# Deep Audit – FoodFlow 360

| Document Control | |
|---|---|
| Document ID | FF-DEEP-AUDIT-001 |
| Version | 1.1 – status note added; findings unchanged |
| Prepared by | Claude (AI), at the request of Ayush Dubey |
| Audited | https://github.com/dayush685-debug/foodflow-360-business-analysis, branch `main`, commit `1700739` |
| Audit date | 24-Dec-2026 |
| Status | **Baseline findings** at commit `1700739`, before any correction. What was done about each: [FF-QUALITY-ISSUE-REGISTER-001](FF-QUALITY-ISSUE-REGISTER-001_Quality_Issue_Register.md) |
| Relationship | Supersedes the conclusions of FF-FINAL-AUDIT-001, which rated internal consistency and traceability "High" |

This is an AI-assisted internal audit. It is not an external review by a practising BA, and must not be described as one.

---

## 1. Verdict

The project shows real analytical structure, and most of it holds together. It is **not yet safe to defend in an interview**, for two reasons:

1. **Some statements about how the work was done are untrue or contradict the repository's own records.** These cover AI use, a "mentor" review, the project's duration, and one story told in the interview deck.
2. **The headline differentiator, right-time dispatch, contradicts its own KPI.** If dispatch works as specified, the KPI-05 target cannot be met.

Generic AI phrasing is not the main weakness. A search for 17 common buzzwords ("seamless", "robust", "leverage" and similar) found one hit across about 275,000 words. The real problems are contradictions, volume, and claims that go further than the evidence.

| Severity | Count | Meaning |
|---|---|---|
| Critical | 5 | A false or contradictory claim about the work itself. Fix before sending the link to anyone |
| High | 12 | Breaks business logic, traceability or BRD–SRS consistency |
| Medium | 13 | A real defect an attentive reviewer would find |
| Low | 3 | Tidy-up |
| **Total** | **33** | |

## 2. What was inspected

| Coverage | Scope |
|---|---|
| All 177 tracked files | Inventory, sizes and types, Git history |
| All Markdown, CSV, HTML and script files | Scripted checks: links, whether each cited ID exists, wording, labels |
| 59 documents read in full | README, Phase 1 set (except the kickoff minutes), discovery records, BRD and review log, all SRS documents except the RTM, main process models, change register, test strategy and plan, UAT completion and sign-off, go-live, closure, KPI review, previous audit, most portfolio documents |
| About 12 read in part | Case study, walkthrough script, challenge questions, tracker, RTM v2.0, coverage reports, release notes, journey maps |
| Six data files processed in full | RTM, requirement-to-test matrix, 192 test cases, 46 UAT cases, 221 execution rows, 26 defect records |
| Viewed as rendered images | Interview deck (12 slides); part of the wireframes |

**Not read line by line:** learning notes, interview parts 004A–E and 004X, SLA, maintenance plan, technical documentation, user manual, sprint documents, UAT session records and generator scripts. They need reading before the final quality audit.

**Not verified:** how the Mermaid diagrams look on github.com in a browser. All 50 parse without error in Mermaid 11.

## 3. What already works

- **Links:** 208 of 208 internal Markdown links resolve.
- **IDs:** every business rule, requirement, story, criterion and NFR ID that is cited exists. Several point to the wrong thing (QI-13).
- **Diagrams:** 50 of 50 Mermaid blocks parse.
- **Core chain:** all 15 requirements traced in §5 have a story, a test and a UAT case.
- **Test arithmetic:** execution totals reconcile (179 passed + 5 failed + 1 blocked + 7 not run = 192).
- **Simulation banners:** the execution, UAT, deployment and pilot documents that were read all state clearly that nothing was built or run.
- **Best analysis:** the capacity check (FF-RPM-001 §3), decision paper D-15 (FF-SRN-001 §3), the cancellation cost matrix, and the "project success is not product success" position in FF-PCR-001.

## 4. Issue register

