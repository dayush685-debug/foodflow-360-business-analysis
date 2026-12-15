"""Generate Phase 9 (QA Validation) artefacts from SIMULATED execution data.

EVERYTHING produced here is SIMULATED. No software exists and no test was run. The outcomes below are an
illustrative scenario designed for learning; they are not evidence of anything.

Reads : 08_QA_Strategy/FF-TC-001 CSV, 07_Development_Support/FF-PB-001 CSV, 04_SRS (AC, US, BRC, NFRD)
Writes: 09_QA_Validation/ FF-TEL-001 (log .md/.csv), FF-TER-001, FF-DR-001 (.md/.csv), FF-BTR-001, FF-RCR-001,
        FF-RTR-001, FF-RGC-001, FF-OIR-001
Usage : python -I generate_phase9_artifacts.py "<project root>"
"""
import csv, re, sys, pathlib
from collections import Counter, defaultdict, OrderedDict

ROOT = pathlib.Path(sys.argv[1]); OUT = ROOT / "09_QA_Validation"; OUT.mkdir(exist_ok=True)
SRS = ROOT / "04_SRS"
rd = lambda pat: next(SRS.glob(pat)).read_text(encoding="utf-8")
TC = list(csv.DictReader(open(ROOT / "08_QA_Strategy/FF-TC-001_Detailed_Test_Cases.csv", encoding="utf-8-sig")))
TCD = {t["Test Case ID"]: t for t in TC}
PB = list(csv.DictReader(open(ROOT / "07_Development_Support/FF-PB-001_Product_Backlog.csv", encoding="utf-8-sig")))
SPRINT = {r["ID"]: r["Sprint / release"] for r in PB}
SPRINT["US-052"] = "S3"   # SIMULATED: carried over from S2 (S2 delivered 80 of 82 points)

# ------------------------------------------------------------------ SIMULATED timeline
BUILDS = OrderedDict([
 ("RC1",   ("15-Feb-2027 09:00", "S0–S2 stories (US-052 carried to S3)")),
 ("RC1.1", ("17-Feb-2027 10:00", "Hotfix: DEF-001, 002, 003, 004")),
 ("RC2",   ("18-Feb-2027 09:00", "S3 stories + fixes DEF-007, 008, 010, 011, 021, 022, 023")),
 ("RC2.1", ("19-Feb-2027 12:00", "Fixes DEF-004 (reopened), 005, 006, 017, 018 (attempt), 019, 025, 026")),
])
def build_on(date):
    return {"15-Feb": "RC1", "16-Feb": "RC1", "17-Feb": "RC1.1", "18-Feb": "RC2", "19-Feb": "RC2.1"}[date]

NOT_RUN = {  # dropped under the plan's fallback (D-17 not decided at Gate 8) – all P3
 "TC-AUTH-008": "90-day session; low risk", "TC-CART-003": "24 h cart persistence", "TC-DISC-005": "No-match search message",
 "TC-ORD-021": "Photo 2 MB limit", "TC-RAT-005": "Rating edit restrictions", "TC-CAN-014": "Hidden cause codes (UI)",
 "TC-TRK-010": "SMS when push disabled"}
BLOCKED = {"TC-FIN-006": "Tax lines cannot be verified until Finance approves rates (TBD-01, R-21). Mechanics checked with the illustrative table: numbering and GSTIN OK."}
CYCLE2_OVERRIDE = {"TC-PLT-004", "TC-PLT-007", "TC-PLT-008", "TC-PLT-009", "TC-PLT-013"}  # performance/security runs on 18-Feb
TESTER = lambda tc: ("Ayush (BA)" if re.match(r"TC-(CART|PAY|REF|FIN|CAN)", tc) else
                     "Sameer (dev pair-test)" if re.match(r"TC-(DSP|DEL)", tc) else
                     "Divya (dev pair-test)" if tc.startswith("TC-ADM") else "Rahul (QA)")

