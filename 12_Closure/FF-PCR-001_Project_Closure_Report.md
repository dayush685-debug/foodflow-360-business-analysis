# Project Closure Report – FoodFlow Pilot MVP

| Document Control | |
|---|---|
| Document ID | FF-PCR-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: OTP wording, criteria count, RTM v3.0 (QI-04, 11, 27). Before that: v1.1 Approved at Gate 12 (v1.1: corrects when D-14 and D-16 were raised – FF-FINAL-AUDIT-001 D-11; no other change) |
| Owner | Ayush Dubey, Business Analyst, with Karan Malhotra, PM (fictional) |
| Reviewers | Neha Kapoor (CTO), Priya Nair (Finance), Vikram Singh (Ops), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Written | 15-Dec-2026 (project calendar: Fri 05-Mar-2027, 18:00) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-CHARTER-001, FF-SUCCESS-001, FF-OBJ-001, FF-BUDGET-001, FF-PLAN-001, FF-KPI-001, FF-ISR-001, FF-FDC-001, FF-LL-001, FF-FSO-001 |

> ⚠ **Read §2 first.** This is a **simulated case study**. The BA documents are real work; the software, team, approvals, test results, launch and pilot figures are **[SIMULATED]**. "Actual" in the planned-vs-actual tables below means *the outcome within the simulation*, not a real-world result.

## 1. Executive Summary
| Question | Answer |
|---|---|
| Did the project deliver what was promised? | **Mostly yes** [SIMULATED]: on time (go-live 26-Feb 11:00 as planned), within budget, all 52 Must stories delivered and accepted, handover complete. **No Should story was delivered** (target ≥ 70 %). That trade-off was made knowingly at Gate 4 (D-13), but the success criterion was never formally changed. |
| Did the product achieve its business objectives? | **Not known yet, and this report does not claim it.** After 7 days, 3 of 14 KPIs are on track, 4 on watch, 1 off track (rider wait at pickup), 3 show early direction only, and 3 cannot be measured yet (FF-KPI-001). The objectives' own windows are 4 weeks to 6 months. |
| What is left open? | 3 known defects, the R1.1/R1.2 backlog (13 Should stories, 6 change requests under assessment), 1 new decision (D-19 late-delivery compensation), 2 decisions due at week 4 (D-09, D-16 review), 8 open risks. All have owners (§9). |
| Recommendation | **Close the project** and move FoodFlow to business-as-usual under the Product Owner, with the monitoring plan (FF-PLM-001), SLA (FF-SLA-001) and maintenance plan (FF-MNT-001). |

## 2. What Is Real and What Is Simulated
| Item | Classification | Evidence |
|---|---|---|
| 142 tracked deliverables across 12 phases (130 with their own file, 12 revisions of existing documents): requirements, models, wireframes, test cases, plans, checklists | **[ACTUAL]** documents authored in this engagement | FF-FDC-001 (file check against the repository: 0 missing) |
| 8 scripts (7 generators and a diagram viewer builder) that build and cross-check counts, traceability and checklists | **[ACTUAL]** | `00_Project_Management/tools/` |
| Self-review corrections (wrong counts, stale logs, snapshot leaks) found and fixed | **[ACTUAL]** | FF-LL-001 §2 |
| Stakeholders, interviews, survey responses | **[SIMULATED]** / synthetic | FF-MOM-001..005 |
| Gate approvals G1–G11 | **[SIMULATED]** – recorded by the learner on the Sponsor's behalf, all on 15-Dec-2026 | FF-TRACKER-001 |
| Sprints, builds, test execution, defects, UAT sessions | **[SIMULATED]** | Phases 7–10 (banners on each document) |
| Deployment, store publishing, go-live, hypercare tickets, pilot KPIs | **[SIMULATED]** – nothing was deployed or published | Phases 11–12 |
| Market facts (incumbent fees, regulations) | **[SOURCED]** or **[PUBLIC-UNVERIFIED]**, labelled where used | FF-COMP-001, FF-BRD-001 |

**Consequence:** a planned-vs-actual comparison with **real** evidence is possible only for the BA work itself (§11). For product and project outcomes, the comparison shows how a closure report is built and argued; it is not proof that anything happened.

