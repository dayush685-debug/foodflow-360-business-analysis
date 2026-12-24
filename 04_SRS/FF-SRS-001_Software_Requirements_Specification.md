# Software Requirements Specification (SRS)
## FoodFlow Pilot MVP

| Document Control | |
|---|---|
| Document ID | FF-SRS-001 |
| Version | 1.4 – deep-audit corrections, 24-Dec-2026: D-15 tie-break, sign-off labels (QI-10, 15). Before that: v1.3 final audit: document-map counts corrected. v1.2: §9 TBD log brought up to date at go-live. v1.1: Gate 5 clarification (§5.5) |
| Standard followed | Structure adapted from ISO/IEC/IEEE 29148 (requirements engineering) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA Lead), Sana Sheikh (UX), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional); Neha Kapoor, CTO (technical feasibility) |
| Created / Revised | 15-Dec-2026 (project calendar: 04–08 Jan 2027) |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval; v1.1 change approved at Gate 5 (15-Dec-2026); v1.2 approved at Gate 11 (15-Dec-2026) |

### Revision History
| Version | Date (project calendar) | Author | Change |
|---|---|---|---|
| 0.5 | 05-Jan-2027 | A. Dubey | Draft: sections 1–6 |
| 0.9 | 07-Jan-2027 | A. Dubey | Integrations, data model, state model; CTO review (simulated) |
| 1.0 | 08-Jan-2027 | A. Dubey | Submitted for Gate 4 |
| 1.1 | 15-Jan-2027 | A. Dubey | §5.5: restaurant alert on customer cancellation after acceptance (G-PM-06, FF-PM-009) |
| 1.2 | 25-Feb-2027 | A. Dubey | §9 TBD log: status of every item at go-live. The log had not been updated since Gate 4; TBD-02 found still open during the handover parameter check |
| 1.4 | 24-Dec-2026 (deep audit) | A. Dubey, AI-assisted | §5.2: longest-idle tie-break removed, as D-15 decided; §10 sign-off rows labelled |
| 1.3 | 15-Dec-2026 (post-closure audit) | A. Dubey | §1 document map: counts corrected to the approved baselines (88 FRs, 66 stories, 49 rules). No requirement changed (FF-FINAL-AUDIT-001) |

---

## 1. Introduction

### 1.1 Purpose
This SRS states **what the FoodFlow pilot software must do and how well**, at a level of precision that lets the development team design and build it, and lets QA test it. It turns the business requirements of **FF-BRD-001 v1.0 (approved at Gate 3)** into system requirements.

### 1.2 SRS Document Set
The SRS is a **set** of linked documents. This document is the umbrella; the details live in:

| Doc ID | Content |
|---|---|
| **FF-SRS-001** (this) | Product overview, interfaces, cross-module behaviour (pricing, dispatch, ETA, refunds), order state model, data model, integrations, technical dependencies |
| FF-FRD-001 | 88 functional requirements by module |
| FF-NFRD-001 | 38 non-functional requirements with verification methods |
| FF-BRC-001 | Business rules catalogue (45 rules at Gate 4; 49 in v1.5) with configuration parameters |
| FF-US-001 | 66 user stories, 243 points (product backlog) |
| FF-AC-001 | Acceptance criteria (Given-When-Then) for every story |
| FF-UC-001 | 12 use case specifications |
| FF-RTM-001 | Requirement traceability matrix (+ CSV) |
| FF-MVP-001 | Release 1.0 vs Release 1.1 vs Phase 2 feature matrix |
| FF-RPM-001 | Requirement prioritisation matrix and capacity check |

### 1.3 Scope
Pilot MVP for one delivery zone: Android customer app, restaurant web dashboard, Android rider app (English/Hindi), admin web panel, platform services and five external integrations. Out of scope: as listed in FF-BRD-001 §5.2.

### 1.4 Definitions
See FF-BRD-001 Glossary. Additional terms:

| Term | Meaning |
|---|---|
| Food-ready time (FRT) | Acceptance time + declared prep time (+ any extension), or the actual "Food ready" time if earlier |
| Eligible rider | Defined in BRU-12 |
| Idempotency key | Unique key that makes a repeated request (e.g., a duplicate webhook) have no extra effect |
| p90 / p95 | 90th / 95th percentile of measured values |
| Config parameter | Value changeable in the admin panel without a release (FF-BRC-001 §3) |