# (id, title, area, found_by, req, found_date, sev, exposure, default_pri, final_pri, reason, classification,
#  actual, impact, workaround, root_cause, status, fail_tcs, events[(date, build, tcs, result, note)])
D = [
("DEF-001","[Bill] Totals ending in ₹0.50 round down (banker's rounding) – ₹386.50 billed as ₹386","Order placement","TC-CART-004","US-010, AC-010-01, BRU-45","15-Feb","S2","E1","P1","P1","Override 1 – money on every half-rupee bill; invoice would not match payment",
 "Defect","Payable shown ₹386 (rounding −0.50). RCD-02 example A expects ₹387. Library default HALF_EVEN used.","Every bill whose total ends in .50 (common: GST on fees is often x.50) is under-charged by ₹0.50 and COD cap decisions shift","None","Code – rounding mode not set (HALF_EVEN default)","Closed",["TC-CART-004"],
 [("17-Feb","RC1.1",["TC-CART-004","TC-CART-005","TC-PAY-015"],"Passed","₹387 / ₹250 / ₹801 as expected")]),
("DEF-002","[Payments] Late success webhook revives an order already auto-failed at 15 min","Payments","TC-PAY-012","US-014, BRU-27, NFR-REL-04","15-Feb","S1","E3","P1","P1","Money + food lost; restaurant prepares a refunded order",
 "Defect","Webhook at 16:00 moved order to PLACED and alerted Rasoi Junction while the auto-refund was also processed.","Any gateway delay > 15 min → free food and restaurant dispute","Ops cancels manually if noticed","Code – state guard missing on webhook handler","Closed",["TC-PAY-012"],
 [("17-Feb","RC1.1",["TC-PAY-012","TC-PAY-006"],"Passed","Order stays PAYMENT_FAILED; webhook logged and ignored")]),
("DEF-003","[Security] Customer can read another customer's order (name, address, items) by changing the order ID","Platform","TC-PLT-006","NFR-SEC-02, BRU-40, CR-01","16-Feb","S1","E3","P1","P1","Override 2 – personal-data exposure (DPDP)",
 "Defect","GET /orders/{id} with customer A's token returned customer B's order with full address.","Any logged-in user could enumerate orders → personal data breach","None","Code – object-level authorisation missing","Closed",["TC-PLT-006"],
 [("17-Feb","RC1.1",["TC-PLT-006"],"Passed","403 for other customers' orders"), ("18-Feb","RC2",["TC-PLT-006"],"Passed","Re-run incl. invoices (S3): 403")]),
("DEF-004","[Dispatch] Rider with cash-in-hand exactly ₹2,000 still receives COD orders","Delivery assignment","TC-DSP-007","US-046, AC-046-02, BRU-32","16-Feb","S2","E2","P2","P1","Override 1 – cash risk to rider and FoodFlow",
 "Defect","Offer sent to rider with ₹2,000 (check used '>' instead of '≥'). After fix, manual assignment (US-052) still allowed it – reopened 18-Feb.","Riders carry more cash than policy allows; loss and safety exposure","Ops checks cash before assigning","Code – boundary operator; same rule duplicated in manual-assign path","Closed",["TC-DSP-007"],
 [("17-Feb","RC1.1",["TC-DSP-007"],"Passed","Rider at ₹2,000 skipped"),
  ("18-Feb","RC2",["TC-ADM-009"],"Failed","REOPENED – Ops could manually assign a COD order to the ₹2,000 rider"),
  ("19-Feb","RC2.1",["TC-ADM-009","TC-DSP-007"],"Passed","Rule moved to one shared eligibility check; both paths block")]),
("DEF-005","[Cancellation] Grace period uses the phone's clock – 100 % refund offered at 61 s when the device clock is behind","Cancellations","TC-CAN-002","US-019, AC-019-03, BRU-22, IX-04","18-Feb","S2","E2","P2","P1","Override 1 – refunds money not due",
 "Defect","Device clock 20 s slow: Cancel at server 61 s showed and processed 100 % (₹387).","Customers with wrong clocks get full refunds after cooking started; restaurant/FoodFlow bears cost","None","Code – client time used for quote","Closed",["TC-CAN-002"],
 [("19-Feb","RC2.1",["TC-CAN-002"],"Passed","Quote from server time: 59 s → ₹387, 61 s → ₹0")]),
("DEF-006","[Cancellation] Cancel sheet keeps showing ₹387 refund after grace expires while the sheet is open","Cancellations","TC-CAN-006","US-019, FF-UX-005 §2.2","18-Feb","S2","E2","P2","P1","Override 1 – money; customer told one amount, gets another",
 "Defect","Sheet opened at 50 s, confirmed at 65 s: screen said ₹387, server (correctly) refunded ₹0 → misleading message.","Complaints and support calls; consumer-protection risk (CR-05)","None","Code – sheet does not re-quote","Closed",["TC-CAN-006"],
 [("19-Feb","RC2.1",["TC-CAN-006"],"Passed","Sheet re-quotes to ₹0 before confirm")]),
("DEF-007","[Restaurant] Acceptance timeout counted from when the dashboard showed the order, not from PLACED – auto-cancel at ~184 s","Order placement","TC-ORD-007","US-030, AC-030-03, BRU-08 v1.3","16-Feb","S3","E2","P3","P2","BRU-08 was explicitly changed at Gate 7 (DQ); Ops 120 s alert also late",
 "Defect","Auto-cancel at 184 s and Ops alert at 124 s (timer started on dashboard receipt).","Customer waits a few extra seconds; Ops alerts drift","None","Code – timer anchored to wrong event","Closed",["TC-ORD-007"],
 [("18-Feb","RC2",["TC-ORD-007","TC-ORD-008","TC-ADM-006"],"Passed","180 s / 120 s from PLACED")]),
("DEF-008","[Restaurant] New-order sound stops after the first of two new orders is acknowledged","Order placement","TC-ORD-002","US-029, AC-029-02","16-Feb","S2","E2","P2","P2","Peak-hour orders may be missed → timeouts",
 "Defect","Order 2 stayed in New silently after order 1 acknowledged.","Missed orders at peak → restaurant-caused cancellations (BO-02)","Staff watch the New column","Code","Closed",["TC-ORD-002"],
 [("18-Feb","RC2",["TC-ORD-002","TC-ORD-001"],"Passed","Sound continues until both acknowledged")]),
("DEF-009","[Tracking] Delay push sent when ETA slips exactly 10 min (rule: more than 10)","Tracking","TC-TRK-006","US-017, AC-017-01, BRU-44","16-Feb","S3","E2","P3","P3","One extra message; no money or safety impact",
 "Defect","Push sent at +10 min.","Slightly more notifications than designed","None needed","Code – '≥' instead of '>'","Open",["TC-TRK-006"],[]),
("DEF-010","[Refunds] Support refund of exactly ₹300.00 sent for Ops approval (limit is up to ₹300)","Refunds","TC-REF-007","US-054, AC-054-01, BRU-28","15-Feb","S3","E2","P3","P3","Extra approval step only; no wrong money",
 "Defect","₹300.00 queued for Ops; ₹250 issued; ₹300.01 queued (correct).","Small extra Ops workload","Ops approves","Code – '<' instead of '≤'","Closed",["TC-REF-007"],
 [("18-Feb","RC2",["TC-REF-007"],"Passed","₹300.00 issued by Support")]),
("DEF-011","[Delivery] Rider at the restaurant inside a multi-storey food court cannot confirm pickup – GPS reads 240 m away","Delivery","EXP-RID-1 (exploratory); TC-DEL-006","US-039, AC-039-02","16-Feb","S2","E2","P2","P2","Riders blocked at some restaurants; Ops override is the only path",
 "Requirement gap","AC-039-02 uses a hard 200 m radius and is silent on GPS accuracy; indoor accuracy was ±80–120 m.","Pickups delayed at indoor locations; Ops load","Ops confirms pickup on the board","Requirement ambiguity – resolved by DQ-24 (accept if distance − reported accuracy, capped at 100 m, is ≤ 200 m)","Closed",[],
 [("18-Feb","RC2",["TC-DEL-006"],"Passed","Original 199/201 m checks pass; added indoor step (accuracy 90 m, distance 240 m) → accepted")]),
("DEF-012","[Finance] Restaurant statement net differs by the GST part of item refunds (₹2.25 in RCD-02 example E)","Finance","TC-FIN-001","US-057, AC-057-01, DQ-20","18-Feb","S2","E2","P2","P1","Override 1 – payouts wrong; cannot be fixed until Finance decides who bears refund GST",
 "Requirement gap","Statement deducts ₹47.25 per naan refund; Finance's expected sheet deducts ₹45.00. Requirement silent (DQ-20 open).","Every restaurant-fault item refund mis-states payout by the GST portion","Finance adjusts manually in the payout file","Requirement ambiguity – DQ-20 open since 02-Feb","Open",["TC-FIN-001"],[]),
("DEF-013","[Finance] Statement should show a per-order GST breakdown column","Finance","TC-FIN-001 (review by Priya)","US-057","18-Feb","–","–","–","–","Not in any approved requirement",
 "Change request","Request raised by Finance while reviewing the statement; current output matches AC-057-01.","Nice to have for reconciliation","Export order report and join","n/a","Converted to CR (CHG-09)",[],[]),
("DEF-014","[Checkout] Delivery fee ₹30 for an address 2.9 km away","Order placement","TC-CART-006","US-010, BRU-04","15-Feb","–","–","–","–","Works as specified",
 "Not a defect","Tester measured straight-line distance; BRU-04 uses road distance (3.4 km by road) → ₹30 correct. Re-run with TD-1 addresses passed.","None","n/a","Tester used wrong data","Rejected – Not a defect",["TC-CART-006"],
 [("16-Feb","RC1",["TC-CART-006"],"Passed","2.8 → ₹20, 3.0 → ₹20, 3.2 → ₹30 (road distance)")]),
("DEF-015","[Notifications] Cancellation SMS not received","Tracking","TC-TRK-002","US-015, US-061","15-Feb","–","–","–","–","Environment",
 "Environment issue","QA env SMS sink routed only the OTP template; other templates dropped. Config fixed by CTO 16-Feb.","None in product","n/a","Environment configuration","Closed – Environment",["TC-TRK-002"],
 [("16-Feb","RC1",["TC-TRK-002"],"Passed","Confirmation, cancellation and refund SMS received in sink")]),
("DEF-016","[Payments] COD offered for a ₹800.50 subtotal","Payments","TC-PAY-015","US-013, BRU-30","15-Feb","S2","E2","P2","P1","Same root cause as DEF-001",
 "Duplicate","₹800.50 rounded to ₹800 → COD offered. Duplicate of DEF-001.","See DEF-001","–","See DEF-001","Closed – Duplicate of DEF-001",["TC-PAY-015"],[]),
("DEF-017","[Performance] Rider offer reaches device in 3.8 s at p95 under peak load (target ≤ 3 s)","Delivery assignment","TC-PLT-009","US-038, AC-038-03, NFR-PERF-04","18-Feb","S2","E1","P1","P1","Every order; 30 s offer window shrinks",
 "Defect","Peak run 600 orders/h: p95 3.8 s, p50 1.4 s.","Riders miss offers → slower assignment (BO-03)","None","Code – push sent at normal priority","Closed",["TC-PLT-009"],
 [("19-Feb","RC2.1",["TC-PLT-009"],"Passed","High-priority push: p95 2.6 s")]),
("DEF-018","[Performance] Home screen p90 load 2.6 s on low-end device (target ≤ 2.0 s)","Platform","TC-PLT-007","US-005, AC-005-03, NFR-PERF-01","18-Feb","S3","E1","P2","P2","Slower first impression; conversion risk (BO-01) but app usable",
 "Defect","p90 2.6 s on 3 GB Android 10 device; after image-size fix 2.2 s.","Possible lower conversion on low-end phones","None","Code – full-size images; further work needs API change","Open",["TC-PLT-007"],
 [("19-Feb","RC2.1",["TC-PLT-007"],"Failed","Improved to p90 2.2 s – still above 2.0 s")]),
("DEF-019","[Delivery] Ops can override delivery OTP through the API without a reason","Delivery","TC-DEL-011","US-040, US-059, BRU-19","18-Feb","S3","E3","P3","P2","Audit gap on a fraud-sensitive action",
 "Defect","UI requires reason; API accepts blank reason and writes audit entry without it.","Untraceable overrides","Ops supervisor review","Code – validation only in UI","Closed",["TC-DEL-011"],
 [("19-Feb","RC2.1",["TC-DEL-011"],"Passed","API rejects blank reason")]),
("DEF-020","[Admin] Uploading an invalid GeoJSON zone file shows an error page (HTTP 500)","Admin","TC-ADM-013","US-055, AC-055-04","16-Feb","S3","E3","P3","P3","Admin-only, rare, workaround",
 "Defect","Server error page instead of a validation message; valid files work.","Ops confused; no data change","Validate file before upload","Code – missing error handling","Open",["TC-ADM-013"],[]),
("DEF-021","[Accessibility] At 130 % font size the Pay button amount is cut off on a 320 dp screen","Order placement","ACC-02 / DEV-01 checklist","US-010, UI-01, FF-UX-006 D4/D6","16-Feb","S3","E2","P2","P2","Customer may not see the amount before paying",
 "Defect","'Pay ₹38…' truncated.","Low-vision users on small phones","Scroll to bill summary","Code – fixed width","Closed",[],
 [("18-Feb","RC2",[],"Passed","Checklist ACC-02 / DEV-01 re-run: full amount visible")]),
("DEF-022","[Search] Veg marker on search results shows the icon without the text label","Order placement","TC-DISC-007","US-007, UI-06","15-Feb","S4","E1","P3","P3","Accessibility principle UI-06",
 "Defect","Icon only on result cards (menu screen correct).","Colour-blind users","Open the menu","Code","Closed",["TC-DISC-007"],
 [("18-Feb","RC2",["TC-DISC-007"],"Passed","Icon + 'Veg' label shown")]),
("DEF-023","[Refunds] Refund-failure counter counts failures across all of a customer's refunds, not per refund","Refunds","TC-REF-011","US-054, AC-054-05, BRU-47","16-Feb","S3","E3","P3","P2","Healthy refunds pushed to manual queue → Finance workload, slower refunds",
 "Requirement gap","Two failures on refund A + one on refund B sent B to manual queue. BRU-47 did not say 'per refund'.","Manual queue grows; customers wait longer","Finance processes manually","Requirement ambiguity – resolved by DQ-25 ('per refund transaction')","Closed",["TC-REF-011"],
 [("18-Feb","RC2",["TC-REF-011"],"Passed","Counter per refund")]),
("DEF-024","[Tracking] 'Last updated 1 min ago' label never increases (stays '1 min' at 3 min)","Tracking","TC-TRK-005","US-016, AC-016-03","16-Feb","S4","E2","P4","P4","Cosmetic; stale state is still shown",
 "Defect","Label stuck at '1 min ago'.","Minor confusion","None needed","Code","Open",["TC-TRK-005"],[]),
("DEF-025","[Ratings] Rating API accepts a rating from a customer who did not place the order","Customer","TC-RAT-006","US-022, BRU-36","18-Feb","S2","E3","P2","P2","Fake ratings possible through the API",
 "Defect","Customer B rated customer A's order through the API.","Rating manipulation","None","Code – ownership check missing","Closed",["TC-RAT-006"],
 [("19-Feb","RC2.1",["TC-RAT-006"],"Passed","403 for non-owner")]),
("DEF-026","[Audit] Audit entries for menu changes made by CSV import have no 'before' values","Admin","TC-ADM-015","US-059, US-025","18-Feb","S3","E3","P3","P2","US-059 requires before/after for every admin action",
 "Defect","Import writes 'after' only.","Cannot reconstruct menu price history","Keep the CSV files","Code","Closed",["TC-ADM-015"],
 [("19-Feb","RC2.1",["TC-ADM-015"],"Passed","Before and after recorded")]),
]
KEYS = ["id","title","area","found_by","req","found","sev","exp","dpri","pri","reason","cls","actual","impact","workaround","root","status","fail_tcs","events"]
DEF = [dict(zip(KEYS, d)) for d in D]
DEFD = {d["id"]: d for d in DEF}
OPEN_STATUSES = {"Open"}

