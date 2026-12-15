# Acceptance Criteria

| Document Control | |
|---|---|
| Document ID | FF-AC-001 |
| Version | 1.5 – UAT requirement gap: new AC-039-05 rider sees the landmark (UDEF-02). v1.4: AC-039-02 GPS accuracy (DQ-24, DEF-011) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Rahul Verma (QA Lead), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 4) |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval; v1.2 additions approved at Gate 5 (15-Dec-2026); v1.3 changes approved at Gate 7 (15-Dec-2026), incl. D-15; v1.4 change approved at Gate 9 (15-Dec-2026); v1.5 addition approved at Gate 10 (15-Dec-2026) |

## How to Read This
- **Given-When-Then (GWT)** is used where behaviour depends on state, rules or money. **Checklist** format is used for simple display stories. Both are testable.
- IDs: `AC-<story>-<n>`. QA derives test cases from these in Phase 8 (several tests per criterion: positive, negative, boundary).
- Values in *italics* are configurable defaults (FF-BRC-001).
- **Definition of Done (applies to every story, not repeated below):** acceptance criteria pass; code reviewed; unit tests written; no open Critical/High defects; events logged (BR-25); works on the reference device/browser (NFR-COMP); Product Owner accepts in sprint review.

---

## EP-01 Customer Access & Consent

**US-001 – OTP login**
- **AC-001-01** Given a new valid 10-digit Indian mobile number, When the customer requests an OTP, Then a 6-digit OTP is sent by SMS and the entry screen shows a 30 s resend countdown.
- **AC-001-02** Given a correct OTP entered within *5 min*, When submitted, Then the customer is logged in and taken to Home (or consent screen if first time).
- **AC-001-03** Given 5 wrong OTP attempts, When a 6th is tried, Then entry is locked for *15 min* with a message showing when to retry (BRU-42).
- **AC-001-04** Given an OTP older than *5 min*, When submitted, Then it is rejected as expired.
- **AC-001-05** Given a number that has requested 5 OTPs in the last hour, When it requests another, Then the request is refused with a retry time (NFR-SEC-06).

**US-002 – Delivery location**
- **AC-002-01** Given location permission is granted, When the customer opens address setup, Then the map centres on the current location with a movable pin.
- **AC-002-02** Given a pin inside the zone, When the customer saves the address with house/flat details, Then restaurants are listed for that address.
- **AC-002-03** Given a pin outside the zone, When saved, Then the app shows "We don't deliver here yet" and no restaurants are listed (FR-CUS-05).
- **AC-002-04** Given permission is denied, When the customer types an address, Then the system geocodes it and places the pin for confirmation.

**US-003 – Saved addresses** (checklist)
- [ ] Customer can save, label (Home / Work / Other), edit and delete addresses.
- [ ] Selecting a saved address re-runs the zone check.

**US-004 – Consent, policies, deletion**
- **AC-004-01** Given a first-time login, When the consent screen is shown, Then it links to terms, privacy notice and refund & cancellation policy, and ordering is blocked until the customer accepts.
- **AC-004-02** Given the Help screen, Then grievance officer name, email and phone are visible (FR-CUS-29).
- **AC-004-03** Given a customer requests account deletion, When submitted, Then a request is logged in admin with status "Open" and the customer sees an acknowledgement with reference number (FR-ADM-16).
- **AC-004-04** Given the consent record, Then timestamp and policy version are stored.

## EP-02 Discovery & Search

**US-005 – Restaurant list**
- **AC-005-01** Given a deliverable address, When Home loads, Then only restaurants that are open, verified and within delivery radius are listed, each with ETA, rating (or "New" – BRU-36), cuisine and veg flag.
- **AC-005-02** Given a restaurant closes or pauses, When the list refreshes, Then it is shown as closed or hidden within 10 s.
- **AC-005-03** Home loads in ≤ 2.0 s p90 on the reference device (NFR-PERF-01).
- **AC-005-04** *(v1.3)* Given a restaurant closes in *20 min* or less, Then it shows "Closes soon" and checkout is blocked with "This restaurant has stopped taking orders for today" (BRU-48).