### 4.1 Critical – claims about the work

| ID | Document | Finding | Why it matters | Recommended correction |
|---|---|---|---|---|
| QI-01 | README, FF-PORT-001, 002, 004, 005, FF-MENTOR-REVIEW-001 | **AI help is not disclosed where readers look.** The README never mentions it. The case study says all 142 deliverables were "written by me" and refers to "8 Python scripts I wrote". Yet FF-FINAL-AUDIT-001 and FF-FINAL-RELEASE-001 say AI assistance was used, and "decide how to describe AI assistance" is still an open item in the release record | An interviewer can find this contradiction in minutes. It puts every other claim in doubt | Add one honest disclosure to the README and case study. Change every "my own work" and "I wrote" line to match it |
| QI-02 | FF-CHARTER-001 §14, FF-BRD-RVW-001, 10 reviewer rows, learning notes | **An unlabelled "Senior BA / Project Mentor".** The charter records "Mentor review – Senior BA – Reviewed" with no simulated label. The BRD review log calls comment RC-14 "a real review comment from the mentor". The README says no external review has happened | It reads as a claimed professional review, contradicted elsewhere | Say who or what the mentor was. If it was an AI assistant, say so and label the rows |
| QI-03 | FF-PORT-002 §2b, FF-PORT-005 | **Duration.** The LinkedIn draft says "I've just finished a 12-week, end-to-end business analysis case study". The tracker shows all 12 gates approved on one real date, 15-Dec-2026 (LL-16 admits this), and the simulated calendar runs to 05-Mar-2027, which is still in the future | The repository's own document dates contradict the post | Say "a case study simulating a 12-week engagement" and give the actual time spent |
| QI-04 | FF-PORT-001 §9, FF-PORT-003 slide 8, FF-PORT-005, deck (PPTX and PDF), FF-PCR-001 §7 | **The delivery-OTP story is false.** The deck says walkthroughs found gaps the SRS missed, "e.g. a delivery OTP", and the case study says BRU-19 was "added at Gate 6". In fact the OTP was in FR-RID-08 at Phase 2 and in the BRD at Gate 3. Design feedback FB-07 only settled a 4-digit versus 6-digit conflict | It is a rehearsed interview story that the BRD disproves | Replace it with a true gap: G-PM-04, refund failure → BRU-47 |
| QI-05 | FF-PORT-004I, J2, J19, J20 | **Scripted answers that are not true.** "I've asked a practising BA to review the portfolio" (the release record shows this as pending). J19 accepts the premise "This took months". J20 ends "Then I checked it was built and tested against that", but nothing was built | The author would be saying something false in an interview | Rewrite all three |

### 4.2 High – logic, traceability and consistency

