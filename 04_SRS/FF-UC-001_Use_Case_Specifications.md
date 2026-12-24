# Use Case Specifications

| Document Control | |
|---|---|
| Document ID | FF-UC-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: UC-09, UC-12 (QI-10, 23). Before that: v1.0 Approved at Gate 4 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 4) |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval |

Use cases describe **end-to-end interactions** between an actor and the system, including what goes wrong. User stories slice the work for sprints; use cases keep the whole journey coherent. Use case diagrams follow in Phase 5.

**Format:** fully-dressed (Cockburn style), simplified. **MF** = main flow · **AF** = alternate flow · **EF** = exception flow.

## Use Case Index
| UC | Name | Primary actor | Stories |
|---|---|---|---|
| UC-01 | Register / log in | Customer, restaurant user, rider | US-001–004, 024, 036, 061 |
| UC-02 | Discover and select a restaurant | Customer | US-005–008 |
| UC-03 | Place and pay for an order | Customer | US-009–014, 023 |
| UC-04 | Process an order (restaurant) | Restaurant staff | US-029–032 |
| UC-05 | Assign a rider (dispatch) | System; Ops executive | US-037, 038, 045–047, 052 |
| UC-06 | Deliver and track an order | Rider; customer | US-015–018, 039–041, 044, 063 |
| UC-07 | Cancel an order | Customer; Ops/support | US-019, 053 |
| UC-08 | Report an issue and get a refund | Customer; support agent | US-020, 021, 054 |
| UC-09 | Manage menu and store | Restaurant owner/staff | US-025–028 |
| UC-10 | Rate an order | Customer | US-022, 034 |
| UC-11 | Operate and configure the platform | Ops / Finance / Super admin | US-035, 048–051, 055, 056, 059, 060 |
| UC-12 | Settle payouts and reconcile | Finance executive | US-033, 042, 057, 058, 065 |

---

## UC-01 Register / Log In
| Field | Detail |
|---|---|
| Actors | Primary: customer (also restaurant user, rider). Secondary: SMS provider |
| Trigger | User opens the app/dashboard without a valid session |
| Preconditions | App installed (customer/rider) or dashboard URL opened; network available |
| Postconditions (success) | User authenticated; session created (BRU-43); first-time customer has given consent |
| MF | 1. User enters mobile number. 2. System validates format and rate limit (BRU-42), sends OTP. 3. User enters OTP. 4. System verifies OTP. 5. **First-time customer:** system shows terms, privacy notice and grievance contact; customer accepts (FR-CUS-27, 29). 6. System creates session and opens Home (customer: asks for location – UC-02 step 1). |
| AF1 – Rider first login | At 5, rider sees profile with status "Pending verification – visit orientation"; Ops captures KYC at orientation (US-050, D-13); rider cannot go online until verified and oriented (BRU-34). |
| AF2 – Restaurant staff | At 6, role "Staff" sees order screens only (FR-RES-01). |
| EF1 – Wrong OTP | System shows remaining attempts; after 5 failures locks for 15 min (BRU-42). |
| EF2 – OTP not received | "Resend" enabled after 30 s. |
| EF3 – SMS provider down | System shows "We can't send codes right now, please retry in a few minutes"; Ops alerted (NFR-OBS-01). |
| Business rules | BRU-42, BRU-43, BRU-34 |
| NFRs | SEC-04, SEC-06, PRIV-01 |
| Frequency | High (every new device / session expiry) |

## UC-02 Discover and Select a Restaurant
| Field | Detail |
|---|---|
| Actor | Customer · Secondary: Maps |
| Trigger | Customer on Home |
| Preconditions | Logged in |
| Postconditions | Customer is viewing a deliverable restaurant's menu |
| MF | 1. System gets location (permission) or saved address; customer confirms pin and address details. 2. System checks zone and radius (BRU-03). 3. System lists open, deliverable restaurants with ETA, rating, cuisine, veg flag (FR-CUS-06). 4. Customer searches (FR-CUS-07) and/or applies filters (FR-CUS-08). 5. Customer selects a restaurant. 6. System shows menu by category with prices, markers, availability and FSSAI number (FR-CUS-09, 10, 28). |
| AF1 – Saved address | At 1, customer picks a saved address (US-003). |
| AF2 – No results | At 4, system shows "No matches" with suggestion to clear filters. |
| EF1 – Out of zone | At 2, system shows "We don't deliver here yet" and lets customer change address (FR-CUS-05). |
| EF2 – Location permission denied | Customer types address; pin placed by geocoding. |
| EF3 – Restaurant closes while browsing | Menu shows "Closed now"; add-to-cart disabled. |
| Rules / NFRs | BRU-03 · PERF-01, PERF-02 |

