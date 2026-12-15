"""Generate Phase 7 artefacts from the approved baseline.

Reads : 04_SRS/FF-US-001 (stories), FF-RTM-001 v1.1 CSV, FF-BRC-001 (rules), FF-AC-001 (criteria),
        06_Design/FF-UX-001 (screens)
Writes: 07_Development_Support/FF-PB-001 (.md/.csv), FF-SB-001, FF-RTM-001 v2.0 (.md/.csv), FF-BRV-001

Usage : python -I generate_phase7_artifacts.py "<project root>"

All sprint outcomes are SIMULATED (no software has been built). Edit the plan data below, not the outputs.
"""
import csv, io, re, sys, pathlib
from collections import defaultdict, OrderedDict

ROOT = pathlib.Path(sys.argv[1])
SRS, UX, OUT = ROOT / "04_SRS", ROOT / "06_Design", ROOT / "07_Development_Support"
OUT.mkdir(exist_ok=True)
rd = lambda pat, d=SRS: next(d.glob(pat)).read_text(encoding="utf-8")

# ------------------------------------------------------------------ baseline data
stories = OrderedDict()
epic = None
for line in rd("FF-US-001*.md").splitlines():
    m = re.match(r"## (EP-\d+) – (.+)", line)
    if m:
        epic = (m.group(1), m.group(2).strip()); continue
    m = re.match(r"\| (US-\d{3}) \| (.*?) \| (Must|Should|Could)[^|]* \| (\d+) \| ([^|]*)\|", line)
    if m:
        text = re.sub(r"\*\*", "", m.group(2))
        w = re.search(r"I want (?:to )?(.*?), so that", text)
        stories[m.group(1)] = dict(id=m.group(1), epic=epic[0], epic_name=epic[1], pri=m.group(3),
                                   pts=int(m.group(4)), title=(w.group(1) if w else text)[:90],
                                   frs=m.group(5).strip())

screens = defaultdict(list)
for line in rd("FF-UX-001*.md", UX).splitlines():
    m = re.match(r"\| ((?:CUS|RES|RID|ADM)-[A-Z0-9/]+) \|", line)
    if m:
        for s in set(re.findall(r"US-\d{3}", line)):
            screens[s].append(m.group(1))

ac_text = rd("FF-AC-001*.md")
# BA manual review (Phase 7): ACs that test a rule by value/behaviour without citing its ID
CONTENT = {"BRU-01": "AC-009-01", "BRU-03": "AC-002-03, AC-005-01", "BRU-05": "AC-010-01",
           "BRU-06": "n/a – contractual (Legal review)", "BRU-11": "Process – Ops weekly review; data via AC-056-02",
           "BRU-12": "AC-036-02, AC-046-01/02", "BRU-13": "AC-038-01/02", "BRU-15": "AC-045-01..03",
           "BRU-17": "AC-047-01", "BRU-18": "AC-046-01", "BRU-24": "AC-030-02", "BRU-30": "AC-013-01/02",
           "BRU-34": "AC-036-02; US-050 checklist", "BRU-35": "n/a – process (Finance/Legal notice); shown in ADM-A07",
           "BRU-40": "AC-063-01; US-034 checklist", "BRU-45": "AC-010-01, AC-010-04, AC-058-02"}

# ------------------------------------------------------------------ plan (SIMULATED)
SPRINTS = OrderedDict([
    ("S0", dict(dates="11–15 Jan 2027 (W5)", stories="061 062 064 056 048")),
    ("S1", dict(dates="18–29 Jan 2027 (W6–7; 26-Jan holiday)",
                stories="001 002 004 005 006 007 008 009 010 024 025 026 028 029 030 031 013")),
    ("S2", dict(dates="01–12 Feb 2027 (W8–9)",
                stories="025 013 045 046 047 036 037 038 039 040 041 042 015 016 017 018 012 014 049 051 052 054 055")),
    ("S3", dict(dates="15–19 Feb 2027 (W10)", stories="050 053 019 020 021 022 057 058 059")),
])
for s in SPRINTS.values():
    s["stories"] = ["US-" + x for x in s["stories"].split()]
