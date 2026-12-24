"""Generate Phase 10 (UAT) artefacts from SIMULATED UAT data.

EVERYTHING produced here is SIMULATED. No FoodFlow software exists, no UAT session took place, and no
participant gave feedback or signed anything. The data below is an illustrative scenario for BA training.

Reads : 03_BRD/FF-BRD-001 (business requirements and their priority)
Writes: 10_UAT/ FF-UATSC-001 (scenarios), FF-UATC-001 (.md/.csv test cases), FF-UFR-001 (.md/.csv feedback),
        FF-UDL-001 (defect log), FF-UCR-001 (completion report), FF-USO-001 (sign-off document)
Usage : python -I generate_phase10_artifacts.py "<project root>"
"""
import csv, re, sys, pathlib
from collections import Counter, OrderedDict

ROOT = pathlib.Path(sys.argv[1]); OUT = ROOT / "10_UAT"; OUT.mkdir(exist_ok=True)
BRD = next((ROOT / "03_BRD").glob("FF-BRD-001_*.md")).read_text(encoding="utf-8")
BR_PRI = dict(re.findall(r"^\| (BR-\d+) \| [^|]+\| ([MSCW]) \|", BRD, flags=re.M))
R11_OR_LATER = {"BR-09", "BR-10", "BR-14", "BR-15", "BR-16", "BR-21", "BR-29", "BR-31"}  # Should/Could deferred (FF-MVP-001)
problems = []

# ------------------------------------------------------------------ participants (all fictional)
PEOPLE = OrderedDict([
 ("C1", ("Customer", "Student, orders 6+ a month, budget Android phone (discovery C1)")),
 ("C2", ("Customer", "Working parent, orders family meals (discovery C2)")),
 ("C3", ("Customer", "Retired, pays cash on delivery, uses large system font (discovery C3)")),
 ("C4", ("Customer", "Young professional, pays by card and UPI (discovery C4)")),
 ("C5", ("Customer", "Shop owner, new to food apps (discovery C5)")),
 ("RA", ("Restaurant", "Rajesh – Annapurna Family Restaurant, dine-in + delivery, 2 tablets at the counter (discovery RA)")),
 ("RB", ("Restaurant", "Biryani Box – cloud kitchen with 3 brands (discovery RB)")),
 ("RC", ("Restaurant", "Mithaas Sweets – mostly walk-in, small menu (discovery RC)")),
 ("D1", ("Rider", "Full-time rider, 2 GB Android phone (discovery D1)")),
 ("D2", ("Rider", "Part-time evening rider (discovery D2)")),
 ("D3", ("Rider", "Full-time rider, new to the pilot zone (discovery D3)")),
 ("D4", ("Rider", "Prefers Hindi (discovery D4)")),
 ("D5", ("Rider", "Carries COD cash most nights (discovery D6)")),
 ("Pooja", ("Ops", "Ops desk executive, dinner shift")),
 ("Vikram", ("Ops", "Vikram Singh, Head of Operations – UAT business owner")),
 ("Meera", ("Support", "Meera Joshi, Customer Support Lead")),
 ("Priya", ("Finance", "Priya Nair, Finance & Compliance")),
])

BUILDS = OrderedDict([
 ("RC2.1", ("19-Feb-2027 18:00", "System-test exit build, deployed to the UAT environment; smoke run R2 passed (FF-RGC-001)")),
 ("RC2.2", ("23-Feb-2027 08:00", "DEF-012 fix (DQ-20 decision), UDEF-01, UDEF-02; approved tax-rate table loaded as configuration (TBD-01)")),
 ("RC2.3", ("24-Feb-2027 13:00", "UDEF-03, UDEF-04, UDEF-05 – go-live candidate if UAT is signed off")),
])
DAYS = {"D1": "Mon 22-Feb", "D2": "Tue 23-Feb", "D3": "Wed 24-Feb"}

# ------------------------------------------------------------------ scenarios
SC = OrderedDict([
 ("UAT-SC-01", ("Customer finds food, pays online and tracks the order", "Customer", "BR-01, BR-02, BR-03, BR-04, BR-05", "PSC-05 (prepaid)")),
 ("UAT-SC-02", ("Restaurant receives, accepts and prepares orders during service", "Restaurant", "BR-12, BR-13", "–")),
 ("UAT-SC-03", ("Rider receives fair, informative offers at the right time", "Rider", "BR-17, BR-18", "–")),
 ("UAT-SC-04", ("Rider picks up, finds the customer and proves delivery", "Rider", "BR-19", "PSC-05")),
 ("UAT-SC-05", ("Cash on delivery stays within the business limits", "Customer + Rider + Ops", "BR-04, BR-22", "PSC-05 (COD)")),
 ("UAT-SC-06", ("Customer is told early when the order runs late", "Customer + Restaurant", "BR-05, BR-13", "–")),
 ("UAT-SC-07", ("Cancellations at every stage give the promised refund", "Customer + Restaurant", "BR-06, BR-12", "–")),
 ("UAT-SC-08", ("Problems with an order are refunded quickly and visibly", "Customer + Support + Finance", "BR-07, BR-23", "–")),
 ("UAT-SC-09", ("Customer rates the restaurant and the delivery", "Customer", "BR-08", "–")),
 ("UAT-SC-10", ("Customer access, delivery zone and privacy", "Customer", "BR-01, BR-27", "–")),
 ("UAT-SC-11", ("Restaurant keeps menu and store status accurate in real time", "Restaurant", "BR-11", "–")),
 ("UAT-SC-12", ("Rider sees the same earnings that Finance pays", "Rider + Finance", "BR-20, BR-26", "–")),
 ("UAT-SC-13", ("Ops monitors live orders and intervenes", "Ops", "BR-23", "–")),
 ("UAT-SC-14", ("Ops configures the business without a release", "Ops", "BR-24", "–")),
 ("UAT-SC-15", ("Finance reconciles statements and COD cash", "Finance + Restaurant", "BR-26", "–")),
 ("UAT-SC-16", ("Every delivered order has a correct GST invoice", "Finance", "BR-27", "–")),
 ("UAT-SC-17", ("KPIs can be calculated from day one", "Ops", "BR-25", "PSC-09")),
])