| ID | Document | Finding | Business impact | Recommended correction |
|---|---|---|---|---|
| QI-06 | FF-OBJ-001, BRD, BRU-15, FF-PM-002 | **KPI-05 conflicts with right-time dispatch.** KPI-05 measures from restaurant acceptance to rider acceptance, target ≤ 3 min. BRU-15 deliberately delays the search. In the project's own example (accepted 19:00), the search starts at 19:12, so KPI-05 is at least 12 min. FF-PM-002 uses a third version, "after dispatch start". The KPI review still reports 2.6 min | The feature working correctly would show as a missed KPI | Redefine KPI-05 as rider accepted − **search start**. Update BO-03, the BRD, the deck and the case study |
| QI-07 | FF-OBJ-001, BRD §4 and §16 | **KPI-07 and KPI-08 targets cannot both be right.** In the state model a placed order ends either delivered or cancelled, so the two rates add to 100 %. Targets are ≥ 92 % delivered and ≤ 6 % cancelled. The simulated week shows the result: 93.4 % "meets" and 6.6 % "misses", from the same 948 orders | One result passes and fails at once | Align them. Recommended: completion ≥ 94 %, cancellation ≤ 6 % |
| QI-08 | FF-OBJ-001 §5–6 | **Unit economics use the highest delivery fee as the average.** The model earns ₹30 per order, but BRU-04 charges ₹20 up to 3 km and ₹30 only for 3–5 km. At a ₹25 average, margin falls from ₹10.50 to ₹5.50, or ₹3.25 after CR-08. A ₹20 order earns ₹0.50, or −₹1.75 after CR-08 | The case for BO-07a is overstated | Re-model with a stated distance mix |
| QI-09 | FF-BRD-001 v1.0, FF-SCOPE-001 v1.1 | **The BRD was never updated after Gate 3.** It has 40 rules; 49 are in force. For grace-period cancellations it says the restaurant is not paid; BRU-22 v1.5 says it is, at FoodFlow's cost. It still lists promo codes, Hindi, SOS and masked calling in scope, all later moved to R1.1 | The BRD and SRS set disagree on money and scope | Issue BRD v1.1 with a change log. Keep v1.0 in Git history |
| QI-10 | FF-NFRD-001, FF-FRD-001, FF-US-001, FF-UC-001, SRS §5.2 | **D-15 changes were applied to the acceptance criteria only.** Rider location: NFR-REL-02 says every 10–15 s, AC-016-01 says 30 s, and a test exists for each. Menu: FR-RES-02 lets the owner create categories; the US-025 criteria give that to Ops by CSV. Dispatch: SRS §5.2 keeps the longest-idle tie-break that D-15 removed | Developers and testers get two answers | Apply D-15 to every affected document. State whether 10–15 s is the send interval and 30 s the display interval |
| QI-11 | FF-RTM-001 v2.0, README §10, FF-SUCCESS-001 | **The "full" RTM has no tests in it.** All 103 rows that should have tests show "TBD" for both Test Cases and UAT. Statuses stop at 05-Feb. Yet PSC-06 requires design, test and UAT links "in RTM" and is marked met | The first row an interviewer opens looks unfinished | Generate RTM v3.0 with test and UAT links from the existing data |
| QI-12 | FF-RTT-001 | **"Proves every requirement has a test" is not true.** 23 of 38 NFRs are not cited by any test case, and 17 of those are Must. Eleven Must NFRs, including capacity, availability, observability and consent, are never cited by ID in Phases 8–11 | An overclaim on the project's strongest theme | Map each NFR to a test, a checklist or an accepted gap, and correct the wording |
| QI-13 | FF-PM-007 | **Seven IDs point to the wrong thing.** FR-RES-07 for "mark ready" (should be 09), FR-RID-06 for pickup (07), FR-CUS-24 for creating a ticket (21), FR-ADM-09 for payout export (10). KPI-07 is called on-time delivery, KPI-10 resolution time, KPI-11 time to activate; they are completion rate, average rating and 30-day repeat rate | Anyone checking the BPMN document will find it. The previous audit checked meaning only in the portfolio | Correct the IDs. P2 and P3 need their own measures or "no KPI" |
| QI-14 | FF-RCD-001, TC-CART-004, UAT-02, wireframe CUS-S08 | **Tests expect a feature that is not in the release.** The packaging charge (US-027) is deferred to R1.1. The main bill example, a P1 test, a Critical UAT case and the checkout wireframe all include ₹20 packaging and a ₹387 total | A Critical UAT case "passes" on something that would not exist | Rework the R1.0 example without packaging, or bring US-027 into R1.0 through change control |
| QI-15 | BRD §18, SRS §10, FF-RSO-001, FF-CHARTER-001 | **Approved documents show pending signatories.** The BRD header says Approved while Ops, Finance and CTO are Pending. In the SRS even the Sponsor is Pending | Finance never accepted the money rules, even in the simulation | Record one consistent simulated decision per signatory, or say "Sponsor approval only" |
| QI-16 | FF-OBJ-001, UAT-10 | **KPI-06 can be met by making food wait.** See §6. No KPI measures food waiting for a rider, although US-045 promises it won't | The differentiator could look successful while food goes cold | Add a paired KPI: median time from READY to PICKED_UP |
| QI-17 | README §14 | **Scripted events presented as learning.** Three of the four "key learnings" come from simulated events. "Real users find what specification-based tests can't" describes users who did not exist | It blurs the line the project works hard to draw elsewhere | Lead with the real lessons (LL-01, 06, 07, 08) and label the rest |