CARRIED = {"US-025": "Re-estimated 5→8 (photo handling, add-ons; scope creep SC-05 removed)",
           "US-013": "Blocked 4 days on COD-cap clarification DQ-02"}
# D-15 proposal: simplified estimates (story: (from, to, change))
D15 = {"US-012": (8, 6, "Gateway hosted checkout only; no custom payment-method UI"),
       "US-016": (5, 3, "Rider location refresh every 30 s; no route line [AC-016-01 changes 15 s → 30 s]"),
       "US-025": (8, 5, "Ops bulk menu import by CSV; owners edit name, price, stock, photo [US-025 checklist changes]"),
       "US-055": (5, 3, "Zone polygon uploaded as a GeoJSON file (no drawing tool); fees and limits editable in UI [AC-055-04 still met]"),
       "US-041": (5, 3, "Rider sees cash-in-hand; deposits recorded by Finance (no in-app deposit flow)"),
       "US-042": (3, 2, "Per-order list + day/week totals; payout history via statement links"),
       "US-049": (3, 2, "Document checklist with reference numbers; no file storage in R1.0"),
       "US-054": (5, 4, "COD refund bank/UPI details captured as a structured note"),
       "US-046": (8, 7, "No longest-idle tie-break in R1.0 (nearest only)"),
       "US-052": (3, 2, "Reassign = unassign + assign (two actions)")}
R11_ORDER = "044 011 063 043 032 003 027 033 066 023 034 060 035".split()
OWNER = {"EP-01": "Aditi (M) / Karan (BE)", "EP-02": "Aditi (M) / Karan (BE)", "EP-03": "Aditi (M) / Karan (BE)",
         "EP-04": "Karan (BE) / Aditi (M)", "EP-05": "Aditi (M) / Farhan (BE-c)", "EP-06": "Aditi (M) / Karan (BE)",
         "EP-07": "Aditi (M) / Karan (BE)", "EP-08": "Sameer (Web) / Divya (BE)", "EP-09": "Sameer (Web) / Divya (BE)",
         "EP-10": "Rohit (M) / Nisha (M-c)", "EP-11": "Farhan (BE-c) / Divya (BE)", "EP-12": "Sameer (Web) / Divya (BE)",
         "EP-13": "Karan (BE)"}

def pts(sid, sprint=None):
    """Points used in a sprint: original, carried re-estimate, or D-15 simplified (S2/S3)."""
    if sprint in ("S2", "S3") and sid in D15:
        return D15[sid][1]
    return stories[sid]["pts"]

sprint_of, status_of = {}, {}
for sp, d in SPRINTS.items():
    for sid in d["stories"]:
        sprint_of[sid] = sp
        if sp == "S0":
            status_of[sid] = "Done (simulated)"
        elif sp == "S1":
            status_of[sid] = "Carried over → S2" if sid in CARRIED else "Done (simulated)"
        elif sp == "S2":
            status_of[sid] = "Committed – in progress"
        else:
            status_of[sid] = "Forecast"
# carried stories finally live in S2
for sid in CARRIED:
    sprint_of[sid] = "S2"; status_of[sid] = "Committed (carried from S1)"
for i, x in enumerate(R11_ORDER):
    sprint_of["US-" + x] = "R1.1"; status_of["US-" + x] = f"R1.1 backlog (rank {i+1})"
sprint_of["US-065"] = "Post-pilot"; status_of["US-065"] = "Pending D-09"
missing = [s for s in stories if s not in sprint_of]
assert not missing, missing

