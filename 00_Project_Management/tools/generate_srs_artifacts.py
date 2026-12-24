"""Generate FoodFlow Phase 4 traceability artefacts from one data source.

Reads the baselined FR collection (FF-FRC-001) and NFR collection (FF-NFR-001),
applies Phase 4 refinements, and writes:
  04_SRS/FF-FRD-001_Functional_Requirements_Document.md
  04_SRS/FF-NFRD-001_Non_Functional_Requirements_Document.md
  04_SRS/FF-US-001_User_Stories.md
  04_SRS/FF-RTM-001_Requirement_Traceability_Matrix.md
  04_SRS/FF-RTM-001_Requirement_Traceability_Matrix.csv
and prints coverage checks. Re-run after editing the data below; later phases
fill the Design / Test / UAT columns.

Usage: python generate_srs_artifacts.py <project_root>
"""
import csv
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = ROOT / "04_SRS"
DATE = "15-Dec-2026 (project calendar: Week 4)"

# ---------------------------------------------------------------- FRs
frc = (ROOT / "02_Requirements" / "FF-FRC-001_Functional_Requirements_Collection.md").read_text(encoding="utf-8")
FR = OrderedDict()
for m in re.finditer(r"^\| (FR-[A-Z]{3}-\d{2}) \| (.+?) \| (BR-[^|]+?) \| ([^|]+?) \|\s*$", frc, re.M):
    FR[m.group(1)] = {"text": m.group(2).strip(), "br": m.group(3).strip(), "pri": m.group(4).strip(), "note": ""}

# Phase 4 refinements: business rule IDs renumbered in the BRD (Appendix B)
RULE_FIX = {
    "FR-CUS-20": ("(BRU-01–04)", "(BRU-20 – BRU-23)"),
    "FR-RES-08": ("(BRU-02)", "(BRU-08, BRU-21)"),
    "FR-RID-05": ("(BRU-11)", "(BRU-14)"),
    "FR-RID-10": ("(BRU-14)", "(BRU-32)"),
}
for fid, (old, new) in RULE_FIX.items():
    assert old in FR[fid]["text"], fid
    FR[fid]["text"] = FR[fid]["text"].replace(old, new)
    FR[fid]["note"] = "Rule ID updated to BRD numbering"

NEW_FR = [
    ("FR-CUS-28", "The system shall display the restaurant's FSSAI licence/registration number on the restaurant page.", "BR-27", "Must", "New – CR-04"),
    ("FR-CUS-29", "The system shall show the grievance officer's contact details and links to terms, privacy notice and the refund & cancellation policy.", "BR-27", "Must", "New – CR-05"),
    ("FR-ADM-15", "The system shall let Finance record rider COD deposits and reconcile them against COD collections per rider per day.", "BR-22, BR-26", "Must", "New – BRU-32"),
    ("FR-ADM-16", "The system shall let Support log, process and close customer data access/deletion requests with an audit trail.", "BR-27", "Must", "New – CR-01"),
    ("FR-ADM-17", "The system shall let Ops record rider orientation completion; a rider cannot go online until it is recorded.", "BR-27", "Must", "New – BRU-34"),
    ("FR-ADM-18", "The system shall let Support re-enable COD for a customer, with a mandatory reason.", "BR-22", "Must", "New – BRU-31"),
    ("FR-DSP-06", "The system shall prompt Ops to cancel and refund (BRU-25) when food has been ready for 15 min with no rider assigned.", "BR-23, BR-06", "Must", "New – BRU-25"),
]
# D-13 (approved at Gate 4): simplifications
D13_FR = {
    "FR-CUS-07": "The system shall search restaurants and dishes by name using prefix and contains matching. (Typo tolerance moved to FR-CUS-30 / R1.1 – D-13.)",
    "FR-RID-01": "The system shall provide OTP login and a profile for riders; KYC details and documents are captured by Ops in the admin panel during orientation (FR-ADM-03). Rider self-upload is deferred to Phase 2 (D-13).",
}
for fid, text in D13_FR.items():
    FR[fid]["text"] = text
    FR[fid]["note"] = "Reworded – D-13 simplification (Gate 4)"
NEW_FR.append(("FR-CUS-30", "The system shall return relevant search results when the query contains a one-character spelling error.", "BR-02", "Should", "New – split from FR-CUS-07 by D-13 (R1.1)"))
for fid, text, br, pri, note in NEW_FR:
    FR[fid] = {"text": text, "br": br, "pri": pri, "note": note}

def fr_sort_key(fid):
    order = ["CUS", "RES", "RID", "DSP", "ADM", "INT"]
    _, mod, num = fid.split("-")
    return (order.index(mod), int(num))
