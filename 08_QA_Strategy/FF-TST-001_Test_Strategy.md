# Test Strategy – FoodFlow R1.0 (Indore Pilot)

| Document Control | |
|---|---|
| Document ID | FF-TST-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: load model, iOS, SRS references (QI-18, 19, 32). Before that: v1.0 Approved at Gate 8 |
| Owner | Rahul Verma, QA Lead (fictional) – co-authored with Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Arjun Rao (Sponsor/PO), Priya Nair (Finance), Vikram Singh (Ops) – fictional |
| Created / Revised | 15-Dec-2026 (project calendar: Week 9, 08–12 Feb 2027) |
| Status | **Approved – Gate 8 (QA Readiness)** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Inputs | FF-SRS-001 v1.1, FF-NFRD-001, FF-AC-001 v1.3, FF-BRC-001 v1.3, FF-UX-005, FF-UX-006, FF-RCD-001, FF-RTM-001 v2.0 |
| Related | Test Plan FF-TPL-001 · Scenarios FF-TSC-001 · Test cases FF-TC-001..004 · Traceability FF-RTT-001 · Defect template FF-DRT-001 · Prioritisation matrix FF-DPM-001 |

> **Labels.** This is a *planning* document: **[ACTUAL]** it was written in this exercise. Everything about tools, people and environments is **[ASSUMPTION]** for a fictional startup. **No test has been executed.** Execution results come in Phase 9 and will be labelled **[SIMULATED]**.

---

## 1. Purpose
The **strategy** answers *how we will test and why*, for the whole release. The **plan** (FF-TPL-001) answers *what, when and by whom* for this cycle. The strategy changes rarely; the plan changes every release.

## 2. Quality Objectives (linked to business objectives)
| # | Quality objective | Why it matters (business link) | Measured by |
|---|---|---|---|
| QO-1 | **No money error reaches a customer, restaurant or rider** | Wrong charges or refunds destroy trust and create GST and consumer-law exposure (BO-07a margin, CR-02 GST, CR-05 consumer protection, CR-07 RBI) | 100 % pass on money tests (bill, COD cap, refunds, payouts, invoices) |
| QO-2 | **The order state machine never gets stuck or goes backwards** | A stuck order = hungry customer + food waste + support call (BO-04 ≥ 94 % delivered, BO-05 cancellations ≤ 6 %) | All state-transition, timer and race-condition tests pass |
| QO-3 | **Every order gets a rider or a fair cancellation** | Dispatch failure is the top operational risk (BO-03: rider accepts ≤ 3 min after the search starts) | Dispatch suite passes; escalation timers verified at their boundaries |
| QO-4 | **Users always know what is happening** | "Where is my order?" drives support load and ratings (BO-06) | Tracking and notification tests pass; no silent failure |
| QO-5 | **Personal data and payments are protected** | DPDP Act 2023 and RBI payment rules (CR-01, CR-07; NFR-SEC-01..06) | Security tests pass; no card data stored; no cross-user data access |
| QO-6 | **The app works on the phones our users actually own** | Riders and many customers use low-end Android (BO-01 conversion; NFR-PERF-01) | Device and network matrix in §9 passes |

## 3. Scope
**In scope:** all 52 **Must** stories (178 points after D-15) of R1.0: customer app, restaurant dashboard, rider app, admin panel, and integrations (payment gateway sandbox, SMS/DLT, push, maps).

**Out of scope:** Should/Could stories deferred to R1.1 (e.g. US-011 promos, US-032 item-unavailable flow), change requests CHG-01/02/04/06/08, the gateway's and maps provider's internal behaviour (we test our integration, not their product), and load beyond pilot volumes (§8.1).

## 4. Risk-Based Approach
We cannot test everything equally in 2–3 weeks. **Risk = likelihood of a defect × business impact.** High-risk areas get more cases, more negative and boundary tests, and run first.

| Area | Likelihood | Impact | Risk | Depth of testing |
|---|---|---|---|---|
| Payments and webhooks | High (third party, async) | Very high (money) | **Critical** | All P1; idempotency, signature, amount mismatch, late webhook, 15-min auto-fail |
| Bill, fees, rounding, COD cap | Medium | Very high | **Critical** | Every slab and cap boundary; RCD-02 worked examples as expected results |
| Cancellations and refunds | High (many rules, 3 cost bearers) | Very high | **Critical** | Each cause code; grace boundary; support limit; refund failure fallback |
| Dispatch and timers | High (time-based, concurrency) | High | **High** | RCD-01 timelines; 30 s offer, 5 min, 15 min boundaries; race conditions RCD-03 |
| Order handling (restaurant) | Medium | High | **High** | 180 s timeout, alerts, queues |
| Tracking and notifications | Medium | Medium | Medium | State-by-state push/SMS matrix; location privacy |
| Search, menu, ratings | Low | Medium | Low–Medium | Positive paths + key negatives |
| Admin config, audit, finance | Medium | High | **High** | Role access, maker-checker, audit immutability, statements reconcile |