**US-006 – Search**
- **AC-006-01** Given "paneer tikka", When searched, Then matching dishes and restaurants appear in ≤ 1.5 s p90.
- ~~**AC-006-02**~~ *Moved to US-066 (R1.1) by D-13.*
- **AC-006-03** Given no matches, Then "No matches" is shown with a "clear filters" suggestion.
- **AC-006-04** Results never include restaurants that cannot deliver to the selected address.

**US-066 – Typo-tolerant search** (Should – R1.1, added by D-13)
- **AC-066-01** Given a one-character spelling error ("paner tikka"), When searched, Then the same results appear as for "paneer tikka".

**US-007 – Filters** (checklist)
- [ ] Veg-only shows only restaurants/items marked veg.
- [ ] Cuisine, rating ≥ 4.0 and delivery-time filters can be combined; active filters are visible and removable.
- [ ] Filters persist while the customer browses back and forth in the same session.

**US-008 – Menu**
- **AC-008-01** Given a restaurant page, Then categories, item prices, veg/non-veg markers with text labels, descriptions and FSSAI number are shown.
- **AC-008-02** Given an out-of-stock item, Then it is greyed with "Unavailable" and cannot be added.
- **AC-008-03** Given an item with required customisation (e.g., size), When adding, Then the customer must choose before the item is added; add-on prices are shown.

## EP-03 Cart & Checkout

**US-009 – Single-restaurant cart**
- **AC-009-01** Given a cart with items from Restaurant A, When an item from Restaurant B is added, Then a prompt asks "Replace cart?"; Yes clears and adds, No keeps the existing cart.
- **AC-009-02** Cart persists if the app is closed and reopened within 24 h.

**US-010 – Itemised bill**
- **AC-010-01** Given a cart, Then the bill shows item total, packaging (if any), delivery fee, platform fee, discount (if any), each tax line, rounding and amount payable (SRS §5.1).
- **AC-010-02** Given a distance of 2.8 km, Then delivery fee = *₹20*; given 3.2 km, Then *₹30* (BRU-04 boundary).
- **AC-010-03** Given the item total is below *₹99*, Then Pay is disabled and the shortfall is shown (BRU-02).
- **AC-010-04** Given any amount changes between cart view and payment, When the customer taps Pay, Then the updated bill is shown and must be confirmed again; the amount charged always equals the amount last shown.

**US-011 – Promo code**
- **AC-011-01** Given a valid active code, When applied, Then the discount line appears and amount payable reduces; discount never exceeds item total.
- **AC-011-02** Given an expired / invalid / budget-exhausted code, Then it is rejected with the specific reason.
- **AC-011-03** Given a code is already applied, When another is entered, Then it replaces the first (one code per order – BRU-38).

## EP-04 Payments

**US-012 – Online payment**
- **AC-012-01** Given a confirmed bill, When the customer pays successfully by UPI, card or net banking, Then a verified gateway success webhook moves the order to PLACED and the confirmation screen shows the order ID within 5 s of the webhook.
- **AC-012-02** Given payment fails or is cancelled, Then the order is PAYMENT_FAILED, the cart is preserved and the customer can retry.
- **AC-012-03** Given the gateway sends the same success webhook twice, Then only one order is placed and one charge recorded (NFR-REL-01).
- **AC-012-04** Given a webhook with an invalid signature or mismatched amount, Then it is rejected and an alert is raised.
- **AC-012-05** No card number, CVV or expiry is ever stored or logged by FoodFlow (NFR-SEC-03).

**US-013 – COD**
- **AC-013-01** Given amount payable ≤ *₹800* and COD not disabled for the customer, Then COD is offered.
- **AC-013-02** Given amount payable = *₹801*, Then COD is hidden with message "COD available up to ₹800".
- **AC-013-03** Given the customer's COD was disabled after a refusal (BRU-31), Then COD is hidden with "Pay online for this order".