FR = OrderedDict(sorted(FR.items(), key=lambda kv: fr_sort_key(kv[0])))

# ---------------------------------------------------------------- Stories
EPICS = OrderedDict([
    ("EP-01", "Customer Access & Consent"), ("EP-02", "Discovery & Search"), ("EP-03", "Cart & Checkout"),
    ("EP-04", "Payments"), ("EP-05", "Order Tracking & Notifications"), ("EP-06", "Cancellations, Issues & Refunds"),
    ("EP-07", "Ratings & Repeat Orders"), ("EP-08", "Restaurant Menu & Store"), ("EP-09", "Restaurant Order Handling"),
    ("EP-10", "Delivery Partner App"), ("EP-11", "Dispatch"), ("EP-12", "Admin & Operations"),
    ("EP-13", "Platform Services & Integrations"),
])
S = [  # id, epic, role, want, so that, MoSCoW, points, FRs, use case
 ("US-001","EP-01","customer","log in with my mobile number and an OTP","I can order without creating or remembering a password","Must",5,"FR-CUS-01 FR-CUS-02","UC-01"),
 ("US-002","EP-01","customer","set my delivery location with a map pin and address details","the rider reaches the right door and I only see restaurants that deliver to me","Must",5,"FR-CUS-03 FR-CUS-05","UC-01"),
 ("US-003","EP-01","customer","save and label several addresses","I can switch between home and work quickly","Should",2,"FR-CUS-04","UC-01"),
 ("US-004","EP-01","customer","see the terms, privacy notice and grievance contact, give consent and request deletion of my account","I know how my data is used and can exercise my rights","Must",2,"FR-CUS-27 FR-CUS-29 FR-ADM-16","UC-01"),
 ("US-005","EP-02","customer","see restaurants that are open and deliver to my address, with ETA, rating and cuisine","I only consider places that can actually serve me","Must",5,"FR-CUS-06","UC-02"),
 ("US-006","EP-02","customer","search for a restaurant or dish by name","I find what I'm craving quickly","Must",3,"FR-CUS-07","UC-02"),
 ("US-007","EP-02","customer","filter by veg-only, cuisine, rating and delivery time","I narrow the choice to what suits me","Must",3,"FR-CUS-08","UC-02"),
 ("US-008","EP-02","customer","browse a restaurant's menu by category with prices, veg markers, customisations, availability and FSSAI number","I can choose confidently and trust the restaurant","Must",5,"FR-CUS-09 FR-CUS-10 FR-CUS-28","UC-02"),
 ("US-009","EP-03","customer","build a cart from one restaurant and be warned before switching restaurants","I don't accidentally lose or mix my order","Must",3,"FR-CUS-11","UC-03"),
 ("US-010","EP-03","customer","see every charge itemised before I pay","the amount I pay is never a surprise","Must",3,"FR-CUS-12","UC-03"),
 ("US-011","EP-03","customer","apply a promo code and see the discount before paying","I can use offers I've been given","Should",3,"FR-CUS-13","UC-03"),
 ("US-012","EP-04","customer","pay online by UPI, card or net banking and get a confirmed order","I can complete my order with my preferred method","Must",8,"FR-CUS-14 FR-CUS-16 FR-INT-01","UC-03"),
 ("US-013","EP-04","customer","choose cash on delivery when I am eligible","I can order even if I don't want to pay online","Must",3,"FR-CUS-15","UC-03"),
 ("US-014","EP-04","customer","have my money returned automatically if I'm charged but no order is created","I never lose money because of a technical failure","Must",3,"FR-INT-01","UC-03"),
 ("US-015","EP-05","customer","see my order's status timeline and be notified at each step","I know what's happening without calling anyone","Must",5,"FR-CUS-17 FR-CUS-25","UC-06"),
 ("US-016","EP-05","customer","see the rider's live location after pickup","I can be ready at the door","Must",5,"FR-CUS-18 FR-RID-13","UC-06"),
 ("US-017","EP-05","customer","be told early when my order is running late, with a new ETA","I can plan instead of waiting anxiously","Must",3,"FR-CUS-19","UC-06"),
 ("US-018","EP-05","customer","see my delivery OTP once my order is picked up","I can confirm I received my order","Must",1,"FR-CUS-26","UC-06"),
 ("US-019","EP-06","customer","cancel my order and see the refund I'll get before confirming","I can decide under a clear, fair policy","Must",5,"FR-CUS-20","UC-07"),
 ("US-020","EP-06","customer","report missing, wrong or poor-quality items with an optional photo","my problem gets resolved quickly","Must",5,"FR-CUS-21","UC-08"),
 ("US-021","EP-06","customer","see the status of my refund","I know when to expect my money","Must",2,"FR-CUS-22","UC-08"),
 ("US-022","EP-07","customer","rate the restaurant and the delivery","my feedback improves quality and helps others choose","Must",3,"FR-CUS-23","UC-10"),
 ("US-023","EP-07","customer","reorder a previous order in one tap","I save time on regular orders","Should",3,"FR-CUS-24","UC-03"),
 ("US-024","EP-08","restaurant owner","log in and give my staff limited access","staff can handle orders without changing prices or seeing payouts","Must",3,"FR-RES-01","UC-01"),
 ("US-025","EP-08","restaurant owner","edit my menu items, prices, photos and stock (Ops loads categories and add-ons for me)","customers see an accurate menu","Must",5,"FR-RES-02","UC-09"),
 ("US-026","EP-08","restaurant staff member","mark an item in or out of stock with one tap","customers can't order what we can't make","Must",2,"FR-RES-03","UC-09"),
 ("US-027","EP-08","restaurant owner","set a packaging charge per item","my packaging cost is covered transparently","Should",2,"FR-RES-04","UC-09"),
 ("US-028","EP-08","restaurant staff member","open, close or pause the store with an auto-resume time","we don't receive orders we can't handle","Must",2,"FR-RES-05","UC-09"),
 ("US-029","EP-09","restaurant staff member","get a repeating alert for each new order until I acknowledge it, and see orders in queues","I never miss an order in a noisy kitchen","Must",5,"FR-RES-06 FR-RES-11","UC-04"),
 ("US-030","EP-09","restaurant staff member","accept an order with a prep time or reject it with a reason","the customer and rider get accurate timings","Must",5,"FR-RES-07 FR-RES-08","UC-04"),
 ("US-031","EP-09","restaurant staff member","mark food ready, or extend prep time once","the rider arrives when the food is actually ready","Must",3,"FR-RES-09 FR-RES-10 FR-DSP-05","UC-04"),
 ("US-032","EP-09","restaurant staff member","flag an item as unavailable in an accepted order","the customer can remove it instead of losing the whole order","Should",5,"FR-RES-12","UC-04"),
 ("US-033","EP-09","restaurant owner","see order-level earnings and weekly payout statements","I can verify what I'm paid and why","Should",5,"FR-RES-13","UC-12"),
 ("US-034","EP-09","restaurant owner","see ratings and comments","I can improve my food and service","Should",2,"FR-RES-14","UC-10"),
 ("US-035","EP-09","restaurant owner","register myself and upload my documents","I can join without waiting for a visit","Should",5,"FR-RES-16","UC-11"),
 ("US-036","EP-10","delivery partner","log in with OTP and see my profile and verification status","I know when I can start earning (Ops captures my KYC at orientation)","Must",2,"FR-RID-01","UC-01"),
 ("US-037","EP-10","delivery partner","go online or offline","I only get offers when I'm ready to work","Must",2,"FR-RID-03","UC-05"),
 ("US-038","EP-10","delivery partner","see pickup distance, drop distance and earnings, then accept or decline an offer","I choose orders that are worth my time","Must",5,"FR-RID-04 FR-RID-05","UC-05"),
 ("US-039","EP-10","delivery partner","navigate with Google Maps and update my trip status","the restaurant, customer and Ops know where I am","Must",3,"FR-RID-06 FR-RID-07","UC-06"),
 ("US-040","EP-10","delivery partner","complete a delivery by entering the customer's OTP","there is proof the order reached the right person","Must",3,"FR-RID-08","UC-06"),
 ("US-041","EP-10","delivery partner","see the cash to collect on COD orders and my cash-in-hand","I collect the right amount and know when to deposit","Must",5,"FR-RID-09 FR-RID-10","UC-06"),
 ("US-042","EP-10","delivery partner","see my earnings per order, day and week, and my payout history","I can trust I'm paid correctly","Must",3,"FR-RID-11","UC-12"),
 ("US-043","EP-10","delivery partner","use the app in Hindi","I understand every instruction clearly","Should",5,"FR-RID-02","Cross-cutting"),
 ("US-044","EP-10","delivery partner","press an SOS button in an emergency","help reaches me quickly","Should",3,"FR-RID-12","UC-06"),
 ("US-045","EP-11","Ops head","dispatch to start based on expected food-ready time","riders don't wait at restaurants and food doesn't wait for riders","Must",8,"FR-DSP-01 FR-DSP-05","UC-05"),
 ("US-046","EP-11","Ops head","orders offered to the nearest eligible rider, then the next one if declined or timed out","orders are assigned quickly and fairly","Must",8,"FR-DSP-02 FR-DSP-03","UC-05"),
 ("US-047","EP-11","Ops executive","be alerted when no rider accepts in time, or ready food has had no rider for 15 min","I can step in before the customer is let down","Must",2,"FR-DSP-04 FR-DSP-06","UC-05"),
 ("US-048","EP-12","super admin","give each admin user a role with specific permissions","people only access what their job needs","Must",3,"FR-ADM-01","UC-11"),
 ("US-049","EP-12","Ops executive","create a restaurant account, record documents and mark verification","restaurants go live only when compliant","Must",3,"FR-ADM-02","UC-11"),
 ("US-050","EP-12","Ops executive","verify riders and record orientation completion","only verified, trained riders receive orders","Must",2,"FR-ADM-03 FR-ADM-17","UC-11"),
 ("US-051","EP-12","Ops executive","see a live order list with delay flags and filters","I spot problems before customers complain","Must",5,"FR-ADM-04","UC-11"),
 ("US-052","EP-12","Ops executive","manually assign or reassign a rider","I can recover orders automatic dispatch can't","Must",3,"FR-ADM-05","UC-05"),
 ("US-053","EP-12","Ops / support executive","cancel an order with a cause code","refunds and costs are applied correctly by rule","Must",3,"FR-ADM-06","UC-07"),
 ("US-054","EP-12","support agent","issue full or item-level refunds within my limit, re-enable COD and see issues per order","I resolve complaints quickly and consistently","Must",5,"FR-ADM-07 FR-ADM-14 FR-ADM-18","UC-08"),
 ("US-055","EP-12","Ops / Finance admin","change zone, fees, commission model, limits and promo codes without a code release","the business can adjust quickly and open new zones","Must",5,"FR-ADM-08","UC-11"),
 ("US-056","EP-12","product owner","every order, offer and refund event logged with timestamps","we can measure every KPI from day one","Must",3,"FR-ADM-09","UC-11"),
 ("US-057","EP-12","Finance executive","export payout statements and daily COD reconciliation as CSV, and record rider deposits","partners are paid correctly and cash is accounted for","Must",3,"FR-ADM-10 FR-ADM-15","UC-12"),
 ("US-058","EP-12","Finance executive","a GST-compliant invoice generated for every order from an approved template","we meet tax obligations","Must",3,"FR-ADM-11","UC-12"),
 ("US-059","EP-12","compliance officer","every admin action logged with before/after values","we can audit who changed what","Must",2,"FR-ADM-12","UC-11"),
 ("US-060","EP-12","Sponsor","see KPIs by day and week on a dashboard","I can judge the pilot without asking for reports","Should",5,"FR-ADM-13","UC-11"),
 ("US-061","EP-13","product owner","OTP and critical SMS sent through a DLT-registered provider","messages are delivered legally and reliably","Must",2,"FR-INT-03","UC-01"),
 ("US-062","EP-13","product owner","push notifications delivered to all apps and the dashboard","users get timely updates at low cost","Must",3,"FR-INT-04","Cross-cutting"),
 ("US-063","EP-13","restaurant staff member or rider","call the customer about an active order without either side seeing real numbers","we resolve issues while protecting privacy","Should",5,"FR-RES-15 FR-INT-05","UC-06"),
 ("US-064","EP-13","product owner","maps services for geocoding, zone checks, distance and ETA","location features are accurate and within budget","Must",3,"FR-INT-02","Cross-cutting"),
 ("US-066","EP-02","customer","get results even when I make a small spelling mistake","I still find what I want","Should",2,"FR-CUS-30","UC-02"),
 ("US-065","EP-10","delivery partner","be compensated when I wait beyond the food-ready time","my waiting time is valued","Could",5,"","UC-12"),
]
NOUN_WANTS = {"US-045", "US-046", "US-056", "US-058", "US-059", "US-061", "US-062", "US-064"}
STORIES = OrderedDict()
for sid, ep, role, want, so, pri, pts, frs, uc in S:
    STORIES[sid] = dict(epic=ep, role=role, want=want, so=so, pri=pri, pts=pts, frs=frs.split(), uc=uc)

