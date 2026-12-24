# Business Rules Catalogue

| Document Control | |
|---|---|
| Document ID | FF-BRC-001 |
| Version | 1.6 – deep-audit corrections, 24-Dec-2026: offline threshold from DQ-23 (QI-37). Before that: v1.5 – BRU-22 cost bearer (D-16), new BRU-49 COD variance (D-14), BRU-10 and BRU-45 launch values (TBD-02, TBD-01), all 25-Feb. v1.4: BRU-47 per refund (DQ-25) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Priya Nair (Finance), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 4); revised Week 5 |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval; v1.1 additions approved at Gate 5 (15-Dec-2026); v1.2 change approved at Gate 6 (15-Dec-2026); v1.3 changes approved at Gate 7 (15-Dec-2026); v1.4 change approved at Gate 9 (15-Dec-2026); v1.5 changes approved at Gate 11 (15-Dec-2026) |

The single authoritative list of business rules. It extends **FF-BRD-001 §10** (BRU-01 – BRU-40, approved at Gate 3) with five rules identified during SRS analysis (BRU-41 – BRU-45), plus two found during process modelling (BRU-46 – BRU-47, FF-PM-009). The BRD states *what* each rule is. This catalogue adds **rule type, configuration parameter, owner and where it's implemented**, so rules can be changed safely.

## 1. Rule Types Used
| Type | Meaning | Example |
|---|---|---|
| **Constraint** | Something that must or must not happen | BRU-01 single-restaurant cart |
| **Computation** | How a value is calculated | BRU-44 ETA |
| **Action enabler** | When X happens, do Y | BRU-08 auto-cancel on timeout |
| **Inference** | If conditions are true, conclude a fact | BRU-12 eligible rider |
| **Policy (cost allocation)** | Who bears a cost | BRU-25 FoodFlow pays when no rider |

## 2. Catalogue