# ------------------------------------------------------------------ UAT test cases
# (id, scenario, title, participants, preconditions/data, steps, expected, refs, priority, day,
#  first_build, first_result, final_result, final_build, feedback, defects, notes)
P, PC, F, B = "Passed", "Passed with comments", "Failed", "Blocked"
TC = [
("UAT-01","UAT-SC-01","Find an open restaurant for my address and search for a dish","C1, C2","Home addresses in zone; RA, RB, RC open; Closed Kitchen closed",
 "1 Set home address · 2 Look at the list · 3 Search 'paneer' · 4 Filter veg-only","Only open restaurants that deliver to the address are listed with ETA, rating and cuisine; 'paneer' found in ≤ 3 taps","BR-01, BR-02; US-005, US-006, US-007","High","D1","RC2.1",P,PC,"RC2.1","UFB-02, UFB-04","–","C1 found the dish in 2 taps, C2 in 3. C1 noticed the first load on her phone (DEF-018 variance)"),
("UAT-02","UAT-SC-01","See every charge before paying and pay by UPI","C1","RA menu; cart = RCD-02 example A (₹387)",
 "1 Add items · 2 Open the bill · 3 Pay by UPI (sandbox) · 4 Compare with the UPI amount","Bill itemises food, delivery, platform fee, GST and rounding; ₹387 shown = ₹387 charged","BR-03, BR-04; US-009, US-010, US-012; BRU-45","Critical","D1","RC2.1",P,P,"RC2.1","UFB-01, UFB-05","–","BRD BR-03 criterion: 100 % of UAT orders charged the amount shown – 34 of 34 prepaid UAT orders matched (48 UAT orders in total: 34 prepaid, 14 COD)"),
("UAT-03","UAT-SC-01","Pay by card and by net banking","C4","Sandbox test card and test bank",
 "1 Order from RB, pay by card · 2 Order from RC, pay by net banking","Both orders confirmed; restaurant receives them; no card data stored by FoodFlow","BR-04; US-012","Critical","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-04","UAT-SC-01","Follow my order from confirmation to delivery","C4, D1","Prepaid order from UAT-03",
 "1 Watch the status timeline · 2 After pickup, watch the rider on the map · 3 See the delivery OTP","Every status change shows within 10 s with a notification; rider location only after pickup; OTP shown after pickup","BR-05; US-015, US-016, US-018","High","D1","RC2.1",P,P,"RC2.1","UFB-06","–","–"),
("UAT-05","UAT-SC-02","Hear every new order and accept it with a prep time","RA","RA's own counter tablet, left as in normal service (screen timeout 2 min)",
 "1 Leave the dashboard idle · 2 Customer places an order · 3 Acknowledge · 4 Accept with 20 min","Alert repeats every 10 s with a full-width banner until acknowledged; acceptance sets food-ready time","BR-12; US-029, US-030; AC-029-01","Critical","D1","RC2.1",F,P,"RC2.2","UFB-09","UDEF-01","First run: tablet screen had gone to sleep; no sound for 3 min, order auto-cancelled. Retest 23-Feb on the same tablet after RC2.2: alert heard within 4 s"),
("UAT-06","UAT-SC-02","Handle two orders at once at peak","RB","Two orders placed 20 s apart",
 "1 Acknowledge order 1 only · 2 Then order 2 · 3 Move both through Preparing → Ready","Alert continues until both are acknowledged; orders move between queues automatically","BR-12; US-029; AC-029-02, AC-029-03","Critical","D1","RC2.1",P,PC,"RC2.1","UFB-11, UFB-12, UFB-13","UDEF-06","Works. Queue header typo 'Recieved'"),
("UAT-07","UAT-SC-02","Mark food ready, and extend prep time only once","RC","Accepted order",
 "1 Extend by 10 min · 2 Try to extend again · 3 Mark ready","One extension allowed, second refused; customer ETA and dispatch time update","BR-13; US-031; BRU-07","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-08","UAT-SC-03","See pickup distance, drop distance and earnings before accepting","D1","D1 online near RA",
 "1 Receive an offer · 2 Read it · 3 Accept within 30 s","Offer shows restaurant, pickup distance, drop distance, earnings and a 30 s countdown","BR-17; US-038; AC-038-01","Critical","D1","RC2.1",P,P,"RC2.1","UFB-16","–","–"),
("UAT-09","UAT-SC-03","Decline an offer without a penalty","D2, D1","Two riders online",
 "1 D2 declines · 2 Check who gets the offer · 3 Check D2's record","Offer moves to the next rider (D1); no penalty or score change for D2","BR-17; US-046; BRU-14; AC-038-02","High","D1","RC2.1",P,P,"RC2.1","UFB-17","–","–"),
("UAT-10","UAT-SC-03","Rider is sent when the food will be ready, not when the order is placed","D1, RA, Vikram","Accepted order, prep 20 min, rider 6 min away",
 "1 Note the computed dispatch time on the Ops board · 2 Note when the offer is sent","Search starts at the computed time ± 1 min (BRD RC-03 UAT criterion)","BR-18; US-045; BRU-15","Critical","D1","RC2.1",P,P,"RC2.1","–","–","Dispatch 19:42 vs computed 19:42; 3 other orders within ± 40 s"),
("UAT-11","UAT-SC-03","Go online and offline; an unverified rider cannot go online","D4, Test Rider P","Test Rider P has pending KYC",
 "1 D4 goes online, then offline · 2 Test Rider P tries to go online","D4 receives offers only while online; Test Rider P is blocked with the reason shown","BR-17; US-036, US-037; BRU-34","High","D1","RC2.1",P,P,"RC2.1","UFB-20","–","D4 completed all rider tasks in English after the orientation"),
("UAT-12","UAT-SC-04","Find the customer and deliver with the OTP","D3, C4","C4's address has the landmark 'Opposite Shiv temple' saved",
 "1 Pick up at RA · 2 Navigate · 3 Find the door · 4 Enter C4's OTP","Rider sees the full drop address including landmark; correct OTP marks the order delivered and updates earnings","BR-19; US-002, US-039, US-040; AC-040-01","Critical","D1","RC2.1",F,P,"RC2.2","UFB-18, UFB-19","UDEF-02","First run: landmark missing on the rider's drop card; D3 called Ops to find the house (+6 min). OTP step itself worked. Retest 23-Feb on RC2.2 passed"),
("UAT-13","UAT-SC-04","Customer can't give the OTP – Ops overrides with a reason","D5, Pooja","Order with 3 wrong OTP entries",
 "1 Rider enters a wrong OTP 3 times · 2 Calls Ops · 3 Pooja overrides","'Call Ops for help' shown; override needs a reason; override visible in the audit log","BR-19; US-040, US-059; BRU-19; AC-040-02","Critical","D1","RC2.1",P,P,"RC2.1","UFB-30","–","Pooja needed 2 minutes to find the override – added to the Ops guide"),
("UAT-14","UAT-SC-05","Cash on delivery offered only up to ₹800","C3","Carts payable ₹800 and ₹801",
 "1 Check payment options at ₹800 · 2 Add an item (₹801)","COD offered at ₹800; hidden at ₹801 with the reason shown","BR-04, BR-22; US-013; BRU-30","Critical","D1","RC2.1",P,P,"RC2.1","UFB-08","–","–"),
("UAT-15","UAT-SC-05","Rider collects cash and confirms it","D5, C3","COD order ₹387",
 "1 Rider arrives · 2 App shows the amount to collect · 3 Collects and confirms","Amount shown before Deliver; cash-in-hand rises by ₹387","BR-22; US-041; AC-041-01","Critical","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-16","UAT-SC-05","Rider at the ₹2,000 cash limit gets no COD orders – automatic or manual","D1, Pooja","D1 cash-in-hand set to ₹2,000",
 "1 Place a COD order near D1 · 2 Pooja tries to assign it to D1 manually","No COD offer to D1; manual assignment refused with the reason (DEF-004 regression)","BR-22; US-046, US-052; BRU-12, BRU-32; AC-041-02","Critical","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-17","UAT-SC-05","COD disabled after a refusal, and re-enabled by Support","C5, Meera","C5 has 1 refused COD order (test data)",
 "1 C5 checks payment options · 2 Meera re-enables COD with a reason · 3 C5 checks again","COD hidden with an explanation; after re-enabling it is offered again; action logged","BR-22, BR-23; US-054; BRU-31","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-18","UAT-SC-06","Told early when the order will be late","C2, RA","Accepted order, ETA 19:55",
 "1 RA extends prep by 10 min, the maximum · 2 RA marks the food ready 3 min later than that · 3 C2 watches the app","New ETA shown; delay notification sent because the ETA slipped by more than 10 min","BR-05, BR-13; US-017; BRU-44","High","D1","RC2.1",P,P,"RC2.1","–","–","C2: \"This is exactly what I wanted.\" (Exactly-10-min boundary is DEF-009, deferred)"),
("UAT-19","UAT-SC-07","Cancel before the restaurant accepts","C5","Order PLACED, not accepted",
 "1 Open Cancel · 2 Confirm","Refund ₹ total shown and issued (100 %)","BR-06; US-019; BRU-20","Critical","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-20","UAT-SC-07","Cancel within the 60-second grace period after acceptance","C1, RA","RA has just accepted the order",
 "1 C1 cancels 50 s after acceptance · 2 Watch RA's dashboard","100 % refund shown and issued; RA gets a repeating 'Order cancelled – stop preparing' alert","BR-06; US-019; BRU-22; AC-019-02, AC-019-06","Critical","D1","RC2.1",P,P,"RC2.1","UFB-10","–","Behaviour correct. RA raised who pays for food already started – D-16 (DIS-01)"),
("UAT-21","UAT-SC-07","Cancel after the grace period","C1","Accepted 70 s ago",
 "1 Open Cancel · 2 Read the refund","Refund ₹0 shown before confirming, with 'Contact support'","BR-06; US-019; BRU-23; AC-019-03","Critical","D1","RC2.1",P,PC,"RC2.1","UFB-03","–","Works as specified; C1 did not know free cancellation had ended – CHG-10 (countdown)"),
("UAT-22","UAT-SC-07","Restaurant rejects an order","RB, C5","New order",
 "1 RB rejects: 'Item unavailable' · 2 C5 checks the app","Customer told immediately, 100 % refund; restaurant recorded as cost bearer","BR-06, BR-12; US-030; BRU-24","Critical","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-23","UAT-SC-07","Unaccepted order auto-cancels at 3 minutes","RC, C2, Pooja","RC ignores a new order",
 "1 Wait · 2 Watch Ops board at 2 min · 3 Watch customer at 3 min","Ops alerted at 120 s; auto-cancel at 180 s with 100 % refund; counts against the restaurant","BR-12; BRU-08, BRU-21","Critical","D1","RC2.1",P,P,"RC2.1","–","–","Real timer profile (production values)"),
("UAT-24","UAT-SC-07","No customer cancellation after pickup","C4","Order picked up",
 "1 Look for Cancel","No Cancel option; Help available","BR-06; AC-019-04","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-25","UAT-SC-08","Report a missing item with a photo and follow the refund","C4","Delivered order with 1 Butter Naan (RCD-02 example D)",
 "1 Report 'Missing item' with a photo · 2 Support approves · 3 C4 watches refund status","Issue logged against the item; refund ₹47.25; status shown at each stage","BR-07; US-020, US-021; BRU-28","Critical","D1","RC2.1",P,P,"RC2.1","–","–","C4: \"Now I know where my money is.\""),
("UAT-26","UAT-SC-08","Support refunds within the ₹300 limit; larger refunds need Ops","Meera, Vikram","Issues worth ₹262.50 and ₹320",
 "1 Meera refunds ₹262.50 · 2 Meera tries ₹320 · 3 Vikram approves ₹320","₹262.50 issued by Support; ₹320 queued for Ops approval, then issued; both logged","BR-07, BR-23; US-054; BRU-28","Critical","D2","RC2.2",P,P,"RC2.2","UFB-25","–","–"),
("UAT-27","UAT-SC-08","Money debited but no order created","C5","Sandbox 'pending then failed' instrument",
 "1 Pay · 2 Payment stays pending past 15 min · 3 Check app and SMS","Order not created; customer told; automatic full reversal started","BR-04, BR-07; US-014; BRU-27","Critical","D1","RC2.1",P,P,"RC2.1","–","–","DEF-002 regression: late success webhook ignored"),
("UAT-28","UAT-SC-08","Failed refund moves to Finance and is completed by bank transfer","Priya","Sandbox refund failing 3 times",
 "1 Refund fails 3 times · 2 Priya opens the manual queue · 3 Records the UTR","Refund appears in the Finance queue; recording the reference completes it and the customer sees 'Refunded'","BR-07, BR-26; US-057; BRU-47 v1.4; AC-057-03","High","D2","RC2.2",P,P,"RC2.2","–","–","–"),
("UAT-29","UAT-SC-09","Rate the restaurant and the delivery","C3","Delivered COD order",
 "1 Rate restaurant 4, delivery 5 · 2 Submit","Both ratings saved once, linked to restaurant and rider","BR-08; US-022; BRU-36; AC-022-01","High","D1","RC2.1",P,PC,"RC2.1","UFB-07","UDEF-08","Second tap on Submit showed an error although the rating had been saved"),
("UAT-30","UAT-SC-10","Out-of-zone address and closed restaurants","C5","Address 10 m outside the zone; Closed Kitchen",
 "1 Save the out-of-zone address · 2 Switch back to home · 3 Look for Closed Kitchen","'We don't deliver here yet' and no restaurants; closed restaurant shown as closed, cannot order","BR-01; AC-002-03; BRU-03","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-31","UAT-SC-10","Log in, read the privacy notice and request deletion","C1","New phone number",
 "1 Log in with OTP · 2 Open Privacy & grievance · 3 Request account deletion","OTP login works; terms, privacy notice and grievance contact visible; deletion request acknowledged and logged","BR-27; US-001, US-004; CR-01","High","D1","RC2.1",P,P,"RC2.1","–","–","Legal wording itself is checked by the legal advisor (BR-27 checklist), not in UAT"),
("UAT-32","UAT-SC-11","Mark an item out of stock during service","RC, C3","Laddoo box in stock",
 "1 RC marks it out of stock · 2 C3 refreshes the menu","Item unavailable to customers within 10 s","BR-11; US-026","Critical","D1","RC2.1",P,P,"RC2.1","UFB-14, UFB-15","–","Seen by C3 in 4 s"),
("UAT-33","UAT-SC-11","Change a price and an add-on; pause the store with auto-resume","RB","RB menu",
 "1 Change Chicken Biryani price · 2 Send 'Extra raita' to Ops, who load it by CSV (D-15) · 3 Pause for 30 min","Changes visible to customers; store reopens automatically at the chosen time","BR-11; US-025, US-028; BRU-09","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-34","UAT-SC-11","Counter staff have limited access","RA (staff login)","Staff role",
 "1 Log in as staff · 2 Try to open payouts and edit prices","Staff can handle orders and stock only; payouts and prices hidden","BR-11; US-024","High","D1","RC2.1",P,P,"RC2.1","–","–","–"),
("UAT-35","UAT-SC-12","Rider earnings in the app match the payout statement","D1, Priya","D1's 6 UAT deliveries",
 "1 D1 opens earnings by order and day · 2 Priya exports the rider payout statement","Every order and the total match exactly","BR-20, BR-26; US-042, US-057","Critical","D2","RC2.2",P,PC,"RC2.2","UFB-22","UDEF-07","Totals matched to the paisa; amounts shown as '₹45.0'"),
("UAT-36","UAT-SC-12","Rider deposits less cash than collected","D5, Priya","D5 collected ₹1,450 and deposits ₹1,400",
 "1 Priya records the deposit · 2 Check reconciliation · 3 Check D5's payout","₹50 variance flagged for D5 (AC-057-02). Payout treatment: per decision D-14","BR-22, BR-26; US-057; AC-057-02","Critical","D2","RC2.2",B,B,"RC2.2","UFB-21","–","Variance flagged correctly. Payout expected result cannot be set: D-14 (does a variance block the payout?) is still open. Blocked by decision, not by the system"),
("UAT-37","UAT-SC-13","Ops board flags problem orders and keeps my filter","Pooja","Orders not accepted, no rider and late (seeded)",
 "1 Filter 'Late' · 2 Keep working for 2 minutes","Flags Not accepted / No rider / Late shown; board refreshes ≤ 10 s; filter stays applied","BR-23; US-051; AC-051-01..04","Critical","D2","RC2.2",F,P,"RC2.3","UFB-23","UDEF-04","First run: the filter was cleared at every 10 s refresh. Retest 24-Feb on RC2.3 passed"),
("UAT-38","UAT-SC-13","Reassign a rider and cancel an order with a cause","Vikram","Assigned order; separate order to cancel",
 "1 Reassign to another eligible rider · 2 Cancel order 2 with cause 'Restaurant closed early' · 3 Open the audit log","Both actions succeed; audit shows who, when, before and after","BR-23; US-052, US-053, US-059","Critical","D2","RC2.2",P,P,"RC2.2","–","–","–"),
("UAT-39","UAT-SC-13","No rider found – escalation and cancellation","Pooja","All riders offline; order ready",
 "1 Watch for the no-rider alert · 2 Wait until 15 min after ready","Ops alerted; at 15 min order cancelled with 100 % refund; restaurant still paid; FoodFlow bears cost","BR-23; US-047; BRU-17, BRU-25","High","D2","RC2.2",P,P,"RC2.2","–","–","–"),
("UAT-40","UAT-SC-14","Change fees and the COD cap without a release","Vikram","Current slabs and ₹800 cap",
 "1 Change the 3–5 km fee ₹30 → ₹35 · 2 Change the COD cap to ₹700 · 3 Place orders · 4 Revert · 5 Open audit","New values apply to new orders immediately; audit shows before/after values","BR-24; US-055, US-059","Critical","D2","RC2.2",P,P,"RC2.2","UFB-24","–","Reverted to approved values after the test"),
("UAT-41","UAT-SC-14","Verify a restaurant and a rider; unverified ones cannot go live","Vikram","Unverified Bites; Test Rider O (not oriented)",
 "1 Try to set Unverified Bites live · 2 Complete docs and verify · 3 Record orientation for Test Rider O","Go-live blocked until verification; after verification allowed; rider eligible only after orientation","BR-24; US-049, US-050; BRU-33, BRU-34","High","D2","RC2.2",P,P,"RC2.2","–","–","–"),
("UAT-42","UAT-SC-15","Weekly restaurant statement reconciles to the rupee","Priya, RA","UAT week orders for RA incl. 1 missing-naan refund",
 "1 Export RA's statement · 2 Total it in a spreadsheet · 3 Compare with order lines","Net = gross − commission − refunds (item value without GST, per DQ-20) − statutory deductions; total = sum of lines","BR-26; US-057; AC-057-01","Critical","D2","RC2.2",F,P,"RC2.3","UFB-26, UFB-28","UDEF-03","First run: figures right (naan refund deducted ₹45.00 – DEF-012 fixed) but amounts exported as text, so the totals couldn't be checked in Excel. Retest 24-Feb passed"),
("UAT-43","UAT-SC-15","Grace-period cancellation on the restaurant statement","Priya, RA","UAT-20 order (cancelled at 50 s)",
 "1 Find the order on RA's statement · 2 Check who bears the food cost","Per decision D-16 (DQ-21)","BR-26, BR-06; AC-019-05; BRU-22","Critical","D3","RC2.3",B,B,"RC2.3","UFB-10","–","Blocked by decision: the system records a cost bearer, but the business has not decided who it should be (D-16)"),
("UAT-44","UAT-SC-15","Daily COD reconciliation","Priya","UAT day 1 COD orders and deposits",
 "1 Export daily reconciliation · 2 Compare collected vs deposited per rider","Riders with equal amounts show ₹0 variance; differences are flagged per rider","BR-22, BR-26; US-057; AC-057-02","Critical","D3","RC2.3",P,P,"RC2.3","–","–","–"),
("UAT-45","UAT-SC-16","GST invoice for every delivered order, with approved rates","Priya","Orders delivered at 19:10 and 00:20 IST; approved rate table (TBD-01)",
 "1 Download both invoices · 2 Check number, GSTIN, tax lines, total, date","Sequential numbers; FoodFlow GSTIN; 5 % / 18 % lines; total = amount paid; invoice date in IST","BR-27; US-058; AC-058-01, AC-058-02","Critical","D3","RC2.2",F,P,"RC2.3","UFB-27","UDEF-05","First run: the 00:20 IST order showed the previous day's date (UTC). Retest 24-Feb on RC2.3 passed"),
("UAT-46","UAT-SC-17","Calculate the pilot KPIs from UAT data","Vikram, BA","3 days of UAT events",
 "1 Export event data · 2 Calculate KPI-01..12 with the agreed definitions","Every KPI can be calculated from captured events (BRD BR-25)","BR-25; US-056","High","D3","RC2.3",P,PC,"RC2.3","UFB-29","–","All 12 calculated from exports; dashboard (BR-31, US-060) is R1.1"),
]
TCD = {t[0]: t for t in TC}

