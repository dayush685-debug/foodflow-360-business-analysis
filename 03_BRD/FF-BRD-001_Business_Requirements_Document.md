# Business Requirements Document (BRD)
## FoodFlow – Multi-Vendor Food Delivery Platform: Pilot MVP

| Document Control | |
|---|---|
| Document ID | FF-BRD-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: see §19 (QI-06 to 09, 15). Before that: v1.0 Approved at Gate 3 |
| Classification | Internal – Confidential (case study: fictional company) |
| Document Owner | Ayush Dubey, Business Analyst |
| Reviewers | Senior BA review role (simulated); Karan Malhotra (PM); Neha Kapoor (CTO); Vikram Singh (Ops); Priya Nair (Finance); Meera Joshi (CS) – *fictional* |
| Approver | Arjun Rao, Founder & CEO – Project Sponsor / Product Owner – *fictional* |
| Created | 15-Dec-2026 (project calendar: 28-Dec-2026) |
| Last Revised | 15-Dec-2026 (project calendar: 31-Dec-2026) |
| Approval Status | **Approved – Gate 3 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated); §17 working assumptions accepted |

> **Case-study notice.** FoodFlow is fictional. Stakeholder input in this BRD comes from **simulated** interviews and workshops (FF-MOM-001 to 005) and **synthetic** survey data. Market facts marked [SOURCED] come from dated public reports (FF-COMP-001 §7). Regulatory statements are **to be confirmed by legal/tax advisors** and are not legal advice.

### Revision History
| Version | Date (project calendar) | Author | Summary of change |
|---|---|---|---|
| 0.1 | 28-Dec-2026 | A. Dubey | Skeleton and sections 1–8 from Gate 1–2 baselines |
| 0.5 | 29-Dec-2026 | A. Dubey | Business requirements, business rules, compliance |
| 0.9 | 30-Dec-2026 | A. Dubey | Issued for structured walkthrough (simulated) |
| 1.0 | 31-Dec-2026 | A. Dubey | 14 review comments resolved (FF-BRD-RVW-001); submitted for sign-off |
| 1.1 | 24-Dec-2026 (real date; after closure) | A. Dubey, AI-assisted | Brought up to date with decisions made after Gate 3: release split (D-13), rules BRU-41 – BRU-49 and changed rules (§10.8), KPI-05, KPI-07 and margin corrections. Change list in §19. v1.0 is in Git history (`1700739`) |

### Distribution
Sponsor · PM · CTO · Ops Head · Finance & Compliance · CS Lead · UI/UX Designer · QA Lead · Development team (read-only)

### Reference Documents
| ID | Title | Version |
|---|---|---|
| FF-CHARTER-001 | Project Charter | 1.0 |
| FF-PS-001 | Business Problem Statement | 1.1 |
| FF-OBJ-001 | Business Objectives & KPIs | 1.2 |
| FF-SCOPE-001 | Project Scope Document | 1.1 |
| FF-STK-001 | Stakeholder Register | 1.1 |
| FF-RISK-001 | Risk Register | 1.1 |
| FF-BRR-001 / FF-PRIO-001 | Business Requirement Register / MoSCoW | 1.0 |
| FF-FRC-001 / FF-NFR-001 | Functional / Non-Functional Requirements Collection | 1.0 |
| FF-COMP-001 / FF-GAP-001 | Competitor Analysis / Gap Analysis | 1.0 |
| FF-ACL-001 | Assumptions & Constraints Log | 1.0 |
| FF-MOM-001 – 005 | Discovery minutes (simulated) | 1.0 |

### Glossary
| Term | Meaning |
|---|---|
| AOV | Average order value |
| COD | Cash on delivery |
| Delivery partner / rider | Gig worker who collects and delivers orders |
| Dispatch | Choosing and assigning a rider to an order |
| ETA | Estimated time of arrival of the order at the customer |
| Food-ready time | Time the restaurant expects (or confirms) the order to be packed and ready |
| KPI | Key performance indicator |
| MVP | Minimum viable product – smallest release that can test the business hypotheses |
| Masked calling | Phone call routed through a virtual number so neither party sees the other's real number |
| Prep time | Time the restaurant needs to prepare an order |
| Zone | Geographic area (polygon) where FoodFlow takes orders |
| BR / BRU / FR / NFR | Business requirement / business rule / functional requirement / non-functional requirement |

---

## 1. Executive Summary

FoodFlow plans to launch a food delivery marketplace as a **closed pilot in one ~5 km zone of a Tier-2 Indian city** on **26-Feb-2027**. It connects customers, independent restaurants and its own small fleet of gig delivery partners.

**The opportunity.** Incumbents keep raising customer platform fees (₹14.90 + GST per order since March 2026 [SOURCED]). Restaurants describe their effective aggregator costs as 25–30% [SIMULATED]. Riders lose unpaid time waiting at restaurants (median 11 min in synthetic observations). Customers' main complaints are late deliveries and bills that turn out higher than expected (synthetic survey).

**The positioning.** Discovery showed that low commission alone no longer differentiates: a zero/flat-fee entrant and low-commission ONDC apps exist [SOURCED]. FoodFlow will therefore compete as **the most reliable and transparent local delivery service**:
- Customers see the full price up front and are told about delays early.
- Restaurants get simple peak-hour tools and clear statements.
- Riders are dispatched to arrive when the food is ready, see their earnings before accepting, and are paid twice a week.

**What this BRD asks the Sponsor to approve:**
- **31 business requirements**: 21 Must, 7 Should, 1 Could, 2 Won't.
- **49 business rules** (40 at Gate 3, 9 added later – §10.8) and **10 compliance requirements**.
- Success metrics for the pilot.

The build is estimated at **≈ ₹36 L (rough order of magnitude)** over 12 weeks. Go-to-market costs are excluded and must be budgeted separately.

**Top risks:**
- a compressed build window (R-01)
- restaurant supply (R-03)
- payment gateway activation (R-05)
- a 74% Must-have share leaving little contingency (R-16)

**Sign-off is conditional:** 10 business decisions are still working assumptions (§17).

---

## 2. Business Background

FoodFlow Technologies Pvt. Ltd. (fictional) is a seed-funded startup. Its founders believe a focused, local operator can serve independent restaurants and delivery partners better than national platforms in a dense area, and win customers through reliability.

