# Business Requirement Register

| Document Control | |
|---|---|
| Document ID | FF-BRR-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: objective links (QI-25). Before that: v1.0 Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated); Neha Kapoor (CTO – effort sizing, fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 (project calendar: Week 2) |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

**Business requirement (BR)** = *what* the business needs, and why, independent of the solution. Functional requirements (FF-FRC-001) describe *what the system does* to meet it.

**Sources:** MoM-001 kickoff · MoM-002 restaurants · MoM-003 riders · MoM-004 customers · MoM-005 business rules workshop. All are **simulated** (see each MoM).
**Effort (T-shirt, indicative from CTO – simulated):** S = 1 · M = 2 · L = 3 points.

## 1. Register

| BR ID | Business Requirement | Stakeholder | Objective | Source | Priority | Effort |
|---|---|---|---|---|---|---|
| BR-01 | Customers must be able to discover restaurants that are open and deliver to their address | Customer | BO-01 | MoM-001, MoM-004 | **Must** | M |
| BR-02 | Customers must be able to find a restaurant or dish quickly through search and filters | Customer | BO-01 | MoM-004 | **Must** | M |
| BR-03 | Customers must see the complete price breakdown (items, packaging, fees, taxes, discounts) before paying | Customer | BO-01, BO-06 | MoM-004 (C1, 78% importance) | **Must** | S |
| BR-04 | Customers must be able to pay online, or by cash on delivery within business limits | Customer, Finance | BO-04 | MoM-001 Q8, MoM-004 | **Must** | L |
| BR-05 | Customers must see order status and an up-to-date delivery estimate, and be told proactively about delays | Customer | BO-06 | MoM-004 (C2) | **Must** | L |
| BR-06 | Customers must be able to cancel orders under a clear stage-based policy, with automatic refunds where due | Customer, Finance, CS | BO-05 | MoM-005 BRU-01–10 | **Must** | M |
| BR-07 | Customers must be able to report problems with an order and see refund status | Customer, CS | BO-06 | MoM-004 (C4), CS input | **Must** | M |
| BR-08 | Customers must be able to rate the restaurant and the delivery | Customer | BO-06 (KPI-10) | MoM-001 | **Must** | S |
| BR-09 | Customers should be able to reorder from past orders | Customer | BO-06 (KPI-11) | MoM-001 | Should | S |
| BR-10 | Business should be able to run a simple promo code for customer acquisition | Marketing, Sponsor | BO-01 | MoM-001 Q12, D-05 | Should | S |
| BR-11 | Restaurants must be able to manage menu, prices and item availability in real time | Restaurant | BO-02, BO-05 | MoM-002 F-R4 | **Must** | M |
| BR-12 | Restaurants must receive new-order alerts they cannot miss, and accept or reject with a prep time | Restaurant | BO-02 | MoM-002 F-R1, F-R5 | **Must** | M |
| BR-13 | Restaurants must be able to signal food readiness and extend prep time | Restaurant, Rider | BO-03 | MoM-002 F-R6 | **Must** | S |
| BR-14 | Restaurants should see transparent order-level earnings and weekly payout statements in their dashboard | Restaurant | BO-02 | MoM-002 F-R2, F-R10 | Should *(workaround: weekly statement file sent by Finance – BR-26)* | M |
| BR-15 | Restaurants and riders should be able to contact the customer about an active order without seeing personal phone numbers | Restaurant, Rider, Customer | BO-04 | MoM-002 F-R8, MoM-003 F-D9 | Should *(D-10)* | M |
| BR-16 | Restaurants should be able to self-onboard and upload compliance documents | Restaurant, Ops | BO-07b | MoM-002 F-R12 | Should *(Must-have workaround: Ops onboards via admin panel)* | M |
| BR-17 | Riders must see pickup distance, drop distance and earnings before accepting an order | Rider | BO-03 | MoM-003 F-D2 | **Must** | S |
| BR-18 | The platform must assign riders so they arrive close to food-ready time | Rider, Restaurant, Ops | BO-03, BO-04 | MoM-003 F-D1, DH-02 | **Must** | L |
| BR-19 | Riders must update trip status and confirm delivery with a customer OTP | Rider, Customer | BO-04 | MoM-001 | **Must** | M |
| BR-20 | Riders must see earnings per order and payout history | Rider | BO-03 | MoM-003 F-D2, PH-04 | **Must** | S |
| BR-21 | Rider app should be available in Hindi | Rider | BO-03 | MoM-003 F-D6 | Should *(scope addition)* | M |
| BR-22 | The business must control COD cash risk (order cap, refusal block, rider cash limit) | Finance, Rider | BO-07a | MoM-005 BRU-12–15 | **Must** *(if D-03 accepted)* | M |
| BR-23 | Operations must be able to monitor live orders and intervene (reassign, cancel, refund) | Ops, CS | BO-04, BO-05 | MoM-001, MoM-005 | **Must** | L |
| BR-24 | Ops/Finance must configure zone, fees, commission model (% or flat fee), COD and cash limits, without code changes | Ops, Finance | BO-07b | MoM-005 D-07, FF-OBJ-001 | **Must** | M |
| BR-25 | The platform must capture the events needed to calculate KPI-01 to KPI-12 from day 1 | Sponsor, Ops | All BOs | FF-SUCCESS-001 PSC-09 | **Must** | S |
| BR-26 | Finance must generate restaurant and rider payout statements and reconciliation reports (incl. COD and GST data) | Finance | BO-07a | MoM-005 | **Must** | M |
| BR-27 | The platform must meet legal obligations: DPDP consent and data rights, FSSAI details shown for restaurants, GST invoicing as e-commerce operator | Finance, Legal | – (compliance) | MoM-001 Q11, C-04 | **Must** | M |
| BR-28 | Multi-brand restaurants (cloud kitchens) should manage all brands under one login | Restaurant | BO-02 | MoM-002 F-R9 | **Won't (this release)** | L |
| BR-29 | Riders should be compensated for waiting beyond food-ready time | Rider, Finance | BO-03 | MoM-003 F-D1, D-09 | Could *(data capture is covered by BR-25)* | M |
| BR-30 | Customers could tip riders | Customer, Rider | BO-03 | Parking lot | **Won't (this release)** | S |
| BR-31 | Management should have a KPI dashboard in the admin panel | Sponsor, Ops | All BOs | FF-OBJ-001 | Should *(workaround: weekly KPI extract from BR-25 data)* | M |

**Objective links that are indirect (v1.1 note).** BR-20 (earnings), BR-21 (Hindi) and BR-30 (tipping) do not move a BO-03 measure directly. They affect whether riders join and accept offers, which drives rider supply (R-04) and, through it, KPI-05. BR-16 is a Should because Ops onboards restaurants at launch; that Must path is FR-ADM-02 / US-049, traced to BR-27 (verified documents before go-live).

## 2. How vague statements became BRs (worked examples)

| Raw statement (source) | Problem with it | Clarifying questions asked | Resulting BR |
|---|---|---|---|
| "The app should be fast and easy." (Sponsor) | Not testable; mixes NFR and UX | Fast at what? Easy for whom? What does slow cost us? | BR-02 (findability) + NFR-PERF-01/02 + BO-01 conversion target |
| "Riders shouldn't waste time." (Ops) | Solution unclear; no measure | Where is time wasted? How much? Who pays for it? | BR-18 (timed assignment), BR-25 (capture wait time), BR-29 (compensation – Could) |
| "I want to call the customer." (Restaurant RA) | Is a solution (phone call), conflicts with privacy | Why do you need to call? How often? What happens if you can't? | BR-15: *contact without exposing numbers* – need kept, solution left open (D-10) |
| "Refunds should be quick." (CS) | "Quick" undefined; partly outside our control (banks) | Which part do we control? What does the customer need to know? | BR-07 + BRU-16 (initiate ≤ 2 h) + BRU-17 (show bank-stage status) |
| "We need coupons like Swiggy." (Sponsor) | Copies a competitor; unbounded scope | Which business goal? How many coupon types? Who funds them? | BR-10: one simple promo code (Should); full engine deferred |

## 3. Summary by Priority (see FF-PRIO-001 for analysis)
| Priority | Count | Effort points | Share of release effort |
|---|---|---|---|
| Must | 21 | 40 | 74% |
| Should | 7 | 12 | 22% |
| Could | 1 | 2 | 4% |
| Won't (this release) | 2 | (4) | excluded |
