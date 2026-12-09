import csv
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import msrc_rce_report as r  # noqa: E402

FIX = ROOT / "tests" / "fixtures"


@pytest.fixture
def cfg():
    return r.load_config(ROOT / "config.toml")


@pytest.fixture
def vulns(cfg):
    doc = json.loads((FIX / "cvrf_2099_dec.json").read_text())
    out = r.parse_cvrf(doc)
    for v in out:
        r.evaluate(v, cfg)
    return {v.cve: v for v in out}


def test_patch_tuesday_dates():
    assert r.patch_tuesday(2026, 12) == dt.date(2026, 12, 8)
    assert r.patch_tuesday(2026, 11) == dt.date(2026, 11, 10)
    assert r.patch_tuesday(2026, 9) == dt.date(2026, 9, 8)    # 1st is a Tuesday -> 8th
    assert r.cvrf_id(2026, 12) == "2026-Dec"


def test_parse_vector_and_exploit_status():
    assert r.parse_vector("CVSS:3.1/AV:N/PR:N/UI:N")["UI"] == "N"
    s = r.parse_exploit_status("Publicly Disclosed:No;Exploited:Yes;Latest Software Release:Exploitation Detected")
    assert s["exploited"] == "Yes" and s["latest software release"] == "Exploitation Detected"


def test_revision_formatting():
    assert r._revision("1.0000000000") == "1"
    assert r._revision("2.1000000000") == "2.1"
    assert r._revision("10") == "10"


def test_parsing_fields(vulns):
    v = vulns["CVE-2099-0001"]
    assert v.exploited and not v.publicly_disclosed
    assert v.max_severity == "Critical"
    assert len(v.products) == 5 and "Windows Server 2025" in v.products
    assert v.kbs == ["5070000"]
    assert v.revision == "1"
    assert vulns["CVE-2099-0007"].kbs == []          # non-numeric remediation ignored


def test_matches(vulns):
    matched = {c for c, v in vulns.items() if v.status == "match"}
    assert matched == {"CVE-2099-0001", "CVE-2099-0002", "CVE-2099-0006"}


def test_vector_order_does_not_matter(vulns):
    assert vulns["CVE-2099-0002"].status == "match"


def test_multiple_score_sets_use_qualifying_set(vulns):
    v = vulns["CVE-2099-0006"]
    assert v.status == "match" and v.base_score == 8.8 and "PR:N" in v.vector


def test_near_misses_name_the_failed_condition(vulns):
    assert vulns["CVE-2099-0003"].failures == ["Base score 7.8"]
    assert vulns["CVE-2099-0004"].failures == ["UI:R"]
    assert vulns["CVE-2099-0008"].failures == ["AV:A"]
    assert all(vulns[c].status == "near_miss" for c in ("CVE-2099-0003", "CVE-2099-0004", "CVE-2099-0008"))


def test_excluded(vulns):
    assert vulns["CVE-2099-0005"].status == "excluded"   # EoP, local
    assert vulns["CVE-2099-0007"].status == "excluded"   # Chromium, no CVSS / impact


def test_threshold_is_inclusive(cfg, vulns):
    cfg["filter"]["min_base_score"] = 8.1
    v = vulns["CVE-2099-0002"]
    r.evaluate(v, cfg)
    assert v.status == "match"


def _run(tmp_path, *extra):
    return r.main(["--cvrf-file", str(FIX / "cvrf_2099_dec.json"), "--kev-file", str(FIX / "kev.json"),
                   "--epss-file", str(FIX / "epss.json"), "--out", str(tmp_path),
                   "--config", str(ROOT / "config.toml"), *extra])


def test_end_to_end_and_rerun(tmp_path, monkeypatch):
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    assert _run(tmp_path) == 0
    month = tmp_path / "2099-12"
    for name in ("report.md", "report.html", "matches.csv", "near_misses.csv", "state.json", "changes.md"):
        assert (month / name).exists(), name
    assert (tmp_path / "README.md").exists()

    md = (month / "report.md").read_text()
    assert "## Exploited in the wild" in md and "CVE-2099-0001" in md and "KEV due 2099-12-29" in md
    # exploited CVE sorted first
    rows = list(csv.DictReader((month / "matches.csv").open()))
    assert [x["cve"] for x in rows] == ["CVE-2099-0001", "CVE-2099-0006", "CVE-2099-0002"]
    assert rows[0]["kev"] == "True" and rows[0]["epss"] == "0.91234"
    assert rows[0]["product_count"] == "5"

    # second run with identical data: nothing rewritten
    before = (month / "state.json").read_text()
    assert _run(tmp_path) == 0
    assert (month / "state.json").read_text() == before
    assert (month / "changes.md").read_text().count("## ") == 1


def test_revision_is_detected(tmp_path, monkeypatch):
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    assert _run(tmp_path) == 0
    doc = json.loads((FIX / "cvrf_2099_dec.json").read_text())
    for v in doc["Vulnerability"]:
        if v["CVE"] == "CVE-2099-0002":          # Microsoft flips exploitation status
            for t in v["Threats"]:
                if t["Type"] == 1:
                    t["Description"]["Value"] = "Publicly Disclosed:No;Exploited:Yes;Latest Software Release:Exploitation Detected"
        if v["CVE"] == "CVE-2099-0003":          # rescored up into scope
            v["CVSSScoreSets"][0]["BaseScore"] = 8.1
    revised = tmp_path / "revised.json"
    revised.write_text(json.dumps(doc))
    assert r.main(["--cvrf-file", str(revised), "--kev-file", str(FIX / "kev.json"), "--no-epss",
                   "--out", str(tmp_path), "--config", str(ROOT / "config.toml")]) == 0
    changes = (tmp_path / "2099-12" / "changes.md").read_text()
    assert "CVE-2099-0002** exploited: `False` → `True`" in changes
    assert "CVE-2099-0003** status: `near_miss` → `match`" in changes


def test_enrichment_failure_does_not_fail_run(tmp_path, monkeypatch):
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    bad = tmp_path / "bad.json"
    bad.write_text("not json")
    assert r.main(["--cvrf-file", str(FIX / "cvrf_2099_dec.json"), "--kev-file", str(bad), "--no-epss",
                   "--out", str(tmp_path / "out"), "--config", str(ROOT / "config.toml")]) == 0
    assert "CISA KEV lookup failed" in (tmp_path / "out" / "2099-12" / "report.md").read_text()