## 5. Test Levels
| Level | Who | What | When | Entry → Exit (summary) |
|---|---|---|---|---|
| **Unit** | Developers | Functions: bill calculator, state machine, timers, rule checks | In sprint, every commit | Code compiles → unit tests pass in CI, money functions ≥ 90 % branch coverage **[RECOMMENDATION]** |
| **Integration / API** | Developers + QA | Service-to-service and third-party contracts: gateway webhooks, SMS, push, maps | In sprint | Story code-complete → API suite passes on QA env |
| **System (functional)** | QA | End-to-end flows across all 4 apps, FF-TC-001 | In sprint (story) + system cycle W10 | Build deployed, smoke passes → exit criteria §11 |
| **Non-functional** | QA + CTO | Performance, security, accessibility, device | W10 | §8 |
| **Regression** | QA | Re-run of P1 + affected areas after each fix/build | Every build W10–W11 | §10 |
| **UAT** | Business users (Phase 10) | Real business scenarios on UAT env | W11 | Gate 9 approved → UAT sign-off |

**Where the BA fits:** the BA does not execute most system tests. The BA (a) makes sure every requirement is testable and traced, (b) writes expected results from the rules, (c) answers "what *should* happen?" during testing, (d) triages defects vs requirement gaps vs change requests (Phase 9), and (e) prepares UAT.

## 6. Test Types and Design Techniques
| Technique | Used for | Example |
|---|---|---|
| **Positive (valid path)** | Confirm the feature works | TC-PAY-001 UPI success → PLACED |
| **Negative** | Confirm invalid / hostile input is refused safely | TC-PAY-007 forged webhook rejected |
| **Boundary value analysis** | Every numeric or time threshold | ₹800 / ₹801 COD; 59 / 61 s grace; 179 / 180 s accept |
| **Equivalence partitioning** | Group inputs that behave the same; test one per group | Payment methods: UPI, card, net banking, COD |
| **Decision table** | Rules with several conditions | Cancellation: state × timing × cause → refund % and cost bearer (FF-SRS-001 §5.4 and §6.2) |
| **State transition** | Order lifecycle | Valid transitions pass; invalid (Deliver before Pickup) refused – TC-DEL-007 |
| **Race / concurrency** | Two actors, same moment | RCD-03: cancel vs accept, two riders accept, late webhook |
| **Exploratory (time-boxed)** | Finding what scripts miss | 2 × 90-min charters per app per cycle, notes logged |

## 7. Test Environments
| Env | Purpose | Data | Integrations | Timers |
|---|---|---|---|---|
| DEV | Developer testing | Synthetic | Stubs | Any |
| **QA** | System, API, regression | Seeded test data set TD-1 (§7.1) | Gateway **sandbox**, SMS to a **test sink** (no real SMS), maps real key with quota cap | **Two profiles:** *Fast* (accept 18 s, offer 5 s, grace 10 s, 15 min → 90 s) for exploratory and flow tests; *Real* (production values) for boundary cases |
| **UAT** | Business acceptance (Phase 10) | Realistic Indore data, fictional people | Sandbox gateway; real SMS to registered UAT phones only | Real |
| PROD | Live pilot | Real | Live | Real |

**Why two timer profiles?** Testing a 15-minute rule 20 times at real speed costs 5 hours. The fast profile is set through the same config keys (BRU parameters), which also proves the values are not hard-coded. Boundary tests **must** run on real values, because a fast profile can hide an off-by-one at the real threshold.

**Test clock [ASSUMPTION – DQ to raise with CTO]:** QA needs a server-side controllable clock (or time-travel hook) on QA env for 24 h / 48 h / 90-day rules. If not available, those cases use database back-dating of timestamps, approved by the CTO.

### 7.1 Test data set TD-1 (all fictional)
| Data | Examples |
|---|---|
| Customers | Riya (prepaid user), Kabir (COD disabled after refusal), Meenal (new, no orders), 20 bulk customers |
| Restaurants | Rasoi Junction (% commission, open 11:00–23:00), Chai Point Test (flat fee), Closed Kitchen (closed), Unverified Bites (pending docs), Far Away Dhaba (outside radius) |
| Riders | Imran, Aman, Sunil (verified + oriented); Test Rider P (pending KYC); Test Rider O (verified, not oriented); one rider with ₹1,999 cash in hand |
| Addresses | Points at 1.8 km, 2.8 km, 3.0 km, 3.2 km, 4.9 km road distance; 10 m inside and outside the zone polygon |
| Money | Carts reproducing RCD-02 examples A–E; payable ₹800 / ₹801 |
| Payment | Sandbox success, failure and pending instruments; test cards from the gateway documentation |