# ------------------------------------------------------------------ helpers
def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def control(doc_id, title, extra=""):
    return f"""# {title}

| Document Control | |
|---|---|
| Document ID | {doc_id} |
| Version | 1.0 – Submitted for Gate 7 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Weeks 7–8, as at 05-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |
| Generated by | `00_Project_Management/tools/generate_phase7_artifacts.py` – edit the plan data in the script, not this file |
{extra}
> **[SIMULATED]** Sprint statuses, completion and velocity are simulated for the case study. **No software has been developed.** "Done (simulated)" means the story *would* have met the Definition of Done in this scenario.
"""

problems = []

# ------------------------------------------------------------------ 1. Product backlog
pb_rows, rank = [], 0
order = []
for sp in ["S0", "S1", "S2", "S3"]:
    for sid in SPRINTS[sp]["stories"]:
        if sid not in order and not (sp == "S1" and sid in CARRIED):
            order.append(sid)
order += ["US-" + x for x in R11_ORDER] + ["US-065"]
for sid in order:
    s = stories[sid]; rank += 1
    sp = sprint_of[sid]
    est = pts(sid, sp)
    note = []
    if sid in D15 and sp in ("S2", "S3"):
        note.append(f"D-15: {D15[sid][0]}→{D15[sid][1]} pts")
    if sid in CARRIED:
        note.append("Carried from S1")
    pb_rows.append([rank, sid, s["epic"], s["title"], s["pri"], s["pts"], est, sp,
                    "R1.0" if sp.startswith("S") else sp, ", ".join(sorted(screens.get(sid, []))) or "Backend",
                    status_of[sid], "; ".join(note) or "–"])
change_items = [
    ["CHG-02", "Ops edits delivery address before pickup (≤ 1 km, in zone)", "Should", 3, 3, "R1.1", "R1.1", "ADM-A03", "Approved for R1.1", "FF-CHG-001"],
    ["CHG-03", "Kitchen order ticket (KOT) printing", "Should?", 5, 5, "R1.1?", "R1.1?", "RES-R02", "Under assessment", "FF-CHG-001"],
    ["CHG-06", "Delivery instructions field for the rider", "Should", 1, 1, "R1.1", "R1.1", "CUS-S08", "Approved for R1.1", "FF-CHG-001"],
    ["CHG-08", "GST summary report export (Finance)", "Should", 2, 2, "R1.1", "R1.1", "ADM-A09", "Approved for R1.1", "FF-CHG-001"],
]
for c in change_items:
    rank += 1
    pb_rows.append([rank, c[0], "CHG", c[1], c[2], c[3], c[4], c[5], c[6], c[7], c[8], c[9]])

must = [s for s in stories.values() if s["pri"] == "Must"]
must_base = sum(s["pts"] for s in must)
plan_pts = {sp: sum(pts(x, sp) for x in d["stories"]) for sp, d in SPRINTS.items()}
s1_done = sum(stories[x]["pts"] for x in SPRINTS["S1"]["stories"] if x not in CARRIED)
must_now = plan_pts["S0"] + s1_done + plan_pts["S2"] + plan_pts["S3"]
d15_saving = sum(a - b for a, b, _ in D15.values())
if must_base != 191: problems.append(f"Must baseline {must_base} != 191")
if must_now != must_base + 3 - d15_saving: problems.append("Must re-plan arithmetic mismatch")