## UC-03 Place and Pay for an Order
| Field | Detail |
|---|---|
| Actor | Customer · Secondary: Payment gateway |
| Trigger | Customer taps "Add" on a menu item |
| Preconditions | UC-02 completed; restaurant open |
| Postconditions (success) | Order in state PLACED; restaurant alerted; confirmation shown with order ID |
| MF | 1. Customer adds items, chooses customisations. 2. System keeps cart to one restaurant (BRU-01). 3. Customer opens cart; system shows itemised bill (BRU-45). 4. Customer optionally applies promo code (US-011). 5. Customer selects online payment. 6. System creates order (PAYMENT_PENDING) and gateway payment with idempotency key. 7. Customer completes payment in gateway checkout. 8. Gateway sends success webhook; system verifies signature and amount → PLACED (T1). 9. System shows confirmation and notifies restaurant. |
| AF1 – COD | At 5, if eligible (BRU-30, BRU-31) customer selects COD → order PLACED directly. |
| AF2 – Different restaurant | At 1, adding an item from another restaurant asks "Replace cart?" (FR-CUS-11). |
| AF3 – Reorder | Starts from order history; unavailable items are listed and skipped (US-023). |
| EF1 – Payment failed / cancelled | At 7–8, order → PAYMENT_FAILED; customer may retry with a new attempt; cart preserved. |
| EF2 – Debited but no confirmation | Webhook missing → system polls at 2 min; if confirmed, proceed to 8; if unresolved by 15 min → PAYMENT_FAILED + automatic reversal (BRU-27, NFR-REL-04). |
| EF3 – Price/availability changed during checkout | System recalculates bill and requires re-confirmation (SRS §5.1). |
| EF4 – Below minimum order value | Pay disabled; message shows shortfall (BRU-02). |
| EF5 – Invalid promo | Reason shown (expired, budget exhausted, not eligible). |
| Rules / NFRs | BRU-01, 02, 04, 05, 27, 30, 31, 38, 45 · REL-01, REL-04, SEC-03, USA-01 |

## UC-04 Process an Order (Restaurant)
| Field | Detail |
|---|---|
| Actor | Restaurant staff · Secondary: Dispatch (system) |
| Trigger | Order enters PLACED |
| Preconditions | Restaurant open; staff logged in; browser audio allowed |
| Postconditions | Order READY (success) or CANCELLED (rejection/timeout) |
| MF | 1. System plays repeating alert and shows order in "New" (FR-RES-06). 2. Staff acknowledges and reviews items. 3. Staff accepts and selects prep time (FR-RES-07) → ACCEPTED (T3). 4. System computes FRT and dispatch time; notifies customer. 5. Staff prepares food. 6. Staff marks "Food ready" (FR-RES-09) → READY (T5). |
| AF1 – Extend prep | At 5, staff extends once by 5 or 10 min (BRU-07); ETA and dispatch recalculated. |
| AF2 – Item unavailable after acceptance | Staff flags item (US-032); customer chooses remove item (partial refund) or cancel (full refund). |
| EF1 – Reject | At 3, staff rejects with reason → CANCELLED, full refund (BRU-24); counts toward BRU-10. |
| EF2 – No response | No acceptance in 180 s → auto-cancel, full refund (BRU-08, BRU-21). |
| EF3 – Dashboard offline | Orders queue on server; Ops board flags "not acknowledged 2 min"; Ops phones the restaurant. |
| Rules / NFRs | BRU-07, 08, 10, 21, 24 · PERF-03, USA-03 |