# ------------------------------------------------------------------ feedback register
# (id, date, group, participant, case, feedback, classification, criticality, decision, link, owner, status)
FB = [
("UFB-01","22-Feb","Customer","C1","UAT-02","\"₹387 on the bill and ₹387 on UPI. Other apps add things at the end.\"","Positive","–","Confirms BR-03 / BO-01 (52 % of surveyed customers named surprise fees)","–","–","Noted"),
("UFB-02","22-Feb","Customer","C1","UAT-01","\"Home took a second longer on my phone the first time; after that it was fine.\"","Decision needed","Minor","Evidence for OI-02: 1 of 5 customers noticed; none abandoned","OI-02 / DEF-018","Sponsor + CTO","Open – Gate 10"),
("UFB-03","22-Feb","Customer","C1","UAT-21","\"I cancelled at about 70 seconds and got nothing back. Nothing told me free cancellation had ended.\"","Change request","Minor","Works as specified (BRU-23 shows ₹0 before confirm). Countdown on the order screen logged as CHG-10","CHG-10","PO","Logged – R1.1 assessment"),
("UFB-04","22-Feb","Customer","C2","UAT-01","\"Can I order lunch now for tomorrow?\"","Change request","–","Already decided: CHG-04 (scheduled orders) is Phase 2 with a demand trigger. Counted as 1 data point","CHG-04","PO","Closed – existing decision"),
("UFB-05","22-Feb","Customer","C5","UAT-02","\"Where do I put a promo code?\"","Planned – R1.1","–","BR-10 / US-011 is R1.1 (Should)","US-011","–","Closed – planned"),
("UFB-06","22-Feb","Customer","C4","UAT-04","\"Can I tip the rider?\"","Out of scope","–","BR-30 Won't have this release; revisit after pilot rider feedback","BR-30","–","Closed – out of scope"),
("UFB-07","22-Feb","Customer","C3","UAT-29","\"I pressed Submit twice and it said error, but my rating was there.\"","Defect","Minor","Fix in hypercare (button not disabled after first tap)","UDEF-08","PO","Deferred – hypercare"),
("UFB-08","22-Feb","Customer","C3","UAT-14","\"Good that cash is there. Otherwise my son has to pay for me.\"","Positive","–","Confirms D-03 (COD with cap)","–","–","Noted"),
("UFB-09","22-Feb","Restaurant","RA","UAT-05","\"My tablet went to sleep and I never heard the order.\"","Defect","Critical","Fix before sign-off: keep the screen awake while the dashboard is open; warn if the browser can't","UDEF-01","CTO","Closed – fixed RC2.2"),
("UFB-10","22-Feb","Restaurant","RA","UAT-20","\"The customer cancelled 50 seconds after I accepted; the naan was already in the tandoor. Who pays me?\"","Decision needed","Major","Expected behaviour undefined: D-16 / DQ-21. Positions recorded (DIS-01); options to Sponsor","D-16","Sponsor + Finance","Open – Gate 10"),
("UFB-11","22-Feb","Restaurant","RB","UAT-06","\"Three brands means three logins on three tabs.\"","Out of scope","–","BR-28 Won't have; workaround (separate logins) confirmed workable by RB","BR-28","–","Closed – out of scope"),
("UFB-12","22-Feb","Restaurant","RB","UAT-06","\"We need the kitchen ticket printed.\"","Planned – R1.1","–","CHG-03 under assessment for R1.1; tablet-in-kitchen workaround","CHG-03","Ops","Closed – planned"),
("UFB-13","22-Feb","Restaurant","RB","UAT-06","\"'Recieved' is spelled wrong.\"","Defect","Cosmetic","Fix in hypercare","UDEF-06","PO","Deferred – hypercare"),
("UFB-14","22-Feb","Restaurant","RC","UAT-32","\"One tap and the laddoo is off. That's what I wanted.\"","Positive","–","Confirms F-R4 (out-of-stock skipped in rush)","–","–","Noted"),
("UFB-15","22-Feb","Restaurant","RC","UAT-32","\"Can I say only 5 boxes are left?\"","Change request","–","New: stock quantity per item. Logged CHG-11","CHG-11","PO","Logged – R1.1 assessment"),
("UFB-16","22-Feb","Rider","D1","UAT-08","\"Now I see drop distance and money before I accept.\"","Positive","–","Confirms F-D2 / BR-17","–","–","Noted"),
("UFB-17","22-Feb","Rider","D2","UAT-09","\"30 seconds is short when I'm riding.\"","Works as designed","–","AC-038-01 / BRU-13 (configurable). Keep 30 s; Ops monitors offer time-outs in the first 2 pilot weeks","BRU-13","Ops","Closed – monitor in pilot"),
("UFB-18","22-Feb","Rider","D3","UAT-12","\"The customer wrote 'opposite Shiv temple' but my app shows only the street.\"","Requirement gap","Major","Fix in UAT (display only; data already captured). CHG-06 deferral relied on this field. New AC-039-05","UDEF-02","PO + CTO","Closed – fixed RC2.2"),
("UFB-19","22-Feb","Rider","D3","UAT-12","\"Let customers write 'call at the gate'.\"","Planned – R1.1","–","CHG-06 (delivery instructions) approved for R1.1","CHG-06","–","Closed – planned"),
("UFB-20","22-Feb","Rider","D4","UAT-11","\"Hindi would be easier.\"","Planned – R1.1","–","BR-21 / US-043 R1.1. All 5 riders completed their tasks without help, so not a blocker (DIS-03). Action: Hindi quick-reference card for orientation","US-043","Ops","Closed – planned + training"),
("UFB-21","23-Feb","Rider","D5","UAT-36","\"If I deposit ₹50 less by mistake, will my whole payout stop?\"","Decision needed","Major","Expected behaviour undefined: D-14. Positions recorded (DIS-02); options to Sponsor","D-14","Sponsor + Legal","Open – Gate 10"),
("UFB-22","23-Feb","Rider","D1","UAT-35","\"Earnings show ₹45.0 – looks wrong.\"","Defect","Cosmetic","Amount is correct; format fix in hypercare","UDEF-07","PO","Deferred – hypercare"),
("UFB-23","23-Feb","Ops","Pooja","UAT-37","\"Every refresh clears my 'Late' filter. At peak I lose my place.\"","Defect","Major","Fix before sign-off (AC-051-04)","UDEF-04","CTO","Closed – fixed RC2.3"),
("UFB-24","23-Feb","Ops","Vikram","UAT-40","\"Changing the COD cap without calling developers is what we needed.\"","Positive","–","Confirms BR-24 / BO-07b","–","–","Noted"),
("UFB-25","23-Feb","Support","Meera","UAT-26","\"Give me a list of standard refund reasons instead of typing.\"","Change request","–","New: reason pick-list for Support refunds. Logged CHG-12","CHG-12","PO","Logged – R1.1 assessment"),
("UFB-26","23-Feb","Finance","Priya","UAT-42","\"Amounts come out as text with ₹. I can't total them in Excel.\"","Defect","Major","Fix before sign-off: numeric columns, currency in the header","UDEF-03","CTO","Closed – fixed RC2.3"),
("UFB-27","24-Feb","Finance","Priya","UAT-45","\"The 00:20 order has yesterday's invoice date.\"","Defect","Critical","Fix before sign-off: legal document (GST invoice date)","UDEF-05","CTO","Closed – fixed RC2.3"),
("UFB-28","23-Feb","Finance","Priya","UAT-42","\"I still want the per-order GST column.\"","Change request","–","Already logged as CHG-09 (R1.1, with CHG-08)","CHG-09","PO","Closed – existing CR"),
("UFB-29","24-Feb","Ops","Vikram","UAT-46","\"Can we see the KPIs on a screen instead of exports?\"","Planned – R1.1","–","BR-31 / US-060 KPI dashboard is R1.1; exports used for the first pilot weeks","US-060","–","Closed – planned"),
("UFB-30","22-Feb","Ops","Pooja","UAT-13","\"It took me a while to find the OTP override.\"","Training","Minor","Add to the Ops guide and the Phase 11 training session","Ops guide","BA","Open – Phase 11 training"),
]