hdr = ["Rank", "ID", "Epic", "Item", "MoSCoW", "Baseline pts", "Current est.", "Sprint / release", "Release", "Screens", "Status", "Notes"]
md = control("FF-PB-001", "Product Backlog") + f"""
The product backlog is the **single ordered list of everything the product might need**. The Product Owner (Sponsor) owns the order. The BA keeps it refined: stories are ready (Definition of Ready, FF-SPP-001 §1), estimated, and traced to requirements and design. Order follows the approved build sequence (FF-RPM-001 §2): enablers first, then the happy path, then the highest-risk logic, then lower-risk features.

## 1. Summary
| Measure | Value |
|---|---|
| Must stories | {len(must)} · baseline {must_base} pts (Gate 4) |
| Must after Sprint 1 re-estimate (+3, US-025) and D-15 simplifications (−{d15_saving}) | **{must_now} pts** *(D-15 accepted at Gate 7)* |
| Delivered (simulated) | S0 {plan_pts['S0']} pts · S1 {s1_done} pts of {plan_pts['S1']} committed |
| Committed S2 / forecast S3 | {plan_pts['S2']} / {plan_pts['S3']} pts |
| Should (R1.1) | {sum(1 for s in stories.values() if s['pri']=='Should')} stories · {sum(s['pts'] for s in stories.values() if s['pri']=='Should')} pts + 4 change items |

## 2. Backlog
{table(hdr, pb_rows)}

*Current est. = points used for planning now (S2/S3 items show D-15 simplified estimates). An Excel copy is in `FF-PB-001_Product_Backlog.csv`.*
"""
(OUT / "FF-PB-001_Product_Backlog.md").write_text(md, encoding="utf-8")
with open(OUT / "FF-PB-001_Product_Backlog.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(pb_rows)

# ------------------------------------------------------------------ 2. Sprint backlogs
parts = [control("FF-SB-001", "Sprint Backlogs (Sprints 0–3)")]
parts.append("A sprint backlog is the set of stories the team **commits to in one sprint**, plus their tasks. Planning context, goals and capacity are in FF-SPP-001; outcomes are in FF-SRN-001.\n")
for sp, d in SPRINTS.items():
    rows = []
    for sid in d["stories"]:
        s = stories[sid]
        if sp == "S1":
            st = "Not done → S2" if sid in CARRIED else "Done (simulated)"
        else:
            st = status_of[sid] if sprint_of[sid] == sp else "–"
        note = CARRIED.get(sid, "") if sp in ("S1", "S2") else ""
        if sp in ("S2", "S3") and sid in D15:
            note = (note + "; " if note else "") + f"D-15: {D15[sid][2]}"
        rows.append([sid, s["epic"], s["title"], pts(sid, sp), OWNER[s["epic"]], st, note or "–"])
    total = sum(r[3] for r in rows)
    parts.append(f"## {sp} – {d['dates']}\n**Planned: {total} pts**" +
                 (f" · **Done (simulated): {s1_done} pts** ({s1_done/total:.0%})" if sp == "S1" else "") + "\n\n" +
                 table(["Story", "Epic", "Story (short)", "Pts", "Owners", "Status", "Notes"], rows) + "\n")
parts.append("""## Example Task Breakdown – Sprint 2 (selected stories)
| Story | Task | Owner | Est. (h) |
|---|---|---|---|
| US-045 Dispatch timing | Compute FRT and dispatch_at on ACCEPTED/EXTENDED/READY events | Farhan | 6 |
| | Scheduler: start search at dispatch_at; immediate if ≤ now (RCD-01 cases 1–4) | Farhan | 8 |
| | Unit tests from RCD-01 worked timelines | Farhan | 4 |
| | Config keys `dispatch.buffer_min`, travel-time cache 60 s | Divya | 3 |
| US-012 Online payment | Gateway order create + hosted checkout launch (D-15 simplification) | Karan | 6 |
| | Signed webhook handler, idempotency key, amount check | Karan | 8 |
| | 2-min status poll + 15-min auto-resolution (BRU-27) | Karan | 5 |
| | Sandbox tests: success, failure, delayed and duplicate webhook | Karan + QA | 4 |
| US-054 Refunds | Refund quote service (SRS §5.4; RCD-02 examples) | Divya | 6 |
| | Approval limits by role (BRU-28) | Divya | 4 |
| | Retry + manual queue after 3 failures in 24 h (BRU-47) | Divya | 5 |
| | ADM-A04 screen with side panel | Sameer | 8 |
""")
(OUT / "FF-SB-001_Sprint_Backlogs.md").write_text("\n".join(parts), encoding="utf-8")

# ------------------------------------------------------------------ 3. RTM v2.0
src = next(SRS.glob("FF-RTM-001*.csv"))
rows = list(csv.reader(io.StringIO(src.read_text(encoding="utf-8-sig"))))
head, body = rows[0], rows[1:]
i_us, i_design, i_status = head.index("User Stories"), head.index("Design (Ph 6)"), head.index("Status")
new_head = head[:i_design] + ["Design (Ph 6)", "Sprint / release (Ph 7)", "Change refs"] + head[i_design + 1:]
new_body, uncovered = [], []
for r in body:
    us = re.findall(r"US-\d{3}", r[i_us])
    scr = sorted({x for u in us for x in screens.get(u, [])})
    spr = sorted({sprint_of.get(u, "?") for u in us}, key=lambda x: (len(x), x))
    chg = sorted({"D-15" for u in us if u in D15} | {"Carried S1→S2" for u in us if u in CARRIED})
    sts = {status_of.get(u, "") for u in us}
    if not us:
        state = r[i_status]; uncovered.append(r[3])
    elif all(s.startswith("Done") for s in sts):
        state = "Built (simulated) – awaiting test"
    elif any(s.startswith(("Committed", "Done")) for s in sts):
        state = "In development (S2)"
    elif all(s.startswith("R1.1") or s.startswith("Pending") for s in sts):
        state = "Deferred – R1.1"
    else:
        state = "Planned"
    nr = r[:i_design] + [", ".join(scr) or "Backend – no screen", ", ".join(spr) or "–", ", ".join(chg) or "–"] + r[i_design + 1:]
    nr[len(nr) - 1] = state
    new_body.append(nr)
with open(OUT / "FF-RTM-001_Requirement_Traceability_Matrix_v2.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(new_head); w.writerows(new_body)
from collections import Counter
sc = Counter(r[-1] for r in new_body)
md = control("FF-RTM-001 (v2.0)", "Requirement Traceability Matrix – v2.0 (development view)",
             "| Supersedes | FF-RTM-001 v1.1 (04_SRS, Gate 4 baseline – kept unchanged for audit) |") + f"""
**What changed from v1.1:** the Design column now holds screen IDs (FF-UX-001, Gate 6). New columns show the sprint or release and any change reference (D-15 simplification, carried stories). Status now reflects the development stage. Test and UAT columns stay TBD until Phases 8 and 10.

## 1. Status Summary ({len(new_body)} rows)
{table(["Status", "Rows"], sorted(sc.items()))}

## 2. Matrix
{table(new_head, new_body)}
"""
(OUT / "FF-RTM-001_Requirement_Traceability_Matrix_v2.md").write_text(md, encoding="utf-8")

# ------------------------------------------------------------------ 4. Business rules validation checklist
brc = rd("FF-BRC-001*.md")
rules = []
for line in brc.splitlines():
    m = re.match(r"\| \**(BRU-\d+)\**[^|]*\| ([^|]+)\| ([^|]+)\| ([^|]+)\| ([^|]+)\| ([^|]+)\| ([^|]*)\|", line)
    if m:
        rules.append([x.strip() for x in m.groups()])
METHOD = {"Computation": "Unit tests with worked examples (RCD-02)", "Constraint": "Boundary + negative tests",
          "Policy": "Scenario tests + Finance/Ops sign-off", "Action enabler": "Timer / event tests (server time)",
          "Inference": "Data-driven tests", "Constraint (contractual)": "Contract review (Legal) – no system test"}
ac_lines = [l for l in ac_text.splitlines() if l.lstrip().startswith(("- **AC-", "- [ ]"))]
brv_rows, gaps = [], []
for rid, name, text, rtype, cfg, owner, us in rules:
    n_ac = sum(1 for l in ac_lines if re.search(rf"{rid}(?!\d)", l))
    sids = re.findall(r"US-\d{3}", us)
    sps = sorted({sprint_of.get(s, "?") for s in sids}, key=lambda x: (len(x), x)) if sids else ["–"]
    if sids and all(status_of.get(s, "").startswith("Done") for s in sids):
        st = "Demonstrated in sprint review (simulated) – QA test pending"
    elif any(sp in ("S2", "S3") for sp in sps):
        st = "To validate in " + "/".join(sp for sp in sps if sp.startswith("S"))
    elif sps and all(sp in ("R1.1", "Post-pilot") for sp in sps):
        st = "R1.1"
    else:
        st = "Process / contractual – no build"
    cfg_ok = "✔ " + cfg if cfg not in ("–", "-", "") else "n/a (fixed rule)"
    content = CONTENT.get(rid, "")
    flag = "" if n_ac or content else "⚠ NOT COVERED"
    if flag: gaps.append(rid)
    brv_rows.append([rid, name, rtype, cfg_ok, ", ".join(sids) or "–", n_ac, content or "–", METHOD.get(rtype, "Scenario tests"), ", ".join(sps), st + (" · " + flag if flag else "")])
if len(rules) != 48: problems.append(f"rule count {len(rules)} != 48")
md = control("FF-BRV-001", "Business Rules Validation Checklist") + f"""
This checklist confirms that **every business rule is implemented, configurable where intended, covered by acceptance criteria, and has a validation method**. It is the BA's check that rules survive the journey from document to code. Rule text is in FF-BRC-001 v1.3.

## 1. Summary
| Measure | Value |
|---|---|
| Rules | {len(rules)} |
| Configurable (parameter defined) | {sum(1 for r in brv_rows if r[3].startswith('✔'))} |
| Cited by rule ID in at least one acceptance criterion | {sum(1 for r in brv_rows if r[5] > 0)} |
| Not cited by ID but covered in content, or a process/contractual rule (BA review) | {sum(1 for r in brv_rows if r[5] == 0 and r[6] != '–')} |
| **Not covered** | **{len(gaps)}**{(': ' + ', '.join(gaps)) if gaps else ''} |

**Phase 7 finding [ACTUAL]:** the first run of this check found 22 rules not cited by ID. A manual review showed 13 were tested by value or behaviour (e.g. AC-013-02 tests the BRU-30 ₹800 COD cap) and 3 were process or contractual. **6 had no criterion at all: BRU-26, 37, 39, 41, 46, 48.** These were added to FF-AC-001 v1.3 (AC-053-03, AC-022-04, AC-057-04, AC-053-04, AC-019-07, AC-005-04). **Recommendation:** cite rule IDs in criteria from now on, so this check needs no manual step.

## 2. Checklist
{table(["Rule", "Name", "Type", "Config parameter", "Stories", "# AC citing ID", "Covered in content (BA review)", "Validation method", "Sprint", "Status"], brv_rows)}

## 3. Validation Questions Asked per Rule (BA checklist)
1. Is the rule implemented in **one place** (a rules or config service), not copied across apps?
2. If configurable: is the default value loaded, is the allowed range enforced, and is a change audit-logged (FF-BRC-001 §3)?
3. Does the UI show the rule's effect to the user *before* it applies (refunds, COD eligibility, timers)?
4. Is there a boundary test on each side of every threshold (e.g. 179/181 s, ₹300/₹301, 2.8/3.2 km)?
5. Is the rule ID logged with the event it affected (cancellations, refunds), so KPI-08 and audits can use it?
"""
(OUT / "FF-BRV-001_Business_Rules_Validation_Checklist.md").write_text(md, encoding="utf-8")

print(f"Stories {len(stories)} | Must {must_base} -> {must_now} (D-15 saves {d15_saving}) | "
      f"plan S0 {plan_pts['S0']} S1 {plan_pts['S1']} (done {s1_done}) S2 {plan_pts['S2']} S3 {plan_pts['S3']}")
print(f"RTM rows {len(new_body)} status {dict(sc)} | rows without stories: {len(uncovered)}")
print(f"Rules {len(rules)} | rules without AC: {gaps}")
print("Problems:", problems or "none")
