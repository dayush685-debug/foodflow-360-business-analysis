"""Generate Phase 8 test artefacts from the test-case data below.

Reads : 04_SRS/FF-AC-001 (criteria), FF-US-001 (priority), FF-BRC-001 (rules)
Writes: 08_QA_Strategy/FF-TC-001 (.md/.csv), FF-TC-002/003/004 (positive/negative/boundary),
        FF-TSC-001 (scenarios), FF-RTT-001 (.md/.csv)
Usage : python -I generate_phase8_artifacts.py "<project root>"

No test has been executed: Actual Result is blank and Status is "Not Run" for every case.
"""
import csv, re, sys, pathlib
from collections import defaultdict, OrderedDict, Counter

ROOT = pathlib.Path(sys.argv[1]); SRS = ROOT / "04_SRS"; OUT = ROOT / "08_QA_Strategy"; OUT.mkdir(exist_ok=True)
rd = lambda pat: next(SRS.glob(pat)).read_text(encoding="utf-8")

TS = OrderedDict([
 ("TS-01", ("Customer OTP login and sessions", "Access")), ("TS-02", ("Consent, policies and account deletion", "Access")),
 ("TS-03", ("Delivery address and zone check", "Access")), ("TS-04", ("Restaurant discovery list", "Order placement")),
 ("TS-05", ("Search and filters", "Order placement")), ("TS-06", ("Menu browsing and item selection", "Order placement")),
 ("TS-07", ("Cart rules", "Order placement")), ("TS-08", ("Bill calculation", "Order placement")),
 ("TS-09", ("Online payment – success paths", "Payments")), ("TS-10", ("Online payment – failures, webhooks, reversal", "Payments")),
 ("TS-11", ("Cash on delivery eligibility", "Payments")), ("TS-12", ("Restaurant new-order alert and queues", "Order placement")),
 ("TS-13", ("Restaurant accept / reject / timeout", "Order placement")), ("TS-14", ("Prep time, food ready and extension", "Order placement")),
 ("TS-15", ("Store status and menu management", "Restaurant")), ("TS-16", ("Restaurant roles and customer privacy", "Restaurant")),
 ("TS-17", ("Dispatch timing", "Delivery assignment")), ("TS-18", ("Rider selection and offers", "Delivery assignment")),
 ("TS-19", ("Dispatch escalation and recovery", "Delivery assignment")), ("TS-20", ("Rider onboarding gate and availability", "Delivery")),
 ("TS-21", ("Trip progression and pickup geofence", "Delivery")), ("TS-22", ("Delivery completion with OTP and COD", "Delivery")),
 ("TS-23", ("Customer unreachable and COD refusal", "Delivery")), ("TS-24", ("Tracking, notifications and ETA alerts", "Tracking")),
 ("TS-25", ("Customer cancellation and refund quote", "Cancellations")), ("TS-26", ("Ops / restaurant cancellations by cause", "Cancellations")),
 ("TS-27", ("Issue reporting", "Refunds")), ("TS-28", ("Refund approval, execution and failure handling", "Refunds")),
 ("TS-29", ("Ratings", "Customer")), ("TS-30", ("Ops live board and manual assignment", "Admin")),
 ("TS-31", ("Configuration and zones", "Admin")), ("TS-32", ("Admin roles, onboarding and audit", "Admin")),
 ("TS-33", ("Payouts, COD reconciliation, maker-checker", "Finance")), ("TS-34", ("GST invoices", "Finance")),
 ("TS-35", ("Event logging and KPIs", "Admin")), ("TS-36", ("Integrations: SMS, push, maps", "Platform")),
 ("TS-37", ("Security and data protection", "Platform")), ("TS-38", ("Performance", "Platform")),
 ("TS-39", ("Concurrent actions (race conditions)", "Platform")),
])

