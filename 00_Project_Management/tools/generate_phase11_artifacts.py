"""Phase 11 helper: fills the configuration-parameter table in FF-TECH-001 from the rules catalogue and
checks the summary counts written in the Phase 11 checklists.

The system and all statuses are SIMULATED. This script only keeps the documents consistent with each other.
Usage : python -I generate_phase11_artifacts.py "<project root>"
"""
import re, sys, pathlib
from collections import Counter

ROOT = pathlib.Path(sys.argv[1]); D11 = ROOT / "11_Deployment_Handover"
problems = []

# ---- 1. parameter table from FF-BRC-001
brc = next((ROOT / "04_SRS").glob("FF-BRC-001_*.md")).read_text(encoding="utf-8")
rows = []
for line in brc.splitlines():
    if not re.match(r"^\| \**BRU-\d+", line): continue
    c = [x.strip() for x in line.strip("|").split(" | ")]
    rid = re.search(r"BRU-\d+", c[0]).group(0)
    params = re.findall(r"`([^`]+)`(?:\s*\(([^)]*)\))?", c[4])
    rows.append((rid, re.sub(r"\*", "", c[1]), params, c[5]))
tbl = "| Rule | Name | Parameter | Launch value | Owner (BRC) |\n|---|---|---|---|---|\n"
n_params = 0
for rid, name, params, owner in rows:
    if not params: continue
    for p, v in params:
        n_params += 1
        if (v or "").startswith("TBD-06"): v = "n/a – promo codes are R1.1"
        if (v or "").startswith("TBD"): problems.append(f"{p} still has an open TBD value: {v}")
        tbl +=f"| {rid} | {name} | `{p}` | {v or 'see rule'} | {owner} |\n"
no_param = [r[0] for r in rows if not r[2]]
tbl += (f"\n**{n_params} parameters** from {sum(1 for r in rows if r[2])} rules. Rules without a parameter ({len(no_param)}: "
        f"{', '.join(no_param)}) are fixed policy, process or computation rules. "
        "Also set at launch: the release switch `zone.indore.live` (operational flag, not a business rule). "
        "TBD values were closed at go-live (FF-SRS-001 v1.2 §9) [SIMULATED decisions].\n")
tech = D11 / "FF-TECH-001_Technical_Documentation.md"
t = tech.read_text(encoding="utf-8")
t = re.sub(r"<!-- PARAMS:START -->.*?<!-- PARAMS:END -->", "<!-- PARAMS:START -->\n" + tbl + "<!-- PARAMS:END -->", t, flags=re.S)
tech.write_text(t, encoding="utf-8")
if "`cancel.grace_cost_bearer`" not in tbl: problems.append("D-16 parameter missing from table")

# ---- 2. checklist counts
def statuses(path, pattern):
    out = Counter()
    for line in (D11 / path).read_text(encoding="utf-8").splitlines():
        if re.match(pattern, line):
            st = line.rstrip(" |").split(" | ")[-1].strip()
            key = ("Open – non-blocking" if "non-blocking" in st else "Open – blocking" if "blocking" in st
                   else "n/a" if st.startswith("n/a") else "Done" if st.startswith("Done") else st)
            out[key] += 1
    return out
drc = statuses("FF-DRC-001_Deployment_Readiness_Checklist.md", r"^\| [A-K]\d+ \|")
txt = (D11 / "FF-DRC-001_Deployment_Readiness_Checklist.md").read_text(encoding="utf-8")
for k, label in [("Done", "Done"), ("Open – non-blocking", "Open – non-blocking"), ("n/a", "n/a")]:
    m = re.search(rf"^\| {re.escape(label)} \| (\d+)", txt, re.M)
    if not m or int(m.group(1)) != drc[k]: problems.append(f"DRC summary {label}: written {m and m.group(1)} vs counted {drc[k]}")
if drc["Open – blocking"]: problems.append("DRC has a blocking item open")
pgv = statuses("FF-PGV-001_Payment_Gateway_Verification_Checklist.md", r"^\| PG-\d+ \|")
hih = statuses("FF-HIH-001_Hosting_Infrastructure_Handover_Checklist.md", r"^\| H-\d+ \|")
sch = statuses("FF-SCH-001_Source_Code_Repository_Handover_Checklist.md", r"^\| C\d+ \|")
print("Parameters:", n_params, "| DRC:", dict(drc), "| PGV:", dict(pgv), "| HIH:", dict(hih), "| SCH:", dict(sch))
print("Problems:", problems or "none")
