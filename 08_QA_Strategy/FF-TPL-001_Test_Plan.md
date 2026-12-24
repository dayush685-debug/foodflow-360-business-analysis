# Test Plan – FoodFlow R1.0, System Test Cycle (Weeks 9–10)

| Document Control | |
|---|---|
| Document ID | FF-TPL-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: iOS, SRS reference (QI-19, 32). Before that: v1.0 Approved at Gate 8 |
| Owner | Rahul Verma, QA Lead (fictional) – with Ayush Dubey, BA |
| Approver | Arjun Rao (Sponsor/PO), Neha Kapoor (CTO) – fictional |
| Created / Revised | 15-Dec-2026 (project calendar: Week 9, 08–12 Feb 2027) |
| Status | **Approved – Gate 8** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Parent | FF-TST-001 Test Strategy (approach, levels, environments, criteria are defined there and not repeated here) |

> **[ACTUAL]** planning document. Dates, people and effort are for the fictional project. **No test has been executed.**

## 1. Test Items
| Item | Version under test | Source |
|---|---|---|
| Customer app (Android) | Release candidate RC1 (S0–S2), RC2 (+S3) | Sprint backlogs FF-SB-001 |
| Restaurant dashboard (web/tablet) | RC1, RC2 | |
| Rider app (Android) | RC1, RC2 | |
| Admin panel (web) | RC1, RC2 | |
| Integrations | Gateway sandbox, SMS test sink → DLT, FCM, maps | FF-SRS-001 §3.3 |

## 2. Features to be Tested
All 52 Must stories (178 points after D-15), through **39 scenarios / 192 test cases** (FF-TSC-001, FF-TC-001):

| Build | Sprint | Stories (points) | Test cases (approx.) |
|---|---|---|---|
| RC1 | S0 + S1 + S2 | 14 + 54 + 82 = 150 pts delivered/committed | ≈ 160 |
| RC2 | S3 | 28 pts forecast (+ S1 carry-overs US-025, US-013 if in S2) | ≈ 32 |

The per-case sprint mapping is taken from FF-RTM-001 v2.0 "Sprint / release" column; Phase 9 reports execution by build.

## 3. Features NOT to be Tested (this cycle)
- Should/Could stories (R1.1) – their 9 numbered acceptance criteria are traced in FF-RTT-001 as "Deferred".
- Change requests deferred/rejected: CHG-01, 02, 04, 06, 08.
- External pen test (accepted risk R-QA-2).
- GST tax rates with real values until TBD-01 closes (cases run with the illustrative table and are re-run later).

## 4. Schedule
| Date (2027) | Activity | Output | Owner |
|---|---|---|---|
| Mon 08 – Wed 10 Feb | Test design complete; peer review of cases by BA + developers; QA env + TD-1 data; smoke suite automated | FF-TC-001 reviewed | QA, BA, CTO |
| 08 – 12 Feb | In-sprint testing of S2 stories (DoD D4) | Story-level results in Jira | QA + devs |
| **Fri 12 Feb** | **Gate 8 – QA Readiness Approval**; S2 review; velocity guardrail decision (D-15) | Gate record | Sponsor |
| Mon 15 Feb | RC1 deployed; smoke; **System cycle 1 starts** (Critical/High-risk scenarios first: payments, bill, cancel/refund, dispatch) | Daily status | QA |
| 15 – 17 Feb | Cycle 1 execution, daily triage 10:00 | Defect register | QA, BA, CTO, PO |
| 15 – 19 Feb | S3 in-sprint testing (28 pts) | | QA + devs |
| Thu 18 Feb | Performance peak run + soak; security checks | NFR results | CTO + QA |
| Thu 18 – Fri 19 Feb | RC2 (S3 + fixes): retest, regression (strategy §10), S3 P1 cases | Retest + regression reports | QA |
| **Fri 19 Feb** | **Gate 9 – Business and QA Validation** (exit criteria FF-TST-001 §11) | Test execution report | Sponsor |
| 22 – 24 Feb | UAT (Phase 10); QA supports, fixes retested | UAT logs | Business users |
| 25 Feb | Final regression on go-live build | Go/no-go input | QA |

