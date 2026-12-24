# Requirement Prioritisation Matrix & Capacity Check

| Document Control | |
|---|---|
| Document ID | FF-RPM-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: §6 look-back (QI-29). Before that: v1.0 Approved at Gate 4 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Karan Malhotra (PM), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 4) |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval – D-13 Options A + B accepted |

MoSCoW (FF-PRIO-001) answers **"is it in this release?"** This matrix answers two further questions:
1. **In what order should we build and protect things?** (weighted scoring)
2. **Does the Must-have scope actually fit the team's capacity?** (capacity check)

## 1. Weighted Scoring by Epic

**Criteria and weights** (agreed with PM and CTO – simulated):

| Criterion | Weight | Scale (1 → 5) |
|---|---|---|
| Business value – KPI impact | 30% | No KPI link → directly moves a headline KPI |
| Pain severity – discovery evidence | 20% | Not raised → top pain for a stakeholder group |
| Launch-critical / compliance | 20% | Optional → launch blocked or illegal without it |
| Risk reduction | 10% | None → removes a top-5 risk |
| Effort (inverse) | 20% | > 40 pts = 1 · 26–40 = 2 · 16–25 = 3 · 11–15 = 4 · ≤ 10 = 5 |

| Rank | Epic | Points | Value | Pain | Launch / compliance | Risk | Effort | **Weighted score** |
|---|---|---|---|---|---|---|---|---|
| 1 | EP-11 Dispatch | 18 | 5 | 5 | 5 | 5 | 3 | **4.6** |
| 2 | EP-03 Cart & Checkout | 9 | 5 | 4 | 5 | 2 | 5 | **4.5** |
| 3 | EP-04 Payments | 14 | 5 | 3 | 5 | 4 | 4 | **4.3** |
| 3 | EP-09 Restaurant Order Handling | 30 | 5 | 5 | 5 | 4 | 2 | **4.3** |
| 5 | EP-06 Cancellations, Issues & Refunds | 12 | 4 | 4 | 5 | 4 | 4 | **4.2** |
| 6 | EP-05 Tracking & Notifications | 14 | 4 | 5 | 4 | 3 | 4 | **4.1** |
| 6 | EP-08 Restaurant Menu & Store | 14 | 4 | 4 | 5 | 3 | 4 | **4.1** |
| 8 | EP-10 Delivery Partner App | 39 | 4 | 5 | 5 | 4 | 2 | **4.0** |
| 9 | EP-02 Discovery & Search | 18 | 5 | 3 | 5 | 2 | 3 | **3.9** |
| 10 | EP-12 Admin & Operations | 52 | 4 | 3 | 5 | 5 | 1 | **3.5** |
| 11 | EP-01 Customer Access & Consent | 15 | 3 | 2 | 5 | 3 | 4 | **3.4** |
| 11 | EP-13 Platform Services & Integrations | 13 | 3 | 2 | 5 | 3 | 4 | **3.4** |
| 13 | EP-07 Ratings & Repeat Orders | 6 | 3 | 2 | 3 | 2 | 5 | **3.1** |

*Weighted score = Σ(score × weight). Example EP-11: 5×0.3 + 5×0.2 + 5×0.2 + 5×0.1 + 3×0.2 = 4.6.*

**How to use this (and how not to):**
- It does **not** decide scope. EP-12 Admin scores lower but is Must, because the pilot can't run without it.
- It **does** guide: (a) build order: high-score, high-risk epics first, so problems surface early; (b) where QA effort concentrates (dispatch, payments, order handling); (c) which Should items to fight for if capacity appears.

### Value vs Effort View
| | **Lower effort (≤ 15 pts)** | **Higher effort (> 15 pts)** |
|---|---|---|
| **Higher value (≥ 4.0)** | **Quick wins:** EP-03, EP-04, EP-06, EP-05, EP-08 | **Strategic core:** EP-11, EP-09, EP-10 |
| **Lower value (< 4.0)** | **Fill-ins:** EP-01, EP-13, EP-07 | **Necessary heavy lifting:** EP-02, EP-12 – simplify where possible |