# (id, scenario, type P/N/B, requirement refs, title, preconditions, steps (; separated), expected, priority)
TC = [
# ---------------- ACCESS
("TC-AUTH-001","TS-01","P","US-001, AC-001-01, US-061","Request OTP for a valid new number","New number 98000 00001 not registered; SMS sink connected","Open app; enter 98000 00001; tap Get OTP","6-digit OTP received via approved DLT template; entry screen shows 30 s resend countdown","P1"),
("TC-AUTH-002","TS-01","P","US-001, AC-001-02, AC-004-01","First login with correct OTP","TC-AUTH-001 done; OTP < 5 min old","Enter correct OTP; submit","Logged in; consent screen shown; ordering blocked until Accept is tapped","P1"),
("TC-AUTH-003","TS-01","B","US-001, AC-001-04, BRU-42","OTP validity boundary 5 min","OTP requested at T0 (test clock)","Submit correct OTP at T0+4:59; repeat flow and submit at T0+5:01","4:59 → accepted; 5:01 → rejected as expired with resend option","P2"),
("TC-AUTH-004","TS-01","B","US-001, AC-001-03, BRU-42","Wrong-OTP lockout after 5 attempts","OTP requested","Enter wrong OTP 5 times; attempt a 6th; wait until lock time + 1 s; retry","Attempts 1–5 show 'OTP doesn't match'; 6th → locked 15 min with retry time; after 15 min entry allowed","P2"),
("TC-AUTH-005","TS-01","N","US-001, AC-001-05, NFR-SEC-06","OTP request rate limit","Number has requested 5 OTPs in the last 60 min","Request a 6th OTP","Request refused with retry time; no SMS sent","P2"),
("TC-AUTH-006","TS-01","B","US-001, AC-001-01","Resend OTP timer","OTP just requested","Tap Resend at 29 s; tap again at 30 s","29 s → disabled; 30 s → new OTP sent, old OTP invalid","P3"),
("TC-AUTH-007","TS-01","N","US-001, AC-001-01","Invalid mobile number formats","App on login screen","Enter 9 digits; 11 digits; number starting with 5; letters","Each rejected inline with format message; Get OTP disabled","P3"),
("TC-AUTH-008","TS-01","B","BRU-43, US-001","Customer session lifetime 90 days idle","Logged-in customer; test clock","Advance idle time to 89 days 23 h, open app; advance to 90 days 1 h, open app","First → still logged in; second → login screen","P3"),
("TC-AUTH-009","TS-02","P","US-004, AC-004-04","Consent record stored","New customer accepts consent","Query consent record","Timestamp and policy version stored against the customer","P2"),
("TC-AUTH-010","TS-02","P","US-004, AC-004-02","Grievance officer details on Help","Logged-in customer","Open Help","Grievance officer name, email and phone visible","P2"),
("TC-AUTH-011","TS-02","P","US-004, AC-004-03","Account deletion request","Logged-in customer","Help → Delete account → submit","Acknowledgement with reference number; admin queue shows request 'Open'","P2"),
("TC-AUTH-012","TS-03","P","US-002, AC-002-01","Address with location permission","Permission granted; device in zone","Open address setup","Map centred on current location with movable pin","P2"),
("TC-AUTH-013","TS-03","P","US-002, AC-002-02, BRU-03","Save in-zone address","Pin inside zone","Move pin; add flat details; save","Address saved; restaurants for that address listed","P1"),
("TC-AUTH-014","TS-03","N","US-002, AC-002-03, BRU-03","Save out-of-zone address","Pin outside zone","Save address","'We don't deliver here yet'; no restaurants listed","P1"),
("TC-AUTH-015","TS-03","P","US-002, AC-002-04","Typed address when permission denied","Location permission denied","Type an in-zone address; confirm pin","Address geocoded; pin placed for confirmation","P2"),
("TC-AUTH-016","TS-03","B","BRU-03, US-002","Zone polygon edge","Two test points 10 m inside and 10 m outside the polygon edge","Save each address","Inside → serviceable; outside → not serviceable","P2"),
# ---------------- DISCOVERY / MENU / CART / BILL
("TC-DISC-001","TS-04","P","US-005, AC-005-01, BRU-36","Home lists only eligible restaurants","Seed: R1 open verified in radius; R2 closed; R3 unverified; R4 outside radius","Open Home for in-zone address","Only R1 listed with ETA, rating or 'New', cuisine, veg flag","P1"),
("TC-DISC-002","TS-04","P","US-005, AC-005-02","Paused restaurant leaves the list","R1 listed on Home","Pause R1 on dashboard; watch Home","R1 shown closed or hidden within 10 s","P2"),
("TC-DISC-003","TS-04","B","US-005, AC-005-04, BRU-48","Last-order buffer 20 min","R1 closes at 23:00; test clock","Open R1 and checkout at 22:39; repeat at 22:40","22:39 → checkout allowed; 22:40 → 'Closes soon' and checkout blocked with message","P2"),
("TC-DISC-004","TS-05","P","US-006, AC-006-01","Search dish by name","Seed dish 'Paneer Tikka' at R1","Search 'paneer tikka'","Matching dishes and restaurants shown","P2"),
("TC-DISC-005","TS-05","N","US-006, AC-006-03","Search with no matches","–","Search 'xyzqq'","'No matches' with clear-filters suggestion","P3"),
("TC-DISC-006","TS-05","N","US-006, AC-006-04, BRU-03","Search never returns undeliverable restaurants","R4 (outside radius) has 'Paneer Tikka'","Search 'paneer tikka'","R4 not in results","P1"),
("TC-DISC-007","TS-05","P","US-007","Veg-only and combined filters","Seed mix of veg and non-veg","Apply veg-only; add cuisine and rating ≥ 4.0; remove one chip; navigate back and forth","Only matching results; chips visible and removable; filters persist in session","P2"),
("TC-DISC-008","TS-05","B","US-007","Rating filter boundary","Restaurants rated 3.9 and 4.0","Apply rating ≥ 4.0","4.0 included; 3.9 excluded","P3"),
("TC-DISC-009","TS-06","P","US-008, AC-008-01","Menu content","R1 with FSSAI number on record","Open R1","Categories, prices, veg/non-veg symbols with text labels, descriptions, FSSAI number shown","P1"),
("TC-DISC-010","TS-06","N","US-008, AC-008-02, US-026","Out-of-stock item cannot be added","Item marked out of stock","Try to add it","Greyed 'Unavailable'; cannot be added","P2"),
("TC-DISC-011","TS-06","N","US-008, AC-008-03","Required customisation","Item with mandatory size","Tap Add without choosing size; then choose size and add-on","Blocked until size chosen; add-on price shown and added","P2"),
("TC-CART-001","TS-07","P","US-009, AC-009-01, BRU-01","Replace cart – Yes","Cart has items from R1","Add item from R2; choose Replace","Cart cleared and R2 item added","P2"),
("TC-CART-002","TS-07","N","US-009, AC-009-01, BRU-01","Replace cart – No","Cart has items from R1","Add item from R2; choose Keep current","R1 cart unchanged; R2 item not added","P2"),
("TC-CART-003","TS-07","B","US-009, AC-009-02","Cart persistence 24 h","Cart created at T0","Reopen app at T0+23:59; again at T0+24:01","23:59 → cart present, prices revalidated; 24:01 → cart empty","P3"),
("TC-CART-004","TS-08","P","US-010, AC-010-01, BRU-04, BRU-05, BRU-45","Bill example A rounds up (RCD-02)","Cart: Paneer Butter Masala ₹250 + 2 × Butter Naan ₹45; 1.8 km; illustrative tax table","Open checkout","Lines: item 340.00, delivery 20.00, platform 5.00, GST 17.00, GST 4.50, rounding +0.50; payable ₹387","P1"),
("TC-CART-005","TS-08","P","US-010, AC-010-01, BRU-45","Bill example B rounds down (RCD-02)","Item total ₹199; 3.2 km","Open checkout","GST 9.95 and 6.30; rounding −0.25; payable ₹250","P1"),
("TC-CART-006","TS-08","B","US-010, AC-010-02, BRU-04","Delivery fee slab boundary","Addresses at 2.8 km, 3.0 km and 3.2 km road distance","Open checkout for each","2.8 → ₹20; 3.0 → ₹20; 3.2 → ₹30","P1"),
("TC-CART-007","TS-08","B","US-010, AC-010-03, BRU-02","Minimum order value","Item totals ₹98 and ₹99","Open checkout for each","₹98 → Pay disabled, 'Add ₹1 more'; ₹99 → Pay enabled","P1"),
("TC-CART-008","TS-08","N","US-010, AC-010-04, BRU-45","Price change before Pay","Customer on checkout showing ₹387","Restaurant raises naan price to ₹50; customer taps Pay","Updated bill shown and must be confirmed; amount charged = amount last shown","P1"),
# ---------------- PAYMENTS
("TC-PAY-001","TS-09","P","US-012, AC-012-01","UPI payment success","Gateway sandbox; bill ₹387","Pay by UPI (sandbox success VPA)","Verified success webhook → order PLACED; confirmation with order ID within 5 s of webhook","P1"),
("TC-PAY-002","TS-09","P","US-012, AC-012-01","Card payment success","Sandbox test card","Pay by card","Order PLACED; confirmation shown","P1"),
("TC-PAY-003","TS-09","P","US-012, AC-012-01","Net banking success","Sandbox bank","Pay by net banking","Order PLACED; confirmation shown","P2"),
("TC-PAY-004","TS-10","N","US-012, AC-012-02","Payment failure","Sandbox failure VPA","Pay; observe; retry with success VPA","First → PAYMENT_FAILED, cart kept, plain-language message; retry → PLACED","P1"),
("TC-PAY-005","TS-10","N","US-012, AC-012-02","Customer abandons gateway sheet","–","Open gateway sheet; press back; confirm cancel","PAYMENT_FAILED/abandoned; back on checkout with cart intact","P2"),
("TC-PAY-006","TS-10","N","US-012, AC-012-03, NFR-REL-01","Duplicate success webhook","Order paid","Replay the same success webhook","One order and one charge recorded; duplicate ignored (idempotency)","P1"),
("TC-PAY-007","TS-10","N","US-012, AC-012-04","Webhook with invalid signature","–","Send forged success webhook with wrong signature","Rejected; order not placed; alert raised","P1"),
("TC-PAY-008","TS-10","N","US-012, AC-012-04","Webhook amount mismatch","Bill ₹387","Send signed webhook for ₹1","Rejected; alert raised; order not placed","P1"),
("TC-PAY-009","TS-10","N","US-012, AC-012-05, NFR-SEC-03","No card data stored or logged","Card payments done in TC-PAY-002","Scan database and logs for card-number patterns, CVV, expiry","No card data found","P1"),
("TC-PAY-010","TS-10","P","US-014, AC-014-01","Missing webhook resolved by status poll","Sandbox: success without webhook","Pay; wait 2 min","At 2 min system queries gateway; order moves to PLACED","P1"),
("TC-PAY-011","TS-10","B","US-014, AC-014-02, BRU-27, NFR-REL-04","15-min unresolved payment","Sandbox: pending status","Observe at 14:59 and at 15:00","14:59 → still pending; 15:00 → PAYMENT_FAILED, captured amount auto-refunded, customer notified","P1"),
("TC-PAY-012","TS-39","N","US-014, BRU-27, RCD-03","Late success webhook after auto-fail","Order auto-failed at 15 min","Send success webhook at 16 min","Order stays PAYMENT_FAILED; amount refunded; order not revived; customer notified","P1"),
("TC-PAY-013","TS-10","N","US-012, FF-UX-005 IX-02","Double tap on Pay","Checkout ready","Tap Pay twice quickly","One gateway order created; button disabled after first tap","P2"),
("TC-PAY-014","TS-11","B","US-013, AC-013-01, AC-013-02, BRU-30","COD cap ₹800 / ₹801","Bills with payable ₹800 and ₹801","Open payment methods for each","₹800 → COD offered; ₹801 → hidden with 'COD available up to ₹800'","P1"),
("TC-PAY-015","TS-11","B","US-013, BRU-30","COD cap uses rounded payable","Subtotals ₹800.40 and ₹800.50","Open payment methods","₹800.40 → payable ₹800, COD offered; ₹800.50 → payable ₹801, COD hidden","P2"),
("TC-PAY-016","TS-11","N","US-013, AC-013-03, BRU-31","COD disabled after refusal","Customer's COD disabled","Open payment methods","COD hidden with 'Pay online for this order'","P2"),
("TC-PAY-017","TS-11","P","US-013","Place COD order","Eligible bill ₹486","Choose COD; place order","Order PLACED directly; restaurant alerted; amount to collect recorded","P1"),
# ---------------- RESTAURANT ORDER HANDLING
("TC-ORD-001","TS-12","P","US-029, AC-029-01, NFR-PERF-03","New-order alert","Dashboard open; order placed","Observe dashboard; acknowledge","Order appears ≤ 5 s; sound every 10 s and full-width banner until acknowledged","P1"),
("TC-ORD-002","TS-12","P","US-029, AC-029-02","Two new orders","Two orders placed within 10 s","Acknowledge one; then the other","Both in New; alert continues until both acknowledged","P2"),
("TC-ORD-003","TS-12","P","US-029, DQ-04","Acknowledge on one of two devices","Two tablets logged in","Acknowledge on tablet 1","Sound stops on both; both show who acknowledged","P3"),
("TC-ORD-004","TS-12","P","US-029, AC-029-03","Queues follow order state","One order through its lifecycle","Accept; mark ready; rider picks up","Card moves New → Preparing → Ready → Picked up automatically","P2"),
("TC-ORD-005","TS-13","P","US-030, AC-030-01","Accept with prep time","New order at 19:00","Accept with 20 min","ACCEPTED; FRT 19:20; customer ETA updated","P1"),
("TC-ORD-006","TS-13","N","US-030, AC-030-02, BRU-10, BRU-24","Reject with reason","New order","Reject with 'Item unavailable'","CANCELLED; 100 % refund; cause restaurant; counts toward weekly limit; restaurant bears cost","P1"),
("TC-ORD-007","TS-13","B","US-030, AC-030-03, BRU-08, BRU-21","Acceptance timeout 180 s","Two new orders (real timer profile)","Accept order 1 at 179 s; leave order 2","Order 1 ACCEPTED; order 2 auto-cancelled at 180 s, 100 % refund, restaurant notified, cause 'restaurant timeout'","P1"),
("TC-ORD-008","TS-13","B","BRU-08, AC-051-01","Ops alert at 120 s without acknowledgement","New order not acknowledged","Observe Ops board at 119 s and 120 s","119 s → no flag; 120 s → 'Not accepted' alert","P2"),
("TC-ORD-009","TS-13","B","BRU-10","Restaurant cancellation limit per week","R1 has 3 restaurant-caused cancellations this week","Cause a 4th","After 3 → no flag; 4th → penalty flag and Ops review task (amount per TBD-02)","P2"),
("TC-ORD-010","TS-14","P","US-031, AC-031-01, BRU-15","Food ready before dispatch","ACCEPTED order, search not started","Tap Food ready","READY; dispatch search starts immediately","P1"),
("TC-ORD-011","TS-14","P","US-031, AC-031-02, BRU-44","Extend prep by 10 min","ACCEPTED order","Extend +10","FRT, ETA and dispatch time recalculated; customer not notified (slip not > 10)","P2"),
("TC-ORD-012","TS-14","N","US-031, AC-031-03, BRU-07","Second extension","Order already extended once","Try to extend again (UI and API)","Option not shown; API refuses","P2"),
("TC-ORD-013","TS-14","B","BRU-07","Extension size limit","ACCEPTED order","Send extension of 10 min; on a second order send 11 min via API","10 → accepted; 11 → rejected","P3"),
("TC-ORD-014","TS-15","P","US-028, AC-028-01, BRU-09","Pause with auto-resume","Store open","Pause 30 min","No new orders during pause; store reopens automatically at 30 min","P2"),
("TC-ORD-015","TS-15","B","US-028, AC-028-02, BRU-09","Maximum pause 120 min","Store open","Pause 120 min; then try 121 min","120 accepted; 121 rejected – staff told to close instead","P2"),
("TC-ORD-016","TS-15","N","US-028, AC-028-03","Close store with orders in preparation","2 ACCEPTED orders","Close store; customer tries to order","Both accepted orders stay active; new orders blocked","P1"),
("TC-ORD-017","TS-15","P","US-026, AC-026-01","Stock toggle","Item in stock","Toggle once","Customers see 'Unavailable' within 10 s","P2"),
("TC-ORD-018","TS-15","P","US-025","Ops bulk menu import and owner edit","Valid CSV with categories, items, add-on groups","Import CSV; owner edits a price","Menu created; price change visible to customers within 10 s","P2"),
("TC-ORD-019","TS-15","N","US-025","Bulk import with invalid rows","CSV with price 0 and missing veg flag rows","Import","Invalid rows rejected with row-level errors; valid rows imported","P2"),
("TC-ORD-020","TS-15","N","US-025","Delete item in an active order","Item in an ACCEPTED order","Owner deletes item","Active order unchanged","P2"),
("TC-ORD-021","TS-15","B","US-025","Photo size limit","Images 2.0 MB and 2.1 MB","Upload each","2.0 MB accepted; 2.1 MB rejected with message","P3"),
("TC-ORD-022","TS-16","N","US-024, AC-024-01","Staff cannot access owner functions","Staff user logged in","Open menu prices, payouts, settings; call the APIs directly","Not visible in UI; APIs return 403","P1"),
("TC-ORD-023","TS-16","P","US-024, AC-024-02","Owner adds staff","Owner logged in","Add staff by mobile; staff logs in with OTP","Staff access granted with staff role","P2"),
("TC-ORD-024","TS-16","B","US-024, AC-024-03, BRU-43","Staff session 12 h","Staff logged in; test clock","Act at 11 h 59 min; again at 12 h 01 min","First allowed; second requires login","P2"),
("TC-ORD-025","TS-16","N","BRU-40, US-024","Customer privacy on dashboard","Active order","Inspect order view and API response","First name only; no phone or address","P1"),
# ---------------- DISPATCH
("TC-DSP-001","TS-17","P","US-045, AC-045-01, BRU-15","Prep-time-aware dispatch start","Accept at 19:00, prep 20; nearest rider travel 6 min","Observe dispatch log","Search starts 19:12 ± 1 min","P1"),
("TC-DSP-002","TS-17","B","US-045, AC-045-02, BRU-15","dispatch_at already passed","Prep 5; nearest rider travel 9","Accept order","Search starts immediately","P1"),
("TC-DSP-003","TS-17","P","US-045, AC-045-03","Food ready before dispatch_at","dispatch_at 19:12","Mark ready at 19:08","Search starts at 19:08","P1"),
("TC-DSP-004","TS-17","P","US-045, RCD-01","Extension before search moves dispatch_at","RCD-01 case 3","Extend +5 at 20:03","dispatch_at moves 20:06 → 20:11","P2"),
("TC-DSP-005","TS-17","P","US-045, RCD-01","Extension after rider assigned","RCD-01 case 4","Extend +5 after rider accepted","Same rider; rider app shows new ready time; no reassignment","P2"),
("TC-DSP-006","TS-18","P","US-046, AC-046-01, BRU-12, BRU-16, BRU-18","Nearest eligible rider","A 4 min online, B 2 min on trip, C 3 min online","Trigger search","First offer to C","P1"),
("TC-DSP-007","TS-18","B","US-046, AC-046-02, AC-041-02, BRU-32","Rider cash limit for COD offers","COD order; rider C cash-in-hand ₹1,999 then ₹2,000","Trigger search for each case","₹1,999 → C offered; ₹2,000 → C skipped","P1"),
("TC-DSP-008","TS-18","P","US-046, AC-046-03","Decline moves to next; no re-offer for 10 min","C declines","Observe offers; force a new search at 9 min and 11 min","Offer goes to A; C excluded at 9 min, eligible again after 10 min","P2"),
("TC-DSP-009","TS-18","B","US-038, AC-038-01, BRU-13","Offer timeout 30 s","Offer shown with countdown","Accept at 29 s; on another order wait to 30 s","29 s → assigned; 30 s → expired, next rider offered","P1"),
("TC-DSP-010","TS-18","N","US-038, AC-038-02, BRU-14","No penalty on decline or timeout","Rider declines one and times out one","Check rider record","No penalty recorded","P2"),
("TC-DSP-011","TS-18","P","US-046, AC-046-04, BRU-16","Maps failure fallback","Maps travel-time stubbed to fail","Trigger search","Ranking by straight-line × 1.4; warning logged","P2"),
("TC-DSP-012","TS-18","N","US-046, BRU-12, BRU-34","Ineligible riders never offered","Riders: unverified, not oriented, offline","Trigger search","None receives an offer","P1"),
("TC-DSP-013","TS-19","B","US-047, AC-047-01, BRU-17, AC-051-02","No acceptance escalation 5 min","Search started; all riders decline","Observe at 4:59 and 5:00","4:59 → no flag; 5:00 → Ops alert 'No rider'; search continues","P1"),
("TC-DSP-014","TS-19","B","US-047, AC-047-02, BRU-25","Ready 15 min with no rider","Order READY, no rider","Observe at 14:59 and 15:00; Ops confirms cancel","15:00 → cancel prompt; on confirm 100 % refund, restaurant paid, cost bearer FoodFlow","P1"),
("TC-DSP-015","TS-19","N","US-046, RCD-01 case 9, PM-006 EX-03","Assigned rider goes offline before pickup","Rider assigned","Rider taps Offline is blocked (TC-DEL-004), so simulate lost connection until the platform marks the rider offline","Order returns to search immediately on offline detection; Ops flagged (offline-detection threshold to be confirmed by CTO – DQ-23)","P1"),
("TC-DSP-016","TS-39","N","US-038, RCD-03","Two accepts for one order","Force offer to two riders (test hook)","Both accept within 100 ms","One assigned; other sees 'Order assigned to another rider'","P2"),
# ---------------- DELIVERY
("TC-DEL-001","TS-20","N","US-036, AC-036-01, BRU-34","New rider pending verification","Rider without KYC","Log in","'Pending verification – visit orientation'; Online disabled","P1"),
("TC-DEL-002","TS-20","N","US-036, AC-036-02, US-050, BRU-34","Verified but not oriented","Ops verified documents only","Log in; try to go online","Online disabled","P1"),
("TC-DEL-003","TS-20","P","US-037, US-050","Go online / offline","Verified and oriented rider","Go online; place order; go offline; place order","Offer only while online","P1"),
("TC-DEL-004","TS-20","N","US-037","Go offline during a trip","Rider on active trip","Tap Offline","Blocked until the trip ends","P2"),
("TC-DEL-005","TS-21","P","US-039, AC-039-01","Navigate","Assigned order","Tap Navigate","Google Maps opens with destination","P2"),
("TC-DEL-006","TS-21","B","US-039, AC-039-02","Pickup geofence 200 m","Mock location 199 m and 201 m from restaurant","Tap Picked up at each","199 m → accepted; 201 m → refused 'Move closer to the restaurant to confirm pickup'","P2"),
("TC-DEL-007","TS-21","N","US-039, AC-039-03","Trip steps cannot be skipped","Assigned order","Try Deliver before Picked up (UI and API)","Buttons appear only in order; API rejects out-of-order status","P2"),
("TC-DEL-008","TS-21","P","US-039, AC-039-04","Arrived before food ready","FRT 20:14","Tap Arrived at 20:10","'Food not ready – expected in 4 min'","P3"),
("TC-DEL-009","TS-22","P","US-040, AC-040-01, BRU-19","Deliver with correct OTP","PICKED_UP order, OTP 7309","Enter 7309","DELIVERED; rider earnings updated","P1"),
("TC-DEL-010","TS-22","B","US-040, AC-040-02, BRU-19","Wrong OTP attempts","PICKED_UP order","Enter wrong OTP twice; then a third time","After 2 → can retry; 3rd → 'Call Ops for help'","P1"),
("TC-DEL-011","TS-22","N","US-040, BRU-19, US-059","Ops override needs a reason","After TC-DEL-010","Ops override without reason; then with reason","Without → blocked; with → DELIVERED and audit entry","P2"),
("TC-DEL-012","TS-22","P","US-041, AC-041-01","Collect COD","COD order ₹486","Reach Deliver step","Amount ₹486 shown; completion requires collection confirmation","P1"),
("TC-DEL-013","TS-22","P","US-042","Rider earnings view","Rider with 4 delivered orders","Open Earnings","Per order, today, week shown; totals equal Finance statement","P2"),
("TC-DEL-014","TS-23","B","US-053, AC-053-04, BRU-41","Customer unreachable rule","Rider at drop; prepaid order","At 9:59 with 1 call, check button; at 10:00 with 2 calls, Ops marks undeliverable","Before → disabled; after → enabled; prepaid: no refund","P1"),
("TC-DEL-015","TS-23","N","BRU-31, BRU-41","COD refused at door","COD order; customer refuses","Rider reports refusal; Ops confirms","Order cancelled; restaurant paid; cost FoodFlow; customer's refusal count +1; COD disabled at configured N","P1"),
# ---------------- TRACKING / NOTIFICATIONS
("TC-TRK-001","TS-24","P","US-015, AC-015-01","Timeline and push per state","Order through full lifecycle","Observe customer app","Timeline updates ≤ 10 s; push per SRS §5.5 matrix for each state","P1"),
("TC-TRK-002","TS-24","P","US-015, AC-015-02, US-061","SMS on confirmation, cancellation, refund","DLT templates approved","Place, cancel and refund orders","SMS sent for each using approved templates; delivery receipts logged","P1"),
("TC-TRK-003","TS-24","P","US-016, AC-016-01","Live location after pickup","PICKED_UP order; rider moving","Watch map 3 min","Location refreshes at least every 30 s","P2"),
("TC-TRK-004","TS-24","N","US-016, AC-016-02","No rider location before pickup","ACCEPTED order with rider assigned","Open tracking; call location API as customer","Location not shown; API refuses","P1"),
("TC-TRK-005","TS-24","B","US-016, AC-016-03","Stale location indicator","PICKED_UP; rider location paused","Observe at 59 s and 61 s without update","59 s → normal; 61 s → 'Last updated 1 min ago'","P3"),
("TC-TRK-006","TS-24","B","US-017, AC-017-01, BRU-44","Delay alert threshold","Last notified ETA 20:26","Make ETA 20:36; then on another order 20:37","+10 → no push; +11 → push with new ETA","P2"),
("TC-TRK-007","TS-24","P","US-017, AC-017-02","Cumulative small slips","Last notified 20:26","Slip 4, 4, then 3 min","Push after the third slip (total 11)","P2"),
("TC-TRK-008","TS-24","P","US-018","Delivery OTP visibility","Order lifecycle","Check customer screen before and after pickup; check rider and restaurant notifications","4-digit OTP only after PICKED_UP; unique per order; never in rider or restaurant notifications","P1"),
("TC-TRK-009","TS-24","P","BRU-44, SRS §5.3","ETA formula","Known prep, travel and buffer values","Compare displayed ETA with formula","Within ± 1 min of the formula result","P2"),
("TC-TRK-010","TS-24","N","US-062, US-015","Push disabled by customer","Notifications off on device","Cancel an order","SMS still sent for cancellation","P3"),
# ---------------- CANCELLATIONS
("TC-CAN-001","TS-25","P","US-019, AC-019-01, BRU-20","Cancel before acceptance","Order PLACED","Customer cancels","Quote and refund 100 % (₹387)","P1"),
("TC-CAN-002","TS-25","B","US-019, AC-019-02, AC-019-03, BRU-22, BRU-23","Grace period boundary","Order ACCEPTED at T0","Open Cancel at T0+59 s; on another order at T0+61 s","59 s → 100 %; 61 s → ₹0 with 'Contact support'","P1"),
("TC-CAN-003","TS-25","N","US-019, AC-019-04","No customer cancel after pickup","PICKED_UP order","Look for Cancel; call cancel API","Not shown; API refuses","P1"),
("TC-CAN-004","TS-25","P","US-019, AC-019-06","Restaurant alerted on customer cancel","ACCEPTED order with rider assigned","Customer cancels within grace","Repeating alert 'Order cancelled – stop preparing' until acknowledged; rider notified","P1"),
("TC-CAN-005","TS-25","N","US-019, AC-019-07, BRU-46","No address edit after payment","Paid order","Look for address edit","Not available; Cancel and Help offered","P2"),
("TC-CAN-006","TS-25","N","US-019, FF-UX-005 §2.2","Quote expires while sheet open","ACCEPTED 50 s ago","Open Cancel; wait 15 s; confirm","Sheet re-quotes ₹0 before confirming; no 100 % refund","P2"),
("TC-CAN-007","TS-39","N","US-019, US-030, RCD-03","Cancel vs accept at the same moment","PLACED order","Fire cancel and accept within 50 ms","Exactly one outcome; loser sees 'Order status changed' and fresh quote","P2"),
("TC-CAN-008","TS-26","P","US-053, AC-019-05, AC-053-02","Cause code mandatory and logged","Any active order","Cancel as Ops without code; then with code","Blocked without code; with code: cause, rule ID, cost bearer stored","P1"),
("TC-CAN-009","TS-26","P","US-053, AC-053-01, BRU-25","Ops cancel – no rider","READY order, no rider","Cancel with 'No rider available'","100 % refund; restaurant paid; cost FoodFlow","P1"),
("TC-CAN-010","TS-26","P","US-053, AC-053-03, BRU-26","Ops cancel – incident after pickup","PICKED_UP order","Cancel with 'Incident after pickup'","100 % refund; restaurant paid; cost FoodFlow","P1"),
("TC-CAN-011","TS-26","P","US-053, BRU-24","Restaurant cannot fulfil after acceptance","ACCEPTED order","Ops cancels with 'Restaurant cannot fulfil'","100 % refund; deducted from restaurant payout","P1"),
("TC-CAN-012","TS-26","P","US-054, BRU-23","Support override after grace","Order accepted 3 min ago","Support issues override ₹200 with reason","₹200 refunded; reason and approver logged","P2"),
("TC-CAN-013","TS-26","N","US-054, BRU-23","Override above amount paid","Paid ₹387","Support enters ₹400","Rejected – cannot exceed amount paid","P2"),
("TC-CAN-014","TS-26","N","US-053, AC-053-02","Invalid cause codes hidden","ACCEPTED (not picked up) order","Open cause list","'Incident after pickup' not offered","P3"),
# ---------------- ISSUES / REFUNDS
("TC-REF-001","TS-27","P","US-020, AC-020-01","Report missing item","Delivered order with 3 items","Report 'Missing item'; select 1 item","Issue created and linked to order and item","P1"),
("TC-REF-002","TS-27","B","US-020, AC-020-02","Photo limits","Images 5.0 MB JPEG, 5.1 MB JPEG, 1 MB GIF","Attach each","5.0 accepted; 5.1 and GIF rejected with message","P3"),
("TC-REF-003","TS-27","B","US-020, AC-020-03, BRU-28","Issue window 24 h","Delivered at T0","Open at T0+23:59; again at T0+24:01","Before → allowed; after → disabled, grievance contact shown","P2"),
("TC-REF-004","TS-27","N","US-020, FF-UX-007 FB-10","'Not received' issue","Delivered (OTP-verified) order","Report 'Not received'","No item selection; priority call-back created; no automatic refund","P2"),
("TC-REF-005","TS-28","P","US-054, SRS §5.4, RCD-02","Item-level refund amount","Issue for 1 Butter Naan (₹45)","Support opens refund","Quote ₹47.25; fees and rounding not included","P1"),
("TC-REF-006","TS-28","P","US-054, SRS §5.4","Whole-order refund includes everything paid","Paid ₹387","Approve full refund","₹387.00 refunded","P1"),
("TC-REF-007","TS-28","B","US-054, AC-054-01, AC-054-02, BRU-28","Support limit ₹300","Refunds of ₹250, ₹300.00 and ₹300.01","Support approves each","₹250 and ₹300.00 issued; ₹300.01 waits for Ops/Finance","P1"),
("TC-REF-008","TS-28","P","US-054, AC-054-03, BRU-29","COD order refund","COD order with valid issue","Support approves","UPI/bank details required; refund queued for Finance","P1"),
("TC-REF-009","TS-28","N","US-054, BRU-29","Refund only to source","Online order","Try to send refund to another account","Not possible; refund to original method only","P2"),
("TC-REF-010","TS-28","N","US-054, AC-054-04","Re-enable COD needs reason","Customer with COD disabled","Re-enable without reason; then with reason","Blocked; then allowed and audit-logged","P2"),
("TC-REF-011","TS-28","B","US-054, AC-054-05, BRU-47","Refund failure fallback","Gateway refund stubbed to fail","Let it fail 2 times; then a 3rd within 24 h","After 2 → retrying; 3rd → manual queue, customer notified, status 'Being processed by our team'","P1"),
("TC-REF-012","TS-28","P","US-057, AC-057-03, BRU-47","Finance completes manual refund","Item in manual queue","Record bank reference; check an item open 4 working days","Marked complete; older item flagged","P2"),
("TC-REF-013","TS-28","P","US-021","Refund status to customer","Refund initiated","Open order; trigger gateway refund webhook","Amount, method, status and date shown; status updates on webhook","P2"),
# ---------------- RATINGS
("TC-RAT-001","TS-29","P","US-022, AC-022-01","Rate restaurant and delivery","Order delivered 1 h ago","Rate 4 and 5","Stored once against restaurant and rider","P2"),
("TC-RAT-002","TS-29","N","US-022, AC-022-02, BRU-36","Second rating blocked","Order already rated","Rate again (UI and API)","Blocked","P2"),
("TC-RAT-003","TS-29","B","US-022, BRU-36","Rating window 48 h","Delivered at T0","Rate at T0+47:59; another order at T0+48:01","Before → allowed; after → not offered","P3"),
("TC-RAT-004","TS-29","B","US-022, AC-022-03, BRU-36","'New' until 10 ratings","Restaurant with 9 ratings","View; add 10th rating; view","9 → 'New'; 10 → average shown","P3"),
("TC-RAT-005","TS-29","N","US-022, AC-022-04, BRU-37","Ratings cannot be edited","Submitted rating","Try edit as customer, restaurant, Ops; Support hides with reason","Edits refused; Support hide needs reason and is audit-logged","P3"),
("TC-RAT-006","TS-29","N","US-022, BRU-36","Non-ordering customer cannot rate","Customer B, order of customer A","Call rating API as B","Refused","P2"),
# ---------------- ADMIN
("TC-ADM-001","TS-32","N","US-048","Role restrictions","Support user","Open Payouts and Configuration; call their APIs","Hidden in menu; APIs return 403","P1"),
("TC-ADM-002","TS-32","B","US-048, BRU-43, NFR-SEC-04","Admin idle timeout 30 min","Admin logged in; test clock","Act at 29 min idle; again at 31 min idle","First allowed; second requires login","P2"),
("TC-ADM-003","TS-32","P","US-049, BRU-33","Restaurant go-live after verification","All BRU-33 documents entered","Mark all Verified; Go live","Go live enabled; restaurant visible to customers","P1"),
("TC-ADM-004","TS-32","N","US-049, BRU-33","Go-live blocked with a rejected document","FSSAI marked Rejected","Try Go live","Disabled with reason","P1"),
("TC-ADM-005","TS-32","P","US-050, BRU-34","Record rider verification and orientation","New rider","Verify documents; record orientation date","Rider can go online (see TC-DEL-003)","P2"),
("TC-ADM-006","TS-30","B","US-051, AC-051-01","Not-accepted flag at 2 min","Order PLACED","Observe at 1:59 and 2:00","1:59 → no flag; 2:00 → red 'Not accepted'","P2"),
("TC-ADM-007","TS-30","B","US-051, AC-051-03","Late flag","Original ETA 20:26","Current ETA 20:36; then 20:37","+10 → no flag; +11 → 'Late'","P2"),
("TC-ADM-008","TS-30","P","US-051, AC-051-02, AC-051-04","Board refresh and filters","Orders in several states","Observe refresh; filter by flag and status","Refresh ≤ 10 s; filters work; 'No rider' flag visible","P3"),
("TC-ADM-009","TS-30","P","US-052","Manual assign and reassign","READY order; riders X and Y eligible","Assign X; then unassign and assign Y with reason","Both riders notified; reason logged","P2"),
("TC-ADM-010","TS-31","P","US-055, AC-055-01, US-059","Fee change applies to new carts only","Placed order with ₹20 fee","Finance changes slab 1 to ₹15","New carts ₹15; placed order unchanged; audit entry with before/after","P1"),
("TC-ADM-011","TS-31","B","US-055, AC-055-02","Config allowed range","Accept timeout range 60–600 s","Save 59, 60, 600, 601","59 and 601 rejected with range; 60 and 600 saved","P2"),
("TC-ADM-012","TS-31","N","US-055, AC-055-03","Ops cannot edit fees","Ops user","Edit platform fee (UI and API)","Read-only; API 403","P1"),
("TC-ADM-013","TS-31","P","US-055, AC-055-04","Zone GeoJSON upload","Valid GeoJSON for new zone; invalid file","Upload valid; activate; upload invalid","Addresses inside become serviceable without release; invalid file rejected","P2"),
("TC-ADM-014","TS-31","N","RCD-03, AC-010-04, BRU-45","Config change while customer on checkout","Customer on checkout at ₹20 fee","Finance sets ₹15; customer taps Pay","Bill refreshes to new fee and must be confirmed; charged = shown","P2"),
("TC-ADM-015","TS-32","P","US-059","Audit log integrity","Several admin changes made","Open audit log; try edit/delete via UI and API","Entries show user, time, before, after, reason; cannot be edited or deleted","P1"),
("TC-ADM-016","TS-35","P","US-056, AC-056-01","Event log completeness","One full order incl. rating","Query event log","All listed timestamps present","P1"),
("TC-ADM-018","TS-30","B","US-051, BRU-11","Weekly acceptance-rate review flag","Config restaurant.min_accept_rate 80 %; R1 accepted 80 of 100 orders last week, R2 79 of 100","Run the weekly acceptance-rate review","R1 (80 %) not flagged; R2 (79 %) listed for Ops review","P3"),
("TC-ADM-017","TS-35","P","US-056, AC-056-02","KPIs computable","UAT data set","Run KPI queries","KPI-01 – KPI-12 each return a value","P2"),
# ---------------- FINANCE
("TC-FIN-001","TS-33","P","US-057, AC-057-01, RCD-02","Restaurant statement – % model","Week with known orders incl. a restaurant-fault refund","Export statement","Net = gross − commission − attributable refunds − statutory; total = sum of lines (RCD-02 E)","P1"),
("TC-FIN-002","TS-33","P","US-057, AC-057-01","Restaurant statement – flat-fee model","Restaurant on flat fee","Export statement","Fee per order applied; totals reconcile","P1"),
("TC-FIN-003","TS-33","B","US-057, AC-057-02","COD variance","Rider collected ₹1,450","Record deposit ₹1,450; second rider ₹1,400","Variance ₹0; ₹50 flagged for second rider","P1"),
("TC-FIN-004","TS-33","P","US-057, AC-057-04, BRU-39","Payout cycles and schedule change","Config: restaurant weekly, rider Mon/Thu","Generate statements; change schedule mid-cycle","Cycles exactly as configured; change applies from next cycle","P2"),
("TC-FIN-005","TS-33","N","US-057, FF-BRC-001 §3","Maker-checker on payout export","Finance user A prepared the file","A tries to approve; user B approves","A blocked; B can approve and export","P1"),
("TC-FIN-006","TS-34","P","US-058, AC-058-01","GST invoice generated","Delivered order; approved tax table (TBD-01)","Download invoice","Unique sequential number, FoodFlow GSTIN, tax lines per table","P1"),
("TC-FIN-007","TS-34","P","US-058, AC-058-02, BRU-45","Invoice total equals amount paid","Order paid ₹387","Compare invoice and payment","Equal, including rounding","P1"),
("TC-FIN-008","TS-34","N","US-058","Invoice numbering under load","50 concurrent deliveries","Generate invoices","No gaps or duplicates","P2"),
# ---------------- PLATFORM
("TC-PLT-001","TS-36","P","US-061, DQ-10","DLT SMS with auto-read hash","Approved template with app hash","Request OTP on Android","Sender ID and template correct; OTP auto-read; receipt logged","P1"),
("TC-PLT-002","TS-36","P","US-062","Push to all apps; offer retry","Customer, rider, dashboard online","Trigger events; block rider receipt for 6 s","Pushes delivered; rider offer retried after 5 s without receipt","P2"),
("TC-PLT-003","TS-36","P","US-064","Maps functions in zone","Zone addresses","Geocode, travel time, map display","All work for in-zone addresses","P2"),
("TC-PLT-004","TS-38","P","US-064, NFR-PERF-05","Maps calls per order","50 test orders end to end","Count maps API calls","Average ≤ 15 per order","P2"),
("TC-PLT-005","TS-36","N","US-064, BRU-16","Maps outage fallback","Maps service stubbed down","Address check and ETA","Straight-line estimates used; user flows continue; warning logged","P2"),
("TC-PLT-006","TS-37","N","NFR-SEC, BRU-40","Access to another customer's order","Customer A and B tokens","A requests B's order and invoice by ID","403; no data returned","P1"),
("TC-PLT-007","TS-38","P","US-005, AC-005-03, NFR-PERF-01","Home load time","Reference device; test data 30 restaurants","Load Home 50 times","p90 ≤ 2.0 s","P2"),
("TC-PLT-008","TS-38","P","US-006, AC-006-01, NFR-PERF-02","Search response time","Reference device","Run 50 searches","p90 ≤ 1.5 s","P2"),
("TC-PLT-009","TS-38","P","US-038, AC-038-03, NFR-PERF-04","Offer delivery time","10 riders online","100 dispatch decisions","Offer on device ≤ 3 s p95","P2"),
("TC-PLT-010","TS-37","N","FF-UX-005 §6, US-018","OTP not exposed on lock screen","Notification previews off","Trigger pickup push","Lock screen shows no OTP","P2"),
("TC-PLT-011","TS-37","N","NFR-SEC-01","Encryption in transit","QA env endpoints","Scan all API and web endpoints; try plain HTTP","TLS 1.2+ only; HTTP redirected or refused","P1"),
("TC-PLT-012","TS-37","N","NFR-SEC-02, US-049, US-050","KYC and personal data protection","Rider KYC docs uploaded","Inspect storage at rest; open KYC as Support and as Ops-onboarding role","Data encrypted at rest; KYC visible only to authorised onboarding role, others 403","P1"),
("TC-PLT-013","TS-37","N","NFR-SEC-05","OWASP / MASVS scan","Release candidate build","Run automated scan + manual checks list (FF-TST-001 §8.2)","No open High/Critical findings","P1"),
("TC-PLT-014","TS-24","P","NFR-REL-02, US-016","Rider location send interval","Rider on trip; rider online idle","Record location pings 10 min each","On trip every 10–15 s; idle ≤ 60 s","P2"),
("TC-PLT-015","TS-21","N","NFR-REL-03, US-039, US-040","Status update during network loss","Rider on trip","Airplane mode; tap Picked up; restore network after 20 s","Update queued, synced ≤ 30 s after reconnect; no duplicate transition","P1"),
]