## 5. Effort Estimate vs Capacity
| Activity | Basis | Hours |
|---|---|---|
| Execute 192 cases | 15 min average incl. setup (money and dispatch cases longer, UI checks shorter) | 48 |
| Real-timer boundary runs | 43 cases; timer waits overlapped across cases | 6 |
| Exploratory charters | 2 × 90 min × 4 apps | 12 |
| Retest + regression | ≈ 20 % defect-driven + 2 regression runs | 20 |
| **Total** | | **≈ 86 h** |

| Capacity | Hours |
|---|---|
| QA lead – in-sprint W9 | 20 |
| QA lead – W10 | 35 |
| BA – 50 % in W10 (money and rule cases, triage) | 17 |
| Developers – pair-testing other people's stories, 2 h/day × 4 days × 2 devs | 16 |
| **Total** | **88** |

**Reading:** capacity ≈ effort with **no slack**. Contingency, in order: (1) drop the 19 P3 cases (≈ 5 h); (2) use the fast timer profile for non-boundary flows; (3) ask the Sponsor for 3 days of a contract tester (≈ ₹0.15 L from contingency ₹1.52 L) **[RECOMMENDATION – decision D-17 at Gate 8]**.

## 6. Execution Order (risk-first)
1. Smoke (10 flows) – stop if it fails.
2. **Critical:** TS-08 Bill · TS-09/10 Payments · TS-11 COD · TS-25 to TS-28 Cancellations and refunds.
3. **High:** TS-13 Accept/timeout · TS-17 to TS-19 Dispatch · TS-22/23 Delivery · TS-33/34 Finance · TS-39 Races.
4. **Medium:** TS-24 Tracking · TS-12/14/15 Restaurant · TS-30 to TS-32 Admin · TS-36 to TS-38 Platform.
5. **Low:** TS-04 to TS-06 Discovery · TS-29 Ratings · remaining P3.

## 7. Entry, Exit, Suspension, Resumption
As in FF-TST-001 §11. In short: exit needs 100 % of P1 executed, all money tests passed, **0 open Critical/High defects**, and every Must acceptance criterion with ≥ 1 passed test.

## 8. Test Deliverables (Phase 9, all [SIMULATED])
Test execution report · Defect register · Bug triage report · Requirement coverage report (FF-RTT-001 with results) · Retesting report · Regression checklist · Open issues register.

## 9. Responsibilities
| Activity | QA | BA | Devs | CTO | PO |
|---|---|---|---|---|---|
| Execute system tests | **R/A** | C (money/rule cases) | C | I | I |
| Set severity | **R/A** | C | C | I | I |
| Set priority | C | **R** | C | C | **A** |
| Fix defects | I | I | **R** | **A** | I |
| Decide: defect vs requirement gap vs CR | C | **R** | C | C | **A** |
| Exit decision (Gate 9) | R | R | I | C | **A** |

R = Responsible · A = Accountable · C = Consulted · I = Informed

## 10. Plan Risks
| Risk | Impact | Mitigation |
|---|---|---|
| S2 delivers < 75 pts (D-15 guardrail) → one-week slip | Test dates move one week | Plan re-baselined at S2 review, 12 Feb |
| Test env unstable | Cycle 1 lost days | CTO owns env; suspension rule; daily env check 09:30 |
| TBD-01 tax rates late (R-21) | GST cases re-run; invoice approval blocked | Re-run 3 cases (≈ 1 h) when rates arrive; Finance escalation |
| D-14 / D-16 undecided | Expected results for COD variance and food cost provisional | Decision needed by 15 Feb, else cases marked "Blocked – decision" |
| Many defects in money flows | Cycle 2 overload | Money API tests automated first; daily triage |