# ------------------------------------------------------------------ UAT defect log
# (id, title, case, found, by, criticality, mapped sev/pri, classification, requirement, actual, impact, workaround, decision, fix build, retest, status)
UD = [
("UDEF-01","Restaurant tablet goes to sleep and the new-order alert stops – order auto-cancelled at 3 min","UAT-05","22-Feb","RA","Critical","S1 / P1","Defect","AC-029-01, BR-12",
 "With the tablet's normal 2-min screen timeout, the browser suspended the dashboard; no sound for 3 min; order auto-cancelled.","Missed orders at every restaurant that lets its tablet sleep → restaurant-caused cancellations (BO-02, BO-05)","Change tablet settings to 'never sleep' (not reliable across devices)","Fix before sign-off","RC2.2","23-Feb, RA's tablet: alert within 4 s after 10 min idle – Passed","Closed"),
("UDEF-02","Rider's drop card does not show the address landmark","UAT-12","22-Feb","D3","Major","S2 / P1","Requirement gap","US-002, US-039; CHG-06 workaround",
 "Landmark entered by the customer is stored but not displayed to the rider. No AC said which address fields the rider sees.","Riders lose time finding houses; CHG-06 was deferred on the assumption that the landmark is visible","Rider calls Ops","Fix in UAT (display only, PO + CTO agreed under code freeze); add AC-039-05","RC2.2","23-Feb, D3: landmark shown – Passed","Closed"),
("UDEF-03","Finance CSV exports amounts as text ('₹1,234.50')","UAT-42","23-Feb","Priya","Major","S2 / P2","Defect","AC-057-01, BR-26",
 "Amount columns contain the ₹ symbol and thousands separators, so spreadsheets treat them as text.","Finance cannot verify that statement totals equal the sum of order lines","Find-and-replace in Excel","Fix before sign-off","RC2.3","24-Feb, Priya: totals summed and matched – Passed","Closed"),
("UDEF-04","Ops board clears the selected filter at every auto-refresh","UAT-37","23-Feb","Pooja","Major","S2 / P2","Defect","AC-051-04, BR-23",
 "Filter 'Late' reset to 'All' every 10 s.","Ops loses track of problem orders at peak","Re-apply filter","Fix before sign-off","RC2.3","24-Feb, Pooja: filter kept for 15 min – Passed","Closed"),
("UDEF-05","GST invoice date printed in UTC – orders between 00:00 and 05:30 IST get the previous day's date","UAT-45","24-Feb","Priya","Critical","S2 / P1","Defect","AC-058-01, BR-27 (GST invoice), override: legal output",
 "Order delivered 24-Feb 00:20 IST → invoice dated 23-Feb.","Wrong date on a legal document; GST return periods misstated at month end","None acceptable","Fix before sign-off","RC2.3","24-Feb, Priya: both invoices dated in IST – Passed","Closed"),
("UDEF-06","Typo 'Recieved' in the restaurant dashboard queue header","UAT-06","22-Feb","RB","Cosmetic","S4 / P4","Defect","FF-UX-005 labels",
 "Spelling error.","None","n/a","Defer to hypercare","–","–","Open – deferred"),
("UDEF-07","Rider earnings show one decimal place ('₹45.0')","UAT-35","23-Feb","D1","Cosmetic","S4 / P4","Defect","UI-04 currency format",
 "Amount correct, format inconsistent.","Rider confusion; trust","n/a","Defer to hypercare","–","–","Open – deferred"),
("UDEF-08","Second tap on rating Submit shows an error although the rating was saved","UAT-29","22-Feb","C3","Minor","S3 / P3","Defect","US-022",
 "Button stays active; second request rejected as 'already rated'.","Customer thinks the rating failed","Ignore the message","Defer to hypercare","–","–","Open – deferred"),
]