### 1.5 References
FF-BRD-001 v1.0 · FF-BRD-RVW-001 · FF-OBJ-001 v1.1 · FF-SCOPE-001 v1.1 · FF-RISK-001 v1.2 · FF-ACL-001.

---

## 2. Overall Description

### 2.1 Product Perspective
FoodFlow is a new, self-contained platform. It **buys rather than builds** commodity capabilities (payments, maps, SMS, push, masked calling) and builds only the marketplace logic: catalogue, orders, dispatch, pricing, payouts and operations tooling.

```mermaid
flowchart LR
    subgraph Clients
      CA[Customer App<br/>Android]
      RA[Rider App<br/>Android EN/HI]
      RD[Restaurant Dashboard<br/>Responsive web]
      AP[Admin Panel<br/>Web]
    end
    subgraph Platform[FoodFlow Platform Services]
      AUTH[Identity & Access]
      CAT[Catalogue & Menu]
      ORD[Orders & State Machine]
      PRC[Pricing & Promotions]
      DSP[Dispatch]
      PAY[Payments & Refunds]
      FIN[Payouts, Invoices & Reconciliation]
      NOT[Notifications]
      EVT[Event Log & KPIs]
      CFG[Configuration & Audit]
    end
    CA & RA & RD & AP --> AUTH
    CA --> CAT & ORD & PRC & PAY
    RD --> CAT & ORD
    RA --> DSP & ORD
    AP --> ORD & DSP & FIN & CFG & EVT
    PAY <--> PG[(Payment Gateway)]
    DSP & ORD <--> MAPS[(Maps)]
    NOT --> SMS[(SMS - DLT)] & PUSH[(Push - FCM)]
    ORD --> MC[(Masked Calling)]
```
*Logical view only. Service boundaries and technology are the CTO's design decisions (Phase 7 architecture), not requirements.*

### 2.2 Product Functions (by epic)
| Epic | Function | Stories |
|---|---|---|
| EP-01 | Customer access, address, consent | US-001 – 004 |
| EP-02 | Discovery, search, filter, menu | US-005 – 008 |
| EP-03 | Cart and transparent bill | US-009 – 011 |
| EP-04 | Online payment, COD, payment failure handling | US-012 – 014 |
| EP-05 | Status, live tracking, delay alerts, delivery OTP | US-015 – 018 |
| EP-06 | Cancellation, issue reporting, refund status | US-019 – 021 |
| EP-07 | Ratings and reorder | US-022 – 023 |
| EP-08 | Restaurant menu and store controls | US-024 – 028 |
| EP-09 | Restaurant order handling, statements, onboarding | US-029 – 035 |
| EP-10 | Rider app | US-036 – 044, US-065 |
| EP-11 | Prep-time-aware dispatch | US-045 – 047 |
| EP-12 | Admin, operations, finance, compliance | US-048 – 060 |
| EP-13 | Integrations | US-061 – 064 |

### 2.3 User Classes and Characteristics
| User class | Interface | Characteristics that drive requirements | Key NFRs |
|---|---|---|---|
| Customer | Customer app | Mixed digital literacy; 35% use COD (synthetic); mostly Android; price-sensitive | USA-01, PERF-01, COMP-01 |
| Restaurant owner | Dashboard | Busy, uses several aggregator tablets; wants control of prices and payouts | COMP-02 |
| Restaurant staff | Dashboard | Works in a noisy kitchen at peak; minimal training; must not see payouts | USA-03, PERF-03 |
| Delivery partner | Rider app | Outdoors, one-handed, low-end phone, battery and data sensitive; 4/6 prefer Hindi | USA-02, EFF-01, LOC-02 |
| Ops executive | Admin | Watches many orders at peak; needs exceptions, not raw data | OBS-01 |
| Support agent | Admin | Resolves complaints; limited refund authority | AUD-01 |
| Finance executive | Admin | Payouts, reconciliation, GST invoices | AUD-01 |
| Super admin | Admin | Configuration and access control | SEC-04 |

### 2.4 Operating Environment
| Component | Environment |
|---|---|
| Customer & rider apps | Android 9+, 2 GB RAM, 4G (NFR-COMP-01); single cross-platform codebase so iOS can follow (D-02) |
| Restaurant dashboard | Chrome (latest 2) on Android tablet/phone or desktop; ≥ 360 px (NFR-COMP-02) |
| Admin panel | Chrome (latest 2) on desktop |
| Hosting | Managed cloud, India region (data residency preferred, legal to confirm under CR-01) |
| Operating hours | 10:00 – 01:00 IST (NFR-AVL-01) |