# ------------------------------------------------------------------ checks
ids = [t[0] for t in TC]
problems = [f"duplicate {i}" for i, c in Counter(ids).items() if c > 1]
problems += [f"{t[0]} bad scenario" for t in TC if t[1] not in TS]
problems += [f"{t[0]} bad type" for t in TC if t[2] not in "PNB"]

us_text = rd("FF-US-001*.md")
pri = {m.group(1): m.group(2) for m in re.finditer(r"^\| (US-\d{3}) \| .*? \| (Must|Should|Could)", us_text, re.M)}
ac_text = rd("FF-AC-001*.md")
acs, checklist_stories, cur = OrderedDict(), set(), None
for line in ac_text.splitlines():
    m = re.match(r"\*\*(US-\d{3}) –", line)
    if m: cur = m.group(1)
    m = re.match(r"- \*\*(AC-\d{3}-\d{2})\*\* (.*)", line)
    if m and not m.group(2).startswith("*(v1.5"): acs[m.group(1)] = (cur, re.sub(r"\*", "", m.group(2))[:140])   # snapshot at Gate 8: v1.5 (UAT) criteria excluded
    if line.startswith("- [ ]") and cur: checklist_stories.add(cur)
rules = re.findall(r"^\| \**(BRU-\d+)\**", rd("FF-BRC-001*.md"), re.M)
EXCLUDED_RULES = {"BRU-06": "Contractual – Legal review, no system behaviour", "BRU-35": "Process – notice to restaurants (Finance/Legal)", "BRU-38": "Promo codes – US-011 is R1.1"}