### 4.3 Medium

| ID | Document | Finding | Recommended correction |
|---|---|---|---|
| QI-18 | FF-ACL-001, NFR-CAP-01, FF-TST-001 | Three peak loads: 100, 300 and 600 orders/hour. A-13 also fails its own arithmetic: 40 restaurants × 10 orders × 30 % = 120, not ≤ 100 "with headroom" | Use one load model |
| QI-19 | FF-TPL-001, FF-TST-001, FF-TER-001 | iOS is in the test plan and was "run" on an iOS device, but the launch is Android-only (D-02) | Remove iOS |
| QI-20 | FF-KPI-001 | 663 prepaid orders were placed but only 658 payments succeeded. Five "payment" cancellations are counted as placed orders, which the state model forbids | Correct the data set or the cause definition |
| QI-21 | FF-PM-004 AD-04 | The geofence is checked at "Arrived". AC-039-02 checks it at "Picked up" | Redraw to match |
| QI-22 | FF-PM-003 BP-01 | The flow cancels unless the order is *acknowledged* in 3 min. The rule says *accepted* | Correct the gateway |
| QI-23 | FF-UC-001 UC-12, FF-PM-003 BP-05 | A COD shortfall blocks further COD offers. BRU-49 allows only a payout deduction | Align with BRU-49 |
| QI-24 | FF-PM-007, BRD §10.4 | Refund starts within 1 h in one document and 2 h in the other | Use the BRD value |
| QI-25 | FF-BRR-001, RTM | Weak objective links. BR-20 (earnings) and BR-21 (Hindi) sit under BO-03, whose measures they do not directly move. BR-16 maps to "BO-07", which was split into 07a and 07b. Ops-assisted onboarding is Must but sits under a Should requirement | Add a rider-adoption objective or state the indirect link. Give Ops onboarding its own BR |
| QI-26 | FF-RTT-001, README, deck | AC-039-05 is a Must criterion with no system test, so coverage is 123 of **124** | Write the test or restate the count |
| QI-27 | FF-PORT-001 | The exception list includes "rider no-show" and "item out of stock", which are not among EX-01..08. It gives 126 criteria at Gate 4; the count was 121 then and 126 at Gate 5 | Correct both |
| QI-28 | FF-STK-001, FF-BUDGET-001 | Restaurants are High power in the grid but Medium influence in the register. The Marketing Lead is vacant, so customer acquisition has no owner or costed budget although it decides pilot demand | Reconcile; name an interim owner |
| QI-29 | FF-RPM-001, deck slide 5 | The slide says the MVP is "sized to the team, not the wish list". Must scope was 142 % of capacity and no Must story was removed. Hindi and SOS, both raised by riders, were deferred without testing whether a Must item could go instead | Retitle the slide; add an explicit "what we could have cut" analysis |
| QI-30 | README | 23.7 KB, 18 sections and about 30 linked documents. A hiring manager will not finish it in 60 seconds | One-screen summary and five links; move the rest lower |

### 4.4 Low

| ID | Document | Finding | Recommended correction |
|---|---|---|---|
| QI-31 | FF-UX-003, FF-UX-004 | Both still say "Submitted for Gate 6". The cart wireframe has a "Cooking instructions" field that no requirement covers | Update the labels; remove the field or raise a change request |
| QI-32 | FF-TST-001, FF-TPL-001 | Wrong SRS section references: §5.5 for cancellation rules (should be §5.4 and §6.2), §7 for integrations (should be §3.3) | Correct |
| QI-33 | 08_QA_Strategy | FF-TC-002, 003 and 004 repeat test cases already in FF-TC-001, adding about 78 KB | Keep for history; link only FF-TC-001 |