## 8. Non-Functional Testing
### 8.1 Performance (NFR-PERF)
- Pilot load model **[ASSUMPTION]**: peak 100 orders/hour (A-13); design target 3 × = 300 orders/hour (NFR-CAP-01). The peak run uses **600 orders/hour**, twice the design target, to find the breaking point, 300 concurrent app users, 60 riders online.
- Targets: Home p90 ≤ 2.0 s; search p90 ≤ 1.5 s; new-order alert ≤ 5 s; rider offer ≤ 3 s p95; webhook to confirmation ≤ 5 s.
- Tool **[RECOMMENDATION]**: k6 or JMeter (free). One 30-min peak run + one 2-h soak in W10.

### 8.2 Security (NFR-SEC, CR-01/02)
OWASP-based checks **[RECOMMENDATION]**: TLS only (TC-PLT-011), encryption at rest and KYC access (TC-PLT-012), OWASP/MASVS scan (TC-PLT-013), auth/OTP abuse (rate limits, lockout – NFR-SEC-06), broken object-level access (TC-PLT-006), role escalation (TC-ADM-001, TC-ORD-022), webhook forgery (TC-PAY-007/008), no card data (TC-PAY-009), PII masking in logs, rider location only after pickup (TC-TRK-004). External penetration test is **out of budget for the pilot** – accepted risk, recommended before scaling (log in risk register at Gate 8).

### 8.3 Accessibility, device and design carry-forwards
Five design checks were "Not yet" at Gate 6 (FF-UX-006). They are tested here:

| Gate 6 check | Test | Pass rule |
|---|---|---|
| B4 – tax rates on bill | TC-FIN-006, TC-CART-004 | **Blocked until TBD-01 is closed (R-21)**; tests run with the illustrative table, re-run with approved rates |
| D3 – colour contrast | Accessibility checklist ACC-01 (axe/Accessibility Scanner on 12 key screens) | Text ≥ 4.5 : 1, large text ≥ 3 : 1 |
| D4 – font scaling | ACC-02: system font 130 % on 8 key screens | No truncated price, button or OTP |
| D6 – 320 dp width | DEV-01: smallest device in matrix | No horizontal scroll; Pay and Deliver buttons visible |
| E5 – OTP on lock screen | TC-PLT-010 | OTP never in notification text |

**Device matrix [ASSUMPTION]:** Android 10, 12, 14 (low-end 3 GB RAM, mid, high); tablet Android 12 (restaurant); Chrome + Edge (admin). Network: 4G, throttled 3G, offline → online for rider app.

## 9. Test Automation Approach [RECOMMENDATION]
With 1 QA lead and ~3 weeks, **automate where repeat value is highest**:
1. **API tests for money and state** (bill calculator, COD cap, refund amounts, state transitions, webhooks). These run on every build – about 40 % of P1 cases.
2. **Smoke suite** (10 flows: login, browse, pay UPI, accept, dispatch, pickup, deliver, cancel, refund, payout export) – automated API + manual UI.
3. UI automation of mobile apps is **not** done for the pilot: the UI is still changing and the payback is too slow. Recommended for R1.1.

## 10. Regression Strategy
- **Every build:** smoke suite + all automated API tests.
- **After a fix:** retest the failed case + the scenario's P1 cases + any case sharing the same rule (traced via FF-RTT-001).
- **Before UAT and before go-live:** full P1 suite + P2 cases in Critical/High risk areas.

## 11. Entry and Exit Criteria (System Test)
**Entry:** build deployed to QA with release notes; smoke suite passes; test data TD-1 loaded; story meets DoD D1–D5 (FF-SPP-001); open DQ items affecting the story answered.

**Exit (to Gate 9):**
| # | Criterion |
|---|---|
| X1 | 100 % of P1 and ≥ 95 % of P2 test cases executed |
| X2 | 100 % of money tests (scenarios TS-08, 09, 10, 11, 25–28, 33, 34) passed |
| X3 | **0 open Critical or High-severity defects**; Medium only with an agreed workaround and Sponsor acceptance |
| X4 | Every Must acceptance criterion has ≥ 1 passed test (FF-RTT-001 updated with results) |
| X5 | Performance targets §8.1 met, or variance accepted by CTO + Sponsor |
| X6 | Regression run on the final build with no new Critical/High defects |