## 3. Project Success Criteria – Planned vs Actual [SIMULATED outcomes]
| ID | Criterion | Target (FF-SUCCESS-001) | Actual | Result |
|---|---|---|---|---|
| PSC-01 | On time | Pilot live by 26-Feb-2027 | Live 26-Feb 11:00; no slip | ✅ **Met** |
| PSC-02 | On budget | Within approved budget incl. contingency (₹35.89 L) | Forecast final cost ₹34.61 L (§5) | ✅ **Met** – final invoices pending |
| PSC-03 | Scope | 100 % Must; ≥ 70 % Should | Must 52/52 (16 simplified); Should **0/13** | ⚠ **Partly met** – Should target missed by a Gate 4 decision (D-13: "zero room for Should items"), but the criterion itself was never re-baselined (LL-05) |
| PSC-04 | Quality at launch | 0 Critical, 0 High open; Medium only with workaround | 0 Critical, 0 High, 0 Medium; 7 Minor/Cosmetic with workarounds (FF-RN-001 §5) | ✅ **Met** |
| PSC-05 | End-to-end flow | Prepaid and COD orders passed by the business panel | UAT-SC-01..05 passed; 46/46 UAT cases after re-runs | ✅ **Met** |
| PSC-06 | Traceability | 100 % of Must requirements traced to design, test, UAT | 52/52 Must stories and 123/123 Must ACs traced (FF-RTT-001); one chain per requirement, with tests and UAT cases, in FF-RTM-001 v3.0 | ✅ **Met** |
| PSC-07 | Formal approvals | G1–G12 documented | G1–G12 recorded (G12 on 15-Dec-2026, FF-FSO-001 §6) | ✅ **Met** – all approvals simulated |
| PSC-08 | Handover | Manuals, technical docs, KT, repo access 100 % | FF-HIH-001 22/22, FF-SCH-001 16/16, KT-01..08 done; KT completion criteria met in hypercare (§8) | ✅ **Met** |
| PSC-09 | Measurement ready | Admin dashboard shows each KPI in UAT | All 12 KPIs **calculated from exports** in UAT (UAT-46); dashboard US-060 is R1.1 | ⚠ **Met with deviation** – the KPIs are capturable; the dashboard isn't built |

**Launch readiness (LRC-01..05):** all met at go-live (27 restaurants vs ≥ 25; 42 riders vs ≥ 40; live gateway; legal documents; support SOPs) [SIMULATED].

**Overall: 7 met (one on approval of Gate 12), 2 met with a deviation or partly.** Neither deviation was hidden: both were decided at gates. Their lesson is that **when a decision changes a success criterion, the criterion document must be updated at the same time** (LL-05).

## 4. Schedule – Planned vs Actual [SIMULATED]
| Milestone | Planned (FF-PLAN-001) | Actual | Variance |
|---|---|---|---|
| G1–G6 (initiation to design) | Weeks 1–6 | Weeks 1–6 | 0 |
| Sprint 0 start (D-04 hybrid model) | W5, 11-Jan | 11-Jan | 0 |
| Sprint 1 velocity check | < 46 pts triggers decision | Velocity 87 % of plan; forecast gap 33 pts → D-15 at Gate 7 | Scope action instead of a slip |
| Code freeze | 22-Feb | RC2.1 19-Feb; fixes RC2.2 23-Feb, RC2.3 24-Feb under freeze rules | 0 (fix-only builds) |
| UAT | 22–24 Feb | 22–24 Feb; 2 cases blocked until 25-Feb by open decisions | +1 day for 2 cases |
| Production deployment | 25-Feb | 25-Feb 13:00 (zone switched off) | 0 |
| Go-live | 26-Feb | 26-Feb 11:00 | 0 |
| Hypercare and closure | 01–05 Mar | 26-Feb – 05-Mar; Gate 12 on 05-Mar | 0 |