# ---------------------------------------------------------------- BR data
BR_TITLE = {
 "BR-01":"Discover open, deliverable restaurants","BR-02":"Search & filter","BR-03":"Full price before payment",
 "BR-04":"Online payment & COD","BR-05":"Status, ETA & delay alerts","BR-06":"Policy-based cancellation & refunds",
 "BR-07":"Report issues & refund status","BR-08":"Ratings","BR-09":"Reorder","BR-10":"Promo code",
 "BR-11":"Menu & availability","BR-12":"Unmissable order alerts; accept/reject","BR-13":"Food ready & prep extension",
 "BR-14":"Restaurant statements","BR-15":"Masked contact","BR-16":"Restaurant self-onboarding",
 "BR-17":"Informative rider offers","BR-18":"Prep-time-aware dispatch","BR-19":"Trip status & OTP delivery",
 "BR-20":"Rider earnings","BR-21":"Hindi rider app","BR-22":"COD cash risk control","BR-23":"Live ops monitoring",
 "BR-24":"Configuration without code","BR-25":"KPI event capture","BR-26":"Payouts & reconciliation",
 "BR-27":"Legal & compliance","BR-28":"Multi-brand login (Won't)","BR-29":"Rider wait compensation",
 "BR-30":"Tipping (Won't)","BR-31":"KPI dashboard",
}
BR_PRI = {**{b:"Must" for b in ["BR-01","BR-02","BR-03","BR-04","BR-05","BR-06","BR-07","BR-08","BR-11","BR-12","BR-13","BR-17","BR-18","BR-19","BR-20","BR-22","BR-23","BR-24","BR-25","BR-26","BR-27"]},
          **{b:"Should" for b in ["BR-09","BR-10","BR-14","BR-15","BR-16","BR-21","BR-31"]},
          "BR-29":"Could","BR-28":"Won't","BR-30":"Won't"}