## 2. Recommended Build Sequence (input to Phase 7 sprint planning)
| Sprint | Weeks | Focus | Why this order |
|---|---|---|---|
| Sprint 0 | W5 | Environments, CI/CD, data model, state machine skeleton; EP-13 enablers; gateway sandbox; DLT application | Integrations have the longest external lead times (SRS §8) |
| Sprint 1 | W6–W7 | EP-01, EP-02, EP-08, EP-09 core (alert, accept, ready), EP-03, payments sandbox flow | Restaurant and customer happy path end-to-end early |
| Sprint 2 | W8–W9 | EP-11 dispatch, EP-10 rider app, EP-05 tracking, EP-04 live payments, EP-12 core (board, refunds, config) | Highest-risk logic while there's still time to fix it |
| Sprint 3 | W10 | EP-06, EP-07, payouts/invoices, hardening | Lower-risk features + defect fixing before UAT |

## 3. Capacity Check – Does the Must Scope Fit?

### 3.1 Inputs [ASSUMPTION – simulated CTO estimate]
| Input | Value | Basis |
|---|---|---|
| Developers | 5 (2 mobile, 2 backend, 1 web) | FF-BUDGET-001 |
| Point calibration | 1 point ≈ 0.5 ideal developer-day | CTO reference story: US-010 (3 pts) ≈ 1.5 days |
| Focus factor | 60% | Meetings, reviews, defects, integration issues – typical for a new team |
| Working days | S0: 5 (50% on setup) · S1: 9 (26-Jan holiday) · S2: 10 · S3: 5 (50% hardening) | FF-PLAN-001 |

### 3.2 Calculation
| Sprint | Dev-days | × focus 60% | × feature share | Ideal days | **Points** |
|---|---|---|---|---|---|
| Sprint 0 | 5 × 5 = 25 | 15 | 50% | 7.5 | **15** |
| Sprint 1 | 5 × 9 = 45 | 27 | 100% | 27 | **54** |
| Sprint 2 | 5 × 10 = 50 | 30 | 100% | 30 | **60** |
| Sprint 3 | 5 × 5 = 25 | 15 | 50% | 7.5 | **15** |
| **Total capacity** | | | | **72** | **≈ 144** |

| Backlog | Points |
|---|---|
| Must stories (52) | **204** (191 after D-13 – see §5) |
| Should stories (12) | 45 |
| Could (1) | 5 |
| **Gap: Must − capacity** | **−60 points (Must scope ≈ 142% of capacity)** |

> **Finding:** on these assumptions, **the team cannot deliver even the Must-have scope by 26-Feb-2027.** This is the most important output of Phase 4. Finding it now, before a line of code is written, is the point of estimating at the SRS stage. The real number will only be known after Sprint 1 velocity is measured, so this is an early warning, not a verdict.

*Why it grew since Gate 2:* SRS analysis added compliance and operations FRs (FSSAI display, grievance contact, data-deletion handling, COD deposits, rider orientation, no-rider escalation) and made integration work visible as stories (US-061 – 064). At BR level the Must share was 74%; at story level it is 80%.

### 3.3 Options (Decision D-13)
| Option | What it means | Capacity effect | Cost / impact |
|---|---|---|---|
| **A. Add contract developers** | +1 backend, +1 mobile for Sprints 1–2 (≈ 19 working days each) | +40 pts (after ~10% onboarding loss) | ≈ ₹2.5 L from contingency (₹4.68 L → ₹2.18 L) |
| **B. Simplify Must stories** (same business outcome, cheaper solution) | See §3.4 | −13 pts of demand | Slightly more manual work for Ops/Finance; fuzzy search delayed |
| **C. Move a 2-week launch slip** | Launch 12-Mar-2027 | +60 pts | ≈ ₹4.75 L people cost; breaks investor date (C-01, C-09) |
| **D. Cut Must scope** | Remove launch features | Any amount | Pilot can't complete orders safely or legally – **not recommended** |

