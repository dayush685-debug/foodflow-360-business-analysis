# Journey Maps – Customer, Restaurant, Delivery Partner, Admin

| Document Control | |
|---|---|
| Document ID | FF-PM-001 |
| Version | 1.0 – Submitted for Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Sana Sheikh (UX), Vikram Singh (Ops), Meera Joshi (CS) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5, 11–15 Jan 2027) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **Evidence basis.** Personas and emotion scores are built from **simulated** discovery (FF-MOM-002 – 005) and **synthetic** survey data. They are design hypotheses to be checked in usability testing (Phase 6) and UAT (Phase 10), not research findings.
> **Score scale in the diagrams:** 1 = frustrated · 3 = neutral · 5 = delighted. AS-IS scores describe today's experience with other apps; TO-BE scores are the *target* experience.

A journey map shows a stakeholder's experience **over time**: what they do, which touchpoint they use, how they feel, where it breaks, and what FoodFlow changes. It connects requirements to real moments in someone's day.

---

## 1. Customer Journey

**Persona (fictional): Riya, 24, postgraduate student.** Orders 6+ times a month, mostly dinner, pays by UPI, compares the final price on two apps before ordering. Main frustrations: late deliveries and surprise fees (MoM-004).

### 1.1 Stage Table
| Stage | Customer actions | Touchpoint | AS-IS pain (today, other apps) | TO-BE FoodFlow response | Stories | KPI |
|---|---|---|---|---|---|---|
| 1. Decide | Opens app, checks address | Splash, login, home | Restaurants shown that later turn out "not serviceable" | Zone check at address; only deliverable, open restaurants | US-001, 002, 005 | KPI-01 |
| 2. Choose | Searches dish, filters veg, opens menu | Search, restaurant page | Favourite restaurant missing; stock shown wrongly | Real-time stock toggle; FSSAI shown | US-006 – 008, 026 | KPI-02 |
| 3. Order | Builds cart, reviews bill | Cart, checkout | Fees appear late; final bill higher than expected (52%) | Itemised bill up front; amount charged = amount shown | US-009, 010 | KPI-01 |
| 4. Pay | Pays by UPI or picks COD | Gateway checkout | Debited but order not confirmed; anxiety | Auto-resolution within 15 min, auto-reversal | US-012 – 014 | KPI-12 |
| 5. Wait | Watches status | Status timeline, push | Learns about delay only when food is late (C2) | Proactive alert when ETA slips > 10 min | US-015, 017 | KPI-09 |
| 6. Receive | Tracks rider, opens door, shares OTP | Live map, OTP | Rider can't find address; calls from unknown numbers | Live location after pickup; masked/support-relayed calls | US-016, 018, 063 | KPI-07 |
| 7. After | Rates, reports issue, reorders | Rating, issue form, refund status | Refund silence for days (C4) | Item-level issue reporting; refund status by stage | US-020 – 023 | KPI-10, 11 |

### 1.2 AS-IS vs TO-BE Experience Curve
```mermaid
journey
    title Customer AS-IS on incumbent apps - simulated research
    section Decide
      Open app and set address: 3: Customer
      Search and browse: 4: Customer
    section Order
      See final bill with fees: 2: Customer
      Pay online: 3: Customer
    section Wait
      Wait without delay warning: 2: Customer
    section Receive
      Rider calls - address unclear: 2: Customer, Rider
      Receive food: 4: Customer
    section After
      Report missing item: 2: Customer
      Wait days for refund news: 1: Customer
```

```mermaid
journey
    title Customer TO-BE on FoodFlow - target experience
    section Decide
      Open app and confirm zone: 4: Customer
      Search and filter menu: 4: Customer
    section Order
      See full itemised bill: 5: Customer
      Pay by UPI or eligible COD: 4: Customer
    section Wait
      Get early delay alert with new ETA: 4: Customer
    section Receive
      Track rider after pickup: 4: Customer, Rider
      Share OTP and receive food: 5: Customer, Rider
    section After
      Rate restaurant and delivery: 4: Customer
      Report item and see refund status: 3: Customer, Support
```

### 1.3 Moments of Truth (where the customer decides to stay or leave)
1. **The bill screen.** If the bill surprises them, they leave and compare elsewhere (DH-03).
2. **The first delay.** An honest early warning keeps trust; silence loses it.
3. **The first problem.** A missing item resolved with a visible refund status turns a bad experience into loyalty (KPI-11).

---

## 2. Restaurant Journey

**Persona (fictional): Rajesh, owner of a family-run North Indian restaurant** (based on RA in FF-MOM-002). About 40 delivery orders a day across two incumbent apps plus phone orders; two tablets and a phone at the counter; a staff member handles orders at peak.

### 2.1 Stage Table
| Stage | Actions | Touchpoint | AS-IS pain | TO-BE response | Stories | KPI |
|---|---|---|---|---|---|---|
| 1. Join | Meets FoodFlow field executive, shares documents | Ops visit, admin panel | Long self-serve forms ("just send someone") | Ops-assisted onboarding; go live after verification | US-049, (035 R1.1) | LRC-01 |
| 2. Set up | Menu, prices, packaging, timings | Dashboard menu | Menu entry is tedious | Ops helps with first upload; simple editor | US-025, (027 R1.1) | – |
| 3. Daily open | Opens store, checks stock | Dashboard home | Several tablets, each to update | One-tap stock and open/pause | US-026, 028 | KPI-04 |
| 4. Receive order | Hears alert, accepts | New-order alert | Alert missed in kitchen noise | Repeating alert + full-width banner until acknowledged | US-029 | KPI-03 |
| 5. Prepare | Cooks, packs | Order queue | Rider arrives too early and crowds the counter | Prep time sets rider timing; extend once if needed | US-030, 031 | KPI-06 |
| 6. Hand over | Gives order to rider | Ready queue | Wrong rider / wrong order confusion | Order ID + rider name visible; pickup geofence | US-039 | KPI-07 |
| 7. Get paid | Checks statement | CSV statement (R1.0), dashboard (R1.1) | Opaque deductions | Order-level statement; weekly payout | US-057, (033) | – |