**US-014 – Automatic reversal**
- **AC-014-01** Given a payment is debited but no success webhook arrives, When 2 min pass, Then the system queries the gateway status; if successful, the order proceeds to PLACED.
- **AC-014-02** Given the status is still unresolved at 15 min, Then the order becomes PAYMENT_FAILED and any captured amount is refunded automatically; the customer is notified (BRU-27, NFR-REL-04).

## EP-05 Order Tracking & Notifications

**US-015 – Status timeline**
- **AC-015-01** Given each state change (SRS §6), Then the customer timeline updates within 10 s and a push notification is sent per the notifications matrix (SRS §5.5).
- **AC-015-02** Given confirmation, cancellation or refund events, Then an SMS is also sent.

**US-016 – Live rider location**
- **AC-016-01** Given the order is PICKED_UP, Then the map shows rider location updated at least every *30 s* *(v1.3 – changed from 15 s by D-15, Gate 7)*.
- **AC-016-02** Given the order is not yet picked up, Then rider location is **not** shown to the customer.
- **AC-016-03** Given a location update gap > 60 s, Then the map shows "Last updated x min ago" instead of a stale position.

**US-017 – Delay alert**
- **AC-017-01** Given a recalculated ETA that is > *10 min* later than the last notified ETA, Then the customer receives a push with the new ETA.
- **AC-017-02** Given repeated small slips that individually are < 10 min, When their total since the last notification exceeds 10 min, Then a notification is sent.

**US-018 – Delivery OTP** (checklist)
- [ ] OTP (4 digits) appears on the order screen only after PICKED_UP.
- [ ] OTP is unique per order and not shown in notifications to the rider or restaurant.

## EP-06 Cancellations, Issues & Refunds

**US-019 – Customer cancellation**
- **AC-019-01** Given order PLACED (not accepted), When the customer cancels, Then the refund shown and issued is 100% (BRU-20).
- **AC-019-02** Given order ACCEPTED *45 s* ago, When the customer cancels, Then the refund is 100% (BRU-22).
- **AC-019-03** Given order ACCEPTED *61 s* ago, When the customer opens Cancel, Then the app shows refund ₹0 and a "Contact support" option (BRU-23).
- **AC-019-04** Given order PICKED_UP, Then no Cancel option is shown to the customer.
- **AC-019-05** Every cancellation records cause code, rule ID and cost bearer.
- **AC-019-06** *(v1.2)* Given an ACCEPTED order, When the customer cancels within grace, Then the restaurant dashboard shows a repeating alert "Order cancelled – stop preparing" until a user acknowledges it, and the assigned rider (if any) is notified (SRS §5.5).
- **AC-019-07** *(v1.3)* Given a paid order, Then the delivery address cannot be edited by the customer; the order screen offers Cancel (per BRU-20/22/23) or Help (BRU-46).

**US-020 – Report an issue**
- **AC-020-01** Given a delivered order within *24 h*, When the customer reports "Missing item" and selects 1 of 3 items, Then an issue is created and linked to that order and item.
- **AC-020-02** Given a photo is attached, Then it is stored with the issue (max 5 MB, JPEG/PNG).
- **AC-020-03** Given 25 h since delivery, Then "Report an issue" is disabled and the grievance contact is shown.

**US-021 – Refund status** (checklist)
- [ ] Shows amount, method, status (Initiated / Processed by bank / Failed – retrying) and date.
- [ ] Status updates from gateway refund webhooks/queries.

## EP-07 Ratings & Repeat Orders