### 3.4 Proposed Simplifications (Option B)
| Story | Simplification | Points saved | Business trade-off |
|---|---|---|---|
| US-036 Rider KYC | Ops enters KYC in admin during orientation (same as restaurants); rider app login + profile only | 3 | Riders must attend orientation anyway (BRU-34) – no real loss |
| US-051 Live order board | Filterable list with flags; no map view | 3 | Ops uses rider location in order detail instead |
| US-057 Payout & COD reconciliation | CSV exports + simple deposit form; no in-app reconciliation screen | 2 | Finance reconciles in a spreadsheet for the pilot |
| US-058 GST invoice | Templated PDF from order data; no custom invoice designer | 2 | None if the tax advisor approves the template |
| US-006 Search | Prefix and contains matching; typo tolerance moved to R1.1 | 2 | AC-006-02 deferred; customers with typos see fewer results |
| US-004 Deletion requests | Logged via Help form into admin queue; processed manually | 1 | Manual effort, low volume expected |
| **Total** | | **13** | Requires FR-CUS-07 and FR-RID-01 wording change via change control if accepted |

### 3.5 BA Recommendation [RECOMMENDATION]
**A + B now, plus a pre-agreed trigger for C.**
- Capacity: 144 + 40 = **184 pts** vs Must demand 204 − 13 = **191 pts**. That leaves a **remaining gap of ~7 pts (4%)**, which is within estimating error but leaves **zero room for Should items** in Release 1.0.
- **Trigger:** if Sprint 1 velocity is below 85% of plan (< 46 pts), the Sponsor chooses by 05-Feb-2027 between a 1-week launch slip and a named further simplification list (prepared by BA + CTO in Sprint 1).
- **All 12 Should stories are planned for Release 1.1** (≈ 4 weeks after launch), each with a launch-day workaround (FF-MVP-001). Should items are pulled into R1.0 only if velocity allows, in the order US-044 → US-011 → US-063 → US-043.

**Budget effect (re-baseline at Gate 4, as the charter required):**

| Line | Gate 1 ROM | Gate 4 estimate |
|---|---|---|
| People | ₹28,50,000 | ₹31,00,000 (+ 2 contract devs, 1 month) |
| Non-people | ₹2,71,000 | ₹2,71,000 |
| Contingency | ₹4,68,150 | ₹2,18,150 |
| **Total** | **₹35,89,150** | **₹35,89,150** (unchanged total; contingency nearly halved → R-20) |

## 4. Story-level MoSCoW Totals
| MoSCoW | Stories | Points | Share |
|---|---|---|---|
| Must | 52 | 204 | 80% |
| Should | 12 | 45 | 18% |
| Could | 1 | 5 | 2% |
| **Total** | **65** | **254** | 100% |

## 5. Decision Record – D-13 (Gate 4, 15-Dec-2026)
**Accepted: Options A + B** (approval given by the learner on the Sponsor's behalf – simulated).
- A: 2 contract developers (1 backend, 1 mobile) for Sprints 1–2; ≈ ₹2.5 L from contingency.
- B: 6 simplifications applied in FF-FRD-001 / FF-US-001 / FF-AC-001 v1.1. Must = **191 pts** (was 204). Typo-tolerant search split into US-066 (Should, R1.1).
- Velocity trigger confirmed: Sprint 1 < 46 pts → Sponsor chooses between a 1-week slip and further simplification by 05-Feb-2027.

## 6. Look-Back: What Could Have Been Cut (v1.1, 24-Dec-2026) [RECOMMENDATION – not applied]
D-13 closed the gap with more people and simpler stories. It never asked which **Must** stories could wait. That is the first question a senior reviewer would raise, so here is the honest answer.

| Must story | Points | Could it wait? | Workaround |
|---|---|---|---|
| US-007 Filters | 3 | Yes. The pilot has 25–40 restaurants, and a customer can scroll that list | Cuisine and veg flag already show on each card |
| US-022 Ratings | 3 | Yes, for 4 weeks. KPI-10 would start later | Support calls a sample of customers |
| US-021 Refund status screen | 2 | Yes. SMS already confirms the refund | SMS plus Support |
| US-059 Audit log | 2 | No. Money and configuration changes need a record from day 1 | – |
| US-055 Configuration | 5 | No. BO-07b depends on it | – |

The first three free **8 points**, exactly the size of the two deferred stories riders cared about: US-044 SOS (3) and US-043 Hindi (5). **The better trade for the pilot would have been rider safety and language in, filters and ratings out.** The four of six simulated riders who preferred Hindi, and later ticket TKT-004, point the same way. D-13 is left as recorded; this is what I would propose differently.