### 2.2 Experience Curve (TO-BE target)
```mermaid
journey
    title Restaurant TO-BE on FoodFlow - target experience
    section Join
      Ops-assisted onboarding: 4: Restaurant, Ops
      Menu uploaded with Ops help: 3: Restaurant, Ops
    section Daily service
      Open store and set stock: 4: Restaurant
      Hear repeating order alert: 4: Restaurant
      Accept with prep time: 4: Restaurant
      Extend prep time at peak: 3: Restaurant
      Rider arrives as food is ready: 5: Restaurant, Rider
    section Money
      Receive clear weekly statement: 4: Restaurant, Finance
```

**Moments of truth:** the first busy Friday dinner (does the alert work in the noise?), and the first payout (does the statement match their own count?).

---

## 3. Delivery Partner Journey

**Persona (fictional): Imran, 27, full-time gig rider** (based on D1–D6 in FF-MOM-003). Works 10 hours a day across two apps on a 2 GB Android phone; fills fuel daily; prefers Hindi; worried about carrying cash at night.

### 3.1 Stage Table
| Stage | Actions | Touchpoint | AS-IS pain | TO-BE response | Stories | KPI |
|---|---|---|---|---|---|---|
| 1. Join | Attends orientation, KYC captured | Ops hub, rider app login | Paperwork, unclear status | KYC at orientation; status visible in app | US-036, 050 | LRC-02 |
| 2. Go online | Switches online | Rider home | – | Simple online/offline; helpline pinned | US-037 | – |
| 3. Get offer | Reviews offer | Offer screen | Can't see drop distance or pay → declines | Pickup + drop distance + earnings, 30 s, no penalty | US-038 | KPI-05 |
| 4. Pick up | Rides to restaurant, waits, picks up | Navigation, status buttons | Waits 11 min (synthetic) unpaid | Timed dispatch; wait measured (compensation later – D-09) | US-039, 045 | KPI-06 |
| 5. Deliver | Rides to customer, collects OTP / cash | Navigation, OTP, COD screen | Can't find address; unknown-number calls; heavy cash | Support-relayed calls (R1.0); cash limit ₹2,000 | US-040, 041 | KPI-07 |
| 6. Get paid | Checks earnings, receives payout | Earnings screen | Weekly pay mismatched with daily fuel costs | Earnings per order; twice-weekly payouts | US-042 | – |

### 3.2 Experience Curve (TO-BE target)
```mermaid
journey
    title Delivery partner TO-BE on FoodFlow - target experience
    section Start
      Orientation and KYC by Ops: 3: Rider, Ops
      Go online: 4: Rider
    section Each order
      See full offer details: 5: Rider
      Arrive as food is ready: 4: Rider, Restaurant
      Find customer with relayed call: 3: Rider, Support
      Enter OTP or collect cash: 4: Rider, Customer
    section Money
      See earnings per order: 4: Rider
      Get paid twice a week: 4: Rider, Finance
```

**Moments of truth:** the first offer (is the information honest?), the first long wait (is FoodFlow different?), and the first payout (on time, correct?).

---

## 4. Admin (Ops Desk) Journey

**Persona (fictional): Pooja, Ops desk executive,** dinner shift 18:00–01:00. Watches every live order, handles escalations, coordinates riders and restaurants by phone.

### 4.1 Stage Table
| Stage | Actions | Touchpoint | Risk if poorly designed | TO-BE response | Stories |
|---|---|---|---|---|---|
| 1. Shift start | Checks riders online, restaurants open | Live order list, rider list | Starts blind | Filters by status/flag | US-051 |
| 2. Monitor | Watches flags | Live order list | Information overload at peak | Only exceptions flagged: not accepted 2 min, no rider 5 min, late > 10 min | US-051 |
| 3. Intervene | Calls restaurant, reassigns rider, cancels | Order detail, manual assign, cancel with cause | Wrong refund applied | Cause code → rule → refund automatically | US-052, 053 |
| 4. Resolve | Refunds, re-enables COD, notes | Refund screen | Over-refunding; no audit | Limits by role; audit log | US-054, 059 |
| 5. Shift end | Hands over open issues | Issue list | Issues lost between shifts | Open issues visible per order | US-054 |

```mermaid
journey
    title Ops desk TO-BE - dinner shift
    section Monitor
      Review flagged orders only: 4: Ops
      Spot late order early: 4: Ops
    section Intervene
      Reassign rider in two taps: 4: Ops
      Cancel with cause code: 3: Ops
    section Resolve
      Refund within role limit: 4: Ops, Support
      Hand over open issues: 3: Ops
```

---

## 5. Cross-Journey Insights
| Insight | Journeys | Implication |
|---|---|---|
| **Food-ready time is the hinge of three journeys.** The restaurant sets it, the rider is timed to it, and the customer's ETA depends on it. | Restaurant, rider, customer | US-030/031/045 are the highest-risk stories; prioritise in testing (FF-RPM-001 rank 1) |
| Contact without numbers matters to every party, but masked calling is R1.1 | Customer, restaurant, rider | Support relay must be staffed at launch (A-16) |
| Money moments (bill, payout, refund) create the strongest emotions | All | Payment, refund and payout flows get the most exception design (FF-PM-006) |
| Ops is the safety net for every exception | Admin | The Ops desk must be staffed for every operating hour, or exceptions go unhandled |