**US-022 – Ratings**
- **AC-022-01** Given an order delivered < *48 h* ago by this customer, When they rate restaurant 4 and delivery 5, Then both ratings are stored once against restaurant and rider.
- **AC-022-02** Given a second rating attempt on the same order, Then it is blocked.
- **AC-022-03** Given a restaurant with 9 ratings, Then it shows "New"; at 10 it shows the average (BRU-36).
- **AC-022-04** *(v1.3)* Given a submitted rating, Then no user can edit it; only a Support user can hide it for abuse, with a mandatory reason recorded in the audit log (BRU-37).

**US-023 – Reorder** (checklist)
- [ ] "Reorder" adds all currently available items with the same customisations.
- [ ] Unavailable items are listed as "not added".

## EP-08 Restaurant Menu & Store

**US-024 – Restaurant roles**
- **AC-024-01** Given a Staff user, Then menu prices, payouts and settings are not visible or accessible (API also refuses).
- **AC-024-02** Given an Owner, When adding a staff member by mobile number, Then that person can log in with OTP as Staff.
- **AC-024-03** Staff sessions expire after *12 h* (BRU-43).

**US-025 – Menu management** (checklist)
- [ ] *(v1.3, D-15)* Ops creates categories, items and add-on groups (min/max selections) by bulk CSV import; the owner edits name, price > 0, description, veg flag, stock and photo (≤ 2 MB).
- [ ] Changes are visible to customers within 10 s.
- [ ] Deleting an item in an active order doesn't change that order.

**US-026 – Stock toggle**
- **AC-026-01** Given an in-stock item, When staff taps the toggle once, Then it becomes out of stock and customers see "Unavailable" within 10 s.

**US-027 – Packaging charge** (checklist)
- [ ] Owner can set ₹0–₹50 packaging per item; shown as a separate bill line (SRS §5.1).

**US-028 – Store status**
- **AC-028-01** Given staff pauses the store for 30 min, Then it stops receiving orders and automatically reopens after 30 min (BRU-09).
- **AC-028-02** Pause longer than *120 min* is not allowed; staff must close instead.
- **AC-028-03** *(v1.2)* Given two accepted orders in preparation, When staff closes or pauses the store, Then only new orders are blocked and both accepted orders remain active.

## EP-09 Restaurant Order Handling

**US-029 – Repeating alert & queues**
- **AC-029-01** Given a new order, When it reaches the dashboard (≤ 5 s p95 after PLACED – NFR-PERF-03), Then a sound repeats every *10 s* and a full-width banner shows until a user acknowledges.
- **AC-029-02** Given two new orders, Then both are listed in "New" and the alert continues until both are acknowledged.
- **AC-029-03** Orders move between New, Preparing, Ready and Picked up queues automatically as states change.

**US-030 – Accept / reject**
- **AC-030-01** Given a new order, When staff accepts with prep time 20 min, Then the order is ACCEPTED, FRT = acceptance time + 20 min and the customer sees an updated ETA.
- **AC-030-02** Given staff rejects with reason "Item unavailable", Then the order is CANCELLED, customer refunded 100% and the cancellation counts toward BRU-10.
- **AC-030-03** Given no action for *180 s*, Then the order is auto-cancelled, customer refunded 100%, restaurant notified, and KPI-04 cause = "restaurant timeout" (BRU-08, BRU-21).

**US-031 – Food ready & extend**
- **AC-031-01** Given an ACCEPTED order, When staff taps "Food ready", Then the order becomes READY and, if no rider is searching yet, dispatch starts immediately.
- **AC-031-02** Given prep extended by 10 min, Then FRT, customer ETA and dispatch time are recalculated and the customer is notified only if the slip > 10 min (BRU-44).
- **AC-031-03** Given prep has already been extended once, Then the extend option is not available (BRU-07).

**US-032 – Item unavailable in accepted order**
- **AC-032-01** Given staff flags 1 item unavailable, Then the customer is asked to choose: remove item (refund that item per SRS §5.4) or cancel whole order (100% refund).
- **AC-032-02** Given the customer doesn't respond in *5 min*, Then the item is removed and refunded by default.

