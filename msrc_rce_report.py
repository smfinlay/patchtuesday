#!/usr/bin/env python3
"""
Patch Tuesday RCE reporter.

Pulls Microsoft's monthly security release from the public MSRC CVRF API,
keeps the CVEs that match the filter in config.toml (by default: network
attack vector, no privileges, no user interaction, Remote Code Execution,
CVSS base score >= 8.0), enriches them with MSRC exploitation status,
CISA KEV and FIRST EPSS, and writes a report to reports/YYYY-MM/.

Re-runs compare against the saved state and only rewrite the report when
something material changed (new/removed CVEs, score, vector, severity,
exploitation status, KEV listing, MSRC revision). Every change is appended
to reports/YYYY-MM/changes.md.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import logging
import os
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

MSRC_BASE = "https://api.msrc.microsoft.com/cvrf/v3.0"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
EPSS_URL = "https://api.first.org/data/v1/epss"
MSRC_CVE_URL = "https://msrc.microsoft.com/update-guide/vulnerability/{cve}"
USER_AGENT = "patchtuesday-rce-report/1.0 (+https://github.com/smfinlay/patchtuesday)"

# CVRF enumerations used by MSRC
THREAT_IMPACT = 0
THREAT_EXPLOIT_STATUS = 1
THREAT_SEVERITY = 3
STATUS_KNOWN_AFFECTED = 3
REMEDIATION_VENDOR_FIX = 2
NOTE_TAG = 7

SEVERITY_RANK = {"critical": 4, "important": 3, "moderate": 2, "low": 1}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]

# Fields compared between runs to decide whether a report needs regenerating.
DIFF_FIELDS = ["status", "base_score", "vector", "max_severity", "exploited",
               "publicly_disclosed", "kev", "revision"]

log = logging.getLogger("rce-report")


# --------------------------------------------------------------------------- #
# Config
# --------------------------------------------------------------------------- #
DEFAULT_CONFIG: dict[str, Any] = {
    "filter": {
        "impact": "Remote Code Execution",
        "min_base_score": 8.0,
        "required_vector": {"AV": "N", "PR": "N", "UI": "N"},
    },
    "report": {"max_products_inline": 4},
}


def load_config(path: Path | None) -> dict[str, Any]:
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    if path and path.exists():
        with path.open("rb") as fh:
            user = tomllib.load(fh)
        for section, values in user.items():
            cfg.setdefault(section, {}).update(values)
    req = cfg["filter"]["required_vector"]
    cfg["filter"]["required_vector"] = {k.upper(): str(v).upper() for k, v in req.items()}
    cfg["filter"]["min_base_score"] = float(cfg["filter"]["min_base_score"])
    return cfg


def describe_filter(cfg: dict[str, Any]) -> str:
    f = cfg["filter"]
    vec = ", ".join(f"{k}:{v}" for k, v in f["required_vector"].items())
    return f"{vec} · Impact = {f['impact']} · CVSS base ≥ {f['min_base_score']:.1f}"


# --------------------------------------------------------------------------- #
# Dates / IDs
# --------------------------------------------------------------------------- #
def cvrf_id(year: int, month: int) -> str:
    return f"{year}-{MONTHS[month - 1]}"


def patch_tuesday(year: int, month: int) -> dt.date:
    first = dt.date(year, month, 1)
    return first + dt.timedelta(days=(1 - first.weekday()) % 7 + 7)


def parse_month(value: str) -> tuple[int, int]:
    try:
        d = dt.datetime.strptime(value, "%Y-%m")
    except ValueError as exc:
        raise SystemExit(f"--month must look like 2026-12, got {value!r}") from exc
    return d.year, d.month


def previous_month(year: int, month: int) -> tuple[int, int]:
    return (year - 1, 12) if month == 1 else (year, month - 1)


# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #
def make_session() -> requests.Session:
    s = requests.Session()
    retry = Retry(total=4, backoff_factor=2, status_forcelist=(429, 500, 502, 503, 504),
                  allowed_methods=("GET",))
    s.mount("https://", HTTPAdapter(max_retries=retry))
    s.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})
    return s


def fetch_cvrf(session: requests.Session, doc_id: str) -> dict | None:
    r = session.get(f"{MSRC_BASE}/cvrf/{doc_id}", timeout=120)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return r.json()


def fetch_kev(session: requests.Session) -> dict[str, dict]:
    r = session.get(KEV_URL, timeout=60)
    r.raise_for_status()
    return index_kev(r.json())


def index_kev(data: dict) -> dict[str, dict]:
    return {v["cveID"].upper(): v for v in data.get("vulnerabilities", []) if v.get("cveID")}


def fetch_epss(session: requests.Session, cves: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for i in range(0, len(cves), 100):
        chunk = cves[i:i + 100]
        r = session.get(EPSS_URL, params={"cve": ",".join(chunk), "limit": len(chunk)}, timeout=60)
        r.raise_for_status()
        out.update(index_epss(r.json()))
    return out


def index_epss(data: dict) -> dict[str, dict]:
    out = {}
    for row in data.get("data", []):
        try:
            out[row["cve"].upper()] = {"epss": float(row["epss"]), "percentile": float(row["percentile"])}
        except (KeyError, TypeError, ValueError):
            continue
    return out


# --------------------------------------------------------------------------- #
# CVRF parsing
# --------------------------------------------------------------------------- #
def _val(x: Any) -> str:
    if isinstance(x, dict):
        x = x.get("Value")
    return "" if x is None else str(x).strip()


def parse_vector(vector: str) -> dict[str, str]:
    parts = {}
    for piece in (vector or "").split("/"):
        if ":" in piece:
            k, v = piece.split(":", 1)
            parts[k.strip().upper()] = v.strip().upper()
    return parts


def parse_exploit_status(text: str) -> dict[str, str]:
    """'Publicly Disclosed:No;Exploited:Yes;Latest Software Release:Exploitation Detected'"""
    out = {}
    for piece in (text or "").split(";"):
        if ":" in piece:
            k, v = piece.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def _to_float(x: Any) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _revision(number: Any) -> str:
    s = "" if number is None else str(number).strip()
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s


@dataclass
class ScoreSet:
    base: float | None
    temporal: float | None
    vector: str
    products: list[str]


@dataclass
class Vuln:
    cve: str
    title: str
    tag: str
    impacts: list[str]
    max_severity: str
    exploited: bool
    publicly_disclosed: bool
    exploitability: str
    score_sets: list[ScoreSet]
    products: list[str]
    kbs: list[str]
    revision: str
    revision_date: str
    # filled in later
    status: str = "excluded"            # match | near_miss | excluded
    failures: list[str] = field(default_factory=list)
    best: ScoreSet | None = None
    kev: dict | None = None
    epss: dict | None = None

    @property
    def base_score(self) -> float | None:
        return self.best.base if self.best else None

    @property
    def vector(self) -> str:
        return self.best.vector if self.best else ""

    @property
    def url(self) -> str:
        return MSRC_CVE_URL.format(cve=self.cve)


def parse_cvrf(doc: dict) -> list[Vuln]:
    names = {p.get("ProductID"): _val(p) for p in
             (doc.get("ProductTree") or {}).get("FullProductName", []) or []}
    vulns: list[Vuln] = []
    for v in doc.get("Vulnerability", []) or []:
        cve = (v.get("CVE") or "").strip().upper()
        if not cve:
            continue
        impacts, severities, exploit = [], [], {}
        for t in v.get("Threats", []) or []:
            desc = _val(t.get("Description"))
            if not desc:
                continue
            if t.get("Type") == THREAT_IMPACT and desc not in impacts:
                impacts.append(desc)
            elif t.get("Type") == THREAT_SEVERITY:
                severities.append(desc)
            elif t.get("Type") == THREAT_EXPLOIT_STATUS and not exploit:
                exploit = parse_exploit_status(desc)
        max_sev = max(severities, key=lambda s: SEVERITY_RANK.get(s.lower(), 0), default="")

        score_sets = [
            ScoreSet(_to_float(s.get("BaseScore")), _to_float(s.get("TemporalScore")),
                     (s.get("Vector") or "").strip(), list(s.get("ProductID") or []))
            for s in v.get("CVSSScoreSets", []) or []
        ]

        product_ids: list[str] = []
        for st in v.get("ProductStatuses", []) or []:
            if st.get("Type") == STATUS_KNOWN_AFFECTED:
                product_ids.extend(st.get("ProductID") or [])
        products = sorted({names.get(pid, pid) for pid in product_ids})

        kbs = sorted({_val(r.get("Description")) for r in v.get("Remediations", []) or []
                      if r.get("Type") == REMEDIATION_VENDOR_FIX and _val(r.get("Description")).isdigit()})

        tag = next((_val(n) for n in v.get("Notes", []) or [] if n.get("Type") == NOTE_TAG), "")
        revs = v.get("RevisionHistory") or []
        last = revs[-1] if revs else {}

        vulns.append(Vuln(
            cve=cve, title=_val(v.get("Title")), tag=tag, impacts=impacts, max_severity=max_sev,
            exploited=exploit.get("exploited", "").lower() == "yes",
            publicly_disclosed=exploit.get("publicly disclosed", "").lower() == "yes",
            exploitability=exploit.get("latest software release", ""),
            score_sets=score_sets, products=products, kbs=kbs,
            revision=_revision(last.get("Number")) if last else "",
            revision_date=str(last.get("Date", ""))[:10],
        ))
    # MSRC occasionally lists a CVE twice; keep the first occurrence.
    seen, unique = set(), []
    for v in vulns:
        if v.cve not in seen:
            seen.add(v.cve)
            unique.append(v)
    return unique


# --------------------------------------------------------------------------- #
# Filtering
# --------------------------------------------------------------------------- #
def evaluate(v: Vuln, cfg: dict[str, Any]) -> None:
    """Sets v.status / v.failures / v.best. A CVE matches if any of its CVSS
    score sets satisfies every condition; otherwise the closest set is kept so
    near misses can say exactly which condition failed."""
    f = cfg["filter"]
    want_impact = f["impact"].casefold()
    impact_ok = any(i.casefold() == want_impact for i in v.impacts)

    candidates: list[tuple[list[str], float, ScoreSet | None]] = []
    for s in v.score_sets or [None]:
        fails = [] if impact_ok else [f"Impact: {', '.join(v.impacts) or 'none listed'}"]
        parts = parse_vector(s.vector) if s else {}
        for key, want in f["required_vector"].items():
            got = parts.get(key)
            if got != want:
                fails.append(f"{key}:{got or '?'}")
        base = s.base if s else None
        if base is None:
            fails.append("No CVSS score")
        elif base < f["min_base_score"]:
            fails.append(f"Base score {base:.1f}")
        candidates.append((fails, -(base or 0.0), s))

    fails, _, best = min(candidates, key=lambda c: (len(c[0]), c[1]))
    v.best, v.failures = best, fails
    v.status = "match" if not fails else "near_miss" if len(fails) == 1 else "excluded"


def enrich(vulns: list[Vuln], kev: dict[str, dict] | None, epss: dict[str, dict] | None) -> None:
    for v in vulns:
        if kev is not None:
            v.kev = kev.get(v.cve)
        if epss is not None:
            v.epss = epss.get(v.cve)


def sort_key(v: Vuln):
    hot = v.exploited or v.kev is not None
    return (not hot, -(v.base_score or 0), -((v.epss or {}).get("epss", 0)), v.cve)


# --------------------------------------------------------------------------- #
# State / diffing
# --------------------------------------------------------------------------- #
def snapshot(vulns: list[Vuln]) -> dict[str, dict]:
    return {
        v.cve: {
            "status": v.status, "title": v.title, "base_score": v.base_score, "vector": v.vector,
            "max_severity": v.max_severity, "exploited": v.exploited,
            "publicly_disclosed": v.publicly_disclosed, "kev": v.kev is not None,
            "revision": v.revision,
        }
        for v in vulns if v.status in ("match", "near_miss")
    }


def diff_snapshots(old: dict[str, dict], new: dict[str, dict]) -> list[str]:
    lines = []
    for cve in sorted(set(old) | set(new)):
        a, b = old.get(cve), new.get(cve)
        if a is None:
            lines.append(f"- **{cve}** added as {_label(b['status'])} — {b['title']}")
        elif b is None:
            lines.append(f"- **{cve}** no longer a match or near miss (was {_label(a['status'])})")
        else:
            changes = [f"{k}: `{a.get(k)}` → `{b.get(k)}`" for k in DIFF_FIELDS if a.get(k) != b.get(k)]
            if changes:
                lines.append(f"- **{cve}** " + "; ".join(changes))
    return lines


def _label(status: str) -> str:
    return {"match": "match", "near_miss": "near miss"}.get(status, status)


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def _md(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def _yes(flag: bool) -> str:
    return "**YES**" if flag else "No"


def _epss_str(v: Vuln) -> str:
    if not v.epss:
        return "—"
    return f"{v.epss['epss']:.1%} (pctl {v.epss['percentile'] * 100:.1f})"


def _products_short(v: Vuln, limit: int) -> str:
    if not v.products:
        return v.tag or "—"
    if len(v.products) <= limit:
        return "; ".join(v.products)
    return f"{v.tag or 'Multiple'} ({len(v.products)} products)"


@dataclass
class Report:
    doc_id: str
    title: str
    release_date: str
    current_release_date: str
    generated: str
    vulns: list[Vuln]
    cfg: dict[str, Any]
    notes: list[str]

    @property
    def matches(self) -> list[Vuln]:
        return sorted((v for v in self.vulns if v.status == "match"), key=sort_key)

    @property
    def near_misses(self) -> list[Vuln]:
        return sorted((v for v in self.vulns if v.status == "near_miss"), key=sort_key)

    def counts(self) -> dict[str, int]:
        m = self.matches
        return {
            "total": len(self.vulns), "matches": len(m), "near_misses": len(self.near_misses),
            "exploited": sum(v.exploited for v in m), "kev": sum(v.kev is not None for v in m),
            "disclosed": sum(v.publicly_disclosed for v in m),
            "critical": sum(v.max_severity.lower() == "critical" for v in m),
        }


def render_markdown(r: Report) -> str:
    c, limit = r.counts(), r.cfg["report"]["max_products_inline"]
    out = [
        f"# Patch Tuesday RCE report — {r.title}",
        "",
        f"**Release:** {r.release_date} · **MSRC document last updated:** {r.current_release_date} · "
        f"**Generated:** {r.generated}",
        "",
        f"**Filter:** {describe_filter(r.cfg)}",
        "",
        "## Summary",
        "",
        "| CVEs in release | Matches | Exploited (MSRC) | In CISA KEV | Publicly disclosed | Critical | Near misses |",
        "|---|---|---|---|---|---|---|",
        f"| {c['total']} | **{c['matches']}** | {c['exploited']} | {c['kev']} | {c['disclosed']} | "
        f"{c['critical']} | {c['near_misses']} |",
        "",
    ]
    hot = [v for v in r.matches if v.exploited or v.kev]
    if hot:
        out += ["## Exploited in the wild", ""]
        for v in hot:
            src = " and ".join(s for s, on in (("MSRC", v.exploited), ("CISA KEV", v.kev)) if on)
            due = f", KEV due {v.kev.get('dueDate')}" if v.kev and v.kev.get("dueDate") else ""
            out.append(f"- [{v.cve}]({v.url}) — {_md(v.title)} (CVSS {v.base_score}; flagged by {src}{due})")
        out.append("")

    out += ["## Matches", ""]
    if r.matches:
        out += ["| CVE | Title | CVSS | Severity | Exploited | KEV | EPSS | MSRC exploitability | Affected | KBs |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for v in r.matches:
            out.append(
                f"| [{v.cve}]({v.url}) | {_md(v.title)} | {v.base_score:.1f} | {v.max_severity or '—'} | "
                f"{_yes(v.exploited)} | {_yes(v.kev is not None)} | {_epss_str(v)} | "
                f"{_md(v.exploitability) or '—'} | {_md(_products_short(v, limit))} | "
                f"{', '.join(v.kbs[:3]) + (' …' if len(v.kbs) > 3 else '') or '—'} |")
    else:
        out.append("_No CVEs in this release meet every condition._")
    out.append("")

    out += ["## Near misses", "", "CVEs that fail exactly one condition.", ""]
    if r.near_misses:
        out += ["| CVE | Title | CVSS | Severity | Exploited | KEV | Missed condition |",
                "|---|---|---|---|---|---|---|"]
        for v in r.near_misses:
            score = f"{v.base_score:.1f}" if v.base_score is not None else "—"
            out.append(f"| [{v.cve}]({v.url}) | {_md(v.title)} | {score} | {v.max_severity or '—'} | "
                       f"{_yes(v.exploited)} | {_yes(v.kev is not None)} | {_md(v.failures[0])} |")
    else:
        out.append("_None._")
    out.append("")

    out += ["## Files", "",
            "- `matches.csv` / `near_misses.csv` — full rows including every affected product and KB",
            "- `report.html` — standalone version of this report for email or sharing",
            "- `changes.md` — what changed between runs as Microsoft revised the release", ""]
    if r.notes:
        out += ["## Notes", ""] + [f"- {n}" for n in r.notes] + [""]
    return "\n".join(out)


HTML_CSS = """
body{font:14px/1.45 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#1f2328;max-width:1200px;margin:24px auto;padding:0 16px}
h1{font-size:22px;margin-bottom:4px}h2{font-size:17px;margin-top:28px;border-bottom:1px solid #d0d7de;padding-bottom:4px}
.meta{color:#59636e;font-size:13px}.kpis{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0}
.kpi{border:1px solid #d0d7de;border-radius:8px;padding:10px 14px;min-width:110px}
.kpi b{display:block;font-size:22px}.kpi span{color:#59636e;font-size:12px}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border:1px solid #d0d7de;padding:6px 8px;text-align:left;vertical-align:top}
th{background:#f6f8fa}tr.hot td{background:#fff1f0}.yes{color:#b42318;font-weight:600}
details summary{cursor:pointer;color:#0969da}a{color:#0969da;text-decoration:none}
"""


def render_html(r: Report) -> str:
    e = html.escape
    c, limit = r.counts(), r.cfg["report"]["max_products_inline"]

    def yes(flag):
        return '<span class="yes">YES</span>' if flag else "No"

    def products(v):
        if len(v.products) <= limit:
            return e("; ".join(v.products) or v.tag or "—")
        items = "".join(f"<li>{e(p)}</li>" for p in v.products)
        return f"<details><summary>{e(v.tag or 'Multiple')} ({len(v.products)})</summary><ul>{items}</ul></details>"

    rows = []
    for v in r.matches:
        cls = ' class="hot"' if v.exploited or v.kev else ""
        rows.append(
            f"<tr{cls}><td><a href='{e(v.url)}'>{e(v.cve)}</a></td><td>{e(v.title)}</td>"
            f"<td>{v.base_score:.1f}</td><td>{e(v.max_severity or '—')}</td><td>{yes(v.exploited)}</td>"
            f"<td>{yes(v.kev is not None)}</td><td>{e(_epss_str(v))}</td><td>{e(v.exploitability or '—')}</td>"
            f"<td>{products(v)}</td><td>{e(', '.join(v.kbs) or '—')}</td><td><code>{e(v.vector)}</code></td></tr>")
    near = []
    for v in r.near_misses:
        score = f"{v.base_score:.1f}" if v.base_score is not None else "—"
        near.append(f"<tr><td><a href='{e(v.url)}'>{e(v.cve)}</a></td><td>{e(v.title)}</td><td>{score}</td>"
                    f"<td>{e(v.max_severity or '—')}</td><td>{yes(v.exploited)}</td><td>{yes(v.kev is not None)}</td>"
                    f"<td>{e(v.failures[0])}</td></tr>")
    kpis = [("CVEs in release", c["total"]), ("Matches", c["matches"]), ("Exploited (MSRC)", c["exploited"]),
            ("In CISA KEV", c["kev"]), ("Critical", c["critical"]), ("Near misses", c["near_misses"])]
    notes = "".join(f"<li>{e(n)}</li>" for n in r.notes)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Patch Tuesday RCE report — {e(r.title)}</title>
<style>{HTML_CSS}</style></head><body>
<h1>Patch Tuesday RCE report — {e(r.title)}</h1>
<div class="meta">Release {e(r.release_date)} · MSRC document last updated {e(r.current_release_date)} · Generated {e(r.generated)}<br>
Filter: {e(describe_filter(r.cfg))}</div>
<div class="kpis">{''.join(f'<div class="kpi"><b>{n}</b><span>{e(l)}</span></div>' for l, n in kpis)}</div>
<h2>Matches</h2>
{'<table><tr><th>CVE</th><th>Title</th><th>CVSS</th><th>Severity</th><th>Exploited</th><th>KEV</th><th>EPSS</th><th>MSRC exploitability</th><th>Affected</th><th>KBs</th><th>Vector</th></tr>' + ''.join(rows) + '</table>' if rows else '<p><em>No CVEs in this release meet every condition.</em></p>'}
<h2>Near misses</h2><p class="meta">CVEs that fail exactly one condition.</p>
{'<table><tr><th>CVE</th><th>Title</th><th>CVSS</th><th>Severity</th><th>Exploited</th><th>KEV</th><th>Missed condition</th></tr>' + ''.join(near) + '</table>' if near else '<p><em>None.</em></p>'}
{f'<h2>Notes</h2><ul>{notes}</ul>' if notes else ''}
</body></html>
"""


CSV_FIELDS = ["cve", "title", "status", "missed_condition", "base_score", "temporal_score", "vector",
              "max_severity", "impact", "exploited", "publicly_disclosed", "msrc_exploitability",
              "kev", "kev_date_added", "kev_due_date", "kev_ransomware", "epss", "epss_percentile",
              "tag", "product_count", "products", "kbs", "msrc_revision", "msrc_revision_date", "url"]


def write_csv(path: Path, vulns: list[Vuln]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        w.writeheader()
        for v in vulns:
            w.writerow({
                "cve": v.cve, "title": v.title, "status": v.status,
                "missed_condition": "; ".join(v.failures), "base_score": v.base_score,
                "temporal_score": v.best.temporal if v.best else None, "vector": v.vector,
                "max_severity": v.max_severity, "impact": "; ".join(v.impacts),
                "exploited": v.exploited, "publicly_disclosed": v.publicly_disclosed,
                "msrc_exploitability": v.exploitability, "kev": v.kev is not None,
                "kev_date_added": (v.kev or {}).get("dateAdded", ""),
                "kev_due_date": (v.kev or {}).get("dueDate", ""),
                "kev_ransomware": (v.kev or {}).get("knownRansomwareCampaignUse", ""),
                "epss": (v.epss or {}).get("epss", ""), "epss_percentile": (v.epss or {}).get("percentile", ""),
                "tag": v.tag, "product_count": len(v.products), "products": "; ".join(v.products),
                "kbs": "; ".join(v.kbs), "msrc_revision": v.revision,
                "msrc_revision_date": v.revision_date, "url": v.url,
            })


def write_index(reports_dir: Path) -> None:
    rows = []
    for state_file in sorted(reports_dir.glob("*/state.json"), reverse=True):
        s = json.loads(state_file.read_text(encoding="utf-8"))
        c = s.get("counts", {})
        month = state_file.parent.name
        rows.append(f"| [{s.get('title', month)}]({month}/report.md) | {s.get('release_date', '')} | "
                    f"{c.get('matches', '')} | {c.get('exploited', '')} | {c.get('kev', '')} | "
                    f"{c.get('near_misses', '')} | {s.get('generated', '')} |")
    body = ["# Patch Tuesday RCE reports", "",
            "| Release | Date | Matches | Exploited | KEV | Near misses | Last updated |",
            "|---|---|---|---|---|---|---|", *rows, ""]
    (reports_dir / "README.md").write_text("\n".join(body), encoding="utf-8")


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def load_json_file(path: str | None) -> Any:
    if not path:
        return None
    return json.loads(Path(path).read_text(encoding="utf-8"))


def resolve_document(session, args) -> tuple[dict | None, str]:
    if args.cvrf_file:
        doc = load_json_file(args.cvrf_file)
        doc_id = _val(((doc.get("DocumentTracking") or {}).get("Identification") or {}).get("ID")) or "local"
        return doc, doc_id
    if args.month:
        y, m = parse_month(args.month)
        doc_id = cvrf_id(y, m)
        return fetch_cvrf(session, doc_id), doc_id
    today = dt.datetime.now(dt.timezone.utc).date()
    y, m = today.year, today.month
    if today >= patch_tuesday(y, m):
        doc = fetch_cvrf(session, cvrf_id(y, m))
        if doc:
            return doc, cvrf_id(y, m)
    # Before this month's release: keep tracking revisions to last month's.
    y, m = previous_month(y, m)
    return fetch_cvrf(session, cvrf_id(y, m)), cvrf_id(y, m)


def folder_for(doc_id: str) -> str:
    try:
        d = dt.datetime.strptime(doc_id, "%Y-%b")
        return f"{d.year}-{d.month:02d}"
    except ValueError:
        return doc_id


def title_for(doc_id: str, doc: dict) -> str:
    try:
        d = dt.datetime.strptime(doc_id, "%Y-%b")
        return f"{MONTH_NAMES[d.month - 1]} {d.year}"
    except ValueError:
        return _val(doc.get("DocumentTitle")) or doc_id


def run(args: argparse.Namespace) -> int:
    cfg = load_config(Path(args.config))
    session = make_session()

    doc, doc_id = resolve_document(session, args)
    if not doc:
        log.info("MSRC has not published %s yet; nothing to do.", doc_id)
        return 0

    vulns = parse_cvrf(doc)
    for v in vulns:
        evaluate(v, cfg)
    log.info("%s: %d CVEs parsed", doc_id, len(vulns))

    notes: list[str] = []
    kev = None
    if not args.no_kev:
        try:
            kev = index_kev(load_json_file(args.kev_file)) if args.kev_file else fetch_kev(session)
        except Exception as exc:  # enrichment must never sink the report
            notes.append(f"CISA KEV lookup failed ({exc.__class__.__name__}); KEV column shows No for all CVEs.")
            log.warning("KEV lookup failed: %s", exc)
    epss = None
    if not args.no_epss:
        wanted = sorted(v.cve for v in vulns if v.status in ("match", "near_miss"))
        try:
            epss = index_epss(load_json_file(args.epss_file)) if args.epss_file else fetch_epss(session, wanted)
        except Exception as exc:
            notes.append(f"EPSS lookup failed ({exc.__class__.__name__}); EPSS column left blank.")
            log.warning("EPSS lookup failed: %s", exc)
    enrich(vulns, kev, epss)

    tracking = doc.get("DocumentTracking") or {}
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    report = Report(
        doc_id=doc_id, title=title_for(doc_id, doc),
        release_date=str(tracking.get("InitialReleaseDate", ""))[:10],
        current_release_date=str(tracking.get("CurrentReleaseDate", ""))[:16].replace("T", " "),
        generated=now, vulns=vulns, cfg=cfg, notes=notes,
    )

    out_dir = Path(args.out) / folder_for(doc_id)
    state_path = out_dir / "state.json"
    new_snap = snapshot(vulns)
    old_state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else None

    changes: list[str] = []
    if old_state is not None:
        if old_state.get("filter") != describe_filter(cfg):
            changes.append(f"- Filter changed to: {describe_filter(cfg)}")
        changes += diff_snapshots(old_state.get("cves", {}), new_snap)
        if not changes and not args.force:
            log.info("No material changes since %s; report left as is.", old_state.get("generated"))
            return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    md = render_markdown(report)
    (out_dir / "report.md").write_text(md, encoding="utf-8")
    (out_dir / "report.html").write_text(render_html(report), encoding="utf-8")
    write_csv(out_dir / "matches.csv", report.matches)
    write_csv(out_dir / "near_misses.csv", report.near_misses)

    changelog = out_dir / "changes.md"
    if old_state is None:
        entry = (f"# Changes — {report.title}\n\n## {now}\n\nFirst report: {report.counts()['matches']} matches, "
                 f"{report.counts()['near_misses']} near misses.\n")
        changelog.write_text(entry, encoding="utf-8")
    elif changes:
        with changelog.open("a", encoding="utf-8") as fh:
            fh.write(f"\n## {now}\n\n" + "\n".join(changes) + "\n")

    state_path.write_text(json.dumps({
        "cvrf_id": doc_id, "title": report.title, "release_date": report.release_date,
        "current_release_date": report.current_release_date, "generated": now,
        "filter": describe_filter(cfg), "counts": report.counts(), "cves": new_snap,
    }, indent=2, sort_keys=True), encoding="utf-8")
    write_index(Path(args.out))

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            if changes:
                fh.write("## Changes this run\n\n" + "\n".join(changes) + "\n\n")
            fh.write(md)
    log.info("Wrote %s (%d matches, %d near misses%s)", out_dir, report.counts()["matches"],
             report.counts()["near_misses"], f", {len(changes)} changes" if changes else "")
    return 0


def build_parser() -> argparse.ArgumentParser:
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0].strip(),
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--month", help="Release to report on, as YYYY-MM (default: latest released)")
    p.add_argument("--config", default=str(here / "config.toml"), help="Filter config (default: config.toml)")
    p.add_argument("--out", default=str(here / "reports"), help="Reports folder (default: reports/)")
    p.add_argument("--force", action="store_true", help="Rewrite the report even if nothing changed")
    p.add_argument("--no-kev", action="store_true", help="Skip CISA KEV enrichment")
    p.add_argument("--no-epss", action="store_true", help="Skip EPSS enrichment")
    p.add_argument("--cvrf-file", help="Use a saved CVRF JSON file instead of the API (testing)")
    p.add_argument("--kev-file", help="Use a saved KEV JSON file instead of the CISA feed (testing)")
    p.add_argument("--epss-file", help="Use a saved EPSS API response instead of the API (testing)")
    p.add_argument("-v", "--verbose", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(message)s")
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