# ------------------------------------------------------------------ build execution log
def sprint_of(tc):
    us = re.findall(r"US-\d{3}", TCD[tc]["Requirement ID"])
    order = {"S0": 0, "S1": 1, "S2": 2, "S3": 3}
    return max((SPRINT.get(u, "S0") for u in us), key=lambda s: order.get(s, 0), default="S0")
CRIT = {"TS-08","TS-09","TS-10","TS-11","TS-25","TS-26","TS-27","TS-28"}
HIGH = {"TS-12","TS-13","TS-14","TS-17","TS-18","TS-19","TS-20","TS-21","TS-22","TS-23","TS-39","TS-33","TS-34"}
first_fail = {}
for d in DEF:
    for t in d["fail_tcs"]: first_fail.setdefault(t, d)
first_fail["TC-ADM-009"] = DEFD["DEF-004"]   # reopen found by first run of carried story
first_fail_date = {"TC-ADM-009": "18-Feb"}

ACTUAL_OK = {
 "TC-CART-005": "Payable ₹250 (GST 9.95 + 6.30, rounding −0.25) – matches RCD-02 B",
 "TC-PAY-001": "Sandbox UPI success → PLACED; confirmation 2.1 s after webhook",
 "TC-PAY-006": "Replayed webhook ignored; 1 order, 1 charge", "TC-PAY-007": "Forged webhook rejected (signature); alert raised",
 "TC-PAY-011": "14:59 pending; 15:00 PAYMENT_FAILED, refund initiated, push + SMS sent",
 "TC-PAY-014": "₹800 → COD offered; ₹801 → hidden with message", "TC-ORD-001": "Alert on dashboard in 2.4 s; sound every 10 s",
 "TC-DSP-001": "Search started 19:12:20", "TC-DSP-009": "29 s accept → assigned; 30 s → next rider offered",
 "TC-DSP-013": "No flag at 4:59; Ops alert at 5:00", "TC-DSP-014": "Cancel prompt at 15:00; refund 100 %, restaurant paid",
 "TC-DEL-009": "OTP 7309 accepted; DELIVERED; earnings +₹38", "TC-DEL-010": "3rd wrong OTP → 'Call Ops for help'",
 "TC-CAN-001": "Quote and refund ₹387 (100 %)", "TC-REF-005": "Quote ₹47.25 (₹40 + ₹5 packaging + GST)", "TC-REF-006": "₹387.00 refunded",
 "TC-FIN-002": "Flat-fee statement reconciles to line total", "TC-FIN-003": "₹0 variance; ₹50 flagged for second rider",
 "TC-FIN-005": "Preparer blocked from approving; second user approved", "TC-FIN-007": "Invoice total ₹387 = amount paid",
 "TC-FIN-008": "50 invoices, sequence continuous, no duplicates", "TC-PLT-004": "Average 11.6 maps calls per order (50 orders)",
 "TC-PLT-008": "Search p90 1.1 s", "TC-PLT-013": "Scan: 0 High/Critical; 3 Low findings logged for hardening backlog",
 "TC-DSP-015": "Blocked on 16-Feb (DQ-23 open). 18-Feb with 45 s threshold: order back in search at 45 s; Ops flagged",
 "TC-TRK-003": "Map refreshed every 28–31 s", "TC-PLT-014": "Trip pings every 12 s; idle every 55 s",
}
LOG = []   # (tc, cycle, date, build, tester, profile, actual, status, defect, evidence)
def profile(tc): return "Real" if TCD[tc]["Type"] == "Boundary" else "Fast"
for t in TC:
    tc = t["Test Case ID"]
    if tc in NOT_RUN:
        LOG.append([tc, "–", "–", "–", "–", "–", f"Not run – dropped under plan fallback (P3): {NOT_RUN[tc]}", "Not Run", "", ""]); continue
    ts = t["Test Scenario"][:5]
    c2 = sprint_of(tc) == "S3" or tc in CYCLE2_OVERRIDE
    if tc in first_fail:
        d = first_fail[tc]; date = first_fail_date.get(tc, d["found"])
    elif c2: date = "18-Feb" if ts in CRIT or tc in CYCLE2_OVERRIDE else "19-Feb"
    else: date = "15-Feb" if ts in CRIT else "16-Feb" if ts in HIGH else "17-Feb"
    cyc = "C2" if date in ("18-Feb", "19-Feb") else "C1"
    ev = f"EV-{cyc}-{tc[3:]}"
    if tc in BLOCKED:
        LOG.append([tc, cyc, date, build_on(date), TESTER(tc), profile(tc), BLOCKED[tc], "Blocked", "", ev]); continue
    if tc == "TC-DSP-015":
        LOG.append([tc, "C1", "16-Feb", "RC1", TESTER(tc), "Fast", "Blocked – offline threshold undefined (DQ-23)", "Blocked", "", "EV-C1-DSP-015a"])
        LOG.append([tc, "C2", "18-Feb", "RC2", TESTER(tc), "Real", ACTUAL_OK[tc], "Passed", "", "EV-C2-DSP-015"]); continue
    if tc in first_fail:
        d = first_fail[tc]
        act = d["actual"] if tc != "TC-ADM-009" else "Ops manually assigned a COD order to a rider holding ₹2,000 – allowed (expected: blocked)"
        LOG.append([tc, cyc, date, build_on(date), TESTER(tc), profile(tc), act, "Failed", d["id"], ev])
    else:
        LOG.append([tc, cyc, date, build_on(date), TESTER(tc), profile(tc), ACTUAL_OK.get(tc, "As expected"), "Passed", "", ev])
