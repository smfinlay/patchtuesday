# Patch Tuesday RCE report

Automated monthly report of the Microsoft Patch Tuesday vulnerabilities that are
remotely exploitable without credentials or user interaction.

The report keeps a CVE if it meets **all** of these conditions (edit them in [`config.toml`](config.toml)):

| Condition | Default |
|---|---|
| CVSS vector components | `AV:N`, `PR:N`, `UI:N` |
| MSRC impact | Remote Code Execution |
| CVSS base score | ≥ 8.0 |

Each match is enriched with:

- **MSRC exploitation status**: Exploited, Publicly Disclosed, and Microsoft's exploitability assessment
- **CISA KEV**: whether the CVE is in the Known Exploited Vulnerabilities catalog, with its due date
- **EPSS**: FIRST's probability of exploitation in the next 30 days, with its percentile

CVEs that fail exactly one condition (for example, a score of 7.8 or `UI:R`) are listed as **near misses**.

Reports are in [`reports/`](reports/README.md), one folder per month.

## How it works

```
GitHub Actions (Tue/Wed/Fri 19:30 UTC)
  └─ msrc_rce_report.py
       ├─ MSRC CVRF API  api.msrc.microsoft.com/cvrf/v3.0/cvrf/<YYYY-Mon>   (public, no key)
       ├─ CISA KEV feed
       ├─ FIRST EPSS API
       └─ writes reports/YYYY-MM/  → committed back to the repo when something changed
```

- **Release day:** the first run after Microsoft publishes creates the month's report.
- **Revisions:** later runs compare against `state.json`. When Microsoft revises the release (new CVEs, rescoring, an exploitation flag flipping to Yes, a CVE being added to KEV), the script rewrites the report and appends the changes to `changes.md`. When nothing changed it writes and commits nothing, so most scheduled runs finish without a commit.
- **Before Patch Tuesday:** runs earlier in the month keep tracking revisions to the previous month's release.

Each month folder contains:

| File | Contents |
|---|---|
| `report.md` | Summary, exploited-in-the-wild callout, matches, near misses (renders on GitHub) |
| `report.html` | Standalone copy for email or sharing |
| `matches.csv`, `near_misses.csv` | Full rows: every affected product, KBs, vector, KEV and EPSS fields |
| `changes.md` | Log of what changed between runs |
| `state.json` | Snapshot used to detect changes (don't edit) |

The summary is also written to the workflow run's **Summary** tab.

## Setup

1. Push this repository to GitHub.
2. **Settings → Actions → General → Workflow permissions:** choose **Read and write permissions** so the workflow can commit reports. The workflow requests `contents: write`, but some accounts and orgs cap the token at read-only.
3. **Actions → Patch Tuesday RCE report → Run workflow** to produce the first report now. Leave *month* blank for the latest release, or enter one such as `2026-11` to backfill.

## Running locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q                                  # offline tests against a synthetic release
python msrc_rce_report.py                  # latest release
python msrc_rce_report.py --month 2026-11  # a specific month
python msrc_rce_report.py --force          # rewrite even if nothing changed
```

Other flags: `--no-kev`, `--no-epss`, `--out DIR`, `--config FILE`, and `--cvrf-file / --kev-file / --epss-file`
to run from saved JSON.

## Notes

- A CVE with several CVSS score sets (for example, different scores per product) matches if **any** set satisfies every condition. The report shows that set's score and vector.
- MSRC's "Max Severity" is shown for context but isn't filtered on. Microsoft's Critical/Important rating doesn't always follow CVSS. To filter on it as well, it's a one-line change in `evaluate()`.
- If the KEV or EPSS lookup fails, the report is still produced, with a note saying which enrichment is missing.
- GitHub pauses scheduled workflows in public repositories after 60 days without repository activity. The monthly report commits normally keep it active. If the workflow is ever paused, re-enable it from the Actions tab.