## UC-05 Assign a Rider (Dispatch)
| Field | Detail |
|---|---|
| Actors | System (primary); rider; Ops executive |
| Trigger | dispatch_at reached for an ACCEPTED/READY order (SRS §5.2) |
| Preconditions | Order ACCEPTED or READY with no assigned rider |
| Postconditions | A rider has accepted the order, or Ops has been alerted |
| MF | 1. System finds eligible riders (BRU-12) within radius, ranked by travel time (BRU-16). 2. System sends offer to the best rider showing pickup distance, drop distance and earnings, with 30 s timer (FR-RID-04). 3. Rider accepts. 4. System assigns rider, notifies customer and restaurant. |
| AF1 – Decline / timeout | At 3, system offers to next candidate (FR-DSP-03). |
| AF2 – Prep extended or food ready early | Dispatch time recalculated (FR-DSP-05). |
| AF3 – Manual assignment | Ops assigns or reassigns a rider from the board (US-052). |
| EF1 – No acceptance in 5 min | Ops alerted; search continues (BRU-17). |
| EF2 – Ready 15 min, no rider | Ops prompted to cancel; full refund; restaurant paid (BRU-25). |
| EF3 – Assigned rider goes offline | Order returns to search; Ops flagged. |
| Rules / NFRs | BRU-12 – 18, 25 · PERF-04, REL-02 |

## UC-06 Deliver and Track an Order
| Field | Detail |
|---|---|
| Actors | Rider (primary); customer · Secondary: Maps, masked calling |
| Trigger | Rider accepts an offer |
| Preconditions | Order assigned |
| Postconditions | Order DELIVERED (or CANCELLED via Ops) |
| MF | 1. Rider navigates to restaurant (Google Maps hand-off) and taps "Arrived". 2. Rider collects food, taps "Picked up" within geofence → PICKED_UP (T7). 3. Customer sees live rider location and OTP; ETA updated (BRU-44). 4. Rider navigates to customer, taps "Arrived". 5. Customer gives OTP; rider enters it → DELIVERED (T9). 6. Customer is prompted to rate; rider sees earnings. |
| AF1 – COD | At 5, rider collects amount shown, confirms; cash-in-hand updated (US-041). |
| AF2 – Address unclear | Rider calls customer via masked number or support relay (US-063). |
| AF3 – ETA slips > 10 min | Customer notified with new ETA (FR-CUS-19). |
| EF1 – Customer unreachable | BRU-41: wait 10 min, 2 contact attempts, Ops decides. |
| EF2 – Wrong OTP | Rider may retry; after 3 failures, call Ops for override (BRU-19). |
| EF3 – Rider emergency | SOS → Ops critical alert with location (US-044); Ops reassigns or cancels (BRU-26). |
| EF4 – COD refused | Ops cancels; BRU-31 applies. |
| Rules / NFRs | BRU-19, 26, 31, 41, 44 · REL-02, REL-03, PRIV-02, EFF-01 |

## UC-07 Cancel an Order
| Field | Detail |
|---|---|
| Actors | Customer (primary); Ops/support executive |
| Trigger | Customer taps "Cancel order", or Ops cancels from the board |
| Preconditions | Order not DELIVERED / CANCELLED |
| Postconditions | Order CANCELLED with cause code, refund decision and cost bearer recorded |
| MF (customer) | 1. Customer taps Cancel. 2. System determines stage and applicable rule (BRU-20/22/23) and shows refund amount. 3. Customer confirms. 4. System cancels, initiates refund (SRS §5.4), notifies restaurant and rider (if assigned). |
| AF1 – After grace | At 2, system shows ₹0 refund and "Contact support" option; support may override (BRU-23). |
| AF2 – Ops-initiated | Ops selects cause code mapped to a rule (FR-ADM-06); system applies the rule. |
| EF1 – Order picked up | Customer cancel button hidden; only support can act. |
| EF2 – Refund API failure | Refund marked "Failed – retrying"; Finance alerted; retried automatically. |
| Rules | BRU-20 – 26, 29 |