**US-033 – Earnings & statements** (checklist)
- [ ] Order-level view: order value, commission/fee, taxes, refunds attributable, net.
- [ ] Weekly statement totals equal the sum of order lines to the rupee.

**US-034 – Ratings view** (checklist)
- [ ] Owner sees average, count and recent comments; customer names shown as first name only.

**US-035 – Self-onboarding** (checklist)
- [ ] Restaurant can register and upload FSSAI, PAN, GST (optional), bank proof.
- [ ] Status shows Pending / Verified / Rejected with reason; restaurant cannot go live until Verified (BRU-33).

## EP-10 Delivery Partner App

**US-036 – Rider login & verification status** *(reworded by D-13: KYC captured by Ops)*
- **AC-036-01** Given a new rider logs in with OTP before Ops has captured KYC, Then the profile shows "Pending verification – visit orientation" and Online is disabled.
- **AC-036-02** Given Ops marks the rider verified but orientation not recorded, Then Online remains disabled (FR-ADM-17).

**US-037 – Online / offline** (checklist)
- [ ] Verified, oriented riders can toggle Online/Offline; only Online riders receive offers.
- [ ] Going offline during an active trip is blocked until the trip ends.

**US-038 – Offer details & response**
- **AC-038-01** Given an offer, Then the rider sees restaurant name, pickup distance, drop distance, estimated earnings and a *30 s* countdown.
- **AC-038-02** Given the rider declines or the timer ends, Then the offer moves to the next rider and **no penalty** is recorded (BRU-14).
- **AC-038-03** Offer reaches the device ≤ 3 s p95 after dispatch decision (NFR-PERF-04).

**US-039 – Navigation & trip status**
- **AC-039-01** Given an assigned order, When the rider taps Navigate, Then Google Maps opens with the destination.
- **AC-039-02** *(v1.4 – DQ-24)* Given the rider's distance from the restaurant **minus the device's reported GPS accuracy (counted up to 100 m)** is > *200 m*, When they tap "Picked up", Then it is refused with "Move closer to the restaurant to confirm pickup" (TBD-03; wording per FF-UX-005 / FB-08, DQ-17). *Example: 240 m away with 90 m accuracy → 150 m → accepted.*
- **AC-039-03** Status buttons appear in order: Arrived at restaurant → Picked up → Arrived at customer → Deliver.
- **AC-039-04** *(v1.2)* Given the rider taps "Arrived at restaurant" before the order is READY, Then the app shows "Food not ready – expected in X min" calculated from the restaurant's food-ready time.
- **AC-039-05** *(v1.5 – UAT, UDEF-02)* Given an assigned order, When the rider opens the drop details, Then the full delivery address is shown, **including the landmark** the customer saved (US-002); the customer's phone number is never shown (BRU-40). *Reason: the CHG-06 deferral relies on the landmark field as the workaround for delivery instructions.*

**US-040 – OTP delivery**
- **AC-040-01** Given the correct customer OTP, When entered, Then the order is DELIVERED and the rider's earnings update.
- **AC-040-02** Given 3 wrong OTP entries, Then the rider sees "Call Ops for help" and Ops can override with a mandatory reason (BRU-19).

**US-041 – COD cash**
- **AC-041-01** Given a COD order, Then the amount to collect is shown before the Deliver step; the rider confirms collection.
- **AC-041-02** Given cash-in-hand reaches *₹2,000*, Then the rider receives no COD offers until Finance records a deposit (BRU-32).

**US-042 – Earnings** (checklist)
- [ ] Earnings per order, today, this week; payout history with dates and amounts.
- [ ] Totals match Finance payout statements exactly.

**US-043 – Hindi** (checklist)
- [ ] Language switch in settings; all rider screens, offers and notifications available in Hindi; reviewed by a native speaker (NFR-LOC-02).

**US-044 – SOS**
- **AC-044-01** Given the rider presses and holds SOS for 2 s, Then Ops receives a critical alert with the rider's live location and active order within 10 s.