BR_BO = {"BR-01":"BO-01","BR-02":"BO-01","BR-03":"BO-01, BO-06","BR-04":"BO-04","BR-05":"BO-06","BR-06":"BO-05",
 "BR-07":"BO-06","BR-08":"BO-06","BR-09":"BO-06","BR-10":"BO-01","BR-11":"BO-02, BO-05","BR-12":"BO-02","BR-13":"BO-03",
 "BR-14":"BO-02","BR-15":"BO-04","BR-16":"BO-07","BR-17":"BO-03","BR-18":"BO-03, BO-04","BR-19":"BO-04","BR-20":"BO-03",
 "BR-21":"BO-03","BR-22":"BO-07a","BR-23":"BO-04, BO-05","BR-24":"BO-07b","BR-25":"All","BR-26":"BO-07a",
 "BR-27":"Compliance","BR-28":"BO-02","BR-29":"BO-03","BR-30":"BO-03","BR-31":"All"}
BR_NFR = {"BR-01":"PERF-01","BR-02":"PERF-02","BR-03":"USA-01","BR-04":"REL-01, REL-04, SEC-03","BR-05":"REL-02, PERF-05",
 "BR-12":"PERF-03","BR-15":"PRIV-02","BR-17":"PERF-04","BR-18":"PERF-04, REL-02","BR-19":"REL-03","BR-21":"LOC-02",
 "BR-23":"OBS-01","BR-24":"SCAL-01","BR-25":"AUD-01","BR-27":"SEC-01–06, PRIV-01–04, COMP-03"}