## UC-08 Report an Issue and Get a Refund
| Field | Detail |
|---|---|
| Actors | Customer; support agent |
| Trigger | Customer taps "Report an issue" on a delivered order |
| Preconditions | Within 24 h of delivery (BRU-28) |
| Postconditions | Issue resolved: refund issued, rejected with reason, or escalated |
| MF | 1. Customer selects issue type and affected items, adds optional photo and comment. 2. System creates issue linked to order (FR-ADM-14). 3. Support reviews and approves item-level refund within ₹300 limit. 4. System initiates refund and shows status to customer (FR-CUS-22). |
| AF1 – Above limit | Ops/Finance approval required (FR-ADM-07). |
| AF2 – COD order | Support collects UPI/bank details; Finance pays (BRU-29). |
| EF1 – Outside 24 h | "Report" disabled; customer directed to grievance contact (FR-CUS-29). |
| Rules | BRU-28, 29 |

## UC-09 Manage Menu and Store
| Field | Detail |
|---|---|
| Actors | Restaurant owner (menu, prices); staff (availability, store status) |
| Trigger | Owner/staff opens Menu or Store settings |
| MF | 1. Ops loads categories, items and add-ons by CSV import; the Owner edits names, prices, descriptions, veg flag, stock and photos (D-15). Packaging charge: R1.1. 2. System validates (price > 0, required fields) and publishes; customers see changes within 10 s (BR-11). 3. Staff toggles item availability or store Open / Closed / Paused (BRU-09). |
| EF1 – Staff attempts price change | Action not available to Staff role (FR-RES-01). |
| EF2 – Item in active carts goes out of stock | Customers re-validated at checkout (UC-03 EF3). |

## UC-10 Rate an Order
| Field | Detail |
|---|---|
| Actor | Customer |
| Trigger | Order DELIVERED; rating prompt or order history |
| MF | 1. Customer gives restaurant rating (1–5) and delivery rating (1–5), optional comment. 2. System stores and attributes them (BRU-36); restaurant average updates; restaurant sees rating (US-034). |
| EF1 – Window passed | Rating disabled after 48 h. |
| EF2 – Abusive comment | Support hides it; action logged (BRU-37). |

## UC-11 Operate and Configure the Platform
| Field | Detail |
|---|---|
| Actors | Ops executive, Finance executive, super admin |
| MF (live operations) | 1. Ops monitors live board; flags show orders not accepted in 2 min, no rider in 5 min, late vs ETA (FR-ADM-04). 2. Ops opens a flagged order and acts: call, reassign (UC-05 AF3), cancel (UC-07 AF2). |
| AF1 – Onboarding | Ops creates restaurant (or reviews self-registration – US-035), records documents, verifies (BRU-33); verifies riders and records orientation (BRU-34). |
| AF2 – Configuration | Authorised user changes a parameter; system validates range, logs before/after (FF-BRC-001 §3). |
| AF3 – KPI review | Sponsor/Ops views KPI dashboard (Should) or KPI extract. |
| EF1 – Unauthorised action | Hidden or blocked per role (FR-ADM-01); attempt logged. |

## UC-12 Settle Payouts and Reconcile
| Field | Detail |
|---|---|
| Actor | Finance executive |
| Trigger | Payout schedule (BRU-39) or daily COD reconciliation |
| MF | 1. Finance generates restaurant (weekly) or rider (twice weekly) statements. 2. System computes gross, commission/fee, refunds attributable, statutory deductions, net. 3. Finance exports bank file and pays manually. 4. Finance marks payout paid; restaurants/riders see it (US-033, US-042). 5. Daily: Finance records rider COD deposits and reviews variances (US-057). |
| EF1 – Variance in COD | Shortfall flagged; after the rider acknowledges it, only the shortfall is deducted from the next payout (BRU-49). COD offers stop only when cash-in-hand reaches the limit (BRU-32). |
| EF2 – Disputed statement | Logged as issue; Finance adjusts in next cycle with note. |
| Rules | BRU-32, 39 · CR-02, CR-03 |