**US-065 – Wait compensation** – *criteria to be written after decision D-09.*

## EP-11 Dispatch

**US-045 – Prep-time-aware dispatch**
- **AC-045-01** Given acceptance at 19:00 with prep 20 min and rider travel time 6 min, Then search starts at 19:12 ± 1 min (FRT 19:20 − 6 − buffer 2).
- **AC-045-02** Given prep 5 min and rider travel 9 min, Then search starts immediately.
- **AC-045-03** Given "Food ready" is tapped at 19:08, Then search starts immediately if it hasn't already.

**US-046 – Nearest eligible rider**
- **AC-046-01** Given riders A (4 min away), B (2 min away, on a trip), C (3 min away, online), Then the offer goes first to C.
- **AC-046-02** Given a COD order and rider C has cash-in-hand ≥ limit, Then C is skipped.
- **AC-046-03** Given C declines, Then the offer goes to A; C is not re-offered this order for 10 min.
- **AC-046-04** Given the maps travel-time call fails, Then ranking uses straight-line distance × *1.4* (BRU-16) and a warning is logged.

**US-047 – Escalation**
- **AC-047-01** Given no acceptance *5 min* after search started, Then the order is flagged on the Ops board with an alert; search continues.
- **AC-047-02** Given the order has been READY for *15 min* with no rider, Then Ops is prompted to cancel; on confirm, the customer gets 100% refund and the restaurant is still paid (BRU-25).

## EP-12 Admin & Operations

**US-048 – Admin roles** (checklist)
- [ ] Roles: Super admin, Ops, Finance, Support; menu items and APIs restricted by role.
- [ ] Admin session times out after *30 min* idle.

**US-049 – Restaurant onboarding by Ops** (checklist)
- [ ] Ops creates restaurant, enters details and documents, marks each document Verified / Rejected.
- [ ] "Go live" is enabled only when all BRU-33 checks are Verified.

**US-050 – Rider verification** (checklist)
- [ ] Ops verifies documents and records orientation date; rider can go online only when both are complete.

**US-051 – Live order board**
- **AC-051-01** Given an order PLACED for > *2 min* without acceptance, Then it is flagged red "Not accepted".
- **AC-051-02** Given an order with no rider *5 min* after search start, Then flagged "No rider".
- **AC-051-03** Given an order's current ETA later than the original by > 10 min, Then flagged "Late".
- **AC-051-04** Board refreshes automatically (≤ 10 s) and can be filtered by flag and status.

**US-052 – Manual assignment** (checklist)
- [ ] Ops can assign any eligible rider; reassigning notifies both riders; action logged with reason.

**US-053 – Cancel with cause**
- **AC-053-01** Given Ops cancels with cause "No rider available" on a READY order, Then BRU-25 applies: 100% refund, restaurant paid, cost bearer = FoodFlow.
- **AC-053-02** A cause code is mandatory; each code maps to exactly one rule.
- **AC-053-03** *(v1.3)* Given Ops cancels a PICKED_UP order with cause "Incident after pickup", Then the customer is refunded 100%, the restaurant is still paid and cost bearer = FoodFlow (BRU-26).
- **AC-053-04** *(v1.3)* Given the rider has waited *10 min* and logged 2 call attempts, When Ops marks the order undeliverable, Then a prepaid order gets no refund and a COD order follows BRU-31; before those conditions the action is disabled (BRU-41).

**US-054 – Refunds & customer exceptions**
- **AC-054-01** Given a ₹250 item-level refund, When a Support agent approves, Then it is issued.
- **AC-054-02** Given a ₹350 refund, When Support submits, Then it waits for Ops/Finance approval (BRU-28).
- **AC-054-03** Given a COD order refund, Then the agent must capture UPI/bank details and the refund is queued for Finance (BRU-29).
- **AC-054-04** Support can re-enable COD for a customer only with a reason (FR-ADM-18).
- **AC-054-05** *(v1.2)* Given a gateway refund fails *3* times within 24 h, Then it moves to the Finance manual-refund queue, the customer is notified, and the refund status shows "Being processed by our team" (BRU-47).