# ------------------------------------------------------------------ checks
fb_ids = {f[0] for f in FB}; ud_ids = {u[0] for u in UD}
for t in TC:
    for ref in [x.strip() for x in t[14].split(",") if x.strip() not in ("–", "")]:
        if ref not in fb_ids: problems.append(f"{t[0]} refers to unknown feedback {ref}")
    for ref in [x.strip() for x in t[15].split(",") if x.strip() not in ("–", "")]:
        if ref not in ud_ids: problems.append(f"{t[0]} refers to unknown defect {ref}")
    if t[1] not in SC: problems.append(f"{t[0]} unknown scenario")
    for p in re.split(r",\s*", t[3]):
        p = p.split(" ")[0]
        if p not in PEOPLE and p not in ("BA", "Test"): problems.append(f"{t[0]} unknown participant {p}")
for f in FB:
    if f[4] not in TCD: problems.append(f"{f[0]} unknown case {f[4]}")
    if f[0] not in TCD[f[4]][14]: problems.append(f"{f[0]} not listed on {f[4]}")
    if f[9].startswith("UDEF") and f[9] not in ud_ids: problems.append(f"{f[0]} unknown defect")
for u in UD:
    if u[0] not in TCD[u[2]][15]: problems.append(f"{u[0]} not listed on its case {u[2]}")
    if not any(f[9] == u[0] for f in FB): problems.append(f"{u[0]} has no feedback item")
# every Must BR in R1.0 must be covered by at least one UAT case
must_r10 = sorted([b for b, p in BR_PRI.items() if p == "M"], key=lambda x: int(x[3:]))
covered = {b for t in TC for b in re.findall(r"BR-\d+", t[7])}
for b in must_r10:
    if b not in covered: problems.append(f"Must {b} has no UAT case")
for b in covered:
    if b in R11_OR_LATER: problems.append(f"UAT case covers deferred {b}")

# ------------------------------------------------------------------ counts
first = Counter(t[11] for t in TC); final = Counter(t[12] for t in TC)
executed_first = len(TC) - first[B]
passed_first = first[P] + first[PC]
executed_final = len(TC) - final[B]
passed_final = final[P] + final[PC]
assert passed_final == executed_final, "Every executed UAT case must finally pass in this scenario"
pri_order = ["Critical", "High"]
by_pri = OrderedDict((p, Counter(t[12] for t in TC if t[8] == p)) for p in pri_order)
by_pri_n = Counter(t[8] for t in TC)
groups = OrderedDict()
for t in TC:
    for p in re.split(r",\s*", t[3]):
        p = p.split(" ")[0]
        g = PEOPLE.get(p, ("Ops" if p == "BA" else "Rider", ""))[0]
        groups.setdefault(g, set()).add(t[0])
fb_cls = Counter(f[6] for f in FB); fb_grp = Counter(f[2] for f in FB)
ud_crit = Counter(u[5] for u in UD); ud_open = [u for u in UD if u[15].startswith("Open")]
pct = lambda a, b: f"{round(100 * a / b)}%" if b else "–"

# ------------------------------------------------------------------ writers
def header(doc_id, title, version, owner, status, extra=""):
    return f"""# {title}

| Document Control | |
|---|---|
| Document ID | {doc_id} |
| Version | {version} |
| Owner | {owner} |
| Reviewers | Vikram Singh (Ops – UAT business owner), Priya Nair (Finance), Meera Joshi (Support), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Period covered | UAT, 22–24 Feb 2027 (Week 11, first half) · written 15-Dec-2026 |
| Status | {status} |
| Generated by | `00_Project_Management/tools/generate_phase10_artifacts.py` |
{extra}
> ⚠ **[SIMULATED] – NOT REAL UAT EVIDENCE.** No FoodFlow software exists, no UAT session took place and no participant gave this feedback. Every participant, quote, result and build below is an **illustrative scenario** for BA training. Participants are fictional and reuse the codes of the fictional discovery interviews (FF-MOM-002/003/004).

"""
STATUS = "**Approved – Gate 10** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026"
w = lambda name, text: (OUT / name).write_text(text, encoding="utf-8")
cell = lambda s: str(s).replace("|", "/").replace("\n", " ")