India's food delivery market is led by Zomato and Swiggy, which operate in many cities including Tier-2 [PUBLIC-UNVERIFIED]. Since 2023 both have added and repeatedly raised customer platform fees [SOURCED]. In 2026 new models appeared: Rapido's Ownly (zero commission or flat fee to restaurants; Bengaluru and Hyderabad) and ONDC-network apps such as magicpin [SOURCED].

FoodFlow's pilot is a **business experiment**: prove in one zone that reliable fulfilment and fair, transparent economics produce repeat customers and positive contribution margin, before raising further capital and expanding zone by zone.

---

## 3. Problem Statement

| | |
|---|---|
| **The problem of** | unreliable order fulfilment and opaque, unfavourable economics in app-based food delivery |
| **affects** | customers, independent restaurants and delivery partners in the pilot city |
| **the impact of which is** | cancellations, late deliveries and slow refunds for customers; thin margins and missed orders for restaurants; unpaid waiting and unpredictable earnings for riders |
| **a successful solution would** | let customers order quickly at an honest, visible price with accurate ETAs; give restaurants simple control at peak hours and clear statements; assign riders so they arrive when the food is ready – reducing cancellations and building repeat usage |

**Evidence status:**

| Hypothesis | Phase 2 evidence (simulated / synthetic) | Status |
|---|---|---|
| PH-01 Commission burden | 2 of 3 restaurants cite 25–30% effective cost | Weakly supported |
| PH-02 Missed orders at peak | Alert missed for ~4 min in observation | Weakly supported |
| PH-03 Rider waiting | Median 11 min; 14 of 20 riders arrived before the food was ready | Supported (synthetic) |
| PH-04 Opaque rider pay | 5 of 6 decline orders without distance or pay information | Supported (simulated) |
| PH-05 Inaccurate ETA / cancellations | 58% late delivery; 24% cancellations after payment | Supported (synthetic) |
| PH-06 Fee surprises | 52% surprised by the final bill | Supported (synthetic) |

---

## 4. Business Objectives

| ID | Objective (SMART) | Primary KPIs |
|---|---|---|
| BO-01 | Within 4 weeks of launch, ≥ 60% checkout conversion and median menu-to-order time ≤ 3 min | KPI-01, KPI-02 |
| BO-02 | Within 4 weeks, median restaurant acceptance ≤ 2 min; restaurant-caused cancellations ≤ 2% | KPI-03, KPI-04 |
| BO-03 | Within 4 weeks, median assignment time ≤ 3 min from dispatch search start; median rider wait at pickup ≤ 8 min | KPI-05, KPI-06 |
| BO-04 | ≥ 94% of placed orders delivered by pilot week 8 | KPI-07, KPI-09, KPI-12 |
| BO-05 | Total cancellations ≤ 6% by pilot week 8, tracked by cause | KPI-08 |
| BO-06 | Average rating ≥ 4.2 and 30-day repeat rate ≥ 25% at pilot week 8 | KPI-10, KPI-11 |
| BO-07a | Positive contribution margin per order by pilot month 6 | KPI-13 |
| BO-07b | New zone opened through configuration only | KPI-14 |

All targets are **hypothesis targets** to be recalibrated after the first 4 pilot weeks (FF-OBJ-001 §1).

---

## 5. Project Scope

### 5.1 In Scope
| Area | Scope |
|---|---|
| Geography | One city, one delivery zone (working assumption D-01) |
| Customer app | Android (D-02): OTP login, address & zone check, discovery, search/filters, menu, single-restaurant cart, transparent bill, online payment + capped COD, single promo code, tracking with live rider location, proactive delay alerts, policy-based cancellation, issue reporting, refund status, ratings, order history/reorder, notifications |
| Restaurant dashboard | Responsive web: roles, menu & availability, packaging charges, open/close/pause, repeating order alert, accept with prep time / reject, food ready, prep-time extension, in-order item unavailability, statements, ratings, masked contact, self-onboarding (Should) |
| Rider app | Android, English + Hindi: KYC, online/offline, informative offers, Google Maps hand-off, trip statuses, delivery OTP, COD cash handling, earnings & payouts, SOS |
| Admin panel | Roles, onboarding & verification, live order board with flags, manual dispatch, cancellation & refunds, configuration (zone, fees, commission model, COD, timeouts, promo), event capture, payout & COD reconciliation exports, GST invoices, audit log, KPI dashboard (Should) |
| Dispatch | Rules-based, prep-time-aware, nearest eligible rider, sequential offers, Ops escalation |
| Integrations | Payment gateway, maps, SMS (DLT), push, masked calling (Should) |

**Release split (D-13, Gate 4).** The table above is the approved scope of the engagement. The pilot launch (R1.0) contains the Must stories only. These Should items moved to **R1.1**, each with a launch-day workaround (FF-MVP-001 §3): promo code, reorder, saved addresses, packaging charge, item unavailable within an order, statements and ratings in the dashboard, self-onboarding, Hindi rider app, SOS button, masked calling, KPI dashboard.

### 5.2 Out of Scope (this release)
Multi-city operation · iOS and customer web · multi-restaurant cart · scheduled orders · wallet / stored value · subscriptions, loyalty, referrals · in-app chat · AI recommendations · tipping · surge pricing · batched deliveries · instant rider payouts · POS integrations · multi-brand restaurant login · customer Hindi UI · dine-in, grocery, pick-up & drop.

### 5.3 Scope Changes since the Charter
SD-01 – SD-09 approved at Gate 2 (FF-SCOPE-001 §6).

---

## 6. Stakeholder Overview

| Group | Key stakeholders | Main interest in the solution | Role in sign-off |
|---|---|---|---|
| Sponsor / PO | Arjun Rao (CEO) | Traction and differentiation within budget | **Approver** |
| Operations | Vikram Singh | Low cancellations, manageable manual work, enough supply | **Signatory** (business owner; delegated PO for ops stories) |
| Finance & Compliance | Priya Nair | Correct money flows, compliance, unit economics | **Signatory** (financial rules, compliance) |
| Technology | Neha Kapoor (CTO) | Feasible scope within 12 weeks | **Signatory** (feasibility) |
| Customer Support | Meera Joshi | Clear policies, order visibility, refund authority | Reviewer |
| Customers | Pilot-zone panel | Speed, honest price, reliability | Represented via research; UAT panel |
| Restaurants | Design partners (3–5) | More orders, less admin, clear payouts | Represented via research; UAT panel |
| Delivery partners | Rider panel (5) | Less waiting, fair visible pay, safety | Represented via research; UAT panel |
| External | Gateway, maps/SMS/push/masked-call vendors, insurer, Google Play, regulators, legal advisor | Compliance, integration | Dependencies (§15) |