| ID | Short name | Rule (summary) | Type | Config parameter (default) | Owner | Stories |
|---|---|---|---|---|---|---|
| BRU-01 | Single-restaurant cart | Cart holds items from one restaurant | Constraint | – | Product | US-009 |
| BRU-02 | Minimum order value | Order total must meet minimum | Constraint | `order.min_value` (₹99) | Finance | US-010 |
| BRU-03 | Deliverability | Restaurant shown only if address in zone and within radius | Inference | `zone.polygon`, `restaurant.delivery_radius_km` (5) | Ops | US-002, US-005 |
| BRU-04 | Delivery fee slabs | Fee by road distance | Computation | `fee.delivery_slabs` (≤3 km ₹20; 3–5 km ₹30) | Finance | US-010 |
| BRU-05 | Platform fee | Fixed fee, separate bill line | Computation | `fee.platform` (₹5) | Finance | US-010 |
| BRU-06 | No price parity / exclusivity | Restaurants set own prices; no parity or exclusivity obligations | Constraint (contractual) | – | Sponsor + Legal | – (contract) |
| BRU-07 | Prep extension | Prep time can be extended once per order | Constraint | `order.prep_extension_max_min` (10) | Ops | US-031 |
| BRU-08 | Acceptance timeout | Unaccepted order auto-cancelled with full refund. *(v1.3)* Timer runs from PLACED in server time; Ops alerted at 120 s if no acknowledgement (DQ-03) | Action enabler | `order.accept_timeout_sec` (180) | Ops | US-030 |
| BRU-09 | Pause auto-resume | Paused store resumes at chosen time | Action enabler | `store.max_pause_min` (120) | Ops | US-028 |
| BRU-10 | Restaurant cancellation penalty | > N restaurant-caused cancellations/week → penalty + review | Policy | `restaurant.cancel_threshold_week` (3); `restaurant.cancel_penalty` (₹0 in pilot – TBD-02 closed 25-Feb) | Ops + Finance | US-053, US-057 |
| BRU-11 | Acceptance-rate review | Weekly acceptance rate below threshold → Ops review | Action enabler | `restaurant.min_accept_rate` (80%) | Ops | US-051 |
| BRU-12 | Eligible rider | Verified, oriented, online, not on trip, under cash limit for COD. *(v1.6)* A rider counts as offline after 45 s without a heartbeat (DQ-23) | Inference | `rider.offline_after_sec` (45) | Ops | US-046 |
| BRU-13 | Offer timeout | Rider has fixed time to respond | Constraint | `dispatch.offer_timeout_sec` (30) | Ops | US-038, US-046 |
| BRU-14 | No decline penalty | Declines carry no penalty during pilot | Policy | – | Ops | US-038 |
| BRU-15 | Dispatch timing | Search starts at FRT − travel time − buffer | Computation | `dispatch.buffer_min` (2) | Ops | US-045 |
| BRU-16 | "Nearest" definition | Shortest travel time; straight-line fallback | Computation | `maps.fallback_road_factor` (1.4) | CTO + Ops | US-046 |
| BRU-17 | Ops escalation | No acceptance within N min → alert Ops | Action enabler | `dispatch.escalate_after_min` (5) | Ops | US-047 |
| BRU-18 | One order per rider | No batching in MVP | Constraint | – | Ops | US-046 |
| BRU-19 | Delivery proof | Delivered only with valid OTP or Ops override + reason. *(v1.2)* Delivery OTP is a 4-digit code generated per order, shown to the customer after pickup, valid until delivery; 3 wrong entries → Ops assistance (FB-07) | Constraint | `delivery.otp_length` (4); `delivery.otp_max_attempts` (3) | Ops | US-018, US-040 |
| BRU-20 | Cancel before acceptance | Customer → 100% refund | Policy | – | Finance | US-019 |
| BRU-21 | Timeout cancellation | System → 100% refund; counts against restaurant | Policy | – | Finance | US-030 |
| BRU-22 | Grace-period cancellation | Customer within grace → 100% refund. *(v1.5, D-16)* If the restaurant had already accepted, the restaurant is paid for the order and **FoodFlow bears the cost** during the pilot; cost tracked weekly and reviewed after 4 pilot weeks | Policy | `order.cancel_grace_sec` (60); `cancel.grace_cost_bearer` (FOODFLOW) | Finance | US-019 |
| BRU-23 | Late customer cancellation | After grace → 0% unless CS override with reason | Policy | – | Finance + CS | US-019, US-054 |
| BRU-24 | Restaurant cancellation | 100% refund; restaurant bears cost | Policy | – | Finance | US-030, US-053 |
| BRU-25 | No rider found | Ready 15 min, no rider → cancel, 100% refund; restaurant paid; FoodFlow bears cost | Policy | `dispatch.ready_no_rider_cancel_min` (15) | Finance + Ops | US-047 |
| BRU-26 | Undelivered after pickup | 100% refund; restaurant paid; FoodFlow bears cost (rider recovery TBD) | Policy | – | Finance + Ops | US-053 |
| BRU-27 | Payment failure | Debit without order → automatic full reversal | Action enabler | – | Finance | US-014 |
| BRU-28 | Item-level complaint | Item-level refund within 24 h; CS limit | Policy | `refund.cs_limit` (₹300); `issue.report_window_h` (24) | Finance + CS | US-020, US-054 |
| BRU-29 | Refund method | Refund to source; COD via UPI/bank transfer | Constraint | – | Finance | US-021, US-054 |
| BRU-30 | COD cap | COD only if order ≤ cap. *(v1.3)* Cap applies to the final amount payable, after discount, taxes and rounding (DQ-02) | Constraint | `cod.max_order_value` (₹800) | Finance | US-013 |
| BRU-31 | COD refusal | Refused COD: FoodFlow bears cost, restaurant paid; customer COD disabled after N refusals | Policy | `cod.refusals_to_disable` (1) | Finance + CS | US-013, US-054 |
| BRU-32 | Rider cash limit | No COD offers above cash-in-hand limit; daily UPI deposit | Constraint | `cod.rider_cash_limit` (₹2,000) | Finance | US-041, US-057 |
| BRU-33 | Restaurant go-live | FSSAI, PAN, GST (if applicable), bank, agreement, ≥ 1 menu category | Constraint | – | Ops + Finance | US-049, US-035 |
| BRU-34 | Rider go-live | Age ≥ 18, ID, licence, RC, bank, agreement, orientation | Constraint | – | Ops | US-036, US-050 |
| BRU-35 | Pricing change notice | ≥ 15 days' notice to restaurants | Constraint | `pricing.notice_days` (15) | Finance + Legal | US-055 |
| BRU-36 | Rating eligibility | Only the ordering customer, once, within 48 h; "New" until ≥ 10 ratings | Constraint | `rating.window_h` (48); `rating.min_count_display` (10) | Product | US-022 |
| BRU-37 | Rating integrity | Ratings not edited/removed except abuse (logged) | Constraint | – | CS | US-034 |
| BRU-38 | Promo code | One per order; FoodFlow-funded; daily budget cap | Constraint | `promo.daily_budget` (TBD-06) | Finance + Marketing | US-011 |
| BRU-39 | Payout cycles | Restaurants weekly (Mon–Sun, paid Wed); riders twice weekly (Mon/Thu) | Policy | `payout.restaurant_schedule`; `payout.rider_schedule` | Finance | US-033, US-042, US-057 |
| BRU-40 | Customer number privacy | Phone never shown to restaurant/rider; first name only | Constraint | – | Legal + Product | US-063 |
| **BRU-41** *(new)* | Customer unreachable | Rider waits at drop for N min and attempts contact twice (masked call or support relay). Then Ops may mark undeliverable. Prepaid: no refund. COD: BRU-31 applies. Food returned or disposed per Ops SOP. **Legal to confirm fairness wording (CR-05).** | Policy | `delivery.unreachable_wait_min` (10) | Ops + Legal | US-039, US-053 |
| **BRU-42** *(new)* | OTP rules | 6-digit OTP valid 5 min; resend after 30 s; lock 15 min after 5 wrong attempts; ≤ 5 requests per number per hour | Constraint | `otp.ttl_sec` (300); `otp.max_attempts` (5); `otp.lock_min` (15) | CTO | US-001, US-061 |
| **BRU-43** *(new)* | Session lifetime | Customer & rider stay logged in until logout or 90 days idle; restaurant staff 12 h; admin 30 min idle | Constraint | `session.*` | CTO | US-001, US-024, US-048 |
| **BRU-44** *(new)* | ETA | ETA formula in FF-SRS-001 §5.3; customer notified if ETA slips > threshold | Computation | `eta.handover_buffer_min` (3); `eta.notify_slip_min` (10); `eta.recalc_interval_sec` (120) | Ops | US-017 |
| **BRU-45** *(new)* | Bill computation | Bill lines and rounding per FF-SRS-001 §5.1; amount charged = amount displayed | Computation | `tax.rate_table` (5 % / 18 % – TBD-01 closed 23-Feb) | Finance | US-010, US-058 |
| **BRU-46** *(new v1.1)* | Address after payment | Customer cannot edit the delivery address after payment. Before pickup they may cancel (BRU-20/22/23) or contact support. Ops address edit is CRC-02 (R1.1) | Constraint | – | Ops + Product | US-019, US-053 |
| **BRU-47** *(new v1.1)* | Refund failure fallback | Gateway refund retried automatically; after N failures **of the same refund** within 24 h *(v1.4, DQ-25)*, moved to Finance queue and paid by bank/UPI transfer within 3 working days; customer notified | Action enabler | `refund.max_auto_retries` (3); `refund.manual_sla_days` (3) | Finance | US-054, US-057 |
| **BRU-48** *(new v1.3)* | Last-order buffer | A restaurant closing within N min shows "Closes soon" and accepts no new checkout, so orders are never placed that the kitchen cannot complete before closing (DQ-07) | Constraint | `store.last_order_buffer_min` (20) | Ops | US-005, US-009 |
| **BRU-49** *(new v1.5, D-14)* | COD variance treatment | When a rider's deposit is less than the cash collected, the variance is flagged per rider (AC-057-02), the rider is shown it and acknowledges it, and **only the variance** is deducted from the next payout. A payout is never withheld in full. A disputed variance goes to Ops review before any deduction | Policy | – (Finance payout procedure; no system parameter) | Finance | US-041, US-057 |

## 3. Configuration Governance
| Rule | Requirement |
|---|---|
| Who can change | Ops parameters: Ops role; fees/commission/tax/COD/payout: Finance role; session/OTP: Super admin (US-048) |
| Audit | Every change logged with before/after value, user, time, reason (US-059) |
| Validation | Each parameter has an allowed range, e.g., `order.accept_timeout_sec` 60–600; `cod.max_order_value` 0–5,000. Out-of-range values rejected |
| Effective time | Immediate for new orders; never changes an order already placed |
| Notice | Changes to commission or fees follow BRU-35 |
| Payout approval *(v1.1)* | Maker-checker: payout and manual-refund files prepared by a Finance executive and approved by a different Finance user before bank export (G-PM-05) |

## 4. Why a Catalogue Matters (BA note)
Rules change far more often than features. If "3 minutes" is buried in code, every policy tweak becomes a development task and a release. FoodFlow's objective BO-07b (open new zones by configuration) is impossible unless rules are catalogued and configurable.