**US-055 – Configuration**
- **AC-055-01** Given Finance changes delivery fee slab 1 from ₹20 to ₹15, Then new carts use ₹15 immediately, orders already placed are unchanged, and the change is audit-logged.
- **AC-055-02** Given an out-of-range value (e.g., accept timeout 20 s), Then the change is rejected with the allowed range.
- **AC-055-03** Given an Ops user, Then fee and commission parameters are read-only.
- **AC-055-04** Given a new zone polygon is created and activated, Then addresses inside it become serviceable without a release (NFR-SCAL-01).

**US-056 – Event logging**
- **AC-056-01** For a completed order, the event log contains timestamps for: checkout start, payment success, placed, accepted, dispatch start, each offer + response, rider arrived, food ready, picked up, delivered, rating.
- **AC-056-02** From UAT data, KPI-01 – KPI-12 can each be calculated by query.

**US-057 – Payout & COD reconciliation**
- **AC-057-01** Given a week of orders, When Finance exports the restaurant statement, Then net = gross − commission/fee − attributable refunds − statutory deductions, and the total equals the sum of order lines.
- **AC-057-02** Given a rider collected ₹1,450 COD and deposited ₹1,450, Then reconciliation variance = ₹0; given ₹1,400 deposited, Then a ₹50 variance is flagged for that rider.
- **AC-057-03** *(v1.2)* Given refunds in the manual-refund queue, Then Finance can record the bank/UPI reference and the refund is marked complete; items open longer than *3* working days are flagged (BRU-47).
- **AC-057-04** *(v1.3)* Given the payout schedule (restaurants weekly Mon–Sun paid Wed; riders Mon/Thu), Then statements are generated for exactly those cycles, and a schedule change in configuration applies from the next cycle only (BRU-39).

**US-058 – GST invoice**
- **AC-058-01** Given a delivered order, Then an invoice with a unique sequential number, FoodFlow GSTIN, tax lines per configured rate table and customer-facing totals is generated and downloadable by the customer.
- **AC-058-02** Invoice totals equal the amount paid.

**US-059 – Audit log** (checklist)
- [ ] Every admin create/update/delete, refund, override and configuration change records user, time, before value, after value, reason.
- [ ] Audit entries cannot be edited or deleted through the application.

**US-060 – KPI dashboard** (checklist)
- [ ] Shows KPI-01 – KPI-12 by day and week with the formula tooltip from FF-OBJ-001.

## EP-13 Platform Services & Integrations

**US-061 – SMS (DLT)** (checklist)
- [ ] OTP and critical SMS use approved DLT templates and sender ID; delivery receipts logged.

**US-062 – Push** (checklist)
- [ ] Push delivered to customer app, rider app and dashboard; critical customer events also sent by SMS; rider offers retried if no receipt in 5 s.

**US-063 – Masked calling**
- **AC-063-01** Given an active order, When the rider taps "Call customer", Then the call connects via a virtual number and neither party sees the other's real number.
- **AC-063-02** Given the order was delivered more than *1 h* ago, Then the virtual number no longer connects.

**US-064 – Maps** (checklist)
- [ ] Geocoding, travel time and map display work for addresses in the zone.
- [ ] Maps calls per order ≤ 15 on average in test (NFR-PERF-05).
- [ ] Fallback to straight-line estimate when the service fails (BRU-16).

---
**Totals (v1.5):** 133 numbered criteria – AC-039-05 added from UAT. **Totals (v1.3):** 66 stories · 132 numbered criteria (5 added from FF-PM-009; 6 added in Phase 7 for rules without criteria) (mostly Given-When-Then; AC-006-02 moved to AC-066-01) for 43 stories · checklist criteria for 22 stories · US-065 pending decision D-09.