refs = {t[0]: t[3] for t in TC}
def cover(token):
    return [i for i, r in refs.items() if re.search(rf"{re.escape(token)}(?![\d-])", r)]

must_acs = [a for a, (s, _) in acs.items() if pri.get(s) == "Must"]
ac_cov = {a: cover(a) for a in acs}
missing_ac = [a for a in must_acs if not ac_cov[a]]
must_checklist = sorted(s for s in checklist_stories if pri.get(s) == "Must")
story_cov = {s: cover(s) for s in pri}
missing_chk = [s for s in must_checklist if not story_cov[s]]
must_stories = [s for s in pri if pri[s] == "Must"]
missing_story = [s for s in must_stories if not story_cov[s]]
rule_cov = {r: cover(r) for r in rules}
nfrs = sorted(set(re.findall(r"^\| \**(NFR-(?:PERF|SEC|REL)-\d{2})", rd("FF-NFRD-001*.md") if list(SRS.glob("FF-NFRD-001*.md")) else "", re.M)))
nfr_cov = {n: cover(n) for n in nfrs}
missing_nfr = [n for n in nfrs if not nfr_cov[n]]
problems += [f"NFR not covered: {missing_nfr}"] if missing_nfr else []
missing_rule = [r for r in rules if not rule_cov[r] and r not in EXCLUDED_RULES]
problems += [f"AC not covered: {missing_ac}"] if missing_ac else []
problems += [f"Checklist story not covered: {missing_chk}"] if missing_chk else []
problems += [f"Must story not covered: {missing_story}"] if missing_story else []
problems += [f"Rule not covered: {missing_rule}"] if missing_rule else []

