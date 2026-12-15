# Navigation Structure

| Document Control | |
|---|---|
| Document ID | FF-UX-002 |
| Version | 1.0 – Submitted for Gate 6 |
| Owner | Ayush Dubey, Business Analyst (with Sana Sheikh, UX – fictional) |
| Reviewers | Neha Kapoor (CTO), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 6) |
| Status | **Approved – Gate 6 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

Navigation structure (information architecture) defines **where each screen lives and how users get there**. Screen IDs come from FF-UX-001. The customer's order path is in FF-PM-008. This document adds the **global navigation** of each app and the rules for back, deep links and notifications.

## 1. Navigation Patterns by Interface
| Interface | Primary navigation | Why |
|---|---|---|
| Customer app | Bottom tab bar (4 tabs) + linear order flow + bottom sheets for decisions | Familiar pattern for consumer apps; one-hand use |
| Restaurant dashboard | Left sidebar (5 items); Orders is the home and never hidden by other pages | Staff glance from a distance; new-order alert must show on **every** page (UI-02) |
| Rider app | **Task-driven**, not menu-driven: during a trip the screen shows only the current step; tabs only when idle | Safety while riding; one primary action per screen (UI-03) |
| Admin panel | Left sidebar grouped by job; items shown only if the role permits | Role-based access (US-048); exception-first home |

## 2. Customer App Sitemap
```mermaid
flowchart TB
    S01["CUS-S01 Splash"] --> S02["CUS-S02 Login"] --> TAB{{"Bottom tabs"}}
    TAB --> H["Home - CUS-S03"]
    TAB --> SR["Search - CUS-S03a"]
    TAB --> OR["Orders - CUS-S15"]
    TAB --> AC["Account - CUS-S16"]
    H --> S04["CUS-S04 Category list"] --> S05["CUS-S05/06 Restaurant and menu"]
    H --> S05
    SR --> S05
    S05 --> S06a["CUS-S06a Customise item - sheet"]
    S05 --> S07["CUS-S07 Cart"] --> S08["CUS-S08 Checkout"] --> S09["CUS-S09 Payment"]
    S09 --> S10["CUS-S10 Confirmation"] --> S11["CUS-S11 Preparing"] --> S12["CUS-S12 Tracking"] --> S13["CUS-S13 Delivered"] --> S14["CUS-S14 Rating"]
    S09 --> S09x["CUS-S09x Payment failed"]
    S11 --> SX1["CUS-SX1 Cancel - sheet"]
    OR --> S11
    OR --> SX2["CUS-SX2 Report issue"]
    S13 --> SX2
    AC --> AD["Addresses"]
    AC --> PR["Privacy, consent, delete account"]
    AC --> HP["Help and grievance contact"]
```

**Active order shortcut:** while an order is active, a persistent strip above the tab bar ("Arriving 8:26 pm ›") opens S11/S12 from any tab.

## 3. Restaurant Dashboard Sitemap
```mermaid
flowchart LR
    R01["RES-R01 Login"] --> R02["RES-R02 Orders board - home"]
    R02 --> R03["RES-R03 Accept or reject - dialog"]
    R02 --> R04["RES-R04 Order detail"]
    R02 --> R07["RES-R07 Store status - header control"]
    R01 --> M["Menu"]
    M --> R05["RES-R05 Menu management"] --> R06["RES-R06 Item editor - owner only"]
    R01 --> E["Earnings - R08, R1.1"]
    R01 --> RT["Ratings - R09, R1.1"]
    R01 --> ST["Staff - R10, owner only"]
```
| Rule | Detail |
|---|---|
| Global alert | The new-order banner overlays every page, and tapping it opens RES-R03 |
| Role visibility | Staff do not see Item editor, Earnings or Staff (US-024) |
| Session | Staff session lasts 12 h (BRU-43), covering one service shift without re-login |

## 4. Rider App Flow
```mermaid
flowchart TB
    D01["RID-D01 Login"] --> D02{"Verified and oriented?"}
    D02 -->|No| D02s["RID-D02 Verification status"]
    D02 -->|Yes| D03["RID-D03 Home - online toggle"]
    D03 --> D04["RID-D04 Offer - 30 s"]
    D04 -->|Decline or timeout| D03
    D04 -->|Accept| D05["RID-D05 To restaurant"] --> D06["RID-D06 Pickup"] --> D07["RID-D07 To customer"] --> D08["RID-D08 Deliver - OTP and COD"] --> D03
    D07 --> D11["RID-D11 Customer unreachable"]
    D03 --> D09["RID-D09 Earnings - tab"]
    D03 --> D10["RID-D10 COD deposit"]
    D03 --> PF["Profile - language D13, helpline, SOS D12 R1.1"]
```
| Rule | Detail |
|---|---|
| Trip lock | During a trip the tab bar is hidden. Back cannot skip a step; only Ops can reverse a status |
| Interruptions | Offers never interrupt an active trip (one order per rider, BRU-18) |
| Always reachable | The Ops helpline is visible on every trip screen |

## 5. Admin Panel Sitemap (menu filtered by role)
| Menu group | Screens | Ops exec | Support | Finance | Super admin |
|---|---|---|---|---|---|
| Live orders | A02, A03 | ✔ | ✔ (view, cancel) | view | ✔ |
| Issues and refunds | A04, A10 | ✔ (approve > ₹300) | ✔ (≤ ₹300) | ✔ (approve, A10) | ✔ |
| Restaurants | A05 | ✔ | view | view | ✔ |
| Riders | A06 | ✔ | view | view | ✔ |
| Customers | A14 | ✔ | ✔ | view | ✔ |
| Payouts and COD | A09 | – | – | ✔ | view |
| Configuration | A07, A08 | Ops parameters | – | Fee/COD/payout parameters | Session/OTP |
| Reports | A13 | ✔ | – | ✔ | ✔ |
| Users and roles, Audit log | A11, A12 | – | – | – | ✔ |

*The permission matrix above is a proposal to be confirmed against FR-ADM-01 in Sprint 1 refinement (FB-05).*

## 6. Cross-App Navigation Rules
| ID | Rule |
|---|---|
| NAV-01 | **Push notification deep links** open the specific order screen, not the home screen (customer → S11/S12/SX3; rider → D04; restaurant → R03) |
| NAV-02 | **Android back** never leaves a payment in an unknown state. Back from S09 asks "Cancel payment?" and returns to S08 |
| NAV-03 | After an order is placed, back from S10/S11 goes to Home, never to Checkout (prevents a duplicate order) |
| NAV-04 | Every screen has one clear title and no more than one primary button |
| NAV-05 | Session expiry mid-flow returns the user to the same screen after login (the cart is kept) |
| NAV-06 | Lost connectivity shows a banner and keeps the last known order state. Actions queue only where safe; payment and OTP need a live connection |
