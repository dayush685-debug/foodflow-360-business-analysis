# Lessons Learned

| Document Control | |
|---|---|
| Document ID | FF-LL-001 |
| Version | 1.1 – Approved at Gate 12 (v1.1: corrects when D-14 and D-16 were raised – FF-FINAL-AUDIT-001 D-11; no other change) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Karan Malhotra (PM), Neha Kapoor (CTO), Priya Nair (Finance), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: retrospective held 05-Mar-2027 [SIMULATED]) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-PCR-001, FF-CFR-001, FF-ISR-001, FF-TRACKER-001 (risks R-20..R-29) |

> **Two kinds of lesson, clearly separated.** **§2 [ACTUAL]** lessons come from real mistakes and fixes made while producing this case study's documents. They are true and verifiable in the repository. **§3 [SIMULATED]** lessons come from the fictional project's events; the reasoning is real, but the events did not happen.

## 1. How Lessons Are Written
A lesson is useful only if someone can act on it. Each one states: **what happened → impact → root cause → what to do next time → where it is applied**. "Communication could be better" is not a lesson.

## 2. Lessons from Doing the BA Work [ACTUAL]
| ID | What happened | Impact | Root cause | Next time | Applied in |
|---|---|---|---|---|---|
| **LL-01** | The SRS open-items (TBD) log was not updated after Gate 4. TBD-02 (restaurant penalty) was found still open on launch eve, only because the parameter table was generated from the rules catalogue | A rule value nearly went live undecided; closed in a rush (R-28) | Log had an owner but no review point; each item's due date passed without a check | Review the open-items log **at every gate** as a standard agenda item; generate open-item lists from the documents, don't keep them by hand | FF-SRS-001 v1.2 §9; FF-MNT-001 §8 (monthly review) |
| **LL-03** | The Sprint 1 trigger in D-13 tested only velocity (< 46 pts). Velocity passed at 87 %, yet the scope gap was 33 pts | The trigger did not fire when it should have; D-15 needed at Gate 7 | The trigger measured an input (velocity), not the outcome (does the remaining scope fit?) | Define triggers on the **outcome** (forecast remaining scope vs remaining capacity) | FF-SRN-001 decision paper D-15 |
| **LL-06** | Summary counts typed by hand were wrong several times: DRC 53 vs 54 checks; DCL "answered 19" after more were answered | Reviewers lose trust in every number when one is wrong | Totals copied by hand from tables that later changed | **Generate or script-check every count**; never type a total | Generators for Phases 7–12; Phase 11 helper checks checklist totals |
| **LL-07** | Re-running the Phase 8/9 generators after a later baseline change pulled a Gate 10 acceptance criterion (AC-039-05) into documents already approved at Gates 8 and 9 | An approved document silently changed after approval | Generators read the *current* baseline, not the version approved at that gate | Pin generated documents to their approved baseline version; restore from backup if a run changes them | Phase 8/9 generators skip v1.5 criteria; Phase 8 outputs restored |
| **LL-08** | Two simulated payment check results were dated after the 25-Feb 16:00 snapshot they were reported in | A simulation that contradicts its own timeline is not credible | Writing results without checking the "as at" time | Every status document states its "as at" time; nothing after it may be reported as done | FF-PGV-001 (PG-15 "initiated", PG-17 open) |
| **LL-16** | Every gate (G1–G11) was approved by one person, the learner on the Sponsor's behalf, on one real date | The case study can't show real multi-stakeholder review, disagreement or sign-off timing | The format of a solo simulated engagement | On a real project: named approvers per gate, review evidence (comments resolved), approval dates matching the calendar. In interviews, say plainly that approvals were simulated | Portfolio honesty notes; FF-PCR-001 §2 |

