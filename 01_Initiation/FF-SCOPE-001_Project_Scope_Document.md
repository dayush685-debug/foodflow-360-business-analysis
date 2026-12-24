# Project Scope Document (incl. In-Scope / Out-of-Scope Matrix)

| Document Control | |
|---|---|
| Document ID | FF-SCOPE-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: release split stated (QI-09). Before that: v1.1 Revised after Gate 2 (Phase 3) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated); Neha Kapoor, Tech Lead (fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

---

## 1. Scope Statement
The project will deliver a **pilot-ready MVP** of the FoodFlow platform for **one delivery zone in one city**, consisting of four interfaces and the minimum integrations needed to take, pay for, dispatch, track and rate a food order end-to-end. The MVP's purpose is to **test the business hypotheses in FF-PS-001**, not to reach feature parity with incumbents.

**Scope principle:** a feature is in the MVP only if (a) an order cannot be completed safely without it, or (b) it directly moves a KPI in FF-OBJ-001, or (c) it is legally required.

## 2. Project Deliverables
| # | Deliverable | Type |
|---|---|---|
| 1 | Customer mobile app (Android) | Product |
| 2 | Restaurant partner web dashboard (responsive, works on tablet/phone browser) | Product |
| 3 | Delivery partner mobile app (Android) | Product |
| 4 | Admin web panel | Product |
| 5 | Backend services & integrations (payments, maps, OTP, push) | Product |
| 6 | BA documentation set (Charter → Closure) | Project |
| 7 | Test & UAT evidence, release notes, user manuals, handover pack | Project |

## 3. In-Scope / Out-of-Scope Matrix

### 3.1 Customer App
| ID | Capability | Scope | Rationale |
|---|---|---|---|
| SC-C-01 | Phone number + OTP sign-up/login | **IN** | Lowest-friction auth in India; no password resets |
| SC-C-02 | Delivery address with map pin & saved addresses | **IN** | Address accuracy drives delivery success |
| SC-C-03 | Restaurant listing within zone (open/closed, ETA, rating) | **IN** | Core |
| SC-C-04 | Search (restaurant, dish) + filters (veg, cuisine, rating, delivery time) | **IN** | Core discovery |
| SC-C-05 | Menu browsing, item customisation (size/add-ons) | **IN** | Core |
| SC-C-06 | Single-restaurant cart, transparent bill breakdown | **IN** | Supports DH-03 |
| SC-C-07 | Online payment via gateway (UPI, cards, net banking) | **IN** | Core |
| SC-C-08 | Cash on Delivery with cap | **IN – pending D-03** | Tier-2 demand vs. fraud risk |
| SC-C-09 | One flat-discount promo code type (admin-configured) | **IN – pending D-05** | Acquisition lever |
| SC-C-10 | Order status tracking + rider live location after pickup | **IN** | Reduces "where is my order" contacts |
| SC-C-11 | Cancel order (rules-based by order stage) | **IN** | Business rule clarity |
| SC-C-12 | Rate restaurant & rider | **IN** | KPI-10 |
| SC-C-13 | Order history & reorder | **IN** | KPI-11 repeat rate |
| SC-C-14 | Raise an issue (form + callback), refund status view | **IN** | Support without chat |
| SC-C-15 | Push + SMS notifications for key status changes | **IN** | Core |
| SC-C-16 | Multi-restaurant cart | OUT | High complexity (split dispatch) |
| SC-C-17 | Scheduled / pre-orders | OUT – Phase 2 | Adds slot & capacity logic |
| SC-C-18 | Wallet / stored value | OUT | Needs RBI PPI licence (C-06) |
| SC-C-19 | Subscriptions, loyalty, memberships | OUT – Phase 2 | Validate repeat behaviour first |
| SC-C-20 | In-app live chat support | OUT – Phase 2 | Staffing cost; form + callback suffices for pilot volume |
| SC-C-21 | Personalised / AI recommendations | OUT | No data yet; no ML capability (C-03) |
| SC-C-22 | Tipping | OUT – Phase 2 | Nice-to-have |
| SC-C-23 | iOS app | OUT – pending D-02 | See charter D-02 |
| SC-C-24 | Customer web ordering site | OUT | App-first pilot |
| SC-C-25 | Regional language UI (e.g., Hindi) | OUT – Phase 2 | Validate need in Phase 2 survey |
| SC-C-26 | Dine-in, table booking, grocery, pick-up & drop | OUT | Different businesses |

### 3.2 Restaurant Dashboard
| ID | Capability | Scope | Rationale |
|---|---|---|---|
| SC-R-01 | Login (OTP / email) with owner and staff roles | **IN** | Staff handle peak hours |
| SC-R-02 | Menu management: categories, items, price, photo, veg flag, add-ons | **IN** | Core |
| SC-R-03 | One-tap item in-stock / out-of-stock toggle | **IN** | Addresses root cause in FF-PS-001 §3 |
| SC-R-04 | Store open / close / pause (busy mode) | **IN** | Prevents unfulfillable orders |
| SC-R-05 | New order alert (sound) → accept with prep time / reject with reason | **IN** | KPI-03, KPI-04 |
| SC-R-06 | Order queue & "food ready" marking | **IN** | Feeds prep-time-aware dispatch |
| SC-R-07 | Earnings & payout statements (read-only) | **IN** | Transparency |
| SC-R-08 | View ratings/reviews | **IN** | Feedback loop |
| SC-R-09 | Self-serve onboarding with document upload (FSSAI, GST, bank) | **IN** – admin approves manually | Compliance (C-04) |
| SC-R-10 | POS / kitchen display integrations | OUT | Integration cost; few pilot restaurants have POS [ASSUMPTION] |
| SC-R-11 | Restaurant-run promotions | OUT – Phase 2 | |
| SC-R-12 | Native restaurant mobile app | OUT | Responsive web is enough for pilot |
| SC-R-13 | Advanced analytics | OUT – Phase 2 | |

### 3.3 Delivery Partner App
| ID | Capability | Scope | Rationale |
|---|---|---|---|
| SC-D-01 | Login + KYC document upload (ID, licence, bank) | **IN** – admin approves manually | Compliance & safety |
| SC-D-02 | Online / offline toggle | **IN** | Availability for dispatch |
| SC-D-03 | Receive assignment offer → accept / decline within timeout | **IN** | Core dispatch |
| SC-D-04 | Navigation via hand-off to Google Maps app | **IN** | Avoid building in-app navigation |
| SC-D-05 | Arrived / picked up / delivered status updates | **IN** | Tracking & KPIs |
| SC-D-06 | Delivery confirmation via customer OTP (for prepaid and COD) | **IN** | Reduces "not delivered" disputes |
| SC-D-07 | COD cash collected tracking | **IN – if D-03 accepted** | Cash reconciliation |
| SC-D-08 | Earnings summary (per order, daily, weekly) | **IN** | Transparency (PH-04) |
| SC-D-09 | In-app turn-by-turn navigation | OUT | Use Google Maps |
| SC-D-10 | Batched / multi-order delivery | OUT – Phase 2 | Needs density first |
| SC-D-11 | Automated instant payouts | OUT – Phase 2 | Weekly bank transfer by Finance |
| SC-D-12 | Incentive / gamification engine | OUT – Phase 2 | |

### 3.4 Admin Panel & Platform
| ID | Capability | Scope | Rationale |
|---|---|---|---|
| SC-A-01 | Restaurant & rider onboarding approval | **IN** | Compliance |
| SC-A-02 | Live order monitor with status & delay flags | **IN** | Ops control |
| SC-A-03 | Manual rider reassignment / order cancellation | **IN** | Exception handling |
| SC-A-04 | Refund initiation (full/partial) via gateway | **IN** | Core |
| SC-A-05 | Configuration: zone boundary, delivery fee, commission %, COD cap, promo code | **IN** | BO-07b config-not-code |
| SC-A-06 | Basic KPI dashboard (KPI-03 to KPI-12) | **IN** | Measure objectives |
| SC-A-07 | Payout statement generation (export for Finance) | **IN** | Restaurants & riders paid weekly, manually |
| SC-A-08 | Rules-based auto-dispatch (nearest available rider, timed to prep time) | **IN** | DH-02 |
| SC-A-09 | ML-based dispatch / demand forecasting | OUT | C-03 |
| SC-A-10 | Surge / dynamic pricing | OUT | Customer-trust risk in pilot |
| SC-A-11 | Multi-city management | OUT – design for it (BO-07b), don't build UI | |
| SC-A-12 | CRM / marketing automation | OUT | Use external tools if needed |

### 3.5 Integrations (In Scope)
| ID | Integration | Example provider [ASSUMPTION – final choice in Phase 4] |
|---|---|---|
| SC-I-01 | Payment gateway (payments, refunds, webhooks) | Razorpay / PayU / Cashfree |
| SC-I-02 | Maps (geocoding, distance, live location display) | Google Maps Platform / Mappls |
| SC-I-03 | SMS OTP | MSG91 / similar DLT-registered provider |
| SC-I-04 | Push notifications | Firebase Cloud Messaging |

## 4. Project (non-product) Scope
**In:** requirements, design, development, QA, UAT, pilot deployment, handover, 1 week hypercare.
**Out:** marketing campaigns, restaurant field sales, rider recruitment drives, customer support staffing, long-term maintenance contract (proposed in Phase 12).

## 5. Acceptance of Scope
Scope is accepted when Gate 1 is approved. After that, any addition, removal or material change follows the Change Request process (FF-CR register, Phase 7) with impact analysis on cost, time, risk and KPIs.

## 6. Scope Changes Approved at Gate 2 (v1.1)
Approved through FF-RSO-001 (Gate 2, 15-Dec-2026, simulated Sponsor approval given by the learner). These amend §3.

| Ref | Change | Affects | New status |
|---|---|---|---|
| SD-01 | Rider app available in Hindi | §3.3 (new SC-D-13) | **IN – Should** |
| SD-02 | Masked calling integration for restaurant/rider ↔ customer contact | §3.5 (new SC-I-05) | **IN – Should** (D-10) |
| SD-03 | Packaging charge per menu item | §3.2 (new SC-R-14) | **IN – Should** |
| SD-04 | Extend prep time; mark item unavailable within an accepted order | §3.2 SC-R-05/06 | **IN** – Must / Should |
| SD-05 | Rider SOS button | §3.3 (new SC-D-14) | **IN – Should** |
| SD-06 | Restaurant self-onboarding (SC-R-09) downgraded; Ops-assisted onboarding via admin is the Must path | §3.2, §3.4 | SC-R-09 → **Should** |
| SD-07 | Commission model configurable as % or flat fee | §3.4 SC-A-05 | **IN – Must** |
| SD-08 | KPI dashboard (SC-A-06) downgraded; KPI event capture is Must | §3.4 | SC-A-06 → **Should** |
| SD-09 | Rider wait-time compensation | §3.3 (new SC-D-15) | **IN – Could** (D-09) |

## 7. Release Split After Gate 4 (v1.2, 24-Dec-2026)
Decision D-13 kept the scope above but split its delivery. **R1.0 (pilot launch)** contains the Must stories. Capabilities marked **IN – Should** in §6, plus promo code (SC-C-09), reorder (SC-C-13) and ratings view (SC-R-08), are delivered in **R1.1**. The KPI dashboard (SC-A-06) is replaced at launch by data exports. FF-MVP-001 is the current release plan.