BR_BRU = {"BR-01":"BRU-01, 03","BR-03":"BRU-04, 05","BR-04":"BRU-27, 30","BR-06":"BRU-20–29","BR-07":"BRU-28, 29",
 "BR-08":"BRU-36, 37","BR-10":"BRU-38","BR-11":"BRU-09","BR-12":"BRU-08, 10, 11","BR-13":"BRU-07","BR-14":"BRU-39",
 "BR-15":"BRU-40","BR-16":"BRU-33","BR-17":"BRU-13, 14","BR-18":"BRU-12, 15–18","BR-19":"BRU-19, 34, 41","BR-20":"BRU-39",
 "BR-22":"BRU-30–32","BR-23":"BRU-17, 25","BR-24":"BRU-35","BR-26":"BRU-39","BR-27":"BRU-33, 34, 40, 42"}

# ---------------------------------------------------------------- NFRs
nfr_src = (ROOT / "02_Requirements" / "FF-NFR-001_Non_Functional_Requirements_Collection.md").read_text(encoding="utf-8")
NFR = OrderedDict()
for line in nfr_src.splitlines():
    if line.startswith("| NFR-"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        NFR[c[0]] = dict(cat=c[1], req=c[2], target=c[3], src=c[4], pri=c[5], note="")
VERIFY = {
 "NFR-PERF-01":"Performance test on reference low-end device, throttled 4G","NFR-PERF-02":"API load test",
 "NFR-PERF-03":"End-to-end timing: payment webhook → dashboard alert","NFR-PERF-04":"End-to-end timing: dispatch decision → rider device",
 "NFR-CAP-01":"Load test at 300 orders/hour","NFR-SCAL-01":"UAT demo: create a zone through configuration",
 "NFR-AVL-01":"Synthetic uptime checks pre-launch; monitoring report post-launch","NFR-AVL-02":"Ops process review",
 "NFR-REL-01":"Idempotency tests: duplicate webhooks, double taps, retries","NFR-REL-02":"Field test on reference device",
 "NFR-REL-03":"Network-drop tests","NFR-REC-01":"Backup restore drill in staging","NFR-SEC-01":"TLS configuration scan",
 "NFR-SEC-02":"Security review and data-store inspection","NFR-SEC-03":"Architecture review (payment flow)",
 "NFR-SEC-04":"Session expiry tests","NFR-SEC-05":"OWASP / MASVS scan + light penetration test",
 "NFR-PRIV-01":"Legal advisor checklist","NFR-PRIV-02":"UI, API response and log inspection","NFR-PRIV-03":"Retention job test",
 "NFR-USA-01":"Tap-count test on checkout flow","NFR-USA-02":"Rider usability test (5 riders)","NFR-USA-03":"UAT observation",
 "NFR-ACC-01":"Contrast checker on design system","NFR-COMP-01":"Device lab test on 3 low-end Android devices",
 "NFR-COMP-02":"Cross-browser test","NFR-EFF-01":"1-hour trip battery test on reference device",
 "NFR-LOC-01":"Screen review","NFR-LOC-02":"Translation review by native Hindi speaker","NFR-AUD-01":"Audit log tests",
 "NFR-OBS-01":"Alert firing test","NFR-MNT-01":"Handover checklist (Phase 11)","NFR-COST-01":"Billing alert test",
}
NEW_NFR = [
 ("NFR-PERF-05","Performance / Cost","ETA recalculated on each status change and every 2 min during the trip, not continuously","≤ 15 maps API calls per order [ASSUMPTION]","RC-12","Must","API call count in test","New – RC-12"),
 ("NFR-REL-04","Reliability","Orders stuck in 'payment pending' are resolved automatically by querying the gateway","Resolved (confirmed or reversed) within 15 min","BR-04, BRU-27","Must","Webhook-failure simulation","New"),
 ("NFR-SEC-06","Security","OTP endpoints protected against abuse","Rate limit ≤ 5 OTP requests per number per hour; lock after 5 wrong attempts (BRU-42)","BR-27","Must","Abuse tests","New"),
 ("NFR-PRIV-04","Privacy","Location collected from riders only while online; never collected from customers in the background","Permission and data-flow review passes","BR-27, CR-01","Must","Permission review","New"),
 ("NFR-COMP-03","Compatibility","Android apps meet Google Play's target API level requirement at release","Play Console pre-launch report clean","CR-09","Must","Play Console pre-launch report","New"),
]
for nid, cat, req, tgt, src, pri, ver, note in NEW_NFR:
    NFR[nid] = dict(cat=cat, req=req, target=tgt, src=src, pri=pri, note=note)
    VERIFY[nid] = ver

# ---------------------------------------------------------------- checks
problems = []
fr_to_stories = defaultdict(list)
for sid, s in STORIES.items():
    for f in s["frs"]:
        if f not in FR:
            problems.append(f"{sid} references unknown {f}")
        fr_to_stories[f].append(sid)
for f in FR:
    if not fr_to_stories[f]:
        problems.append(f"{f} has no story")
def brs_of(fid):
    return [re.match(r"BR-\d+", b.strip()).group(0) for b in FR[fid]["br"].split(",")]
br_to_frs = defaultdict(list)
for f in FR:
    for b in brs_of(f):
        br_to_frs[b].append(f)
for b, p in BR_PRI.items():
    if p in ("Must", "Should") and not br_to_frs[b]:
        problems.append(f"{b} ({p}) has no FR")
for n in NFR:
    if n not in VERIFY:
        problems.append(f"{n} has no verification method")
reviewed = set(RULE_FIX) | {n[0] for n in NEW_FR}
leftover = [f for f in FR if "BRU-" in FR[f]["text"] and f not in reviewed]
if leftover:
    problems.append(f"Old rule IDs remain in {leftover}")

def story_brs(s):
    out = []
    for f in s["frs"]:
        for b in brs_of(f):
            if b not in out:
                out.append(b)
    return out or ["BR-29"]

# ---------------------------------------------------------------- writers
def header(doc_id, title, status="**Approved – Gate 4 (15-Dec-2026)**; v1.1 applies D-13", extra=""):
    return f"""# {title}

| Document Control | |
|---|---|
| Document ID | {doc_id} |
| Version | 1.1 – D-13 changes applied after Gate 4 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | {DATE} |
| Status | {status} |
| Generated by | `00_Project_Management/tools/generate_srs_artifacts.py` – edit the data in the script, not this file |
{extra}
"""

# FRD
lines = [header("FF-FRD-001", "Functional Requirements Document (FRD)")]
lines.append("""Supersedes **FF-FRC-001 v1.0** (Phase 2 collection). Business rules use **BRD numbering** (FF-BRD-001 Appendix B). Behaviour that spans modules (pricing, dispatch, ETA, refunds, order states) is specified in **FF-SRS-001 §5–6**. Acceptance criteria: **FF-AC-001**.

## 1. Changes from FF-FRC-001
| FR ID | Change |
|---|---|
""")
for f, d in FR.items():
    if d["note"]:
        lines.append(f"| {f} | {d['note']} |\n")
mods = OrderedDict([("CUS","Customer App"),("RES","Restaurant Dashboard"),("RID","Delivery Partner App"),("DSP","Dispatch"),("ADM","Admin Panel"),("INT","Integrations")])
for i,(code,name) in enumerate(mods.items(), start=2):
    lines.append(f"\n## {i}. {name} (FR-{code})\n| FR ID | Requirement | BR | Priority | User stories |\n|---|---|---|---|---|\n")
    for f, d in FR.items():
        if f.startswith(f"FR-{code}-"):
            lines.append(f"| {f} | {d['text']} | {d['br']} | {d['pri']} | {', '.join(fr_to_stories[f])} |\n")
cnt = defaultdict(int)
for f in FR: cnt[f.split('-')[1]] += 1
lines.append(f"\n**Count:** {len(FR)} FRs (" + " · ".join(f"{mods[k]} {cnt[k]}" for k in mods) + f"); {sum(1 for d in FR.values() if d['pri'].startswith('Must'))} Must-priority.\n")
(OUT / "FF-FRD-001_Functional_Requirements_Document.md").write_text("".join(lines), encoding="utf-8")

# NFRD
lines = [header("FF-NFRD-001", "Non-Functional Requirements Document (NFRD)")]
lines.append("""Supersedes **FF-NFR-001 v1.0**. Adds a **verification method** for every NFR (an NFR nobody can verify is a wish) and 5 new NFRs from the BRD review and compliance analysis. Targets marked [ASSUMPTION] are confirmed by the CTO at Gate 4 and verified by QA in Phase 8–9.

**Reference test device (for performance, battery and compatibility):** Android 10, 2 GB RAM, entry-level chipset, throttled 4G [ASSUMPTION – QA to procure 3 such devices].

| NFR ID | Category | Requirement | Measure / Target | Source | Priority | Verification method |
|---|---|---|---|---|---|---|
""")
for n, d in NFR.items():
    flag = " *(new)*" if d["note"] else ""
    lines.append(f"| {n}{flag} | {d['cat']} | {d['req']} | {d['target']} | {d['src']} | {d['pri']} | {VERIFY[n]} |\n")
must = sum(1 for d in NFR.values() if d["pri"] == "Must")
lines.append(f"\n**Count:** {len(NFR)} NFRs ({must} Must, {len(NFR)-must} Should).\n")
(OUT / "FF-NFRD-001_Non_Functional_Requirements_Document.md").write_text("".join(lines), encoding="utf-8")

# User stories
lines = [header("FF-US-001", "User Stories (Product Backlog for MVP)")]
lines.append("""Format: **As a** [user], **I want** [capability], **so that** [business value]. Acceptance criteria for every story: **FF-AC-001**.
Estimates are **story points** (Fibonacci) from a simulated estimation session with the CTO and developers – relative size, not hours.

**INVEST check applied to every story:** Independent · Negotiable · Valuable · Estimable · Small (≤ 8 points; larger items were split) · Testable.

""")
tot = defaultdict(lambda: [0, 0])
for ep, en in EPICS.items():
    lines.append(f"## {ep} – {en}\n| Story | User story | MoSCoW | Pts | FRs | BR | Use case |\n|---|---|---|---|---|---|---|\n")
    for sid, s in STORIES.items():
        if s["epic"] == ep:
            tot[s["pri"]][0] += 1; tot[s["pri"]][1] += s["pts"]
            frs = ", ".join(s["frs"]) or "– (to be specified after D-09)"
            art = "an" if s["role"][0].upper() in "AEIOU" else "a"
            want = s["want"] if sid in NOUN_WANTS else "to " + s["want"]
            lines.append(f"| {sid} | As {art} **{s['role']}**, I want {want}, so that {s['so']}. | {s['pri']} | {s['pts']} | {frs} | {', '.join(story_brs(s))} | {s['uc']} |\n")
    lines.append("\n")
allpts = sum(v[1] for v in tot.values())
lines.append("## Backlog Summary\n| MoSCoW | Stories | Points | Share of points |\n|---|---|---|---|\n")
for p in ["Must", "Should", "Could"]:
    lines.append(f"| {p} | {tot[p][0]} | {tot[p][1]} | {round(tot[p][1]*100/allpts)}% |\n")
lines.append(f"| **Total** | **{sum(v[0] for v in tot.values())}** | **{allpts}** | 100% |\n")
lines.append("\nCapacity versus this backlog, and the resulting release plan, are analysed in **FF-RPM-001 §3** and **FF-MVP-001**.\n")
(OUT / "FF-US-001_User_Stories.md").write_text("".join(lines), encoding="utf-8")

# RTM
rows = []
for f, d in FR.items():
    for b in brs_of(f):
        sts = fr_to_stories[f]
        ucs = sorted({STORIES[s]["uc"] for s in sts})
        rows.append(OrderedDict([
            ("BR", b), ("BR Priority", BR_PRI.get(b, "")), ("Objective", BR_BO.get(b, "")),
            ("FR", f), ("FR Priority", d["pri"]), ("User Stories", ", ".join(sts)), ("Use Cases", ", ".join(ucs)),
            ("NFRs (BR level)", BR_NFR.get(b, "–")), ("Business Rules", BR_BRU.get(b, "–")),
            ("Design (Ph 6)", "TBD"), ("Test Cases (Ph 8)", "TBD"), ("UAT (Ph 10)", "TBD"), ("Status", "Specified"),
        ]))
rows.sort(key=lambda r: (int(r["BR"].split("-")[1]), fr_sort_key(r["FR"])))
rows.append(OrderedDict([("BR","BR-29"),("BR Priority","Could"),("Objective","BO-03"),("FR","– (pending D-09)"),("FR Priority","Could"),
    ("User Stories","US-065"),("Use Cases","UC-12"),("NFRs (BR level)","–"),("Business Rules","–"),("Design (Ph 6)","–"),
    ("Test Cases (Ph 8)","–"),("UAT (Ph 10)","–"),("Status","Deferred decision")]))
for b in ("BR-28", "BR-30"):
    rows.append(OrderedDict([("BR",b),("BR Priority","Won't"),("Objective",BR_BO[b]),("FR","–"),("FR Priority","–"),("User Stories","–"),
        ("Use Cases","–"),("NFRs (BR level)","–"),("Business Rules","–"),("Design (Ph 6)","–"),("Test Cases (Ph 8)","–"),("UAT (Ph 10)","–"),("Status","Won't – this release")]))
with open(OUT / "FF-RTM-001_Requirement_Traceability_Matrix.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

lines = [header("FF-RTM-001", "Requirement Traceability Matrix (RTM)")]
lines.append("""The RTM proves that **every business need is built and tested, and everything built traces to a business need**. It is a living document: Design, Test and UAT columns are filled in Phases 6, 8 and 10.

- **Forward traceability:** Objective → BR → FR → Story → Use case → (Design → Test → UAT)
- **Backward traceability:** any story or test can be traced back to a business objective (no "gold-plating").
- An Excel-friendly copy is in `FF-RTM-001_Requirement_Traceability_Matrix.csv`.

## 1. Coverage Summary by Business Requirement
| BR | Title | Priority | Objective | # FRs | Stories | Coverage |
|---|---|---|---|---|---|---|
""")
for b in sorted(BR_PRI, key=lambda x: int(x.split("-")[1])):
    frs = br_to_frs.get(b, [])
    sts = sorted({s for f in frs for s in fr_to_stories[f]}) or (["US-065"] if b == "BR-29" else [])
    if BR_PRI[b] == "Won't": cov = "n/a – Won't"
    elif b == "BR-29": cov = "Partial – decision D-09"
    else: cov = "✅ Covered" if frs and sts else "❌ GAP"
    lines.append(f"| {b} | {BR_TITLE[b]} | {BR_PRI[b]} | {BR_BO[b]} | {len(frs)} | {', '.join(sts) or '–'} | {cov} |\n")
lines.append("\n## 2. Detailed Matrix (one row per BR–FR link)\n| " + " | ".join(rows[0].keys()) + " |\n|" + "---|" * len(rows[0]) + "\n")
for r in rows:
    lines.append("| " + " | ".join(r.values()) + " |\n")
lines.append(f"\n**Rows:** {len(rows)} · **Coverage checks:** {'all passed' if not problems else 'see problems'} (every FR has ≥ 1 story; every Must/Should BR has ≥ 1 FR; every story's FRs exist; every NFR has a verification method).\n")
(OUT / "FF-RTM-001_Requirement_Traceability_Matrix.md").write_text("".join(lines), encoding="utf-8")

# ---------------------------------------------------------------- report
print("FRs:", len(FR), dict(cnt))
print("NFRs:", len(NFR))
print("Stories:", len(STORIES), {k: tuple(v) for k, v in tot.items()}, "total pts", allpts)
print("RTM rows:", len(rows))
print("Problems:", problems or "none")