### 2.5 Design and Implementation Constraints
C-01 – C-09 (FF-BRD-001 §13), plus:
- **SC-01** No card data handled by FoodFlow systems; gateway-hosted checkout or SDK only.
- **SC-02** All monetary amounts stored in paise (integer) to avoid rounding errors.
- **SC-03** All timestamps stored in UTC and displayed in IST.
- **SC-04** Every state change produces an immutable event (BR-25).
- **SC-05** Business rule values marked "Cfg" are read from configuration at runtime, never hard-coded (BR-24).

### 2.6 Assumptions and Dependencies
Assumptions A-01 – A-17 (FF-ACL-001, FF-BRD-001 §12). Dependencies DEP-01 – DEP-12 (FF-BRD-001 §15). Critical technical dependencies: §8.

---

## 3. External Interface Requirements

### 3.1 User Interfaces – principles (wireframes in Phase 6)
| ID | Principle |
|---|---|
| UI-01 | Prices always shown in ₹ with paise only where non-zero; every bill line labelled (no "other charges") |
| UI-02 | Restaurant dashboard's new-order state must be visible from 3 m away (full-width colour banner + sound) |
| UI-03 | Rider app primary actions are bottom-of-screen, ≥ 48 dp, one per screen during a trip |
| UI-04 | Every destructive or money-moving action (cancel, refund, reject) shows a confirmation with its consequence |
| UI-05 | Error messages say what happened and what to do next; no error codes alone |
| UI-06 | Veg / non-veg marker uses the standard green / brown symbol plus text label (accessibility) |

### 3.2 Hardware Interfaces
GPS and network on Android devices; device speaker for restaurant alerts (browser audio permission must be requested on dashboard login); camera for issue photos and KYC documents.

### 3.3 Software Interfaces (integrations)
| ID | System | Purpose | Key interactions | Failure handling |
|---|---|---|---|---|
| IF-01 | Payment gateway (licensed PA) | Online payments, refunds | Create payment order → hosted checkout/SDK → **webhook** (success/failure) → refund API → status query API → settlement reports | Webhooks verified by signature; idempotency key per order; if no webhook in 2 min, poll status; unresolved pending orders auto-resolved within 15 min (NFR-REL-04) |
| IF-02 | Maps platform | Geocoding, zone check, travel time/distance, map display | Geocode address; point-in-polygon zone check (done in-house on stored polygon); travel time rider→restaurant→customer; map SDK in apps | If travel-time call fails, use straight-line distance × road factor 1.4 [ASSUMPTION] (BRU-16); call budget per NFR-PERF-05 |
| IF-03 | SMS provider (DLT) | OTP, critical notifications | Send templated SMS; delivery receipt | Retry once; second provider not in MVP; OTP resend allowed after 30 s |
| IF-04 | Push (FCM) | Status updates, offers, alerts | Send to device token; topic per restaurant | Critical events (confirmation, cancellation, refund) also via SMS; rider offers re-sent if no delivery receipt in 5 s |
| IF-05 | Masked calling (Should) | Restaurant/rider ↔ customer calls | Request virtual number bound to order for its active life; unbind on delivery/cancel + 1 h | Fallback: "Call support" button – support relays call (D-10) |
| IF-06 | Google Maps app (on device) | Rider navigation | Deep link with destination coordinates | If not installed, open browser maps link |

### 3.4 Communications Interfaces
HTTPS (TLS 1.2+) for all client–server traffic; webhooks over HTTPS with signature verification; real-time updates to dashboard and apps via push or persistent connection (technology choice: CTO).

---

## 4. System Features
System features are specified in **FF-FRD-001** (what), **FF-US-001** + **FF-AC-001** (who/why + how verified) and **FF-UC-001** (end-to-end interactions). This section specifies **behaviour that cuts across modules** and must be identical everywhere.

## 5. Cross-Module Behaviour Specifications

### 5.1 Bill Calculation (BR-03, BRU-02 – 05, BRU-45)
All amounts in paise; rounding to nearest rupee only at the final "amount payable" line, with the rounding shown.

| Line | Calculation | Shown to customer |
|---|---|---|
| Item total | Σ (item price + selected add-on prices) × qty | Yes |
| Packaging | Σ (item packaging charge × qty) (if US-027 delivered) | Yes, if > 0 |
| Delivery fee | Slab by road distance restaurant → address (BRU-04) | Yes |
| Platform fee | Fixed (BRU-05) | Yes |
| Discount | Promo value (BRU-38); cannot exceed item total | Yes, as negative |
| Taxes | Per tax line from configurable tax-rate table (rates set by Finance per tax advisor – CR-02) | Yes, itemised |
| **Amount payable** | Sum of the above, rounded | Yes |