# --- Scenarios
s = header("FF-UATSC-001", "UAT Scenarios", "1.0 – Approved at Gate 10", "Ayush Dubey, Business Analyst", STATUS)
s += """UAT scenarios are written as **business outcomes**, not system functions. Each one is a claim the business must be willing to sign: *"this works well enough for real customers, restaurants and riders"*. They are derived from the BRD business acceptance criteria (FF-BRD-001 §9), which were written for UAT, and from the project success criteria PSC-05 and PSC-09.

| ID | Scenario (business outcome) | Who takes part | Business requirements | Success criterion | UAT cases |
|---|---|---|---|---|---|
"""
for sid, (name, who, brs, psc) in SC.items():
    cases = [t[0] for t in TC if t[1] == sid]
    s += f"| {sid} | {name} | {who} | {brs} | {psc} | {', '.join(cases)} |\n"
s += f"""
## Coverage of business requirements (computed)
| Must business requirements in R1.0 | Covered by at least one UAT case |
|---|---|
| {len(must_r10)} ({', '.join(must_r10)}) | **{sum(1 for b in must_r10 if b in covered)} / {len(must_r10)}** |

Should/Could requirements deferred to R1.1 or later ({', '.join(sorted(R11_OR_LATER, key=lambda x: int(x[3:])))}) are **not** in UAT. When a participant asked for one, it was logged in the feedback register as *Planned – R1.1*, not as a defect.

## What UAT deliberately does not repeat
System testing (FF-TER-001) already proved the boundaries: 59/61 s, ₹2,000.00 vs ₹1,999, 48 h, 90 days and so on. UAT does not re-run them. It asks a different question: **can the real users do their real work with it, on their own devices, in their own setting?** Boundary checks appear only where a business owner wanted to see them with their own eyes (₹800 COD cap, 3-minute auto-cancel).
"""
w("FF-UATSC-001_UAT_Scenarios.md", s)

# --- Test cases
cols = ["UAT Case ID", "Scenario", "Title", "Participants", "Preconditions / data", "Steps", "Expected result (business)", "Requirement refs", "UAT priority", "Day", "First-run build", "First-run result", "Final result", "Final build", "Feedback", "Defects", "Notes"]
with open(OUT / "FF-UATC-001_UAT_Test_Cases.csv", "w", newline="", encoding="utf-8-sig") as fh:
    wr = csv.writer(fh); wr.writerow(cols)
    for t in TC: wr.writerow(list(t[:9]) + [DAYS[t[9]]] + list(t[10:]))
s = header("FF-UATC-001", "UAT Test Cases", "1.0 – Approved at Gate 10", "Ayush Dubey, Business Analyst with Rahul Verma, QA Lead", STATUS)
s += f"""**{len(TC)} UAT cases** in {len(SC)} scenarios. Written in the users' language, with a **business** expected result taken from the BRD and the approved rules. Results are **[SIMULATED]**. Full data: `FF-UATC-001_UAT_Test_Cases.csv`.

**Priority:** *Critical* = money, legal output, safety or the core order flow; sign-off is not possible while one is failing. *High* = important business function with a workaround.

**Result values:** Passed · Passed with comments (works; feedback logged) · Failed (defect logged, retested after fix) · Blocked (cannot be judged).

## Summary (computed)
| Priority | Cases | Passed | Passed with comments | Blocked |
|---|---|---|---|---|
"""
for p in pri_order:
    c = by_pri[p]; s += f"| {p} | {by_pri_n[p]} | {c[P]} | {c[PC]} | {c[B]} |\n"
s += f"| **Total** | **{len(TC)}** | **{final[P]}** | **{final[PC]}** | **{final[B]}** |\n\n"
s += f"First run: {passed_first} passed, {first[F]} failed, {first[B]} blocked. All {first[F]} failures were fixed and passed on retest.\n\n"
s += "## Cases\n| ID | Scenario | Title | Participants | Expected result (business) | Refs | Priority | Day | First run | Final | Feedback / defects |\n|---|---|---|---|---|---|---|---|---|---|---|\n"
for t in TC:
    links = ", ".join(x for x in (t[14], t[15]) if x != "–") or "–"
    s += f"| {t[0]} | {t[1][-2:]} | {cell(t[2])} | {t[3]} | {cell(t[6])} | {cell(t[7])} | {t[8]} | {DAYS[t[9]]} | {t[11]} ({t[10]}) | **{t[12]}** ({t[13]}) | {links} |\n"
s += "\n## Steps, data and notes\n"
for t in TC:
    s += f"\n**{t[0]} – {t[2]}**  \nData: {t[4]}  \nSteps: {t[5]}  \nNotes: {t[16]}\n"
w("FF-UATC-001_UAT_Test_Cases.md", s)

# --- Feedback register
fcols = ["Feedback ID", "Date", "Group", "Participant", "UAT case", "Feedback (as said)", "Classification", "Criticality", "Decision / disposition", "Link", "Owner", "Status"]
with open(OUT / "FF-UFR-001_UAT_Feedback_Register.csv", "w", newline="", encoding="utf-8-sig") as fh:
    wr = csv.writer(fh); wr.writerow(fcols); [wr.writerow(f) for f in FB]
s = header("FF-UFR-001", "UAT Feedback Register", "1.0 – Approved at Gate 10", "Ayush Dubey, Business Analyst", STATUS)
s += f"""Every comment made during UAT is logged, including praise. **Nothing is dismissed in the room.** The BA classifies each item afterwards against the approved baseline. Full data: `FF-UFR-001_UAT_Feedback_Register.csv`.

## How feedback is classified
| Classification | Test the BA applies | Goes to |
|---|---|---|
| Defect | The system contradicts an approved requirement or rule | UAT defect log (FF-UDL-001) |
| Requirement gap | The requirement is silent or ambiguous, and the real need is clear | Defect log + baseline update |
| Change request | Works as agreed; the user now wants something new | FF-CHG-001 (change control) |
| Planned – R1.1 | Already approved for a later release | Reply to the participant; no new record |
| Out of scope | A "Won't have" in the BRD | Reply with the reason; no new record |
| Decision needed | The expected behaviour has not been decided by the business | Decision log → Sponsor |
| Works as designed | Behaviour is correct; the user expected something else | Explain; consider training or a CR |
| Training | The function works but the user could not find or use it | Training material / Ops guide |
| Positive | Confirms that a requirement meets the need | Evidence for benefits (BO/KPI) |

**Criticality** (for defects, gaps and decisions): *Critical* = blocks sign-off (money, legal, safety, core flow, no workaround) · *Major* = must be fixed or formally accepted before go-live · *Minor* = workaround is easy; hypercare · *Cosmetic* = no effect on the task; backlog.

## Summary (computed)
| Classification | Count |
|---|---|
"""
for k, v in fb_cls.most_common(): s += f"| {k} | {v} |\n"
s += f"| **Total** | **{len(FB)}** |\n\n| Group | Items |\n|---|---|\n"
for k, v in fb_grp.most_common(): s += f"| {k} | {v} |\n"
s += "\n## Register\n| ID | Date | Group | Who | Case | Feedback (as said) | Classification | Criticality | Decision / disposition | Link | Owner | Status |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n"
for f in FB: s += "| " + " | ".join(cell(x) for x in f) + " |\n"
s += f"""
## What the register tells the business
- **{fb_cls['Positive']} positive items** each confirm a discovery finding: price transparency (52 % of surveyed customers named surprise fees), one-tap stock (F-R4), offer information (F-D2), COD and configuration without a release. This is evidence that the requirements were the right ones, not just built correctly.
- **{fb_cls['Planned – R1.1'] + fb_cls['Out of scope']} requests were already decided** (R1.1 or Won't). They were answered with the reason and no new scope was created.
- **{fb_cls['Change request']} change requests**, of which {sum(1 for f in FB if f[6]=='Change request' and f[9] in ('CHG-10','CHG-11','CHG-12'))} are new (CHG-10..12). None enters R1.0 (code freeze; FF-CHG-001 decision rule).
- **{fb_cls['Decision needed']} items need a business decision**, not a fix: D-16, D-14 and OI-02. They are the reason the recommendation is a *conditional* sign-off.
"""
w("FF-UFR-001_UAT_Feedback_Register.md", s)

# --- Defect log
s = header("FF-UDL-001", "UAT Defect Log", "1.0 – Approved at Gate 10", "Rahul Verma, QA Lead with Ayush Dubey, Business Analyst", STATUS)
s += f"""Defects found **by business users** during UAT. They use the same template and priority matrix as system test (FF-DRT-001, FF-DPM-001); the UAT criticality is mapped to severity/priority so that one triage rule applies across both phases. Code freeze since 22-Feb: only fixes for Critical and Major UAT defects were allowed, each approved by the PO and the CTO.

## Summary (computed)
| Criticality | Raised | Fixed and retested | Open (deferred) |
|---|---|---|---|
"""
for c in ["Critical", "Major", "Minor", "Cosmetic"]:
    n = ud_crit[c]; o = sum(1 for u in ud_open if u[5] == c)
    s += f"| {c} | {n} | {n - o} | {o} |\n"
