# Knowledge Transfer Plan – Project to Business-as-Usual

| Document Control | |
|---|---|
| Document ID | FF-KTP-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Ayush Dubey, Business Analyst, with Karan Malhotra, PM (fictional) |
| Reviewers | Neha Kapoor (CTO), Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (Support) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: plan issued 22-Feb; status as at 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED]** Sessions, attendance and results are fictional. The plan structure and the "proof of understanding" method are real practice.

## 1. Why a KT Plan
A project team knows *why* every rule exists, where the edge cases are, and what was deferred. After go-live that knowledge must live with the people who run the business and the system. **KT is complete only when the receiver has shown they can do the task, not when a meeting has happened.**

## 2. Who Hands Over What to Whom
| Stream | From | To | Knowledge |
|---|---|---|---|
| Business operations | BA, QA | Ops, Support, Finance | Daily tasks, rules, exceptions, D-14/D-16 procedures |
| Partners | Ops (trained by BA) | Restaurants, riders | Dashboard, rider app, payouts |
| Code and system | 2 contract developers | In-house developers, CTO | Dispatch engine, payments module, pipelines, runbooks |
| Testing | QA Lead | In-house developers | Regression suite, test data, how to retest a fix |
| Requirements and product | BA | Product Owner (Sponsor) + future BA | Baselines, RTM, decision log, open CRs, R1.1 backlog, lessons |

## 3. Sessions
| ID | Session | From → To | Method | Date | Proof of understanding | Status [SIMULATED] |
|---|---|---|---|---|---|---|
| KT-01 | Ops: live board, flags, assign, cancel with cause, OTP override, alerts A-01..08 | BA + QA → Vikram, Pooja, 2 Ops executives | Hands-on in staging, using real UAT scenarios | 25-Feb 10:00–12:00 | Each person handles 5 seeded incidents alone | Done – 4/4 passed; one needed help with cause codes (re-done) |
| KT-02 | Support: issues, refund limits, COD re-enable, refund-status script | BA → Meera + 3 agents | Hands-on + role play | 25-Feb 12:30–13:30 | Each agent resolves 3 role-play complaints | Done – 4/4 |
| KT-03 | Finance: statements, COD reconciliation, BRU-49 shortfall procedure, grace-cancellation reporting, manual refunds, maker-checker, settlement check | BA + QA → Priya + 1 Finance executive | Walkthrough using UAT week data | 25-Feb 14:00–15:30 | Executive prepares a payout file; Priya approves it (maker-checker) | Done |
| KT-04 | Code: dispatch engine, payments and webhooks, state machine, pipelines, runbooks | Contract developers → 2 in-house developers, CTO | Code walkthrough + **reverse KT** (receivers explain it back) + live hotfix rehearsal in staging | 24-Feb 15:00–18:00; 25-Feb 09:00–10:30 | In-house developer makes a small change, deploys it to staging via the pipeline, and rolls it back | Done – but only one rehearsal; see §6 risk |
| KT-05 | Testing: regression suite RG-01..22, test data, test clock, how to add AC-039-05 | Rahul → in-house developers | Pairing | 25-Feb 16:30–17:30 | Developer runs the smoke suite unaided | Done |
| KT-06 | Product: where the requirements live, decision log, CR register, deferred defects, R1.1 candidates, how to raise a change | BA → Sponsor (as PO) | Walkthrough of the tracker and FF-TECH-001 §1 | 26-Feb (after go-live day) | PO prioritises the R1.1 backlog with the BA watching | Planned |
| KT-07 | Restaurants: tablet setup, orders, cancellations and pay, stock, statements | Ops → 27 restaurants | Visit or video call + 1-page guide (FF-BUM-001 §3) | 23–25 Feb | Each restaurant receives and accepts a test order in production smoke or on day 1 | 24 of 27 done; 3 visits on 26-Feb before 11:00 |
| KT-08 | Riders: offers, pickup, OTP, COD, shortfall rule, payouts | Ops → 42 riders | Orientation at hub (recorded per rider, BRU-34) + Hindi quick-reference card | 22–25 Feb | Orientation recorded in admin; rider completes a test delivery | Done – orientation recorded for 42; Hindi card due 26-Feb (DRC G6) |

## 4. Materials Handed Over
| Material | For | Location |
|---|---|---|
| Business User Manual | All business users | FF-BUM-001 |
| Release notes and known issues | All | FF-RN-001 |
| Technical documentation, runbooks, alerts | Developers, Ops | FF-TECH-001, repositories |
| Escalation sheet (names, numbers, vendors) | Ops, Support, developers | Shared drive (not reproduced) |
| Requirements baseline and traceability | PO, future BA | 03_BRD, 04_SRS, FF-RTM-001 v2.0, FF-RTT-001 |
| Decision log, CR and clarification logs | PO | Tracker, FF-CHG-001, FF-DCL-001 |
| UAT and test evidence (simulated) | PO, QA | 08–10 folders |

## 5. Hypercare: Transfer Continues on the Job (26-Feb – 05-Mar)
| Shift | Developer on call | Ops lead | QA | BA |
|---|---|---|---|---|
| 10:00–17:00 | In-house dev 1 + contract dev (D-18 A approved) | Vikram | Rahul | Ayush |
| 17:00–01:00 (peak) | In-house dev 2 | Pooja | Rahul (until 22:00) | Ayush (until 22:00) |

Daily 18:00 review: incidents, alerts, parameter questions, feedback from restaurants and riders. Each fix is made by an **in-house** developer, with the project developer only reviewing. That way, ownership has really moved by the end of hypercare.

## 6. KT Risks
| Risk | Mitigation |
|---|---|
| Contract developers leave on 26-Feb **[ASSUMPTION]**; only one live hotfix rehearsal was done | **D-18 (recommended):** keep one contract developer through hypercare; otherwise schedule a paid 2-hour on-call arrangement **[RECOMMENDATION]** |
| 3 restaurants not trained before launch | Ops visits on 26-Feb morning; they go live only after a test order (pause until then) |
| Knowledge in people's heads, not documents | Every hypercare incident gets a 3-line note: symptom, cause, fix. The notes are added to FF-TECH-001 at Phase 12 |
| BA leaves after closure | KT-06 plus the documentation structure; the tracker shows where everything is |

## 7. KT Completion Criteria
KT is complete when:
- KT-01..08 are done, with proof of understanding;
- an in-house developer has fixed and deployed at least one production issue during hypercare without help;
- Ops, Support and Finance have run one full week (including a payout) without project-team help.

The last two can only be confirmed in **Phase 12**.