**Suspension:** stop testing and return the build if smoke fails, the QA env is unavailable > 4 working hours, or > 30 % of P1 cases are blocked. **Resumption:** fixed build passes smoke.

## 12. Defect Management
- Template: **FF-DRT-001**. Tool **[ASSUMPTION]**: Jira (free tier, ≤ 10 users) with fields matching the template.
- Lifecycle: **New → Triaged → Open/Assigned → Fixed → Ready for Retest → Closed** (or Reopened). Side exits: **Rejected – Not a defect**, **Duplicate**, **Deferred**, **Converted to change request**.
- Daily triage in W10 (15 min): QA lead, BA, CTO, PO for Critical/High.
- Severity is set by QA; priority is set by the PO/BA at triage. See §13 and FF-DPM-001.

## 13. Severity vs Priority – the difference
| | **Severity** | **Priority** |
|---|---|---|
| Question | *How badly does it break the system?* | *How soon must we fix it?* |
| Nature | Technical impact – fairly objective | Business urgency – a decision |
| Set by | QA (tester) | Product Owner / BA at triage (with CTO) |
| Changes? | Rarely (unless wrongly classified) | Yes – with schedule, release, workarounds, customer exposure |
| Scale | S1 Critical · S2 High · S3 Medium · S4 Low | P1 Fix now (blocks release) · P2 Fix this release · P3 Fix if time / next release · P4 Backlog |

**They usually move together – but not always. The four corners:**

| | High priority | Low priority |
|---|---|---|
| **High severity** | **Payment captured but order not created** (TC-PAY-010 fails). Money taken, no food. S1 / P1. | **Crash when an admin uploads a 50 MB zone file.** Severe (crash) but only Ops uploads zones, rarely, with a workaround (use a smaller file). S2 / P3. |
| **Low severity** | **Restaurant name "Rasoi Junction" misspelt on the Home banner**, or the GST invoice shows the wrong company name. Nothing breaks, but it is visible to every user or legally wrong. S4 / P1–P2. | **Help screen icon misaligned by 4 px on a tablet.** S4 / P4. |

**Rule of thumb for the interview:** *severity describes the bug; priority describes our decision about the bug.*

## 14. Roles and Responsibilities
| Role | Person (fictional) | Responsibilities |
|---|---|---|
| QA Lead | Rahul Verma | Owns strategy/plan, executes system tests, reports, sets severity |
| Business Analyst | Ayush Dubey | Testability review, expected results, traceability, triage (defect vs requirement gap vs CR), UAT preparation |
| Developers | Karan, Divya, Aditi, Rohit, Sameer, Farhan, Nisha | Unit and API tests, fixes, release notes |
| CTO | Neha Kapoor | Environments, test clock, performance/security sign-off |
| Product Owner / Sponsor | Arjun Rao | Sets priority, accepts residual risk, approves gates |
| Finance | Priya Nair | Verifies money outputs (statements, invoices, refunds) |
| Ops | Vikram Singh / Pooja | Verifies admin board, dispatch escalations; UAT users |

## 15. Assumptions, Dependencies, Risks
| ID | Item | Type | Mitigation |
|---|---|---|---|
| A-QA-1 | One QA lead full-time; developers test their own stories in sprint; BA supports 50 % in W10 | Assumption | If wrong, cut P3 cases first (19 cases) |
| A-QA-2 | Gateway sandbox supports pending, failure and refund-failure simulation | Assumption | Else stub at our webhook layer |
| D-QA-1 | **TBD-01 tax rates** needed for TC-FIN-006/007 and B4 | Dependency – R-21 | Run with illustrative rates; re-run when Finance confirms |
| D-QA-2 | Test clock / back-dating approval | Dependency | Raise as DQ-22 to CTO |
| D-QA-3 | DLT template approval for SMS tests | Dependency | Test sink until approved |
| R-QA-1 | S3 stories (28 pts) are built in W10 while system testing runs → compressed test window | **Risk (new R-22)** | Test S3 stories in sprint; system cycle focuses on S0–S2 first; P1 S3 cases on 22–23 Feb |
| R-QA-2 | No external penetration test | Risk (accepted for pilot) | Internal OWASP checks; pen test before city 2 |
| R-QA-3 | Open decisions D-14 (COD variance vs payout) and D-16 (food cost bearer) change expected results | Risk | Related cases flagged "expected result provisional" in Phase 9 |

## 16. Deliverables of the Test Process
Phase 8 (this gate): FF-TST-001, FF-TPL-001, FF-TSC-001, FF-TC-001..004, FF-RTT-001, FF-DRT-001, FF-DPM-001.
Phase 9: test execution report, defect register, triage report, coverage report, retest report, regression checklist, open issues register – all **[SIMULATED]**.