## 3. Lessons from the Simulated Project [SIMULATED events, real reasoning]
| ID | What happened | Impact | Root cause | Next time | Owner |
|---|---|---|---|---|---|
| **LL-02** | D-14 and D-16 (who pays for COD shortfalls and grace-period cancellations) were raised early (D-14 from design feedback FB-09 in Phase 6; D-16 from DQ-21 on 02-Feb in Phase 7), blocked two UAT cases in Phase 10, and were only decided on 25-Feb, the day before launch | Two UAT cases blocked; Finance could not prepare payout procedures until launch eve (R-25) | Decision requests had no deadline linked to the build; Sponsor time was scarce (R-12 materialised) | Every decision request states **"needed by [date] because [build/test step]"** and a **default if not decided** | PM + BA |
| **LL-04** | D-17 (a 3-day contract tester, ≈ ₹15,000) was never decided and lapsed. 7 lower-priority test cases were dropped | Residual test risk accepted at Gate 10 | No default was stated, so silence meant "no" without anyone deciding it | State the default in the request. Applied for D-18: "if not decided, contracts end 26-Feb", and the decision was made | BA |
| **LL-05** | Two success criteria were missed by design: Should stories 0 % (target ≥ 70 %) after D-13; KPI dashboard replaced by exports (PSC-09) | Closure shows "partly met" for decisions everyone agreed to | Decisions changed scope but not the success criteria document | When a decision changes a success criterion, **update FF-SUCCESS-001 in the same gate** | BA |
| **LL-09** | Production API outage (4 min) from a connection pool sized for staging (TKT-009) | Sev 1 at Sunday peak | Production configuration was not in any checklist; no test environment has production load | Add a **production configuration review** to the release checklist; alert on pool use | CTO (MB-04) |
| **LL-10** | R-26 (tablet sleep) was accepted at Gate 10 with a mitigation, and happened on day 1 (TKT-001): battery saver overrode the fix | 5 orders auto-cancelled; KPI-04 day-1 spike | The mitigation was tested on UAT tablets, not on every restaurant's device settings | For accepted risks, check the mitigation **on the production population** (every device), not a sample | Ops |
| **LL-11** | Business alerts (A-01, A-03, A-04, A-06) detected every Sev 1–2 event before a partner reported it | Fast response; 24 of 25 response SLAs met | BA defined "system up but business failing" conditions in Phase 11 | **Keep:** define business alerts alongside technical monitoring | BA + CTO |
| **LL-12** | Deploying a day early with the zone switched off allowed production checks and a ₹10 live payment before launch | No launch-day surprises in payment or integration set-up | Deployment separated from release | **Keep:** separate deployment from release; make the switch the first rollback | CTO |
| **LL-13** | Real business users in UAT found the landmark gap (AC-039-05) that 184 system test cases (221 executions) did not | A rider-facing defect fixed before launch | System tests check what was specified; users check what is needed | **Keep:** UAT with real users on real tasks, not a demo | BA |
| **LL-14** | No rule existed for late-delivery compensation (TKT-019 → D-19) or the settlement GST line (TKT-008) | The only SLA miss; a reconciliation scare | Support and Finance operations were not walked through in the rules workshop (FF-MOM-005) | Include Support and Finance in rules workshops; walk through **"what do we tell the customer / book in the ledger when…"** scenarios | BA |
| **LL-15** | 42 riders were verified (LRC-02 met), but only 19 were online at dinner peak (TKT-003) | No-rider alerts; KPI-05 weak at peak; KPI-06 off track | The launch criterion counted registered riders, not available supply at peak | Launch criteria measure **capacity when needed** (online riders 19:00–21:00), not registrations | Ops + BA |

## 4. Keep / Stop / Start
| Keep | Stop | Start |
|---|---|---|
| Decision papers with options, cost and a recommendation (D-13, D-15, D-18) | Typing totals by hand (LL-06) | Decision deadlines and defaults on every request (LL-02, LL-04) |
| Rules catalogue with parameters and owners | Letting logs go unreviewed between gates (LL-01) | Updating success criteria when decisions change them (LL-05) |
| Business alerts, deployment ≠ release (LL-11, LL-12) | Counting supply by registrations (LL-15) | Support and Finance in rules workshops (LL-14) |
| UAT with real users; disagreements resolved with evidence (LL-13) | Regenerating approved documents from a newer baseline (LL-07) | Production configuration review (LL-09) |

## 5. Top 3 for the Next Project
1. **Get decisions made, not just asked for:** deadline, default and consequence in every request (LL-02, LL-04).
2. **Every count and list is generated or checked by a script** (LL-01, LL-06, LL-07).
3. **Walk through operations before launch:** what Support says, what Finance books, how many riders are really online (LL-14, LL-15).