s += f"| **Total** | **{len(UD)}** | **{len(UD) - len(ud_open)}** | **{len(ud_open)}** |\n\n"
s += "## Log\n| ID | Title | Case | Found | By | Criticality | Sev / pri | Class | Requirement | Actual | Business impact | Workaround | Decision | Fix build | Retest | Status |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
for u in UD: s += "| " + " | ".join(cell(x) for x in u) + " |\n"
s += """
## Why system testing missed these
| Defect | Why QA did not see it | Lesson |
|---|---|---|
| UDEF-01 sleeping tablet | QA kept the dashboard in the foreground on a laptop | Test on the user's own device **set up as they use it** |
| UDEF-02 landmark | No acceptance criterion listed which address fields the rider sees, so no test checked it | A "workaround" in a deferral decision (CHG-06) is a requirement too – write it down and test it |
| UDEF-03 text amounts | Tests compared values on screen, not what a spreadsheet does with the file | For exports, the acceptance test is the user's next step (totalling in Excel) |
| UDEF-04 filter reset | Each test set a filter and checked it once, not across refreshes | Observe a real shift, not a single action |
| UDEF-05 UTC date | Test orders were placed in daytime | Include day-boundary times (00:00–05:30 IST) in date-based test data |

All five are of the kind UAT exists to catch: **real devices, real working patterns and the user's next step**.
"""
w("FF-UDL-001_UAT_Defect_Log.md", s)

# --- Completion report
gate9 = [
 ("1", "DQ-20 decided; DEF-012 fixed and retested by 24-Feb", "DQ-20 decided 22-Feb by Finance + tax advisor [SIMULATED]: the restaurant bears the item value **without** GST; FoodFlow reverses the GST. DEF-012 fixed in RC2.2; TC-FIN-001 retest passed 23-Feb; confirmed by UAT-42", "**Met**"),
 ("2", "Approved tax rates (TBD-01) by 24-Feb; TC-FIN-006 re-run", "Finance approved the rate table 23-Feb [SIMULATED] (same values as the illustrative table: 5 % food and packaging, 18 % fees). TC-FIN-006 and TC-CART-004 passed 23-Feb; UAT-45 passed after UDEF-05", "**Met**"),
 ("3", "Sponsor/CTO accept or reject the Home-load variance (DEF-018)", "Not decided. UAT evidence: 1 of 5 customers noticed the first load; none abandoned (UFB-02)", "**Not met** – Sponsor decision at Gate 10"),
 ("4", "Test the 3 Must ACs left without a test (AC-006-03, AC-009-02, AC-022-04)", "TC-DISC-005, TC-CART-003 (test clock, DQ-22) and TC-RAT-005 run by QA 22-Feb on RC2.1 – all passed [SIMULATED]", "**Met**"),
]
exitc = [
 ("UX1", "All Critical UAT cases executed", f"{by_pri_n['Critical'] - by_pri['Critical'][B]} of {by_pri_n['Critical']}; UAT-36 and UAT-43 blocked by open decisions D-14 and D-16", "**Not met**"),
 ("UX2", "All executed Critical cases passed", f"{by_pri['Critical'][P] + by_pri['Critical'][PC]} of {by_pri_n['Critical'] - by_pri['Critical'][B]} (after fixes)", "Met"),
 ("UX3", "No open Critical or Major UAT defect", f"0 open; {len(ud_open)} Minor/Cosmetic deferred to hypercare with the business owners' agreement", "Met"),
 ("UX4", "Gate 9 conditions closed", "3 of 4; OI-02 (Home load) awaits the Sponsor", "**Not met**"),
 ("UX5", "Business owners and panel representatives accept", "Ops, Finance and Support leads and the three panels accept **with conditions** [SIMULATED statements, FF-USO-001 §3]", "Met with conditions"),
 ("UX6", "Every expected result is defined by an approved rule", "D-14 (COD variance and payout) and D-16 (food cost on grace cancellations) undecided", "**Not met**"),
]
must_ac_ok = 114 + 3 + 2
s = header("FF-UCR-001", "UAT Completion Report", "1.0 – Approved at Gate 10", "Ayush Dubey, Business Analyst", STATUS)
s += f"""## 1. Executive Summary [SIMULATED]
UAT ran **22–24 Feb 2027** with **{sum(1 for p in PEOPLE.values() if p[0]=='Customer')} customers, {sum(1 for p in PEOPLE.values() if p[0]=='Restaurant')} restaurants, {sum(1 for p in PEOPLE.values() if p[0]=='Rider')} riders** and the Ops, Support and Finance leads, over three builds (RC2.1 → RC2.3). Session record: FF-USR-001.

- **Execution:** {executed_final} of {len(TC)} UAT cases executed and passed ({pct(passed_final, len(TC))}); **{final[B]} blocked** because the business has not decided the expected result (D-14, D-16).
- **First run:** {passed_first} of {executed_first} executed cases passed ({pct(passed_first, executed_first)}); {first[F]} failed, all fixed and retested within the UAT window.
- **Feedback:** {len(FB)} items. {fb_cls['Positive']} positive, {fb_cls['Defect'] + fb_cls['Requirement gap']} defects or gaps, {fb_cls['Change request']} change requests, {fb_cls['Planned – R1.1'] + fb_cls['Out of scope']} already-decided scope, {fb_cls['Decision needed']} decisions needed.
- **Defects:** {len(UD)} ({ud_crit['Critical']} Critical, {ud_crit['Major']} Major, {ud_crit['Minor']} Minor, {ud_crit['Cosmetic']} Cosmetic). **All Critical and Major fixed and retested.** {len(ud_open)} Minor/Cosmetic deferred to hypercare.
- **End-to-end:** prepaid and COD orders completed by the business panel (**PSC-05 met**); all 12 KPIs calculable from UAT data (**PSC-09 met**, via exports).

**Recommendation [RECOMMENDATION]: Conditional UAT sign-off.** The product is accepted for go-live **if**, before deployment on 25-Feb, the Sponsor decides **D-14**, **D-16** and **OI-02**, and UAT-36 and UAT-43 are re-run against those decisions (≈ 1 h with Finance on 25-Feb morning). UX1, UX4 and UX6 are not met, and the report says so.

## 2. Results by Priority
| Priority | Cases | Passed | Passed with comments | Blocked | First-run failures |
|---|---|---|---|---|---|
"""
for p in pri_order:
    c = by_pri[p]; ff = sum(1 for t in TC if t[8] == p and t[11] == F)
    s += f"| {p} | {by_pri_n[p]} | {c[P]} | {c[PC]} | {c[B]} | {ff} |\n"
s += f"| **Total** | **{len(TC)}** | **{final[P]}** | **{final[PC]}** | **{final[B]}** | **{first[F]}** |\n\n"
s += "## 3. Results by Scenario\n| Scenario | Cases | Final | Issues raised |\n|---|---|---|---|\n"
for sid, (name, *_r) in SC.items():
    cs = [t for t in TC if t[1] == sid]; fin = Counter(t[12] for t in cs)
    issues = ", ".join(sorted({x.strip() for t in cs for x in t[15].split(",") if x.strip() != "–"})) or "–"
    s += f"| {sid} {name} | {len(cs)} | " + ", ".join(f"{v} {k.lower()}" for k, v in fin.items()) + f" | {issues} |\n"