**Rule:** the amount charged must equal the amount displayed at the moment the customer taps Pay (BR-03 criterion). If anything changes (price, availability, fee), the bill is recalculated and the customer must confirm again.

### 5.2 Dispatch Algorithm (BR-18, BRU-12 – 18, US-045 – 047)
```
On order ACCEPTED:
    FRT = accepted_at + prep_time
    dispatch_at = FRT − (estimated rider travel time to restaurant) − buffer(Cfg 2 min)
    if dispatch_at ≤ now: start search immediately
On prep time EXTENDED or FOOD READY: recompute FRT and dispatch_at (FR-DSP-05)

Search:
    candidates = eligible riders (BRU-12) within Cfg radius (3 km) of restaurant
    rank by travel time to restaurant (BRU-16); nearest only – the longest-idle tie-break was removed by D-15
    offer to best candidate; wait offer timeout (BRU-13, 30 s)
    on decline/timeout: next candidate (never re-offer to same rider for this order within 10 min)
    if no acceptance 5 min after search start: alert Ops (BRU-17) – search continues
    if food READY for 15 min and no rider: prompt Ops to cancel (BRU-25, FR-DSP-06)
```
*Travel time estimates are cached per rider for 60 s to control maps cost (NFR-PERF-05).*

### 5.3 ETA Calculation (BR-05, BRU-44)
ETA (shown to customer) = now + remaining prep time (until FRT) + max(0, rider-to-restaurant time − remaining prep) + restaurant-to-customer travel time + handover buffer (Cfg 3 min).
Recalculated on every status change and every 2 min during the trip (NFR-PERF-05). If the new ETA is > 10 min later than the last notified ETA, notify the customer (FR-CUS-19).

### 5.4 Refund Computation (BR-06, BRU-20 – 29)
| Scenario | Refund amount |
|---|---|
| Full refund rules (BRU-20, 21, 22, 24, 25, 26, 27) | Entire amount paid, incl. fees and taxes |
| Customer cancels after grace (BRU-23) | ₹0 unless CS override (override amount ≤ amount paid, reason mandatory) |
| Item-level issue (BRU-28) | Item price × affected qty + proportionate packaging + tax on those lines; delivery and platform fee not refunded unless whole order affected |
| Partial-item unavailability chosen by customer (FR-RES-12) | Same as item-level |
| COD order | Paid via UPI/bank transfer after CS collects details (BRU-29) |

Each refund records: cause code, rule ID, amount, cost bearer (customer / restaurant / FoodFlow), approver, gateway reference.

### 5.5 Notifications Matrix
| Event | Customer | Restaurant | Rider | Ops |
|---|---|---|---|---|
| Order placed | Push + SMS | Alert (repeating) | – | Board |
| Accepted | Push | – | – | Board |
| Rejected / auto-cancelled | Push + SMS (with refund info) | – | – | Board |
| Customer cancels after acceptance *(v1.1)* | Push (refund amount) | **Alert (repeating until acknowledged)** | Push if assigned | Board |
| Rider assigned | Push | Dashboard | Offer (push) | Board |
| ETA slip > 10 min | Push | – | – | Flag |
| Picked up | Push (+ OTP shown) | Dashboard | – | Board |
| Delivered | Push (rate prompt) | Dashboard | Earnings update | Board |
| Refund initiated | Push + SMS | – | – | – |
| No rider 5 min / ready 15 min | – | – | – | Alert |
| SOS | – | – | – | **Critical alert** |

---

## 6. Order State Model

### 6.1 States
`PAYMENT_PENDING` → `PLACED` → `ACCEPTED` → `READY` → `PICKED_UP` → `DELIVERED`; terminal `CANCELLED`, `PAYMENT_FAILED`. Sub-status on ACCEPTED: `rider_assigned` (yes/no), `prep_extended` (yes/no).