Full register: FF-STK-001 v1.1 (21 stakeholders).

---

## 7. Current State Analysis (AS-IS)

FoodFlow has no operations yet. The AS-IS describes **how stakeholders work today** with incumbent apps and phone orders, based on simulated discovery.

### 7.1 AS-IS: Restaurant order handling (observed at RA, simulated)

```mermaid
flowchart LR
    A[Order alert on one of 2-3 tablets] -->|often missed in noise| B[Staff walks over and accepts]
    B --> C[Writes paper KOT for kitchen]
    C --> D[Kitchen prepares]
    D -->|app not updated| E[Rider already waiting at counter]
    E --> F[Hand-over; rider marks pickup in own app]
    G[Item runs out] -->|nobody updates apps at peak| H[Later order rejected / cancelled]
```

### 7.2 AS-IS Pain Points

| # | Stakeholder | Pain point | Evidence | Business impact |
|---|---|---|---|---|
| P-01 | Restaurant | Alerts missed among several devices | MoM-002 F-R5 | Missed orders, cancellations |
| P-02 | Restaurant | Stock not updated at peak | F-R4 | Rejections after customer has paid |
| P-03 | Restaurant | Effective platform cost high; ads add to it | F-R2 | Price inflation on apps; lower margins |
| P-04 | Restaurant | No way to signal "need 5 more minutes" | F-R6 | Riders wait; ETAs wrong |
| P-05 | Rider | Arrives before food is ready; waiting is unpaid | MoM-003 F-D1, timed pickups | Lower earnings; rider churn |
| P-06 | Rider | Can't see drop distance or pay before accepting | F-D2 | Declines; slower assignment |
| P-07 | Rider | Weekly pay doesn't match daily fuel costs | F-D4 | Reluctance to join |
| P-08 | Rider | Carrying large COD cash at night | F-D5 | Safety risk; reconciliation errors |
| P-09 | Customer | Final bill higher than expected | MoM-004 (52%) | Cart abandonment; distrust |
| P-10 | Customer | Learns about delays too late | C2; 58% late | Low satisfaction |
| P-11 | Customer | Refund status invisible | C4; 31% | Support contacts; distrust |
| P-12 | All | Cancellation cost ownership unclear (for FoodFlow's own operation) | MoM-001 Q5 | Disputes; uncontrolled losses |

---

## 8. Proposed Future State (TO-BE)

### 8.1 Solution Context

```mermaid
flowchart TB
    C([Customer]) --- CA[Customer App - Android]
    R([Restaurant staff / owner]) --- RD[Restaurant Web Dashboard]
    D([Delivery partner]) --- DA[Rider App - Android, EN/HI]
    O([Ops / CS / Finance]) --- AP[Admin Web Panel]
    CA & RD & DA & AP --- BE[FoodFlow Platform Services: orders, dispatch, pricing, payouts, events]
    BE --- PG[(Payment Gateway)]
    BE --- MP[(Maps)]
    BE --- SMS[(SMS - DLT)]
    BE --- PN[(Push notifications)]
    BE --- MC[(Masked calling - Should)]
    AP -.weekly/twice-weekly payout files.-> BK[(Bank transfer - manual)]
```

### 8.2 TO-BE Order Lifecycle (high level; detailed BPMN in Phase 5)

```mermaid
stateDiagram-v2
    [*] --> Placed: payment success / COD placed
    Placed --> Accepted: restaurant accepts with prep time
    Placed --> Cancelled: customer cancels (BRU-20) / timeout 3 min (BRU-21) / restaurant rejects (BRU-24)
    Accepted --> Preparing
    Preparing --> Ready: restaurant marks food ready
    Preparing --> Preparing: prep time extended once (BRU-07)
    Preparing --> Cancelled: customer in grace (BRU-22) / restaurant (BRU-24)
    Ready --> PickedUp: rider picks up
    Ready --> Cancelled: no rider in 15 min (BRU-25)
    PickedUp --> Delivered: customer OTP verified (BRU-19)
    PickedUp --> Cancelled: undeliverable (BRU-26) / COD refused (BRU-31)
    Delivered --> [*]
    Cancelled --> [*]
    note right of Preparing: Dispatch starts at food-ready time minus rider travel time (BRU-15)
```

### 8.3 How the TO-BE Resolves Each Pain Point

| Pain | TO-BE change | BR |
|---|---|---|
| P-01 | Alert repeats until acknowledged; auto-cancel and refund at 3 min | BR-12 |
| P-02 | One-tap availability; in-order unavailability flow with customer choice | BR-11 |
| P-03 | Configurable % or flat-fee pricing; no ads; clear order-level statements | BR-14, BR-24 |
| P-04 | "Food ready" and one-time prep-time extension, which re-time dispatch | BR-13 |
| P-05 | Prep-time-aware dispatch; wait time measured (compensation decided later) | BR-18, BR-25, BR-29 |
| P-06 | Offer shows pickup distance, drop distance, earnings | BR-17 |
| P-07 | Twice-weekly payouts (policy, D-08) | BR-26 |
| P-08 | COD cap and rider cash-in-hand limit; daily UPI deposit | BR-22 |
| P-09 | Itemised bill before payment; amount shown = amount charged | BR-03 |
| P-10 | ETA recalculated; proactive alert on > 10 min slip | BR-05 |
| P-11 | Refund status visible; initiated within 2 h | BR-07 |
| P-12 | Cancellation & refund matrix (BRU-20 – BRU-29) | BR-06 |

### 8.4 TO-BE Operating Model (people & process, pilot)

| Function | Pilot staffing [ASSUMPTION] | Key manual activities supported by the system |
|---|---|---|
| Ops desk | 1 executive per shift (lunch & dinner peaks) | Watch flagged orders, manual dispatch, rider issues |
| Customer Support | 1 agent per shift (phone callback + issue queue) | Issue resolution, refunds ≤ ₹300, COD re-enablement |
| Onboarding | 2 field executives (Weeks 2–10) | Restaurant visits, document collection, data entry in admin |
| Finance | Part-time | Twice-weekly rider payouts, weekly restaurant payouts, daily COD reconciliation |

**Note:** in a small pilot, several "features" are deliberately done manually (onboarding, payouts). This is a cost-saving design choice, not a gap.

---

## 9. Business Requirements

Priority: **M** Must · **S** Should · **C** Could · **W** Won't (this release). The business acceptance criteria below are what the business will check in UAT. Detailed criteria (Given-When-Then) come in the SRS (Phase 4).

### 9.1 Customer
| BR ID | Requirement | Pri | Business acceptance criterion | BO |
|---|---|---|---|---|
| BR-01 | Discover restaurants that are open and deliver to the customer's address | M | For an in-zone address, only open, deliverable restaurants are listed; an out-of-zone address gets a clear non-serviceable message | BO-01 |
| BR-02 | Find a restaurant or dish quickly via search and filters | M | In a 5-user usability test, ≥ 90% of "find dish X" tasks succeed in ≤ 3 interactions | BO-01 |
| BR-03 | See the complete price breakdown before paying | M | In 100% of UAT orders, the amount shown before payment equals the amount charged; every fee and tax is itemised | BO-01, BO-06 |
| BR-04 | Pay online or by COD within business limits | M | UPI, card, net-banking and COD orders complete end to end; COD is hidden when ineligible (BRU-30 – BRU-32) | BO-04 |
| BR-05 | See order status and an up-to-date ETA; be told early about delays | M | Status changes appear on the customer app within 10 s; a notification is sent when ETA worsens by > 10 min | BO-06 |
| BR-06 | Cancel under a stage-based policy, with automatic refunds where due | M | Every scenario in BRU-20 – BRU-29 produces the correct refund amount and cost allocation in UAT | BO-05 |
| BR-07 | Report problems with an order and see refund status | M | Customer can report item-level issues within 24 h; refund status is shown at each stage | BO-06 |
| BR-08 | Rate the restaurant and the delivery | M | Ratings captured per order, attributable to restaurant and rider (BRU-36) | BO-06 |
| BR-09 | Reorder from past orders | S | One tap adds all still-available items to the cart | BO-06 |
| BR-10 | Use a simple promo code | S | Valid code applies the correct discount; invalid or expired code is rejected with a reason (BRU-38) | BO-01 |

### 9.2 Restaurant
| BR ID | Requirement | Pri | Business acceptance criterion | BO |
|---|---|---|---|---|
| BR-11 | Manage menu, prices and availability in real time | M | Availability change is visible to customers within 10 s | BO-02, BO-05 |
| BR-12 | Receive unmissable new-order alerts; accept with prep time or reject | M | Alert repeats until acknowledged; unaccepted orders auto-cancel at 3 min with refund | BO-02 |
| BR-13 | Signal food readiness and extend prep time | M | Both actions update customer ETA and dispatch timing | BO-03 |
| BR-14 | See order-level earnings and payout statements | S | Statement reconciles to order records to the rupee | BO-02 |
| BR-15 | Contact customer (and rider) about an active order without seeing personal numbers | S | No customer phone number is visible to restaurant or rider in any screen or log | BO-04 |
| BR-16 | Self-onboard with compliance documents | S | Restaurant cannot go live until verification is complete (BRU-33) | BO-07b |

### 9.3 Delivery Partner
| BR ID | Requirement | Pri | Business acceptance criterion | BO |
|---|---|---|---|---|
| BR-17 | See pickup distance, drop distance and earnings before accepting | M | All three values are shown on every offer | BO-03 |
| BR-18 | Be assigned so as to arrive close to food-ready time | M | Dispatch starts at the computed time ± 1 min in UAT; median rider wait ≤ 8 min in pilot (KPI-06) | BO-03, BO-04 |
| BR-19 | Update trip status and confirm delivery with customer OTP | M | An order can be marked delivered only with a valid OTP or a logged Ops override | BO-04 |
| BR-20 | See earnings per order and payout history | M | App earnings match the payout statement exactly | BO-03 |
| BR-21 | Use the app in Hindi | S | All rider-facing screens and notifications are available in Hindi | BO-03 |
| BR-29 | Be compensated for waiting beyond food-ready time | C | (Decision D-09 – after 4 pilot weeks of data) | BO-03 |

### 9.4 Operations, Finance & Platform
| BR ID | Requirement | Pri | Business acceptance criterion | BO |
|---|---|---|---|---|
| BR-22 | Control COD cash risk | M | COD cap, refusal block and rider cash limit enforced in UAT (BRU-30 – BRU-32) | BO-07a |
| BR-23 | Monitor live orders and intervene | M | Flagged orders visible; Ops can reassign, cancel (with cause) and refund; actions are logged | BO-04, BO-05 |
| BR-24 | Configure zone, fees, commission model, COD and limits without code changes | M | A configuration change takes effect without a deployment and is audit-logged | BO-07b |
| BR-25 | Capture KPI events from day 1 | M | KPI-01 – KPI-12 can be calculated from UAT data | All |
| BR-26 | Generate payout statements and reconciliation reports | M | Restaurant/rider statements and daily COD reconciliation show zero unexplained variance on UAT data | BO-07a |
| BR-27 | Meet legal obligations (see §11) | M | Compliance checklist CR-01 – CR-10 signed off by legal/tax advisor before go-live | – |
| BR-31 | KPI dashboard in admin | S | KPI-01 – KPI-12 shown by day and week | All |

### 9.5 Won't Have (this release)
| BR ID | Requirement | Reason | Revisit when |
|---|---|---|---|
| BR-28 | Multi-brand login for cloud kitchens | Effort L; workaround = separate logins | > 20% of restaurants are multi-brand |
| BR-30 | Customer tipping | Low value for pilot | Post-pilot rider feedback |

**Summary:** 21 Must · 7 Should · 1 Could · 2 Won't. Must-have effort share 74% (FF-PRIO-001). Pre-agreed cut order: BR-29 → BR-31 → BR-09 → BR-21 → BR-15 → BR-10.

---

## 10. Business Rules

All values marked **Cfg** are configurable in the admin panel (BR-24). The default is an **[ASSUMPTION]** to be confirmed by the rule owner.

### 10.1 Ordering & Pricing
| ID | Rule | Cfg (default) | Owner | Source |
|---|---|---|---|---|
| BRU-01 | A cart may contain items from one restaurant only | – | Product | Scope |
| BRU-02 | Minimum order value | Cfg (₹99) | Finance | Workshop |
| BRU-03 | A restaurant is shown only if the delivery address is inside the zone and within the restaurant's delivery radius | Cfg (5 km road distance) | Ops | Scope |
| BRU-04 | Delivery fee by distance slab | Cfg (≤ 3 km ₹20; 3–5 km ₹30) | Finance | FF-OBJ-001 §5 |
| BRU-05 | Platform fee: fixed amount per order, always shown as a separate line | Cfg (₹5) | Finance | D-12 positioning |
| BRU-06 | Menu prices are set by the restaurant. FoodFlow imposes **no price-parity or exclusivity obligations** | – | Sponsor | Positioning; competition-law prudence (legal to confirm) |

### 10.2 Restaurant Operations
| ID | Rule | Cfg (default) | Owner | Source |
|---|---|---|---|---|
| BRU-07 | Prep time can be extended once per order | Cfg (max +10 min) | Ops | F-R6 |
| BRU-08 | An order not accepted within the timeout is auto-cancelled with full refund (counts against the restaurant) | Cfg (3 min) | Ops | MoM-005 |
| BRU-09 | A paused restaurant automatically resumes at the time it chose | Cfg (max pause 2 h) | Ops | Scope |
| BRU-10 | More than N restaurant-caused cancellations per week triggers a penalty and an Ops review | Cfg (N = 3; ₹0 in the pilot – TBD-02, so the flag leads to an Ops review only) | Ops + Finance | MoM-005 |
| BRU-11 | Restaurants with weekly acceptance rate below threshold get an Ops review | Cfg (80%) | Ops | Review comment RC-05 |

### 10.3 Dispatch & Delivery
| ID | Rule | Cfg (default) | Owner | Source |
|---|---|---|---|---|
| BRU-12 | Eligible rider = verified, online, not on a trip, and (for COD) under the cash limit | – | Ops | FR-DSP-02 |
| BRU-13 | Offer timeout per rider | Cfg (30 s) | Ops | FR-RID-04 |
| BRU-14 | Riders may decline without penalty during the pilot | – | Ops | F-D3 |
| BRU-15 | Dispatch starts at (food-ready time − rider travel time), or immediately if that time has passed | Cfg (travel-time buffer 2 min) | Ops | DH-02 |
| BRU-16 | "Nearest" means shortest estimated travel time to the restaurant from the maps service; straight-line distance is the fallback if the maps call fails | – | CTO + Ops | Review comment RC-02 |
| BRU-17 | If no rider accepts within 5 min, the order is escalated to the Ops desk | Cfg (5 min) | Ops | FR-DSP-04 |
| BRU-18 | One active order per rider (no batching) | – | Ops | Scope |
| BRU-19 | An order is "Delivered" only with the customer's OTP, or an Ops override with a reason code | – | Ops | F-D9 |

### 10.4 Cancellations & Refunds
| ID | Order stage | Cancelled by / cause | Customer refund | Restaurant paid? | Cost borne by |
|---|---|---|---|---|---|
| BRU-20 | Placed, not accepted | Customer | 100% | No | – |
| BRU-21 | Not accepted within timeout | System (BRU-08) | 100% | No | Restaurant (KPI) |
| BRU-22 | Accepted, within grace period (Cfg 60 s) | Customer | 100% | **Yes** *(v1.1, D-16)* | FoodFlow, during the pilot; reviewed after 4 weeks |
| BRU-23 | Accepted, after grace period | Customer | 0% by default; CS override with reason | Yes | Customer (or FoodFlow on override) |
| BRU-24 | Any stage | Restaurant (unavailable, closing, overload) | 100% | No | Restaurant (BRU-10) |
| BRU-25 | Food ready, no rider within 15 min (Cfg) | Platform | 100% | **Yes** | FoodFlow |
| BRU-26 | Picked up, not delivered (accident / rider fault) | Platform / rider | 100% | Yes | FoodFlow (rider recovery policy TBD) |
| BRU-27 | Payment debited but order not created | Payment failure | 100% automatic reversal | No | – |
| BRU-28 | Missing / wrong item reported within 24 h | CS | Item-level refund; CS limit ₹300 (Cfg), above that needs Ops/Finance approval | Deducted if restaurant at fault | By cause |
| BRU-29 | Refunds go back to the original payment method. **COD refunds are paid by UPI/bank transfer** to details the customer gives (no wallet credit – C-06) | – | Finance | Review comment RC-09 |

**Refund timing:** initiated ≤ 2 h after decision (target); the customer sees "Initiated → Processed by bank". Bank credit time depends on the gateway and bank.

### 10.5 Cash on Delivery (D-03 working assumption)
| ID | Rule | Cfg (default) | Owner |
|---|---|---|---|
| BRU-30 | COD available only for orders ≤ cap | Cfg (₹800) | Finance |
| BRU-31 | COD refused at the door: FoodFlow bears the cost, the restaurant is still paid, and the customer's COD is disabled after the configured number of refusals (CS can re-enable) | Cfg (1 refusal) | Finance + CS |
| BRU-32 | Rider cash-in-hand limit; above it, no COD offers until deposit is recorded. Riders deposit daily by UPI; Finance reconciles daily | Cfg (₹2,000) | Finance |

### 10.6 Onboarding & Verification
| ID | Rule | Owner |
|---|---|---|
| BRU-33 | A restaurant goes live only with: valid FSSAI licence/registration number (verified), PAN, GST registration where applicable, verified bank account, signed partner agreement, ≥ 1 complete menu category | Ops + Finance |
| BRU-34 | A rider goes live only with: age ≥ 18, valid ID and driving licence, vehicle registration, verified bank account, signed partner agreement, completed orientation | Ops |
| BRU-35 | Pricing changes (commission or fee) need ≥ 15 days' written notice to restaurants | Finance + Legal |

### 10.7 Ratings, Promotions, Payouts, Privacy
| ID | Rule | Cfg (default) | Owner |
|---|---|---|---|
| BRU-36 | Only the customer who received an order may rate it, once, within 48 h. A restaurant shows "New" until it has ≥ 10 ratings | Cfg (10) | Product |
| BRU-37 | Ratings are never edited or removed except for abusive content (logged) | – | CS |
| BRU-38 | One promo code per order; FoodFlow funds the discount; daily discount budget cap | Cfg (₹ cap TBD by Finance) | Finance + Marketing |
| BRU-39 | Restaurant payout weekly (Mon–Sun cycle, paid next Wednesday) net of commission/fee, attributable refunds and statutory deductions. Rider payout **twice weekly** (D-08) | Cfg (schedule) | Finance |
| BRU-40 | Customer phone numbers are never shown to restaurants or riders; restaurants see the customer's first name only | – | Legal + Product |

---

### 10.8 Rules Added or Changed After Gate 3 (v1.1)
FF-BRC-001 v1.6 is the authoritative catalogue. This list keeps the BRD aligned with it.

| ID | Rule | Cfg (default) | Added by |
|---|---|---|---|
| BRU-08 | Timer runs from PLACED in server time; Ops is alerted at 120 s | Cfg (180 s) | DQ-03 |
| BRU-12 | A rider counts as offline after 45 s without a heartbeat | Cfg (45 s) | DQ-23 |
| BRU-19 | Delivery OTP has 4 digits; 3 wrong entries lead to Ops help | Cfg | FB-07 |
| BRU-30 | The COD cap applies to the final amount payable | Cfg (₹800) | DQ-02 |
| BRU-41 | Customer unreachable: wait 10 min and try twice. Prepaid: no refund. COD: BRU-31 applies | Cfg (10 min) | SRS analysis |
| BRU-42 | Login OTP: 6 digits, valid 5 min, locked for 15 min after 5 wrong attempts | Cfg | SRS analysis |
| BRU-43 | Session lifetimes by user type | Cfg | SRS analysis |
| BRU-44 | ETA formula and the 10 min delay-notice threshold | Cfg | SRS analysis |
| BRU-45 | Bill lines and rounding; amount charged = amount displayed | Cfg (tax table) | SRS analysis |
| BRU-46 | No address edit after payment | – | Process modelling |
| BRU-47 | A refund that fails 3 times moves to Finance | Cfg (3 tries; 3 working days) | Process modelling |
| BRU-48 | No new checkout within 20 min of closing | Cfg (20 min) | Development |
| BRU-49 | COD shortfall: deduct only the shortfall, after the rider acknowledges it; never withhold a full payout | – | D-14 |

---

## 11. Compliance & Regulatory Requirements

> **To be confirmed by legal and tax advisors (AI-04, AI-15).** These are the BA's understanding of likely obligations, written so the advisors can confirm, correct or extend them. They are not legal advice.

| CR ID | Area | Requirement (to confirm) | Business impact | BR |
|---|---|---|---|---|
| CR-01 | Data protection – DPDP Act 2023 and notified Rules | Clear notice and consent; use data only for stated purposes; honour access, correction and erasure requests; breach notification process; retention limits | Consent screens, deletion flow, retention policy, breach SOP | BR-27, NFR-PRIV-* |
| CR-02 | GST – e-commerce operator | Platforms are understood to be liable to pay GST on restaurant services supplied through them (Sec. 9(5) CGST) and must issue compliant invoices | Tax calculation, invoices, filings; affects bill display | BR-27, FR-ADM-11 |
| CR-03 | Income tax – e-commerce operator TDS | E-commerce operators may need to deduct TDS on payments to sellers (Sec. 194-O) | Payout statements show deductions | BR-26 |
| CR-04 | Food safety – FSSAI | Listed restaurants must hold valid FSSAI licence/registration; platform expected to display it and delist non-compliant sellers | Onboarding checks (BRU-33); licence shown on restaurant page | BR-16, BR-27 |
| CR-05 | Consumer protection – E-Commerce Rules | Grievance officer and redressal timelines; clear display of total price, fees, refund and cancellation policy; no misleading pricing | Grievance contact in app; policy pages; itemised bill | BR-03, BR-06, BR-07 |
| CR-06 | Telecom – SMS | Commercial SMS through DLT-registered sender IDs and templates | Template approval lead time (dependency DEP-07) | FR-INT-03 |
| CR-07 | Payments – RBI | Use a licensed payment aggregator; no card storage on FoodFlow systems | Gateway-hosted checkout (C-05) | BR-04 |
| CR-08 | Gig worker social security | Under India's Code on Social Security, aggregators may have to contribute to a gig-worker welfare fund (reported as a % of turnover, capped relative to payments to gig workers); some states have their own gig-worker laws | **Adds a per-order cost** to unit economics; rider data reporting | BR-26 (Finance) |
| CR-09 | App store – Google Play | Privacy policy, data-safety form, justified background location for rider app | Release readiness (R-06) | NFR-PRIV-01 |
| CR-10 | Contracts | Restaurant and rider partner agreements; customer T&Cs; refund & cancellation policy | Legal drafting before onboarding | BRU-33 – 35 |

---

## 12. Assumptions
Key assumptions (full log: FF-ACL-001):

| ID | Assumption | Status |
|---|---|---|
| A-01 | One city, one ~5 km zone | Working assumption (D-01) |
| A-02 | 25–40 restaurants live by launch | Open – at risk (R-03) |
| A-03 | 40–60 riders onboarded by launch | Open – at risk (R-04) |
| A-05 | Gateway activated by Week 8 | Open (R-05) |
| A-07 | Development runs in sprints from Week 5 | Working assumption (D-04) |
| A-09 | COD ≥ 25% of orders | Weakly supported (synthetic) |
| A-10 | Restaurants use prep time and "Food ready" honestly | Open – key dependency for BR-18 |
| A-13 | Pilot peak ≤ 100 orders/hour | Open |
| A-16 | Ops desk and CS staffed per §8.4 from go-live | **New** – Ops to confirm |
| A-17 | Legal/tax advisors confirm CR-01 – CR-10 by Week 6 without major new scope | **New** – Finance to confirm |

## 13. Constraints
| ID | Constraint |
|---|---|
| C-01 | Fixed 12 weeks; pilot live by 26-Feb-2027 |
| C-02 | Budget ≈ ₹36 L ROM (build only) |
| C-03 | No ML / data-science capability → rules-based dispatch |
| C-04 | FSSAI, GST, DPDP, consumer protection compliance (§11) |
| C-05 | No card data on FoodFlow systems |
| C-06 | No stored-value wallet |
| C-07 | DLT registration for SMS |
| C-08 | Play Store location-permission policy |
| C-09 | Date and budget fixed; scope is the only flexible dimension |

## 14. Risks
Top risks (full register: FF-RISK-001 v1.1):

| ID | Risk | Score | Owner | Key response |
|---|---|---|---|---|
| R-01 | Build window too short | 25 | PM | Sprints from Week 5; thin MVP |
| R-02 | Scope creep toward feature parity | 16 | BA | Change control; Won't list; cut order |
| R-03 | Too few restaurants at launch | 15 | Ops | Early pipeline; design partners |
| R-05 | Gateway activation delay | 15 | Finance | Apply early; backup gateway; COD |
| R-16 | 74% Must share, little contingency | 12 | PM | Must burn-down; pre-agreed cuts |
| R-17 | Zero/low-commission entrant in pilot city | 12 | Sponsor | Reliability positioning; flexible pricing |
| R-18 | Open decisions reversed after sign-off | 9 | BA | Sign-off conditions (§17) |
| R-19 | **New:** gig-worker social security contribution (CR-08) reduces the already thin ~₹5.50/order margin | 12 (P3 × I4) | Finance | Confirm with advisor; update unit economics before Gate 4 |

## 15. Dependencies

| ID | Dependency | Type | Owner | Needed by | Blocks |
|---|---|---|---|---|---|
| DEP-01 | Payment gateway merchant account live | External | Finance | Week 8 (sandbox Week 5) | BR-04, UAT |
| DEP-02 | Maps API account and billing | External | CTO | Week 5 | BR-01, BR-05, BR-18 |
| DEP-03 | Masked-calling vendor selected | External | CTO | Week 7 | BR-15 |
| DEP-04 | ≥ 25 restaurants onboarded with menus | Business | Ops | Week 10 (UAT needs 5 by Week 10) | Launch (LRC-01) |
| DEP-05 | ≥ 40 riders verified and trained | Business | Ops | Week 10 | Launch (LRC-02) |
| DEP-06 | Legal/tax confirmation of CR-01 – CR-10; policies drafted | External | Finance | Week 6 | BR-27, onboarding contracts |
| DEP-07 | DLT sender ID and SMS templates approved | External | CTO | Week 8 | OTP login |
| DEP-08 | Google Play developer account; privacy policy URL | External | CTO | Week 9 | Release |
| DEP-09 | Rider insurance arrangement | Business | Ops | Week 10 | Rider recruitment (R-04) |
| DEP-10 | Hindi translations of rider app strings | Business | Ops | Week 9 | BR-21 |
| DEP-11 | UAT panels (restaurants, riders, customers) recruited | Business | BA + Ops | Week 10 | Gate 10 |
| DEP-12 | Sponsor decisions D-01 – D-10 confirmed | Governance | Sponsor | 06-Jan-2027 | SRS baseline (Gate 4) |

## 16. Success Metrics

| KPI | Metric | Target [ASSUMPTION] | Proxy baseline (Phase 2) | Measured from |
|---|---|---|---|---|
| KPI-01 | Checkout conversion | ≥ 60% | None | Launch |
| KPI-02 | Median menu-to-order time | ≤ 3 min | None | Launch |
| KPI-03 | Median restaurant acceptance time | ≤ 2 min | Requested from RA/RB aggregator dashboards (AI-11) | Launch |
| KPI-04 | Restaurant-caused cancellations | ≤ 2% | As above | Launch |
| KPI-05 | Median assignment time (search start → rider accepts) | ≤ 3 min | None | Launch |
| KPI-06 | Median rider wait at pickup | ≤ 8 min | 11 min (synthetic, 20 pickups) | Launch |
| KPI-07 | Order completion rate | ≥ 94% | None | Launch |
| KPI-08 | Total cancellation rate (by cause) | ≤ 6% | 24% of surveyed customers report a past post-payment cancellation (synthetic; not a rate) | Launch |
| KPI-09 | Average delivery time (≤ 5 km) | ≤ 40 min | None | Launch |
| KPI-10 | Average rating | ≥ 4.2 | None | Launch |
| KPI-11 | 30-day repeat rate | ≥ 25% | None | Launch + 30 days |
| KPI-12 | Payment success rate | ≥ 95% | Gateway benchmark (to request) | Launch |
| KPI-13 | Contribution margin per order | > ₹0 by month 6 | Model ≈ ₹5.50 before CR-08 effect | Monthly |
| KPI-14 | Dev days to open a new zone | 0 | – | Per zone |

**Measurement governance:** targets recalibrated by Sponsor + BA after 4 pilot weeks. Within the 12-week project, only early indicators (KPI-03, 05, 06, 12) can be reported.

## 17. Open Decisions & Sign-off Conditions

These decisions were not explicitly made at Gates 1–2. The BRD is written on the **working assumptions** below. **Signing this BRD accepts these assumptions unless the signatory notes otherwise.** Any later reversal goes through change control (R-18).

| ID | Decision | Working assumption in this BRD | Deadline |
|---|---|---|---|
| D-01 | Pilot city and zone | One Tier-2 city, ~5 km zone | 06-Jan-2027 |
| D-02 | Platforms | Android only | 06-Jan-2027 |
| D-03 | COD | Allowed with ₹800 cap and controls | 06-Jan-2027 |
| D-04 | Build model | Sprints from Week 5 | 06-Jan-2027 |
| D-05 | Promo codes | One simple code type | 06-Jan-2027 |
| D-06 | Fleet | Own gig fleet | 06-Jan-2027 |
| D-07 | Restaurant pricing | % and flat fee both configurable; pilot both | 06-Jan-2027 |
| D-08 | Rider payouts | Twice weekly | 06-Jan-2027 |
| D-09 | Rider wait compensation | Measure first; decide after 4 pilot weeks | Post-launch |
| D-10 | Masked calling | Should; fallback = support-relayed calls | 06-Jan-2027 |

**Other sign-off conditions:** CR-01 – CR-10 legal confirmation by Week 6 (DEP-06); unit economics updated for CR-08 before Gate 4.

## 18. Approval

By signing, the approver confirms that this BRD correctly states the business need, scope, requirements, rules and success measures for the FoodFlow pilot MVP, subject to §17. Changes after approval follow the Change Request process.

| Role | Name | Decision (Approve / Approve with conditions / Reject) | Comments | Date | Signature |
|---|---|---|---|---|---|
| Project Sponsor / Product Owner | Arjun Rao (fictional) – approval given by the learner on the Sponsor's behalf | Approve with conditions (§17 accepted) | | 15-Dec-2026 | *[SIMULATED – no real signature]* |
| Head of Operations | Vikram Singh (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | | | *[SIMULATED]* |
| Finance & Compliance | Priya Nair (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | | | *[SIMULATED]* |
| CTO | Neha Kapoor (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | | | *[SIMULATED]* |
| Customer Support Lead (reviewer) | Meera Joshi (fictional) | Reviewed | | | *[SIMULATED]* |
| Business Analyst (author) | Ayush Dubey | Submitted | | 15-Dec-2026 | – |

---

## 19. Changes in v1.1

| Section | Change | Why |
|---|---|---|
| §1, §10.8 | Rule count 40 → 49; later rules listed | The BRD stopped at Gate 3 while the catalogue moved on |
| §4, §16 | KPI-05 starts at dispatch search start; KPI-07 target 92 % → 94 % | FF-OBJ-001 §7 |
| §5.1 | R1.0 / R1.1 split stated | Should items moved out at Gate 4 (D-13) |
| §10.2, §10.4 | BRU-10 penalty amount; BRU-22 cost bearer | TBD-02, D-16 |
| §14, §16 | Margin ≈ ₹10.50 → ≈ ₹5.50 per order | The model had used the highest delivery fee as the average |
| §18 | Signatories shown as "not recorded" instead of "Pending" | Only the Sponsor decision was ever simulated |

## Appendix A – Traceability Summary (BR → Objective → Source → Downstream)

| BR | Objective(s) | Source | Candidate FRs (FF-FRC-001) | NFRs | Rules |
|---|---|---|---|---|---|
| BR-01 | BO-01 | MoM-001, 004 | FR-CUS-01, 03–06, 09, 11; FR-INT-02 | PERF-01 | BRU-01, 03 |
| BR-02 | BO-01 | MoM-004 | FR-CUS-07, 08 | PERF-02 | – |
| BR-03 | BO-01, 06 | MoM-004 | FR-CUS-12; FR-RES-04 | – | BRU-04, 05 |
| BR-04 | BO-04 | MoM-001, 004 | FR-CUS-14–16; FR-INT-01 | REL-01, SEC-03 | BRU-27, 30 |
| BR-05 | BO-06 | MoM-004 | FR-CUS-17–19, 25 | REL-02 | – |
| BR-06 | BO-05 | MoM-005 | FR-CUS-20; FR-RES-08; FR-ADM-06 | – | BRU-20–29 |
| BR-07 | BO-06 | MoM-004 | FR-CUS-21, 22; FR-ADM-07, 14 | – | BRU-28, 29 |
| BR-08 | BO-06 | MoM-001 | FR-CUS-23 | – | BRU-36, 37 |
| BR-09 | BO-06 | MoM-001 | FR-CUS-24 | – | – |
| BR-10 | BO-01 | MoM-001 | FR-CUS-13; FR-ADM-08 | – | BRU-38 |
| BR-11 | BO-02, 05 | MoM-002 | FR-RES-01–03, 05, 12 | – | BRU-09 |
| BR-12 | BO-02 | MoM-002 | FR-RES-06–08, 11 | PERF-03 | BRU-08, 10, 11 |
| BR-13 | BO-03 | MoM-002 | FR-RES-09, 10; FR-DSP-05 | – | BRU-07 |
| BR-14 | BO-02 | MoM-002 | FR-RES-13 | – | BRU-39 |
| BR-15 | BO-04 | MoM-002, 003 | FR-RES-15; FR-INT-05 | PRIV-02 | BRU-40 |
| BR-16 | BO-07b | MoM-002 | FR-RES-16; FR-ADM-02 | – | BRU-33 |
| BR-17 | BO-03 | MoM-003 | FR-RID-04, 05 | PERF-04 | BRU-13, 14 |
| BR-18 | BO-03, 04 | MoM-003 | FR-DSP-01–05; FR-RID-13 | PERF-04, REL-02 | BRU-12, 15–18 |
| BR-19 | BO-04 | MoM-001 | FR-RID-01, 06–08; FR-CUS-26 | – | BRU-19, 34 |
| BR-20 | BO-03 | MoM-003 | FR-RID-11 | – | BRU-39 |
| BR-21 | BO-03 | MoM-003 | FR-RID-02 | LOC-02 | – |
| BR-22 | BO-07a | MoM-005 | FR-CUS-15; FR-RID-09, 10 | – | BRU-30–32 |
| BR-23 | BO-04, 05 | MoM-001, 005 | FR-ADM-01, 04–07 | OBS-01 | BRU-17 |
| BR-24 | BO-07b | MoM-005 | FR-ADM-08 | SCAL-01 | BRU-35 |
| BR-25 | All | FF-SUCCESS-001 | FR-ADM-09 | AUD-01 | – |
| BR-26 | BO-07a | MoM-005 | FR-ADM-10 | – | BRU-39 |
| BR-27 | Compliance | MoM-001 | FR-CUS-02, 27; FR-ADM-11, 12; FR-RID-12 | SEC-*, PRIV-* | BRU-33, 34, 40 |
| BR-29 | BO-03 | MoM-003 | (not yet specified – Could) | – | – |
| BR-31 | All | FF-OBJ-001 | FR-ADM-13 | – | – |

Full requirement traceability matrix (BR → FR → user story → design → test → UAT): **FF-RTM-001**, created in Phase 4.

## Appendix B – Business Rule ID Mapping (workshop → BRD)

Rules were given **provisional IDs** in the Phase 2 workshop (FF-MOM-005) and the FR collection (FF-FRC-001). The BRD renumbers them into one catalogue by theme. **From Gate 3 onward, only BRD IDs are used** (SRS, test cases, UAT).

| Provisional ID (MoM-005) | BRD ID | Rule |
|---|---|---|
| BRU-01 | BRU-20 | Customer cancels before acceptance |
| BRU-02 | BRU-08, BRU-21 | Acceptance timeout auto-cancel |
| BRU-03 | BRU-22 | Grace-period cancellation |
| BRU-04 | BRU-23 | Cancellation after grace period |
| BRU-05 | BRU-24, BRU-10 | Restaurant-caused cancellation and penalty |
| BRU-06 | BRU-25 | No rider found |
| BRU-07 | BRU-26 | Picked up, not delivered |
| BRU-08 | BRU-27 | Payment failure |
| BRU-09 | BRU-28 | Missing / wrong item |
| BRU-10 | BRU-31 | COD refused at door |
| BRU-11 | BRU-14 | No decline penalty |
| BRU-12 | BRU-30 | COD cap |
| BRU-13 | BRU-31 | COD disable after refusal |
| BRU-14, BRU-15 | BRU-32 | Rider cash limit and daily deposit |
| BRU-16, BRU-17 | §10.4 refund timing note | Refund initiation and bank-stage status |