s += "\n## 4. Builds\n| Build | Deployed | Content |\n|---|---|---|\n"
for b, (d, c) in BUILDS.items(): s += f"| {b} | {d} | {c} |\n"
s += "\nAfter RC2.2 and RC2.3, QA ran the smoke checklist RG-01..10 (FF-RGC-001) before users continued: passed both times [SIMULATED].\n"
s += "\n## 5. Gate 9 Conditions\n| # | Condition | What happened | Status |\n|---|---|---|---|\n"
for g in gate9: s += "| " + " | ".join(g) + " |\n"
s += f"""
**Must acceptance criteria after UAT week:** {must_ac_ok} of 123 verified (Phase 9: 114; + 3 from condition 4; + AC-057-01 and AC-058-01 now passing). The other 4 (AC-005-03, AC-016-03, AC-017-01, AC-055-04) each have an **open, deferred** system-test defect (DEF-018, DEF-024, DEF-009, DEF-020). The new AC-039-05 (v1.5 draft, from UDEF-02) is verified by UAT-12 only; a system test case must be added to the regression suite in Phase 11.

*FF-DR-001 (Phase 9) is kept as the approved Gate 9 snapshot. DEF-012's closure is recorded here and in the tracker, not by rewriting the approved register.*

## 6. Exit Criteria
| ID | Criterion | Result | Status |
|---|---|---|---|
"""
for e in exitc: s += "| " + " | ".join(e) + " |\n"
s += f"""
## 7. Stakeholder Disagreements
| ID | Topic | Positions | BA handling | Owner of the decision |
|---|---|---|---|---|
| DIS-01 | Food cost when a customer cancels within the 60 s grace period after the restaurant accepted (D-16, UFB-10) | Restaurants: "We started cooking; pay us." Customer panel and Support: "60 s free cancellation is the promise that makes us trust the app." Finance: cost must have one owner | Logged both positions in their own words; separated *interest* (restaurants: not losing food money; customers: a safe undo) from *position*; brought data (9 of 48 UAT orders were cancelled: 3 within grace, 2 of them after acceptance); prepared options with impact (§8) | Sponsor (D-16) |
| DIS-02 | Does a COD cash shortfall block the rider's payout? (D-14, UFB-21) | Riders: "Don't stop all my pay for ₹50." Finance: "Unexplained cash must be settled before we pay." | Same method. Showed that AC-057-02 already flags the variance per rider, so the question is only what happens to the payout. Options in §8 | Sponsor + Legal (D-14) |
| DIS-03 | Hindi in the rider app now, not R1.1 (UFB-20) | Riders D4, D5: Hindi is easier. Sponsor deferred BR-21 to R1.1 at Gate 4 (D-13) | **Resolved with evidence, not escalated:** all 5 riders completed every rider task without help after orientation. Kept in R1.1; added a Hindi quick-reference card to orientation | Ops (training action) |

## 8. Decisions Needed Before Go-Live
| Decision | Options | BA recommendation |
|---|---|---|
| **D-16** Food cost for grace-period cancellations after acceptance | **A** FoodFlow pays the restaurant for food started after acceptance, during the pilot; track the cost weekly (UAT: 2 of 48 orders). **B** Restaurant bears it (no change to customers; restaurant goodwill risk – RA said he would "think twice" about accepting fast). **C** Grace period ends at acceptance (change to BRU-22 → change request; weakens the customer promise; needs re-test) | **A** – the grace period is FoodFlow's customer promise, so FoodFlow should fund it; review after 4 pilot weeks with real data |
| **D-14** COD variance and rider payout | **A** Flag the variance; deduct only the variance after the rider acknowledges it; never block the whole payout (original recommendation). **B** Block the payout until settled. **C** Ignore variances under ₹20 | **A** – it protects riders' daily cash flow (F-D4) and still recovers the money |
| **OI-02** Home screen p90 2.2 s vs 2.0 s target | **A** Accept for the pilot; monitor real-user p90; fix in hypercare. **B** Delay go-live for the API change | **A** – 1 of 5 customers noticed, none abandoned; fix planned |
| Residual risk | Accept: 4 dropped P3 system cases (TC-AUTH-008, ORD-021, CAN-014, TRK-010); 4 deferred system defects (DEF-009, 018, 020, 024); {len(ud_open)} deferred UAT defects ({', '.join(u[0] for u in ud_open)}) | Accept – none affects money, legal output, safety or the core flow |

## 9. Changes to Baselines and Logs from UAT
- **FF-AC-001 v1.5 (draft):** new AC-039-05 – the rider's drop card shows the full address including landmark (UDEF-02).
- **FF-AC-001 v1.4 and FF-BRC-001 v1.4:** approved at Gate 9.
- **FF-DCL-001:** DQ-20 answered (22-Feb) [SIMULATED].
- **FF-CHG-001:** CHG-10 (cancellation countdown), CHG-11 (stock quantity), CHG-12 (Support refund reason list) – logged for R1.1 assessment. No change entered R1.0.
- **Ops guide / training (Phase 11):** OTP override location (UFB-30), Hindi quick-reference card (DIS-03), "tablet must stay on the dashboard" note (UDEF-01 fallback).

## 10. Residual Risks Carried to Go-Live
| Risk | Mitigation |
|---|---|
| Only 3 restaurants and 5 riders in UAT; real peak load not seen by users | System-test performance runs (FF-TER-001); hypercare watch on alerts and offers in week 1 |
| UDEF-01 fix depends on the tablet's browser supporting screen wake | Dashboard shows a warning if it cannot keep the screen awake; Ops checks every restaurant's tablet at onboarding |
| Decisions D-14 / D-16 made at go-live time leave 1 day for configuration and re-run | Both are configuration or Finance process only (no code) [ASSUMPTION – confirmed by CTO in the 24-Feb meeting, simulated] |
"""
w("FF-UCR-001_UAT_Completion_Report.md", s)

# --- Sign-off document
s = header("FF-USO-001", "UAT Sign-Off Document", "1.0 – Approved at Gate 10", "Ayush Dubey, Business Analyst", STATUS)
s += f"""> **No signatures are reproduced or invented here.** The acceptance statements in §3 are **simulated** statements by fictional people. The only approval that counts in this case study is the Gate 10 decision recorded by the learner on the Sponsor's behalf.

## 1. What Is Being Accepted
| Item | Value |
|---|---|
| Release | FoodFlow R1.0 (pilot, Indore zone) – build **RC2.3** |
| Scope | Must stories in R1.0 (FF-PB-001), as tested in UAT cases UAT-01..{len(TC):02d} |
| Evidence | FF-UATC-001 (cases), FF-UFR-001 (feedback), FF-UDL-001 (defects), FF-UCR-001 (completion report), FF-USR-001 (session record) – all [SIMULATED] |
| Result | {passed_final} of {len(TC)} cases passed; {final[B]} blocked by open decisions; 0 open Critical/Major defects; {len(ud_open)} Minor/Cosmetic deferred |

## 2. Type of Sign-Off Recommended: **Conditional**
The business accepts R1.0 for go-live **subject to** the conditions below. If any condition is not met by the due time, the sign-off lapses and go-live (Gate 11) does not proceed.

| # | Condition | Owner | Due |
|---|---|---|---|
| C1 | Decide **D-16** (food cost on grace-period cancellations); configure; re-run UAT-43 with Finance | Sponsor → Finance, QA | 25-Feb 10:00 |
| C2 | Decide **D-14** (COD variance and rider payout); update the Finance payout procedure; re-run UAT-36 | Sponsor + Legal → Finance, QA | 25-Feb 10:00 |
| C3 | Decide **OI-02** (accept the Home-load variance for the pilot, or delay) | Sponsor + CTO | 25-Feb 10:00 |
| C4 | Accept the residual risks listed in FF-UCR-001 §8 | Sponsor | Gate 10 |
| C5 | Deferred UAT defects ({', '.join(u[0] for u in ud_open)}) scheduled in the hypercare plan | PO | Phase 11 |

## 3. Acceptance Statements by Business Owners and Panels [SIMULATED]
| Role | Person (fictional) | Statement recorded in the 24-Feb sign-off meeting | Conditions |
|---|---|---|---|
| UAT business owner – Ops | Vikram Singh | Accepts: "Ops can run the pilot on this." | C1, C2; Ops guide updated |
| Finance & Compliance | Priya Nair | Accepts **with conditions**: "Statements, invoices and COD reconciliation are now right. I can't pay riders or restaurants until D-14 and D-16 are decided." | C1, C2 |
| Customer Support | Meera Joshi | Accepts: "Refund limits and status work. CHG-12 would help but is not needed for the pilot." | – |
| Restaurant panel | RA, RB, RC | Accept; RA's acceptance depends on the D-16 outcome | C1 |
| Rider panel | D1–D5 | Accept; ask for D-14 option A | C2 |
| Customer panel | C1–C5 | Accept | – |
| QA Lead | Rahul Verma | Confirms the results recorded are complete and every fix was retested | – |
| Business Analyst | Ayush Dubey | Confirms traceability from BR to UAT case and that every feedback item has a disposition | – |

## 4. Formal Sign-Off (Gate 10)
| Field | Value |
|---|---|
| Decision | **Approved – conditional** (conditions C1–C5). C1–C3 closed 25-Feb, C4 accepted with this approval, C5 in the hypercare plan – see FF-GLA-001 §2 |
| Decided by | Arjun Rao, Sponsor (fictional) – decision taken by the learner on the Sponsor's behalf |
| Date | 15-Dec-2026 (project calendar: 24-Feb-2027) |
| Signature | Not applicable – simulated case study; no signature is collected or reproduced |
"""
w("FF-USO-001_UAT_Sign_Off_Document.md", s)

print(f"Cases {len(TC)} | first: {dict(first)} | final: {dict(final)} | by priority: {dict(by_pri_n)}")
print(f"Feedback {len(FB)}: {dict(fb_cls)}")
print(f"Defects {len(UD)}: {dict(ud_crit)} | open {len(ud_open)}")
print(f"Must BRs {len(must_r10)} covered {sum(1 for b in must_r10 if b in covered)}")
print("Problems:", problems or "none")