**Where the schedule was really at risk:** not in the build, but in **decisions**. D-14 and D-16 (who pays for COD shortfalls and grace-period cancellations) were raised early (D-14 from design feedback FB-09 in Phase 6; D-16 from DQ-21 on 02-Feb in Phase 7), blocked two UAT cases in Phase 10, and were only decided on 25-Feb, the day before launch (R-25). D-17 (a contract tester) was never decided and lapsed. This is risk R-12 (Sponsor's limited time) materialising.

## 5. Budget – Planned vs Actual [SIMULATED / ASSUMPTION – Finance to confirm final invoices]
| Line | Gate 1 ROM | Gate 4 re-baseline | Forecast final | Variance vs Gate 4 |
|---|---|---|---|---|
| People | ₹28,50,000 | ₹31,00,000 (+ 2 contract developers, D-13) | ₹31,77,000 | +₹77,000 (D-15 extension ₹66,000; D-18 hypercare ₹11,000) |
| Non-people | ₹2,71,000 | ₹2,71,000 | ₹2,84,000 | +₹13,000 (extra legal review of the DPDP checklist and tax table ₹10,000; maps usage ₹3,000) |
| Contingency | ₹4,68,150 | ₹2,18,150 | ₹1,28,150 unused | ₹90,000 drawn |
| **Total** | **₹35,89,150** | **₹35,89,150** | **₹34,61,000 spent + ₹1,28,150 unused** | **−₹1,28,150 (3.6 % under the approved total)** |

**Reading this honestly:** the project is under budget because contingency was not fully used, **not** because work cost less than planned. People cost rose 2.5 % over the Gate 4 figure. Contingency fell from 15 % of the base at Gate 1 to 6.5 % at Gate 4, and 41 % of what was left was used. D-17 (≈ ₹15,000 for a tester) was affordable and not taken: money was not the constraint, decision time was.

**Not in this budget (FF-BUDGET-001 §4):** go-to-market spend, rider incentives, post-hypercare run cost (≈ ₹3.8 L/month [ASSUMPTION], FF-MNT-001 §7).

## 6. Scope – Planned vs Delivered
| Scope item | Planned (Gate 4) | Delivered in R1.0 | Note |
|---|---|---|---|
| Must stories | 52 stories, 204 pts → 191 after D-13 | **52 / 52** | 6 simplified at Gate 4 (D-13) and 10 in Sprint 1 (CHG-07/D-15) |
| Should stories | 13 stories, 47 pts (incl. US-066, split out at Gate 4) | **0 / 13** | All in R1.1/R1.2, re-ranked with hypercare evidence (FF-MNT-001 §4) |
| Could stories | 1 (US-065 wait compensation) | 0 | Waits for D-09 |
| Business rules | 45 at Gate 4 | 49 in force (v1.5) | +BRU-46/47 (process modelling), +BRU-48 (dev), +BRU-49 (UAT, D-14) |
| Acceptance criteria | 121 at Gate 4, 126 at Gate 5 | 133 (v1.5) | Gaps found in design, development, testing and UAT were added through change control |
| Change requests | – | 13 logged | 0 pts added to R1.0; 3 approved for R1.1; 1 configuration (CHG-05); 2 deferred to later phases; 1 simplification set; 6 under assessment |
| Developer clarifications | – | 25 answered, 0 open | FF-DCL-001 v1.3 |

**Scope creep held:** no story was added to R1.0 after Gate 4 except through change control, and change control added 0 points.

## 7. Quality Through the Lifecycle [SIMULATED]
| Stage | Found | Closed before next stage | Carried forward |
|---|---|---|---|
| System test (W10) | 26 records: 19 defects, 3 requirement gaps, 4 not defects | 21 closed or resolved | 5 (DEF-009, 012, 018, 020, 024) |
| UAT (W11) | 8 UAT defects (2 Critical, 3 Major, 3 Minor/Cosmetic) + 30 feedback items | DEF-012, all Critical and Major UAT defects fixed | 7 known issues at go-live, all Minor/Cosmetic |
| Hypercare (W12) | 25 tickets: 6 incidents, 6 defect tickets, 3 requirement gaps, 10 other | DEF-018, DEF-009, UDEF-06, UDEF-08 fixed | **3 known defects** (DEF-020, DEF-024, UDEF-07) to BAU |

**Defect leakage:** 0 Critical/High defects in production. Two **Sev 1 incidents** happened in hypercare (gateway delay; connection pool), but neither was a requirements defect. One was a vendor failure, the other a production configuration error. That points to a test-environment limit, not a requirements gap (LL-09).

**Requirement gaps by stage:** process modelling (BRU-46/47, FF-PM-009), design (OTP length conflict between BRU-19 and BRU-42, FB-07), development (BRU-08, 30, 48 clarified, FF-DCL-001), system test (3 gaps, FF-DR-001), UAT (landmark, AC-039-05), operation (TKT-008, 011, 019). Gaps kept appearing at every stage. That is normal, and it is why change control and a living rules catalogue matter more than a "perfect" first SRS.

## 8. Handover and Transition to Business-as-Usual
| KT completion criterion (FF-KTP-001 §7) | Evidence [SIMULATED] | Met |
|---|---|---|
| KT-01..08 done with proof of understanding | FF-KTP-001 records | ✅ |
| An in-house developer fixed and deployed a production issue without help | TKT-013 (DEF-018, 02-Mar) and TKT-016 (hotfix 1.0.1, 03-Mar) by in-house developers; the D-18 contractor reviewed only | ✅ |
| Ops, Support and Finance ran a full week including payouts without project-team help | Rider payout 01-Mar, restaurant payout 03-Mar, D-14 and D-16 procedures applied (TKT-010, TKT-015) | ✅ |

**R-27 (knowledge leaving with contractors): closed.** Contract developer released 05-Mar as planned under D-18.

## 9. Unresolved Issues Handed Over
| # | Issue | Type | Owner | Due |
|---|---|---|---|---|
| 1 | **D-19** – late-delivery compensation rule (TKT-019; caused the only SLA miss) | Decision | Sponsor + Ops | Week 4 |
| 2 | **D-09** – rider wait compensation; KPI-06 off track (9.5 min vs ≤ 8) | Decision | Sponsor | Week 4 |
| 3 | **D-16 review** – keep paying restaurants for grace-period cancellations? (₹2,130 in week 1) | Decision review | Sponsor + Finance | Week 4 |
| 4 | KPI target recalibration from 4 weeks of data | Measurement | Sponsor + PO | Week 4 |
| 5 | Rider supply at dinner peak (TKT-003; A-09 added) | Operations | Ops | Ongoing |
| 6 | DEF-020, DEF-024, UDEF-07 | Defects | CTO | R1.1 |
| 7 | 6 change requests under assessment (CHG-03, 09, 10, 11, 12, 13) | Change control | PO | Weekly product review |
| 8 | TBD-06 promo budget cap (needed before US-011) | Open item | Finance | Before R1.2 |
| 9 | Single gateway and single SMS provider (TKT-005, TKT-017) | Resilience | CTO | Before city 2 |
| 10 | No penetration test (R-23) | Security | CTO + Sponsor | Before city 2 |

**Open risks at closure:** R-04 rider supply (materialised, TKT-003) · R-11/R-17 competitor response · R-15 prep times entered late (materialised: KPI-06) · R-19 social security contribution (CR-08 unconfirmed) · R-23 no pen test · R-26 tablet sleep (mitigated by onboarding step) · **R-29 (new)** single-vendor dependency for payments and SMS. Closed at closure: R-20 (Must scope delivered), R-27 (KT criteria met).

## 10. Future Enhancement Opportunities [RECOMMENDATION]
| Opportunity | Why | Evidence |
|---|---|---|
| Prep-time accuracy: restaurants learn their real prep time; dispatch uses it | Biggest lever on KPI-06 and rider earnings | R-15, KPI-06 |
| Rider peak-hour availability planning | Supply, not demand, limits week-1 performance | TKT-003, A-09 |
| KPI dashboard and automated weekly KPI report | Replace 1 h/day manual sheet; needed for every decision in FF-PLM-001 §5 | US-060 |
| Self-service order and refund status in the app | 90 of 112 routine contacts were status questions | FF-KPI-001 §5 |
| Backup payment method or gateway | One vendor incident = 3 lost orders and 17 failed attempts | TKT-005 |
| Second zone by configuration only | Proves BO-07b before a second city | MB-13 |
| Late-delivery compensation rule (D-19) | Gives Support an answer; protects BO-06 | TKT-019 |
| iOS apps (D-02 revisited at month 3) | Only if customer research shows demand | D-02 |

## 11. Planned vs Actual – BA Work (real evidence)
This is the only comparison backed by real evidence: the documents exist in this repository and were checked by script (FF-FDC-001).

| Planned BA output (master plan) | Actual |
|---|---|
| 12 phases with gate reviews | 12 phases completed in order; each closed with a completion review and an explicit approval request |
| Deliverables listed per phase | 142 deliverables tracked; every one with a document ID exists as a file (FF-FDC-001: 0 missing) |
| Consistent IDs, version control, traceability | Document IDs, revision histories and RTM maintained; generator scripts enforce counts and links |
| Honest labelling | Every simulated document carries a banner; no signature, test result or deployment is presented as real |
| Problems in the BA work | Real issues found by self-review: stale open-items log (TBD-02), wrong checklist totals, simulated results dated after their snapshot, approved snapshots changed by later regeneration. All corrected; lessons in FF-LL-001 |

## 12. Closure Recommendation
Close the FoodFlow pilot project on 05-Mar-2027 [SIMULATED] and transfer ownership to the Product Owner, on these conditions:
1. The Product Owner accepts the items in §9 with the named owners and dates.
2. Finance confirms the final cost after the last contractor invoice (expected ≤ ₹34.61 L).
3. The week-4 review (26-Mar) is booked, with KPI recalibration, D-09, D-16 review and D-19 on its agenda.