## 5. Traceability check

Fifteen requirements were traced using the repository's own data files.

| BR | Objective | FR | Story | Criteria | System tests | UAT | Verdict |
|---|---|---|---|---|---|---|---|
| BR-03 Bill | BO-01, 06 | FR-CUS-12 | US-010 | AC-010-01..04 | TC-CART-004..008 | UAT-02 | Linked; **test content wrong** (QI-14) |
| BR-04 Payment | BO-04 | FR-CUS-14 | US-012 | AC-012-01..05 | TC-PAY-001..009, 013 | UAT-02, 03 | Sound |
| BR-05 Delay alerts | BO-06 | FR-CUS-19 | US-017 | AC-017-01, 02 | TC-TRK-006, 007 | UAT-18 | Sound |
| BR-06 Cancellation | BO-05 | FR-CUS-20 | US-019 | AC-019-01..07 | TC-CAN-001..007 | UAT-19..21 | Linked; **BRD cost rule outdated** (QI-09) |
| BR-11 Stock | BO-02, 05 | FR-RES-03 | US-026 | AC-026-01 | TC-DISC-010, TC-ORD-017 | UAT-32 | Sound |
| BR-12 Order alerts | BO-02 | FR-RES-08 | US-030 | AC-030-01..03 | TC-ORD-005..007, TC-CAN-007 | UAT-05, 22 | Sound; diagram differs (QI-22) |
| BR-13 Food ready | BO-03 | FR-RES-10 | US-031 | AC-031-01..03 | TC-ORD-010..012 | UAT-07 | Sound |
| BR-17 Rider offers | BO-03 | FR-RID-04 | US-038 | AC-038-01..03 | TC-DSP-009, 010, 016, TC-PLT-009 | UAT-08 | Linked; **KPI-05 invalid** (QI-06) |
| BR-18 Timed dispatch | BO-03, 04 | FR-DSP-01 | US-045 | AC-045-01..03 | TC-DSP-001..005 | UAT-10 | Linked; **outcome not tested** (§6) |
| BR-19 Delivery proof | BO-04 | FR-RID-08 | US-040 | AC-040-01, 02 | TC-DEL-009..011, TC-PLT-015 | UAT-12, 13 | Sound |
| BR-20 Rider earnings | BO-03 | FR-RID-11 | US-042 | Checklist only | TC-DEL-013 | UAT-35 | **Weak objective link** (QI-25) |
| BR-22 COD risk | BO-07a | FR-CUS-15 | US-013 | AC-013-01..03 | TC-PAY-014..017 | UAT-14 | Sound |
| BR-23 Live operations | BO-04, 05 | FR-ADM-04 | US-051 | AC-051-01..04 | TC-ADM-006..008, 018 | UAT-37 | Sound |
| BR-24 Configuration | BO-07b | FR-ADM-08 | US-055 | AC-055-01..04 | TC-ADM-010..013 | UAT-40 | Sound |
| BR-26 Payouts | BO-07a | FR-ADM-10 | US-057 | AC-057-01..04 | TC-FIN-001..005, TC-REF-012 | UAT-28, 35, 36, 42, 44 | Linked; COD variance conflict (QI-23) |

**Result:** no missing links. Nine chains are sound and six carry a content defect. The links were generated correctly; what they connect was not always checked.

## 6. BO-03 and KPI-06

**Definition:** median of (picked up − rider arrived at restaurant), target ≤ 8 min, weekly, owned by the Ops Head.