# retests
for d in DEF:
    for (date, b, tcs, res, note) in d["events"]:
        for tc in tcs:
            if tc == "TC-ADM-009" and res == "Failed": continue   # already logged as first run
            LOG.append([tc, "Retest", date, b, TESTER(tc), profile(tc), note, res, d["id"], f"EV-RT-{tc[3:]}-{b}"])
order_key = {"15-Feb": 1, "16-Feb": 2, "17-Feb": 3, "18-Feb": 4, "19-Feb": 5, "–": 9}
LOG.sort(key=lambda r: (order_key[r[2]], r[0]))

final = {}
for r in LOG:
    final[r[0]] = (r[7], r[8])
for tc in BLOCKED: final[tc] = ("Blocked", "")
open_def_tcs = {t for d in DEF if d["status"] in OPEN_STATUSES for t in d["fail_tcs"]}
for tc in open_def_tcs: final[tc] = ("Failed", next(d["id"] for d in DEF if tc in d["fail_tcs"] and d["status"] in OPEN_STATUSES))
fs = Counter(v[0] for v in final.values())
assert sum(fs.values()) == len(TC), (fs, len(TC))

# ------------------------------------------------------------------ helpers
def table(h, rows):
    return "\n".join(["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows])
def control(doc_id, title, extra=""):
    return f"""# {title}

| Document Control | |
|---|---|
| Document ID | {doc_id} |
| Version | 1.0 – Approved at Gate 9 |
| Owner | Rahul Verma, QA Lead (fictional) with Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Priya Nair (Finance), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Period covered | System test, 15–19 Feb 2027 (Week 10) · written 15-Dec-2026 |
| Status | **Approved – Gate 9** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Generated by | `00_Project_Management/tools/generate_phase9_artifacts.py` |
{extra}
> ⚠ **[SIMULATED] – NOT REAL TEST EVIDENCE.** No FoodFlow software exists and no test was executed. Every result, defect, timing, build and evidence reference below is an **illustrative scenario** created for BA training. It must never be presented as actual QA results.
"""
W = lambda name, text: (OUT / name).write_text(text, encoding="utf-8")
pri_of = {t["Test Case ID"]: t["Priority"] for t in TC}
area_of = {t["Test Case ID"]: t["Test Scenario"][:5] for t in TC}

# ------------------------------------------------------------------ FF-TEL-001 execution log
LH = ["Test Case ID", "Cycle", "Date (2027)", "Build", "Tester", "Timer profile", "Actual Result [SIMULATED]", "Status", "Defect", "Evidence ref"]
with open(OUT / "FF-TEL-001_Test_Execution_Log.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(LH); w.writerows(LOG)
W("FF-TEL-001_Test_Execution_Log.md", control("FF-TEL-001", "Test Execution Log") + f"""
One row per execution: first runs in cycle 1 (C1, builds RC1/RC1.1) and cycle 2 (C2, RC2/RC2.1), then retests. {len(LOG)} executions of {len(TC)} test cases. Evidence references point to the (simulated) evidence folder `EV/`. The Excel copy is `FF-TEL-001_Test_Execution_Log.csv`.

## Builds
{table(["Build", "Deployed", "Content"], [[k, v[0], v[1]] for k, v in BUILDS.items()])}

## Log
{table(LH, LOG)}
""")

# ------------------------------------------------------------------ FF-DR-001 defect register
DH = ["Defect ID", "Title", "Area", "Found by", "Requirement", "Found", "Severity", "Exposure", "Default priority", "Final priority", "Classification", "Status", "Fix build", "Root cause"]
def fix_build(d):
    bs = [e[1] for e in d["events"] if e[3] == "Passed"]
    return bs[-1] if bs and d["cls"] not in ("Not a defect", "Environment issue") else "–"
DROWS = [[d["id"], d["title"], d["area"], d["found_by"], d["req"], d["found"], d["sev"], d["exp"], d["dpri"], d["pri"], d["cls"], d["status"], fix_build(d), d["root"]] for d in DEF]
with open(OUT / "FF-DR-001_Defect_Register.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(DH + ["Actual result", "Business impact", "Workaround"]); w.writerows([r + [d["actual"], d["impact"], d["workaround"]] for r, d in zip(DROWS, DEF)])
real = [d for d in DEF if d["cls"] in ("Defect", "Requirement gap")]
sevc = Counter(d["sev"] for d in real); clsc = Counter(d["cls"] for d in DEF)
open_real = [d for d in real if d["status"] in OPEN_STATUSES]
detail = "\n\n".join(f"""### {d['id']} – {d['title']}
| Field | Value |
|---|---|
| Linked test / requirement | {d['found_by']} · {d['req']} |
| Found | {d['found']}-2027 on {build_on(d['found'])} |
| Actual result | {d['actual']} |
| Business impact | {d['impact']} |
| Workaround | {d['workaround']} |
| Severity / exposure / priority | {d['sev']} / {d['exp']} / default {d['dpri']} → **final {d['pri']}** – {d['reason']} |
| Classification | **{d['cls']}** |
| Root cause | {d['root']} |
| Status | **{d['status']}** |
| History | {'; '.join(f"{e[0]} {e[1]}: {e[3]} – {e[4]}" for e in d['events']) or '–'} |""" for d in DEF)
W("FF-DR-001_Defect_Register.md", control("FF-DR-001", "Defect Register") + f"""
Fields follow FF-DRT-001; priorities follow FF-DPM-001. Excel copy: `FF-DR-001_Defect_Register.csv`.

## 1. Summary
| Measure | Value |
|---|---|
| Records logged | {len(DEF)} |
| By classification | {', '.join(f'{k} {v}' for k, v in clsc.most_common())} |
| Real issues (defects + requirement gaps) by severity | {', '.join(f'{k} {sevc[k]}' for k in ['S1','S2','S3','S4'])} |
| Real issues closed | {len(real) - len(open_real)} of {len(real)} |
| **Open at Gate 9** | {len(open_real)}: {', '.join(f"{d['id']} ({d['sev']}/{d['pri']})" for d in open_real)} |
| Reopened | 1 (DEF-004 – same rule, second code path) |

## 2. Register
{table(DH, DROWS)}

## 3. Defect Details
{detail}
""")

# ------------------------------------------------------------------ FF-BTR-001 triage report
TRI = [d for d in DEF]
trh = ["Defect", "Title (short)", "Severity", "Exposure", "Default", "Final", "Override / downgrade reason", "Classification", "Decision", "Decided by"]
def decision(d):
    return {"Defect": "Fix" if d["status"] != "Open" else ("Defer to hypercare" if d["pri"] in ("P3", "P4") else "Fix – open"),
            "Requirement gap": "Clarify, then fix" if d["status"] != "Open" else "Blocked – needs Finance decision (DQ-20)",
            "Change request": "Raise CHG-09; not in R1.0", "Not a defect": "Reject – works as specified", "Environment issue": "Fix environment; re-run",
            "Duplicate": "Close as duplicate of DEF-001"}[d["cls"]]
def by(d):
    if d["cls"] in ("Requirement gap", "Change request"): return "BA (classification) + PO"
    if d["pri"] != d["dpri"] and d["pri"] not in ("–",): return "PO (override) on BA proposal"
    return "QA + PO"
trows = [[d["id"], d["title"].split("] ")[-1][:70], d["sev"], d["exp"], d["dpri"], d["pri"], d["reason"], d["cls"], decision(d), by(d)] for d in TRI]
W("FF-BTR-001_Bug_Triage_Report.md", control("FF-BTR-001", "Bug Triage Report") + f"""
Daily triage, 10:00, 15 minutes. Attendees: Rahul (QA), Ayush (BA), Neha (CTO), Arjun (PO) for S1/S2 items; Priya (Finance) and Vikram (Ops) when their areas are discussed. Method: FF-DPM-001 – QA sets **severity**, BA sets **exposure** and **classification**, PO confirms **priority**.

## 1. Triage Meetings
| Date | Items | Key decisions |
|---|---|---|
| Mon 15-Feb (16:30, extra session) | DEF-001, 002, 010, 014, 015, 016, 022 | DEF-001 and 002 → P1 hotfix RC1.1. DEF-016 closed as duplicate of DEF-001. DEF-014 rejected (road vs straight-line distance – tester data). DEF-015 environment; CTO fixes SMS sink. |
| Tue 16-Feb | DEF-003, 004, 007, 008, 009, 011, 020, 021, 023, 024 | DEF-003 data exposure → P1 hotfix. DEF-004 upgraded P2 → P1 (cash rule). DEF-011 and 023 classified **requirement gaps**: BA raises DQ-24 and DQ-25, PO decides same day. DEF-007 upgraded to P2: BRU-08 was changed on purpose at Gate 7. |
| Wed 17-Feb | RC1.1 retests | DEF-001..004 closed after retest. P3 cases: plan fallback applied (D-17 undecided) – 7 P3 cases dropped. |
| Thu 18-Feb | DEF-004 (reopened), 005, 006, 012, 013, 017, 018, 019, 025, 026 | DEF-005/006 money overrides → P1. DEF-012 = requirement gap on DQ-20, **blocked**, escalated to Sponsor + Finance. DEF-013 → CHG-09 (change request). DEF-019 and 026 upgraded to P2 (audit). |
| Fri 19-Feb | RC2.1 retests; Gate 9 preparation | DEF-018 still 2.2 s → variance decision for Sponsor/CTO. DEF-009, 020, 024 deferred to hypercare (P3/P4). |

## 2. Decisions per Item
{table(trh, trows)}

## 3. How priorities moved (business impact)
- **Upgraded ({sum(1 for d in DEF if d['dpri'] not in ('–',) and d['pri'] < d['dpri'])}):** {', '.join(f"{d['id']} {d['dpri']}→{d['pri']}" for d in DEF if d['dpri'] != '–' and d['pri'] < d['dpri'])}. All upgrades are money, audit or deliberately changed rules – the override rules in FF-DPM-001 §4.
- **Downgraded: 0.** No downgrade was requested, so none needed Sponsor acceptance.
- Prioritising by **business impact**: the same "wrong operator" bug (≥ vs >) is **P1** for the rider cash limit (DEF-004 – money and safety), **P3** for the support refund limit (DEF-010 – one extra approval), and **P3** for the delay push (DEF-009 – one extra message). Same technical mistake, different business consequence.

## 4. Defect, Requirement Gap or Change Request – how the BA decided
| Item | Question asked | Evidence | Classification |
|---|---|---|---|
| DEF-005 grace uses device clock | Does an approved artefact say what to do? | IX-04: timers use server time | **Defect** |
| DEF-011 GPS indoors | Is the requirement clear enough that only one behaviour is right? | AC-039-02 says 200 m but is silent on GPS accuracy; both "refuse" and "accept" are defensible | **Requirement gap** → DQ-24, AC-039-02 v1.4 |
| DEF-023 refund-failure counter | Same | BRU-47 "3 failures in 24 h" – per refund or per customer not stated | **Requirement gap** → DQ-25, BRU-47 v1.4 |
| DEF-012 refund GST on statement | Same – and is the decision available? | DQ-20 open since 02-Feb | **Requirement gap, blocked** on Finance |
| DEF-013 GST breakdown column | Does the system meet the approved requirement? | Yes – AC-057-01 met; this is a new want | **Change request** → CHG-09 |
| DEF-014 fee at 2.9 km | Does it contradict the requirement? | No – BRU-04 uses road distance | **Not a defect** |

**Lesson:** all three requirement gaps are rules silent at their edges – the same weakness Phase 7 found. DQ-20 has been open 17 days and is now blocking a money test. Open questions have a cost.
""")

# ------------------------------------------------------------------ FF-RCR-001 coverage report
us_text = rd("FF-US-001*.md")
pri = {m.group(1): m.group(2) for m in re.finditer(r"^\| (US-\d{3}) \| .*? \| (Must|Should|Could)", us_text, re.M)}
acs, cur = OrderedDict(), None
for line in rd("FF-AC-001*.md").splitlines():
    m = re.match(r"\*\*(US-\d{3}) –", line)
    if m: cur = m.group(1)
    m = re.match(r"- \*\*(AC-\d{3}-\d{2})\*\* (.*)", line)
    if m and not m.group(2).startswith("*(v1.5"): acs[m.group(1)] = cur   # snapshot at Gate 9: criteria added in v1.5 (UAT) are out of scope
rules = re.findall(r"^\| \**(BRU-\d+)\**", rd("FF-BRC-001*.md"), re.M)
nfrs = sorted(set(re.findall(r"^\| \**(NFR-(?:PERF|SEC|REL)-\d{2})", rd("FF-NFRD-001*.md"), re.M)))
def tests_for(tok): return [t["Test Case ID"] for t in TC if re.search(rf"{re.escape(tok)}(?![\d-])", t["Requirement ID"])]
def req_status(tests):
    st = [final[t][0] for t in tests]
    if not tests: return "No test"
    if "Failed" in st: return "Failed"
    if "Passed" in st and all(s in ("Passed", "Not Run") for s in st): return "Verified" if "Not Run" not in st else "Verified (partial – P3 not run)"
    if "Passed" in st: return "Verified (partial – blocked case)"
    return "Not verified (blocked)" if "Blocked" in st else "Not verified (not run)"
def rows_for(ids, label):
    out = []
    for i in ids:
        tl = tests_for(i)
        out.append([i, label(i), len(tl), sum(final[t][0] == "Passed" for t in tl), ", ".join(f"{t} ✗" for t in tl if final[t][0] == "Failed") or "–",
                    ", ".join(t for t in tl if final[t][0] in ("Blocked", "Not Run")) or "–", req_status(tl)])
    return out
RH = ["Requirement", "Story / type", "Tests", "Passed", "Failed (open)", "Blocked / not run", "Status"]
must_ac = [a for a, s in acs.items() if pri.get(s) == "Must"]
ac_rows = rows_for(must_ac, lambda a: acs[a]); st_rows = rows_for([s for s in pri if pri[s] == "Must"], lambda s: "Must")
EXCL = {"BRU-06", "BRU-35", "BRU-38"}
ru_rows = rows_for([r for r in rules if r not in EXCL], lambda r: "Rule"); nf_rows = rows_for(nfrs, lambda n: "NFR")
def summ(rows): c = Counter(r[-1].split(" (")[0] for r in rows); return c
sm = [[n, len(r), summ(r)["Verified"], summ(r)["Failed"], summ(r)["Not verified"], f"{summ(r)['Verified']/len(r):.0%}"] for n, r in
      [("Must acceptance criteria", ac_rows), ("Must stories", st_rows), ("Testable business rules", ru_rows), ("Perf / security / reliability NFRs", nf_rows)]]
W("FF-RCR-001_Requirement_Coverage_Report.md", control("FF-RCR-001", "Requirement Coverage Report") + f"""
Shows, for every requirement, whether its tests **passed** at the end of system testing (19-Feb). It adds results to the design-time traceability in FF-RTT-001.

**Status rules:** *Verified* = at least one test passed and none failed (a dropped P3 or blocked case is shown as partial). *Failed* = at least one mapped test is still failing because of an open defect. *Not verified* = no mapped test has passed.

## 1. Summary
{table(["Requirement set", "Total", "Verified (incl. partial)", "Failed", "Not verified", "Verified %"], sm)}

**Requirements not fully verified at Gate 9** (each tracked in FF-OIR-001):
{table(RH, [r for r in ac_rows + ru_rows + nf_rows if not r[-1].startswith("Verified")])}

## 2. Must Acceptance Criteria
{table(RH, ac_rows)}

## 3. Must Stories
{table(RH, st_rows)}

## 4. Business Rules
{table(RH, ru_rows)}

## 5. Non-Functional Requirements
{table(RH, nf_rows)}
""")

# ------------------------------------------------------------------ FF-RTR-001 retesting report
rt = [r for r in LOG if r[1] == "Retest"] + [r for r in LOG if r[0] == "TC-ADM-009" and r[7] == "Failed"]
rtrows = []
for d in DEF:
    for (date, b, tcs, res, note) in d["events"]:
        rtrows.append([d["id"], d["title"].split("] ")[-1][:60], date, b, ", ".join(tcs) or "Checklist ACC-02/DEV-01", res, note])
rc = Counter(r[5] for r in rtrows)
W("FF-RTR-001_Retesting_Report.md", control("FF-RTR-001", "Retesting Report") + f"""
**Retesting** (confirmation testing) checks that a *specific fix works*: the failed test is re-run on the fixed build with the same data. **Regression testing** (FF-RGC-001) checks that the fix *did not break anything else*.

## 1. Summary
| Measure | Value |
|---|---|
| Retest runs | {len(rtrows)} |
| Passed | {rc['Passed']} |
| Failed | {rc['Failed']} – DEF-004 reopened (other code path), DEF-018 improved but still above target |
| First-time fix rate | {sum(1 for d in real if d['events'] and all(e[3]=='Passed' for e in d['events']))} of {sum(1 for d in real if d['events'])} fixed issues passed on the first retest |

## 2. Retest Log
{table(["Defect", "Issue", "Date", "Build", "Test cases re-run", "Result", "Note"], rtrows)}

## 3. Observations
1. **DEF-004 reopened.** The cash-limit fix covered automatic offers but not Ops manual assignment (US-052, carried into S3). Root cause: the same rule was coded twice. Fix: one shared rider-eligibility check. **BA follow-up:** for each business rule, list every path that can trigger it. Added to the regression checklist as item RG-14.
2. **DEF-018 partial fix.** Image changes improved Home load from 2.6 s to 2.2 s. Reaching 2.0 s needs an API change (smaller first page). This needs a decision: accept a variance for the pilot, or delay.
3. All retests used the original test data and the timer profile of the original case. Boundary cases were re-run on real timers.
""")

# ------------------------------------------------------------------ FF-RGC-001 regression checklist
RG = [
 ("RG-01","Smoke","Customer login (OTP) → home","TC-AUTH-002, TC-DISC-001"),("RG-02","Smoke","Browse menu → cart → bill ₹387 example","TC-CART-004"),
 ("RG-03","Smoke","Pay UPI → PLACED","TC-PAY-001"),("RG-04","Smoke","Restaurant alert → accept","TC-ORD-001, TC-ORD-005"),
 ("RG-05","Smoke","Dispatch → rider accepts","TC-DSP-006, TC-DSP-009"),("RG-06","Smoke","Pickup → deliver with OTP","TC-DEL-006, TC-DEL-009"),
 ("RG-07","Smoke","Customer cancel + refund quote","TC-CAN-001, TC-CAN-002"),("RG-08","Smoke","Support refund within limit","TC-REF-005, TC-REF-007"),
 ("RG-09","Smoke","COD order end to end","TC-PAY-017, TC-DEL-012"),("RG-10","Smoke","Payout statement export (maker-checker)","TC-FIN-002, TC-FIN-005"),
 ("RG-11","Fix impact – rounding (DEF-001)","All money boundaries: bill, COD cap, refunds, invoice","TC-CART-004/005/007, TC-PAY-014/015, TC-REF-005/006, TC-FIN-007"),
 ("RG-12","Fix impact – payment state guard (DEF-002)","All payment state paths","TC-PAY-004, 006, 010, 011, 012"),
 ("RG-13","Fix impact – authorisation (DEF-003)","Object-level access on every customer/restaurant/rider API","TC-PLT-006, TC-ORD-022, TC-ORD-025, TC-ADM-001, TC-TRK-004"),
 ("RG-14","Fix impact – shared eligibility (DEF-004)","Every path that assigns a rider: auto offer, re-offer, manual assign, reassign","TC-DSP-006/007/008/012, TC-ADM-009"),
 ("RG-15","Fix impact – server time (DEF-005/006)","All customer-visible timers: grace, OTP, resend, issue window","TC-CAN-002, TC-CAN-006, TC-AUTH-003, TC-AUTH-006, TC-REF-003"),
 ("RG-16","Fix impact – timer anchor (DEF-007)","Accept timeout, Ops 120 s alert, not-accepted flag","TC-ORD-007, TC-ORD-008, TC-ADM-006"),
 ("RG-17","Fix impact – push priority (DEF-017)","Offer timing; customer push still delivered","TC-PLT-009, TC-PLT-002, TC-TRK-001"),
 ("RG-18","Fix impact – API validation (DEF-019/025/026)","Reason-mandatory and ownership checks on admin and customer APIs","TC-DEL-011, TC-RAT-006, TC-ADM-015, TC-CAN-008, TC-REF-010"),
 ("RG-19","Requirement change – AC-039-02 v1.4 (DQ-24)","Pickup geofence outdoor + indoor","TC-DEL-006"),
 ("RG-20","Requirement change – BRU-47 v1.4 (DQ-25)","Refund-failure counter per refund","TC-REF-011, TC-REF-012"),
 ("RG-21","Integration","SMS templates, push, maps after config changes","TC-TRK-002, TC-PLT-001, TC-PLT-003"),
 ("RG-22","Security","Scan re-run on final build","TC-PLT-011, TC-PLT-013"),
]
def rg_res(tcs):
    ids = re.findall(r"TC-[A-Z]+-\d{3}", tcs)
    exp = []
    for x in re.findall(r"(TC-[A-Z]+-)(\d{3}(?:/\d{3})*)|(?:, )(\d{3})", tcs): pass
    st = [final.get(i, ("?",))[0] for i in ids]
    return "Pass" if all(s == "Passed" for s in st) else "Pass with known open defect" if "Failed" in st else "Partial"
rgrows = [[a, b, c, d, "Pass" if a <= "RG-10" or a in ("RG-11","RG-12","RG-13","RG-16","RG-19","RG-20","RG-21","RG-22") else "n/a (fix not yet in build)", rg_res(d)] for a, b, c, d in RG]
for r in rgrows:
    if r[0] in ("RG-14", "RG-15", "RG-17", "RG-18", "RG-22"): r[4] = "Fail – DEF-004 reopen" if r[0] == "RG-14" else r[4]
W("FF-RGC-001_Regression_Testing_Checklist.md", control("FF-RGC-001", "Regression Testing Checklist") + f"""
**Why:** every fix changes code, and changed code can break things that worked. The checklist has two parts:
- a fixed **smoke set** (RG-01..10), run on every build;
- **fix-impact items** (RG-11..22), chosen by asking *"which other paths use the same rule, data or code?"*. This is where the BA's traceability helps: FF-RTT-001 lists every test that shares a rule.

| Run | Build | Date | Scope | Result |
|---|---|---|---|---|
| R1 | RC2 | 18-Feb | RG-01..14, 16, 19–22 | All pass except RG-14 (DEF-004 reopened) |
| R2 | RC2.1 | 19-Feb | **Full checklist** | All pass. RG-01 includes TC-DISC-001 (Home) – functionally pass; the performance variance DEF-018 is tracked separately |
| R3 (planned) | Go-live build | 25-Feb | Full checklist + UAT fixes | Phase 11 |

## Checklist
{table(["ID", "Type", "What to check", "Test cases", "R1 – RC2 (18-Feb)", "R2 – RC2.1 (19-Feb)"], rgrows)}

**Rule for adding items:** a defect fix adds an RG item when the fixed rule or component is used by more than one path (DEF-004 is the example). The checklist is reused in UAT (Phase 10) and before go-live (Phase 11).
""")

# ------------------------------------------------------------------ FF-OIR-001 open issues
OI = [
 ("OI-01","Open defect / requirement gap","DEF-012: restaurant statement includes refund GST; blocked on DQ-20 (who bears GST on item refunds)","S2 / P1","Payouts wrong for restaurant-fault item refunds","Finance (Priya) + tax advisor","22-Feb","Decide DQ-20; developers fix in 1 day; retest TC-FIN-001 before UAT finance session 24-Feb. Until fixed: Finance adjusts payout file manually."),
 ("OI-02","Open defect – performance variance","DEF-018: Home p90 2.2 s vs 2.0 s target on low-end phone","S3 / P2","Slightly slower first screen on 3 GB phones","CTO + Sponsor","Gate 9","Option A (recommended): accept for pilot, monitor real-user p90, fix in hypercare (API page size). Option B: hold UAT start for 2 days."),
 ("OI-03","Blocked test","TC-FIN-006: GST invoice tax lines – approved rates missing (TBD-01, R-21)","P1 test","Invoices can't be approved; legal requirement for go-live","Finance (Priya)","24-Feb","Rates needed before UAT finance session; re-run TC-FIN-006 and TC-CART-004 (≈ 1 h). Go-live blocker if not closed by 25-Feb."),
 ("OI-04","Open defect – deferred","DEF-009 delay push at exactly +10 min","S3 / P3","One extra notification","PO","Hypercare","Fix in first patch after go-live."),
 ("OI-05","Open defect – deferred","DEF-020 invalid GeoJSON upload shows error page","S3 / P3","Admin confusion; workaround exists","PO","Hypercare","Ops validates files before upload."),
 ("OI-06","Open defect – deferred","DEF-024 stale-location label stuck at '1 min'","S4 / P4","Cosmetic","PO","R1.1","Backlog."),
 ("OI-07","Not run","7 P3 test cases dropped (plan fallback, D-17 not decided). Side effect: 3 Must acceptance criteria now have NO executed test – AC-006-03 (no-match search), AC-009-02 (cart 24 h), AC-022-04 (ratings not editable)","P3","Must criteria unverified; Gate 9 exit X4 not met for these 3","QA + BA","23-Feb","Run TC-DISC-005, TC-CART-003, TC-RAT-005 in UAT week (≈ 1.5 h). The other 4 dropped cases: accept as residual risk at Gate 10."),
 ("OI-08","Decision pending","D-14: does a COD variance block the rider's payout?","–","Finance process for COD; expected result of payout cases","Sponsor + Legal","Before UAT 22-Feb","Decision at Gate 9."),
 ("OI-09","Decision pending","D-16: who bears food cost for cancellations within grace (DQ-21)","–","Restaurant statements; restaurant goodwill","Sponsor + Finance","Before UAT","Recommended: FoodFlow during pilot, tracked."),
 ("OI-10","Decision pending","D-17: contract tester – not decided at Gate 8 (fallback applied)","–","UAT support capacity","Sponsor","Gate 9","Now mainly relevant for UAT support; recommendation: still useful for 22–25 Feb."),
 ("OI-11","Baseline change awaiting approval","AC-039-02 v1.4 (GPS accuracy, DQ-24) and BRU-47 v1.4 (per refund, DQ-25) – decided by PO at triage, built and tested","–","Baseline must match the built system","BA → Sponsor","Gate 9","Approve with Gate 9."),
 ("OI-12","Change request","CHG-09: GST breakdown column on restaurant statement (from DEF-013)","–","None for R1.0","Finance → PO","R1.1 planning","Assess in R1.1."),
 ("OI-13","Risk","R-22 materialised partly: S3 testing compressed into 18–19 Feb; S3 stories have one test cycle only","–","Higher defect escape risk in cancellations, invoices, payouts","QA + BA","UAT","UAT scenarios weighted toward S3 areas (cancel, refund, statement, invoice)."),
]
OH = ["ID", "Type", "Issue", "Sev / pri", "Impact", "Owner", "Due", "Proposed resolution"]
W("FF-OIR-001_Open_Issues_Register.md", control("FF-OIR-001", "Open Issues Register") + f"""
Everything not finished at the end of system testing that someone must **decide, fix or accept** before or during UAT. It is a single list for the Gate 9 discussion.

{table(OH, OI)}

**For Gate 9, the Sponsor is asked to decide:** OI-01 (escalate DQ-20, with a deadline), OI-02 (accept the variance or not), OI-08/09/10 (D-14, D-16, D-17), and OI-11 (approve the AC/BRC v1.4 changes).
""")

# ------------------------------------------------------------------ FF-TER-001 execution report
executed = [tc for tc, v in final.items() if v[0] in ("Passed", "Failed")]
first_runs = {}
for r in LOG:
    if r[1] in ("C1", "C2") and r[7] in ("Passed", "Failed") and r[0] not in first_runs: first_runs[r[0]] = r[7]
fr = Counter(first_runs.values())
byp = {p: Counter(final[t][0] for t in final if pri_of[t] == p) for p in ("P1", "P2", "P3")}
def pct(a, b): return f"{a/b:.0%}" if b else "–"
area_names = {}
for t in TC: area_names[t["Test Scenario"][:5]] = t["Test Scenario"][6:].split(" – ")[0]
FOCUS = OrderedDict([("Payments", ["TS-09","TS-10","TS-11"]), ("Order placement & bill", ["TS-04","TS-05","TS-06","TS-07","TS-08","TS-12","TS-13","TS-14"]),
    ("Cancellations", ["TS-25","TS-26"]), ("Refunds & issues", ["TS-27","TS-28"]), ("Delivery assignment", ["TS-17","TS-18","TS-19"]),
    ("Delivery", ["TS-20","TS-21","TS-22","TS-23"]), ("Tracking", ["TS-24"]), ("Restaurant mgmt", ["TS-15","TS-16"]), ("Customer access & ratings", ["TS-01","TS-02","TS-03","TS-29"]),
    ("Admin", ["TS-30","TS-31","TS-32","TS-35"]), ("Finance", ["TS-33","TS-34"]), ("Platform & NFR", ["TS-36","TS-37","TS-38","TS-39"])])
arows = []
for n, tss in FOCUS.items():
    ids = [t for t in final if area_of[t] in tss]; c = Counter(final[t][0] for t in ids)
    dd = [d["id"] for d in real if any(area_of.get(t) in tss for t in d["fail_tcs"])]
    arows.append([n, len(ids), c["Passed"], c["Failed"], c["Blocked"], c["Not Run"], len(dd)])
money_ts = {"TS-08","TS-09","TS-10","TS-11","TS-25","TS-26","TS-27","TS-28","TS-33","TS-34"}
money = [t for t in final if area_of[t] in money_ts]; mc = Counter(final[t][0] for t in money)
ac_fail = sum(1 for r in ac_rows if not r[-1].startswith("Verified"))
EXIT = [
 ("X1", "100 % P1 and ≥ 95 % P2 executed", f"P1 {pct(byp['P1']['Passed']+byp['P1']['Failed'], sum(byp['P1'].values()))} (TC-FIN-006 blocked); P2 {pct(byp['P2']['Passed']+byp['P2']['Failed'], sum(byp['P2'].values()))}", "**Not met** – 1 P1 blocked (OI-03)"),
 ("X2", "100 % of money tests passed", f"{mc['Passed']} of {len(money)} passed; failed: TC-FIN-001; blocked: TC-FIN-006", "**Not met** (OI-01, OI-03)"),
 ("X3", "0 open Critical/High", f"Open S1: 0 · open S2: {sum(1 for d in open_real if d['sev']=='S2')} (DEF-012)", "**Not met** – DEF-012 blocked on decision"),
 ("X4", "Every Must AC has ≥ 1 passed test", f"{len(ac_rows)-ac_fail} of {len(ac_rows)} verified", f"**Not met** – {ac_fail} criteria: 5 with an open defect, 1 blocked (tax rates), 3 whose only test was a dropped P3 case (see FF-RCR-001 §1)"),
 ("X5", "Performance targets met or variance accepted", "Offer p95 2.6 s ✓, search p90 1.1 s ✓, alert ✓, maps calls ✓; Home p90 2.2 s ✗", "**Pending** – variance decision (OI-02)"),
 ("X6", "Final regression without new Critical/High", "R2 on RC2.1: all items pass", "**Met**"),
]
W("FF-TER-001_Test_Execution_Report.md", control("FF-TER-001", "Test Execution Report – System Test, R1.0") + f"""
## 1. Executive Summary [SIMULATED]
System testing ran **15–19 Feb 2027** over two cycles and four builds (RC1 → RC2.1).
- **Execution:** {len(executed)} of {len(TC)} test cases executed ({pct(len(executed), len(TC))}): {fs['Passed']} passed, {fs['Failed']} failed, {fs['Blocked']} blocked, {fs['Not Run']} not run.
- **Pass rates:** first-run pass rate {pct(fr['Passed'], sum(fr.values()))}; final pass rate of executed cases {pct(fs['Passed'], len(executed))}.
- **Records raised:** {len(DEF)}.
  - {len(real)} real issues: {clsc['Defect']} defects and {clsc['Requirement gap']} requirement gaps.
  - The other {len(DEF)-len(real)}: 1 change request, 1 not a defect, 1 environment issue, 1 duplicate.
- **Severity:** both S1 issues (late-webhook order revival, cross-customer data access) were found and fixed in the first cycle.
- **Open at the end:** {len(open_real)} issues, of which **one is High (DEF-012)**. It cannot be fixed until Finance answers DQ-20.

**QA and BA recommendation: Conditional go to UAT.** UAT can start on 22-Feb, but **go-live readiness depends on 4 conditions**:
1. **DQ-20 decided, DEF-012 fixed and retested by 24-Feb** (OI-01).
2. **Approved tax rates (TBD-01) by 24-Feb**, then TC-FIN-006 re-run (OI-03).
3. **Sponsor/CTO accept or reject the Home-load variance** (OI-02).
4. **The 3 Must criteria left untested by the dropped P3 cases are tested in UAT week** (OI-07).

Not all exit criteria are met (§5). That is stated openly rather than rounded up.

## 2. Execution by Priority
{table(["Priority", "Total", "Passed", "Failed", "Blocked", "Not run", "Executed %"], [[p, sum(c.values()), c['Passed'], c['Failed'], c['Blocked'], c['Not Run'], pct(c['Passed']+c['Failed'], sum(c.values()))] for p, c in byp.items()])}

## 3. Execution by Area (brief's focus areas first)
{table(["Area", "Cases", "Passed", "Failed", "Blocked", "Not run", "Real issues found"], arows)}

## 4. Cycles and Builds
| Cycle | Dates | Builds | First runs | Notes |
|---|---|---|---|---|
| C1 | 15–17 Feb | RC1, RC1.1 | {sum(1 for r in LOG if r[1]=='C1' and r[7] in ('Passed','Failed'))} | Critical areas first. RC1.1 hotfix for 4 P1s on 17-Feb. TC-DSP-015 blocked until DQ-23 was answered. |
| C2 | 18–19 Feb | RC2, RC2.1 | {sum(1 for r in LOG if r[1]=='C2' and r[7] in ('Passed','Failed'))} | S3 stories (incl. carried US-052), performance and security runs, regression R1/R2 |
| Retests | 16–19 Feb | all | {sum(1 for r in LOG if r[1]=='Retest')} runs | FF-RTR-001 |

**Exploratory testing:** 6 of 8 planned charters were run (2 dropped for capacity): EXP-CUS-1 (checkout under poor network), EXP-CUS-2 (cancel and refund), EXP-RES-1 (peak-hour dashboard), EXP-RID-1 (pickup at indoor locations → **DEF-011**), EXP-RID-2 (COD cash), EXP-ADM-1 (config changes during live orders).

**Accessibility and device checks:** ACC-01 contrast (pass), ACC-02 font scaling (DEF-021, fixed), DEV-01 320 dp (DEF-021, fixed). The device matrix ran on 5 devices (3 Android, 1 iOS, 1 tablet) and 2 browsers.

**Performance:** peak run at 600 orders/hour for 30 minutes, plus a 2-hour soak, both on 18-Feb. Results:
- rider offer p95 3.8 s → **2.6 s** after the DEF-017 fix;
- search p90 1.1 s;
- new-order alert p95 3.1 s;
- maps calls 11.6 per order;
- Home p90 2.6 s → **2.2 s**, still above target (DEF-018).

## 5. Exit Criteria Assessment (FF-TST-001 §11)
{table(["#", "Criterion", "Result", "Assessment"], EXIT)}

## 6. Quality Observations
1. **Boundary testing paid off.** 4 of {len(real)} real issues were off-by-one operator errors at rule thresholds: DEF-004, 009 and 010, plus the rounding error DEF-001. Happy-path testing would not have found any of them.
2. **Negative tests found the S1s.** Both S1 issues came from negative cases: a forged or late webhook, and access to another customer's data.
3. **Requirement-side issues:** {clsc['Requirement gap']} requirement gaps, all at rule edges, as Phase 7 predicted. DQ-20 had been open 17 days before it blocked a money test.
4. **S3 risk.** Sprint 3 stories cover cancellation, ratings, invoices, payouts and audit. They had only one test cycle, so UAT should focus on them (OI-13).

## 7. Related Documents
Execution log FF-TEL-001 · Defect register FF-DR-001 · Triage FF-BTR-001 · Coverage FF-RCR-001 · Retesting FF-RTR-001 · Regression FF-RGC-001 · Open issues FF-OIR-001
""")

# ------------------------------------------------------------------ console checks
print("Final:", dict(fs), "| executions", len(LOG), "| first-run", dict(fr))
print("Defects", len(DEF), dict(clsc), "| real", len(real), "open", [d["id"] for d in open_real])
print("AC rows", len(ac_rows), "not verified", ac_fail, [r[0] for r in ac_rows if not r[-1].startswith("Verified")])
print("Money", dict(mc), "| P1", dict(byp["P1"]))
bad = [t for d in DEF for t in d["fail_tcs"] if t not in TCD]
print("Unknown TCs in defects:", bad or "none")