# ------------------------------------------------------------------ writers
def table(h, rows):
    return "\n".join(["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows])

def control(doc_id, title):
    return f"""# {title}

| Document Control | |
|---|---|
| Document ID | {doc_id} |
| Version | 1.0 – Approved at Gate 8 |
| Owner | Rahul Verma, QA Lead (fictional) with Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Vikram Singh (Ops), Priya Nair (Finance) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 9, 08–12 Feb 2027) |
| Status | **Approved – Gate 8** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Generated by | `00_Project_Management/tools/generate_phase8_artifacts.py` – edit the test data in the script, not this file |

> **Not executed.** These are designed test cases. **No test has been run.** "Actual Result" is empty and "Status" is "Not Run" for every case. Execution (simulated) is Phase 9.
"""

TYPE = {"P": "Positive", "N": "Negative", "B": "Boundary"}
H = ["Test Case ID", "Requirement ID", "Test Scenario", "Preconditions", "Test Steps", "Expected Result", "Actual Result", "Status", "Priority", "Type"]
def row(t):
    steps = " ".join(f"{i}) {s.strip()}" for i, s in enumerate(t[6].split(";"), 1))
    return [t[0], t[3], f"{t[1]} {TS[t[1]][0]} – {t[4]}", t[5], steps, t[7], "", "Not Run", t[8], TYPE[t[2]]]
rows = [row(t) for t in TC]

def tc_doc(doc_id, title, subset, intro):
    by_ts = defaultdict(list)
    for t in subset: by_ts[t[1]].append(row(t))
    body = "\n\n".join(f"### {k} – {TS[k][0]} ({TS[k][1]})\n" + table(H, v) for k, v in by_ts.items())
    c = Counter(t[8] for t in subset)
    return control(doc_id, title) + f"\n{intro}\n\n**{len(subset)} test cases** · P1 {c['P1']} · P2 {c['P2']} · P3 {c['P3']}\n\n" + body + "\n"

(OUT / "FF-TC-001_Detailed_Test_Cases.md").write_text(tc_doc("FF-TC-001", "Detailed Test Cases (complete suite)", TC,
  "The complete R1.0 test suite, grouped by test scenario. Each case traces to stories, acceptance criteria and rules (Requirement ID). Positive, negative and boundary views are in FF-TC-002, 003 and 004. An Excel copy is in `FF-TC-001_Detailed_Test_Cases.csv`."), encoding="utf-8")
with open(OUT / "FF-TC-001_Detailed_Test_Cases.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(rows)
(OUT / "FF-TC-002_Positive_Test_Cases.md").write_text(tc_doc("FF-TC-002", "Positive Test Cases", [t for t in TC if t[2] == "P"],
  "**Positive tests** confirm the system does what it should with valid input and normal conditions (the happy path and its valid variants)."), encoding="utf-8")
(OUT / "FF-TC-003_Negative_Test_Cases.md").write_text(tc_doc("FF-TC-003", "Negative Test Cases", [t for t in TC if t[2] == "N"],
  "**Negative tests** confirm the system *refuses or handles safely* invalid input, unauthorised access, failures of other systems and wrong sequences: forged webhooks, out-of-zone addresses, role violations, races."), encoding="utf-8")
BVA = [("OTP validity", "5 min", "4:59 / 5:01", "TC-AUTH-003"), ("OTP lockout", "5 wrong attempts", "5th / 6th", "TC-AUTH-004"),
       ("Resend OTP", "30 s", "29 / 30 s", "TC-AUTH-006"), ("Last-order buffer", "20 min before close", "21 / 20 min", "TC-DISC-003"),
       ("Rating filter", "≥ 4.0", "3.9 / 4.0", "TC-DISC-008"), ("Cart persistence", "24 h", "23:59 / 24:01", "TC-CART-003"),
       ("Delivery fee slab", "≤ 3 km → ₹20", "2.8 / 3.0 / 3.2 km", "TC-CART-006"), ("Minimum order", "₹99 item total", "₹98 / ₹99", "TC-CART-007"),
       ("Payment auto-resolution", "15 min", "14:59 / 15:00", "TC-PAY-011"), ("COD cap", "₹800 payable", "₹800 / ₹801; ₹800.40 / ₹800.50 subtotal", "TC-PAY-014, 015"),
       ("Acceptance timeout", "180 s", "179 / 180 s", "TC-ORD-007"), ("Ops not-acknowledged alert", "120 s", "119 / 120 s", "TC-ORD-008"),
       ("Restaurant cancellations", "> 3 per week", "3rd / 4th", "TC-ORD-009"), ("Prep extension", "once, ≤ 10 min", "10 / 11 min", "TC-ORD-013"),
       ("Pause", "≤ 120 min", "120 / 121 min", "TC-ORD-015"), ("Menu photo", "≤ 2 MB", "2.0 / 2.1 MB", "TC-ORD-021"),
       ("Staff session", "12 h", "11:59 / 12:01", "TC-ORD-024"), ("Rider cash limit", "₹2,000", "₹1,999 / ₹2,000", "TC-DSP-007"),
       ("Offer timeout", "30 s", "29 / 30 s", "TC-DSP-009"), ("No-rider escalation", "5 min", "4:59 / 5:00", "TC-DSP-013"),
       ("Ready without rider", "15 min", "14:59 / 15:00", "TC-DSP-014"), ("Re-offer exclusion", "10 min", "9 / 11 min", "TC-DSP-008"),
       ("Pickup geofence", "200 m", "199 / 201 m", "TC-DEL-006"), ("Wrong delivery OTP", "3 attempts", "2nd / 3rd", "TC-DEL-010"),
       ("Customer unreachable", "10 min + 2 calls", "9:59 & 1 call / 10:00 & 2 calls", "TC-DEL-014"), ("Stale location", "60 s", "59 / 61 s", "TC-TRK-005"),
       ("Delay alert", "> 10 min slip", "+10 / +11", "TC-TRK-006"), ("Cancellation grace", "60 s", "59 / 61 s", "TC-CAN-002"),
       ("Issue window", "24 h", "23:59 / 24:01", "TC-REF-003"), ("Issue photo", "≤ 5 MB", "5.0 / 5.1 MB", "TC-REF-002"),
       ("Support refund limit", "₹300", "₹300.00 / ₹300.01", "TC-REF-007"), ("Refund failures", "3 in 24 h", "2nd / 3rd", "TC-REF-011"),
       ("Rating window", "48 h", "47:59 / 48:01", "TC-RAT-003"), ("'New' badge", "10 ratings", "9 / 10", "TC-RAT-004"),
       ("Admin idle timeout", "30 min", "29 / 31 min", "TC-ADM-002"), ("Not-accepted flag", "2 min", "1:59 / 2:00", "TC-ADM-006"),
       ("Late flag", "> 10 min", "+10 / +11", "TC-ADM-007"), ("Config range (accept timeout)", "60–600 s", "59 / 60 / 600 / 601", "TC-ADM-011"),
       ("Acceptance-rate review", "< 80 %", "80 % / 79 %", "TC-ADM-018"), ("Customer session", "90 days idle", "89 d 23 h / 90 d 1 h", "TC-AUTH-008"), ("Zone edge", "polygon", "10 m in / 10 m out", "TC-AUTH-016")]
bdoc = tc_doc("FF-TC-004", "Boundary Value Test Cases", [t for t in TC if t[2] == "B"],
  """**Boundary value analysis (BVA)**: defects cluster at the edges of ranges ("<" coded as "≤"). For each rule threshold we test the value just inside and just outside the boundary, and the boundary itself where the rule defines it.

**Boundary decisions recorded by the BA:**
- "Within 60 s" means ≤ 60.0 s.
- "≤ 3 km" includes 3.0 km.
- "> 10 min" slip means 10 min exactly does **not** alert.
- "Reaches ₹2,000" means ≥ ₹2,000 is blocked.
- Timers are measured in server time (IX-04).
- QA uses a shortened-timer test profile for exploratory testing, but the boundary cases below run on the **real** timer values.

## Boundary Inventory
""" + table(["Rule / threshold", "Boundary", "Values tested", "Test case"], BVA))
(OUT / "FF-TC-004_Boundary_Value_Test_Cases.md").write_text(bdoc, encoding="utf-8")

# scenarios
ts_rows = []
for k, (name, area) in TS.items():
    cases = [t for t in TC if t[1] == k]
    reqs = sorted({x for t in cases for x in re.findall(r"US-\d{3}", t[3])})
    ts_rows.append([k, area, name, ", ".join(reqs), len(cases), ", ".join(t[0] for t in cases),
                    "P1" if any(t[8] == "P1" for t in cases) else "P2"])
focus = Counter()
for t in TC: focus[TS[t[1]][1]] += 1
(OUT / "FF-TSC-001_Test_Scenarios.md").write_text(control("FF-TSC-001", "Test Scenarios") + f"""
A **test scenario** is *what* to test: one business situation, such as "customer cancels an order". **Test cases** are *how*: the exact steps and expected results. There are {len(TS)} scenarios, covering every Must story, with the brief's focus areas (payments, order placement, cancellations, refunds, delivery assignment, tracking) tested in depth.

## Coverage by Area
{table(["Area", "Test cases"], sorted(focus.items(), key=lambda x: -x[1]))}

## Scenario List
{table(["Scenario", "Area", "Scenario", "Stories", "# Cases", "Test cases", "Highest priority"], ts_rows)}
""", encoding="utf-8")

# RTT
rtt_ac = [[a, s, pri.get(s, ""), d, ", ".join(ac_cov[a]) or ("Deferred – R1.1" if pri.get(s) != "Must" else "⚠ NONE")] for a, (s, d) in acs.items()]
rtt_story = [[s, pri[s], ", ".join(story_cov[s]) or ("Deferred – R1.1" if pri[s] != "Must" else "⚠ NONE")] for s in pri]
rtt_rule = [[r, ", ".join(rule_cov[r]) or EXCLUDED_RULES.get(r, "⚠ NONE")] for r in rules]
should_acs = [a for a, (s, _) in acs.items() if pri.get(s) != "Must"]
with open(OUT / "FF-RTT-001_Requirement_to_Test_Traceability.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["Acceptance criterion", "Story", "MoSCoW", "Criterion (short)", "Test cases"]); w.writerows(rtt_ac)
summary = [["Must numbered acceptance criteria", len(must_acs), len(must_acs) - len(missing_ac), f"{(len(must_acs)-len(missing_ac))/len(must_acs):.0%}"],
           ["Must stories (incl. checklist-only stories)", len(must_stories), len(must_stories) - len(missing_story), f"{(len(must_stories)-len(missing_story))/len(must_stories):.0%}"],
           ["Business rules (excluding 3 contractual/notice/R1.1)", len(rules) - len(EXCLUDED_RULES), len(rules) - len(EXCLUDED_RULES) - len(missing_rule), f"{(len(rules)-len(EXCLUDED_RULES)-len(missing_rule))/(len(rules)-len(EXCLUDED_RULES)):.0%}"],
           ["Performance / security / reliability NFRs", len(nfrs), len(nfrs) - len(missing_nfr), f"{(len(nfrs)-len(missing_nfr))/max(len(nfrs),1):.0%}"],
           ["Should acceptance criteria (R1.1 – not in R1.0 scope)", len(should_acs), sum(1 for a in should_acs if ac_cov[a]), "deferred"]]
(OUT / "FF-RTT-001_Requirement_to_Test_Traceability.md").write_text(control("FF-RTT-001", "Requirement-to-Test Traceability Matrix") + f"""
Extends the RTM (FF-RTM-001 v2.0) to the test level. It shows that **every Must story and every Must acceptance criterion in the Gate 8 baseline has a test** (forward) and that **every test traces to a requirement** (backward: each test case's Requirement ID field). Coverage is computed by the generator, not counted by hand.

## 1. Coverage Summary
{table(["Requirement set", "Total", "Covered", "Coverage"], summary)}

Problems detected by the generator: **{'; '.join(problems) if problems else 'none'}**

## 2. Non-Functional Requirements → Tests (performance, security, reliability)
{table(["NFR", "Test cases"], [[n, ", ".join(nfr_cov[n])] for n in nfrs])}

Other NFR categories (usability, accessibility, compatibility) are tested through the checklists in FF-TST-001 §8.3.

## 2a. Business Rules → Tests
{table(["Rule", "Test cases / reason excluded"], rtt_rule)}

## 3. Stories → Tests
{table(["Story", "MoSCoW", "Test cases"], rtt_story)}

## 4. Acceptance Criteria → Tests
{table(["Acceptance criterion", "Story", "MoSCoW", "Criterion (short)", "Test cases"], rtt_ac)}
""", encoding="utf-8")

c = Counter(t[2] for t in TC); p = Counter(t[8] for t in TC)
print(f"Test cases {len(TC)} | P {c['P']} N {c['N']} B {c['B']} | P1 {p['P1']} P2 {p['P2']} P3 {p['P3']} | scenarios {len(TS)}")
print(f"Must ACs {len(must_acs)} covered {len(must_acs)-len(missing_ac)} | Must stories {len(must_stories)} | rules {len(rules)} excl {len(EXCLUDED_RULES)}")
print(f"NFRs {len(nfrs)} uncovered {missing_nfr}")
print("Problems:", problems or "none")