| Question | Finding |
|---|---|
| Is the business reason sound? | Yes. Unpaid waiting was the top rider complaint (6 of 6 simulated riders), and it affects rider supply (R-04) |
| Where does 8 minutes come from? | Nowhere stated. The proxy baseline is 11 min (synthetic, 20 pickups), and the gap analysis simply subtracts. Dispatch aims for arrival about 2 min before the food is ready, so 8 min allows roughly 6 min of kitchen delay. That reasoning would be defensible, but it is not written down |
| Is the calculation reliable? | Partly. "Arrived" is a manual tap with no location check; the geofence covers only "Picked up". An early or late tap changes the KPI |
| Does a median suffice? | Not alone. The project's own data had a 75th percentile of 17 min. Report p75 or p90 as well |
| Is the outcome tested? | No. TC-DSP-001 and UAT-10 check when the *search starts*, not whether the rider arrives near ready time. The BRD explains why the median cannot be tested in UAT, but one arrival-versus-ready check is missing |
| Can it be gamed? | Yes. Sending riders late lowers KPI-06 while food waits. A paired food-waiting KPI is needed (QI-16) |

**Conclusion:** the BO-03 → KPI-06 chain is valid. The BO-03 → KPI-05 chain is broken by definition.

## 7. Realism: what a senior BA would challenge

1. **Volume.** About 208,000 words in the phase folders for a project team of about 10. FF-CFR-001 has the fictional Ops Head complaining about this. The README admits it, but the portfolio still leads with "142 deliverables".
2. **Prioritisation.** 52 of 66 stories are Must (79 % of points). When scope exceeded capacity by 42 %, the answer was more people and simplification, never a smaller product.
3. **Timeline.** Discovery took three days before Christmas, and the BRD was written over New Year week.
4. **Late testing.** Sprint 3 built customer cancellation, invoices and payouts during the same week as system testing.
5. **Legal and tax.** GST rates were approved three days before launch, yet invoices and payouts depend on them.
6. **Rider supply.** The launch criterion counted registered riders, not riders online at peak. The project found this itself (LL-15), and it is one of its better insights.

## 8. Provisional score: 65 / 100

This is a strict hiring-manager reading of the current public version. It will be re-scored after corrections.

| Area | Max | Score | Main deductions |
|---|---|---|---|
| Business understanding | 15 | 11 | KPI-05 and KPI-07/08 logic (−2); margin model (−1); no acquisition owner (−1) |
| Requirement engineering | 20 | 14 | BRD not maintained (−2); D-15 not carried through (−2); packaging (−1); prioritisation (−1) |
| Documentation quality | 15 | 10 | Volume (−2); pending signatories (−1); conflicting values (−2) |
| Process modelling | 10 | 6 | Seven wrong IDs (−2); two flows differ from the rules (−1); BPMN-style only (−1) |
| Stakeholder management | 10 | 6 | All simulated (−2); grid and register differ (−1); disagreement rarely changes an outcome (−1) |
| QA and UAT | 10 | 7 | iOS (−1); packaging test (−1); dispatch outcome untested (−1) |
| Traceability | 10 | 6 | RTM shows TBD (−2); NFR gap overclaimed (−1); weak objective links (−1) |
| Communication | 10 | 5 | AI and mentor claims (−3); false OTP story (−1); README length (−1) |

**Would this earn a shortlist?** Possibly for a junior role, on the strength of the capacity analysis and cancellation rules. The Critical items would end the process if they came up in the interview.

- **Strongest deliverable:** decision paper D-15.
- **Weakest deliverable:** FF-PM-007.

## 9. What happened next
The corrections were made on 24-Dec-2026. See the issue register for each one, and FF-FINAL-QUALITY-REPORT-001 for the checks.

## 10. Facts only the project owner can supply

1. Who or what was the "Senior BA / Project Mentor": a person, or an AI assistant?
2. What did AI do (drafting, scripts, analysis, checking), and what did you decide or write yourself?
3. How many days did the work actually take?

The disclosure must be true, so these answers cannot be assumed. The proposed line that the owner "reviewed and developed an understanding of the deliverables" should go in only once it is accurate.