```mermaid
stateDiagram-v2
    [*] --> PAYMENT_PENDING: online checkout started
    [*] --> PLACED: COD order placed
    PAYMENT_PENDING --> PLACED: gateway success webhook
    PAYMENT_PENDING --> PAYMENT_FAILED: failure webhook / 15-min timeout
    PLACED --> ACCEPTED: restaurant accepts + prep time
    PLACED --> CANCELLED: customer (BRU-20) / timeout (BRU-21) / reject (BRU-24)
    ACCEPTED --> READY: food ready
    ACCEPTED --> CANCELLED: grace (BRU-22) / after grace (BRU-23) / restaurant (BRU-24) / Ops
    READY --> PICKED_UP: rider confirms pickup
    READY --> CANCELLED: no rider 15 min (BRU-25) / Ops
    PICKED_UP --> DELIVERED: valid OTP or Ops override (BRU-19)
    PICKED_UP --> CANCELLED: undeliverable (BRU-26, BRU-31, BRU-41)
    DELIVERED --> [*]
    CANCELLED --> [*]
    PAYMENT_FAILED --> [*]
```

### 6.2 Transition Table
| # | From → To | Triggered by | Guard / rule | Side effects |
|---|---|---|---|---|
| T1 | PAYMENT_PENDING → PLACED | Gateway webhook (verified) | Amount matches order | Notify restaurant (alert), customer; start acceptance timer |
| T2 | PAYMENT_PENDING → PAYMENT_FAILED | Failure webhook or 15 min timeout | – | If debit later confirmed → automatic refund (BRU-27) |
| T3 | PLACED → ACCEPTED | Restaurant | Prep time from allowed list | Compute FRT, dispatch_at; notify customer |
| T4 | PLACED → CANCELLED | Customer / system timer / restaurant | BRU-20, 21, 24 | Full refund; KPI cause code |
| T5 | ACCEPTED → READY | Restaurant | – | Recompute dispatch; notify rider if assigned |
| T6 | ACCEPTED → CANCELLED | Customer / restaurant / Ops | BRU-22, 23, 24 | Refund per §5.4; release rider |
| T7 | READY → PICKED_UP | Rider | Rider is assigned rider; geofence ≤ 200 m of restaurant [ASSUMPTION] | Show OTP to customer; start live tracking |
| T8 | READY → CANCELLED | Ops | BRU-25 | Full refund; restaurant still paid |
| T9 | PICKED_UP → DELIVERED | Rider | Valid OTP, or Ops override with reason | Rating prompt; rider earnings; COD cash-in-hand update |
| T10 | PICKED_UP → CANCELLED | Ops | BRU-26, 31, 41 | Per rule; incident record |

Any transition not in this table must be **rejected by the system** and logged.

---

## 7. Data Requirements

### 7.1 Logical Data Model (key entities)
```mermaid
erDiagram
    CUSTOMER ||--o{ ADDRESS : has
    CUSTOMER ||--o{ ORDER : places
    RESTAURANT ||--o{ RESTAURANT_USER : employs
    RESTAURANT ||--o{ MENU_CATEGORY : has
    MENU_CATEGORY ||--o{ MENU_ITEM : contains
    MENU_ITEM ||--o{ ADD_ON : offers
    RESTAURANT ||--o{ ORDER : fulfils
    ORDER ||--|{ ORDER_ITEM : contains
    ORDER ||--o{ PAYMENT : paid_by
    ORDER ||--o{ REFUND : may_have
    ORDER ||--o{ ORDER_EVENT : logs
    ORDER ||--o{ DISPATCH_OFFER : generates
    RIDER ||--o{ DISPATCH_OFFER : receives
    RIDER ||--o{ ORDER : delivers
    RIDER ||--o{ COD_DEPOSIT : makes
    ORDER ||--o| RATING : receives
    ORDER ||--o{ ISSUE : may_have
    ORDER ||--|| INVOICE : billed_by
    PAYOUT ||--|{ PAYOUT_LINE : contains
    ZONE ||--o{ RESTAURANT : contains
    PROMO_CODE ||--o{ ORDER : applied_to
    ADMIN_USER ||--o{ AUDIT_LOG : creates
```

### 7.2 Data Classification & Retention (to be confirmed by legal – CR-01)
| Data | Class | Retention [ASSUMPTION] | Access |
|---|---|---|---|
| Customer phone, addresses | Personal | Account life + 1 year after deletion request processing, unless legal hold | Customer; Support (masked except last 4 digits) |
| Rider KYC documents, bank details | Sensitive personal / financial | Engagement + period required by law | Ops (verification), Finance (bank) |
| Rider location history | Personal | 90 days (NFR-PRIV-03) | Ops for disputes |
| Orders, payments, invoices | Financial / tax | As required by tax law (advisor to confirm) | Finance |
| Audit log | Compliance | ≥ 1 year (NFR-AUD-01) | Super admin, compliance |

### 7.3 Reports and Exports
Restaurant payout statement (weekly) · Rider payout statement (twice weekly) · Daily COD reconciliation · GST invoice per order · KPI extract (daily/weekly – KPI-01 to 12) · Refund register (cause, bearer, approver).

---

## 8. Critical Integrations & Technical Dependencies

| ID | Dependency | Why critical | Risk if late | Lead time / owner | Mitigation |
|---|---|---|---|---|---|
| TD-01 | Payment gateway sandbox (Week 5) and live account (Week 8) | No online orders without it | Launch blocked (R-05) | KYC days–weeks; Finance | Apply now; backup gateway shortlisted; COD-only fallback decision pre-agreed |
| TD-02 | Maps API keys, billing and quotas | Zone check, dispatch, ETA, tracking | Dispatch untestable | Days; CTO | Billing alerts; straight-line fallback |
| TD-03 | DLT registration + OTP template approval | Nobody can log in | Login blocked | Can take weeks [PUBLIC-UNVERIFIED]; CTO | Start Week 5; test with provider's pre-approved template if allowed |
| TD-04 | Push (FCM) project | Restaurant alerts, rider offers | Core flow broken | Days; CTO | – |
| TD-05 | Masked calling vendor | BR-15 (Should) | Fallback to support relay | 1–2 weeks; CTO | Fallback exists |
| TD-06 | Google Play developer account + internal test track | Distribution to UAT testers and launch | Launch delay (R-06) | Account verification may take days; CTO | Create in Week 5 |
| TD-07 | Cloud environments (dev, staging, prod), CI/CD, monitoring | Every sprint depends on it | Sprint 1 starts late | Sprint 0; CTO | Sprint 0 exit criteria |
| TD-08 | Hindi translations | US-043 | Feature slips to R1.1 | Week 9; Ops | English + icons fallback |
| TD-09 | Legal confirmation of CR-01 – CR-10 and tax rates | Bill, invoices, consent, retention | Rework of pricing/invoice logic | Week 6; Finance | Tax-rate table configurable (§5.1) so rates can change without code |

---

## 9. Open Issues (TBD Log)
| TBD | Item | Owner | Due | Status at go-live *(v1.2)* |
|---|---|---|---|---|
| TBD-01 | Tax rates and lines on bill (food vs delivery fee vs platform fee) | Finance + tax advisor | Week 6 | **Closed 23-Feb** – 5 % food and packaging, 18 % fees [SIMULATED approval; real rates need a tax advisor]. 11 weeks late (R-21) |
| TBD-02 | Restaurant penalty amount (BRU-10) | Ops + Finance | Week 6 | **Closed 25-Feb** (found open during handover): ₹0 in the pilot – the BRU-10 flag and Ops review apply, no money penalty; amount to be set after 4 pilot weeks [SIMULATED decision by Ops + Finance] |
| TBD-03 | Pickup geofence radius (T7) – 200 m assumed | Ops + CTO | Sprint 2 | **Closed** – 200 m confirmed, with GPS-accuracy allowance (DQ-24, AC-039-02 v1.4) |
| TBD-04 | Road-distance factor for fallback (IF-02) – 1.4 assumed | CTO | Sprint 1 | **In use as assumed (1.4)**, never formally confirmed – CTO to check against pilot data in week 2 |
| TBD-05 | Data retention periods (§7.2) | Legal | Week 6 | **Closed 24-Feb** in the legal advisor's BR-27 checklist: location history 90 days [SIMULATED] |
| TBD-06 | Promo daily budget cap (BRU-38) | Finance | Sprint 2 | Deferred with promo codes to R1.1 (US-011) |
| TBD-07 | Capacity gap response (D-13, FF-RPM-001 §3) | Sponsor + CTO | **Closed** – A + B accepted at Gate 4 | Closed |

## 10. Approval
| Role | Name | Decision | Date | Signature |
|---|---|---|---|---|
| Sponsor / Product Owner | Arjun Rao (fictional) – recorded by the author on the Sponsor's behalf | Approved at Gate 4 (simulated) | 15-Dec-2026 | *[SIMULATED]* |
| CTO (technical feasibility) | Neha Kapoor (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| QA Lead (testability) | Rahul Verma (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| Head of Operations | Vikram Singh (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| Business Analyst (author) | Ayush Dubey | Submitted | 15-Dec-2026 | – |
