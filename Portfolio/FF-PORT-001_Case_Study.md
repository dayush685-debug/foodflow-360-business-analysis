# FoodFlow 360: End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform

| Document Control | |
|---|---|
| Document ID | FF-PORT-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: AI and time disclosure, OTP story, counts (QI-01, 03, 04, 27). Before that: v1.1 final release (v1.0: first version after Gate 12; v1.1: title aligned to "FoodFlow 360", status row added, one rule reference corrected in §5 (refund timing is the BRD §10.4 rule, not BRU-16/17, which were workshop IDs – FF-FINAL-AUDIT-001 D-10)) |
| Author | Ayush Dubey, Business Analyst |
| Written | 15-Dec-2026 |
| Status | Final – self-prepared; not yet reviewed externally (FF-MENTOR-REVIEW-001) |
| Type | Portfolio case study, written after project closure (Gate 12) |
| Source documents | Everything in this repository; start with [FF-TRACKER-001](../00_Project_Management/FF-TRACKER-001_Project_Tracker.md) |

> ## ⚠ Read this first: what is real and what is simulated
> This is a **self-directed, simulated** 12-week engagement. **FoodFlow Technologies Pvt. Ltd. is a fictional company**, and every stakeholder named here is fictional.
>
> | Real [ACTUAL] | Simulated [SIMULATED] |
> |---|---|
> | The analysis and every document in this repository: 142 tracked deliverables, 130 of them separate files, produced with AI assistance | Stakeholders, interviews, survey answers, workshops |
> | The requirement set, models, wireframes, traceability and test design | Sprints, builds, test execution results, defects, UAT sessions |
> | Python scripts that generate and cross-check counts, traceability and checklists, written with AI assistance | Gate approvals (I recorded them on the Sponsor's behalf) |
> | The self-review findings and corrections described in §16 | Deployment, go-live, support tickets and pilot KPIs |
>
> **AI assistance.** AI tools helped draft, structure and check these documents and write the scripts. I directed the work, reviewed the deliverables and am responsible for them. No practising BA has reviewed them yet.
>
> **Time.** The 12 weeks are the simulated project calendar (14-Dec-2026 to 05-Mar-2027), not the time spent. The documents were prepared in December 2026.
>
> **No software was built, tested or deployed. No real client approved anything.** Market facts are labelled [SOURCED] or [PUBLIC-UNVERIFIED] where they appear in the source documents. Where this case study gives a number from the simulation, it is marked [SIMULATED].

---

## Contents
1. [Project Overview](#1-project-overview)
2. [Business Problem](#2-business-problem)
3. [Objectives & KPIs](#3-objectives--kpis)
4. [Stakeholder Analysis](#4-stakeholder-analysis)
5. [Business Requirements Document (BRD)](#5-business-requirements-document-brd)
6. [Software Requirements Specification (SRS)](#6-software-requirements-specification-srs)
7. [User Stories](#7-user-stories)
8. [Process Flows](#8-process-flows)
9. [Wireframes](#9-wireframes)
10. [Requirement Traceability Matrix (RTM)](#10-requirement-traceability-matrix-rtm)
11. [Test Cases](#11-test-cases)
12. [User Acceptance Testing (UAT)](#12-user-acceptance-testing-uat)
13. [Change Management](#13-change-management)
14. [Deployment & Handover](#14-deployment--handover)
15. [Project Closure](#15-project-closure)
16. [Key Learnings & Recommendations](#16-key-learnings--recommendations)

---

## 1. Project Overview

| | |
|---|---|
| **Client (fictional)** | FoodFlow Technologies, a seed-funded start-up |
| **Product** | A multi-vendor food delivery platform with four parts: customer app (Android), restaurant dashboard, delivery partner (rider) app, and admin panel |
| **Pilot** | One Tier-2 city (working assumption: Indore), one zone of about 5 km, 25–40 restaurants |
| **Duration** | 12 weeks, from initiation to closure, with a gate review at the end of each phase |
| **Method** | Hybrid Agile (D-04): Waterfall-style requirements and sign-off for weeks 1–4, then Scrum sprints S0–S3 from week 5, with gates kept as governance checkpoints |
| **My role** | Business Analyst, also covering PM, QA/UAT and documentation tasks |
| **Approved budget** | ₹35.89 L, including contingency [SIMULATED] |

**The 12 phases and what each produced**

| Phase | Focus | Key outputs | Gate |
|---|---|---|---|
| 1 | Initiation & scope | Charter, problem statement, SMART objectives, 14 KPIs, scope, 21 stakeholders, RACI, risks, budget | G1 |
| 2 | Discovery & competitor analysis | Interview guides, simulated interviews and survey, 31 business requirements, MoSCoW, competitor and gap analysis | G2 |
| 3 | BRD | 18-section BRD, review log | G3 |
| 4 | Analysis & SRS | SRS, 88 functional and 38 non-functional requirements, 45 business rules, 66 user stories, 121 acceptance criteria, 12 use cases, RTM | G4 |
| 5 | Process modelling | Journey maps, AS-IS/TO-BE flows, swimlanes, activity diagrams, 8 exception flows, BPMN-style documentation | G5 |
| 6 | UX design support | 60-screen inventory, navigation, 31 wireframed screens, 8 layout templates, design review | G6 |
| 7 | Development support | Product backlog, sprint plans, clarification log, change and scope-creep registers, RTM v2.0 | G7 |
| 8 | QA strategy | Test strategy and plan, 39 scenarios, 192 test cases, requirement-to-test traceability | G8 |
| 9 | QA validation | Test execution log, defect register, triage, coverage report [results SIMULATED] | G9 |
| 10 | UAT | UAT strategy, plan, 17 scenarios, 46 cases, feedback and defect logs, sign-off [SIMULATED session] | G10 |
| 11 | Deployment & handover | Readiness checklist, go-live approval, release notes, technical documentation, user manual, knowledge-transfer plan | G11 |
| 12 | Post-launch & closure | Monitoring plan, ticket register, SLA, KPI review, closure report, lessons learned, final sign-off | G12 |

---

## 2. Business Problem

**Problem statement** ([FF-PS-001](../01_Initiation/FF-PS-001_Business_Problem_Statement.md)):

> *The problem of* unreliable order fulfilment and unfavourable economics in app-based food delivery for independent restaurants in Tier-2 cities *affects* customers, restaurant owners and delivery partners. *The impact is* cancelled orders, late deliveries and lost trust for customers; thin margins for restaurants; and unpaid waiting time for riders. *A successful solution would* let customers order in a few steps with honest prices and ETAs, give restaurants a lower-cost channel with simple order control, and assign riders at the right moment.

**How I approached it**
- **Each pain point was written as a hypothesis, not a fact.** Six problem hypotheses (PH-01..06), one per stakeholder pain, each paired with an observable symptom and a way to test it.
- **5 Whys on cancellations.** The analysis traced "item out of stock but still shown" back to a manual availability process with no system prompt. This led to a one-tap out-of-stock requirement, which is less visible than most features but more valuable.
- **A solution is not a problem.** "We need an app like Swiggy" was treated as a proposed solution, not as the problem.

**How discovery changed the problem** [simulated interviews, real reasoning]
- *Riders:* a timed sample of 20 pickups showed a median wait of 11 minutes. That became the case for **prep-time-aware dispatch**.
- *Competitors:* desk research found a zero-commission entrant and ONDC apps. So I recommended that FoodFlow position on **"most reliable and transparent"**, not "lowest commission", because a better-funded competitor can always undercut on price (D-12, [FF-COMP-001](../02_Requirements/FF-COMP-001_Competitor_Analysis.md)).

---

## 3. Objectives & KPIs

The Sponsor's seven vague goals were turned into **SMART objectives**. Each one is linked to KPIs with a formula, data source, frequency and owner ([FF-OBJ-001](../01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md)).

| Original goal | SMART objective (shortened) | KPIs |
|---|---|---|
| Simplify ordering | BO-01: ≥ 60 % checkout conversion; median time to order ≤ 3 min, within 4 weeks | KPI-01, 02 |
| Improve restaurant order management | BO-02: median acceptance ≤ 2 min; restaurant cancellations ≤ 2 % | KPI-03, 04 |
| Improve rider assignment | BO-03: rider accepts within 3 min of the search starting (median); rider wait ≤ 8 min (median) | KPI-05, 06 |
| Increase completion | BO-04: ≥ 94 % of placed orders delivered by week 8 | KPI-07, 09, 12 |
| Reduce cancellations | BO-05: ≤ 6 % total, tracked by cause | KPI-08 |
| Improve satisfaction | BO-06: rating ≥ 4.2; 30-day repeat ≥ 25 % | KPI-10, 11 |
| Scalable business model | BO-07a: positive contribution margin per order by month 6. BO-07b: a new zone needs configuration only | KPI-13, 14 |

**Design choices I would defend in an interview**
- **No baseline existed**, because FoodFlow was a new platform. So every target is labelled [ASSUMPTION], with a commitment to recalibrate after 4 weeks of pilot data. I didn't invent a baseline.
- **"Scalable" was split in two.** BO-07a covers the economics and BO-07b the technology. They fail for different reasons and have different owners.
- **Project success was kept separate from product success.** [FF-SUCCESS-001](../01_Initiation/FF-SUCCESS-001_Project_Success_Criteria.md) defines 9 project criteria (on time, on budget, scope, quality, and so on). These are judged at closure. The business objectives are judged over their own windows (4 weeks to 6 months).
- **Unit economics were modelled early.** The illustrative contribution margin per order (≈ ₹5.50 [ASSUMPTION]) showed that matching a zero-commission competitor would leave FoodFlow with no margin.

---

## 4. Stakeholder Analysis

I identified 21 stakeholders and classified them by type, internal or external, and primary or secondary ([FF-STK-001](../01_Initiation/FF-STK-001_Stakeholder_Matrix_and_Register.md)). They were mapped on a power/interest grid and given a RACI ([FF-RACI-001](../01_Initiation/FF-RACI-001_RACI_Matrix.md)).

| Quadrant | Stakeholders |
|---|---|
| **Manage closely** | Sponsor/CEO, PM, CTO, Head of Ops, Finance, restaurants* |
| **Keep satisfied** | Investors, Google Play, regulators (FSSAI, GST, DPDP) |
| **Keep informed** | Customers*, riders*, restaurant staff, Support lead, UX, QA, developers |
| **Monitor** | Payment gateway, maps/SMS/push vendors, legal advisor, insurance partner |

\*Customers, riders and restaurants each have little power on their own, but a great deal **collectively**: if they don't adopt the platform, it fails. So I treated them as "manage closely" during discovery and UAT.

**Tensions I named and planned for**

| Tension | How I handled it |
|---|---|
| Speed vs completeness (Sponsor ↔ CTO) | MoSCoW trade-offs with effort estimates; the Sponsor decides |
| Commission vs revenue (restaurants ↔ Finance) | A unit-economics model as the shared fact base |
| Rider pay vs delivery fee (riders ↔ customers ↔ Finance) | All three in the pricing workshop |
| Promotions vs margin (Marketing ↔ Finance) | A discount budget cap written as a business rule |
| Who pays for cooked food when an order is cancelled (Ops/Finance ↔ Support) | A stage-based cancellation and refund policy (business rules) |

---

## 5. Business Requirements Document (BRD)

[FF-BRD-001](../03_BRD/FF-BRD-001_Business_Requirements_Document.md) has 18 sections:
- executive summary, background, problem, objectives and scope;
- stakeholders, AS-IS and TO-BE;
- business requirements, business rules, compliance;
- assumptions, constraints, risks and dependencies;
- success metrics, open decisions and approval;
- two traceability appendices.

**What it contained**
- **31 business requirements** (BR-01..31), each traced to an objective and to a discovery source, and prioritised with MoSCoW. "Won't (this release)" items were recorded explicitly (for example multi-brand logins and tipping).
- **Compliance as requirements, not footnotes:**
  - DPDP Act consent and data rights;
  - FSSAI licence display;
  - GST obligations as an e-commerce operator;
  - gig-worker social-security contributions, added as risk R-19.
- **Open decisions with owners.** D-01..D-10 (pilot city, Android-first, COD cap, build model, promotions, fleet model, pricing model, payout frequency, rider wait compensation, masked calling) were put to the Sponsor in BRD §17 and accepted at Gate 3. The exception was D-09, which was deliberately deferred: "measure first, decide after 4 pilot weeks".

**Example of turning a vague request into requirements**

| Stakeholder said | Why it wasn't usable | Became |
|---|---|---|
| "Riders shouldn't waste time." (Ops) | No measure; solution unclear | BR-18 timed assignment · BR-25 capture wait time · BR-29 compensation (Could) |
| "Refunds should be quick." (Support) | "Quick" undefined; partly controlled by banks | BR-07 + the BRD §10.4 refund-timing rule (refund started ≤ 2 h after the decision; the customer sees "Initiated → Processed by bank") |

---

## 6. Software Requirements Specification (SRS)

[FF-SRS-001](../04_SRS/FF-SRS-001_Software_Requirements_Specification.md) is the umbrella document for:

| Artefact | Count | Notes |
|---|---|---|
| Functional requirements ([FF-FRD-001](../04_SRS/FF-FRD-001_Functional_Requirements_Document.md)) | 88 | Grouped by module: customer (30), restaurant (16), rider (13), dispatch (6), admin (18), integrations (5) |
| Non-functional requirements ([FF-NFRD-001](../04_SRS/FF-NFRD-001_Non_Functional_Requirements_Document.md)) | 38 | 17 categories, including performance, availability, security, privacy, usability, compliance and observability; each one measurable |
| Business rules ([FF-BRC-001](../04_SRS/FF-BRC-001_Business_Rules_Catalogue.md)) | 45 at Gate 4 → 49 at launch | Each rule has a type, a **configurable parameter**, an owner and linked stories |
| Use cases ([FF-UC-001](../04_SRS/FF-UC-001_Use_Case_Specifications.md)) | 12 | From register/login to payout reconciliation |
| MVP vs Phase 2 matrix and prioritisation matrix | – | Includes a capacity check |

**Separating rules from requirements**
Rules such as "COD cap ₹800", "offer timeout 30 s" and "dispatch buffer 2 min" were kept out of the requirement text. They live in a catalogue as named parameters (for example `dispatch.buffer_min`). This had two effects:
- **Ops can tune them without a code change.** That is the basis of BO-07b: a new zone needs configuration only.
- **Undecided values had to be visible.** Values not yet decided were logged as TBD items. When that log was not reviewed, it caused a real problem (see §16, LL-01).

**The capacity check (Gate 4)**
The Must scope came to 204 story points, against roughly 144 points of team capacity. Rather than hide the gap, I prepared a decision paper with options, cost and a recommendation. The (fictional) Sponsor chose D-13: two contract developers funded from contingency, and 6 stories simplified. This kept the launch date, but left **no room for Should stories**. That consequence comes back at closure (§15). Looking back, I would also have asked which Must stories could wait: filters, ratings and the refund screen could have made room for the SOS button and the Hindi rider app (FF-RPM-001 §6).

---

## 7. User Stories

[FF-US-001](../04_SRS/FF-US-001_User_Stories.md): **66 stories, 243 points**.
- By priority: 52 Must, 13 Should, 1 Could.
- By persona: customer, restaurant owner and staff, rider, Ops, Support, Finance and admin.
- Every story is traced to a functional requirement, a business requirement and a use case.
- [FF-AC-001](../04_SRS/FF-AC-001_Acceptance_Criteria.md) held **121 acceptance criteria** at Gate 4, mostly Given/When/Then. By launch there were 133, because gaps found later were added through change control.

**Example: the story behind the main differentiator**

> **US-045** (Must, 8 pts). *As an Ops head, I want dispatch to start based on expected food-ready time, so that riders don't wait at restaurants and food doesn't wait for riders.*
> - **AC-045-01:** Given acceptance at 19:00 with prep time 20 min and rider travel time 6 min, then the rider search starts at 19:12 ± 1 min (food ready 19:20 − travel 6 − buffer 2).
> - **AC-045-02:** Given prep time 5 min and rider travel time 9 min, then the search starts immediately.
> - **Rule BRU-15:** search starts at food-ready time − travel time − buffer, where the buffer is the parameter `dispatch.buffer_min` = 2.

**How I prepared the criteria**
- Each criterion uses concrete numbers, so a tester can check it without asking anyone.
- Boundary cases are covered, as in AC-045-02 where the search start has already passed.

The story was then turned into a backlog ([FF-PB-001](../07_Development_Support/FF-PB-001_Product_Backlog.md)) and sprint backlogs S0–S3 ([FF-SB-001](../07_Development_Support/FF-SB-001_Sprint_Backlogs.md)).

---

## 8. Process Flows

All diagrams are written in Mermaid, so they can be version-controlled and diffed. They are rendered together in [FF-PM-Diagram-Viewer.html](../05_Process_Models/FF-PM-Diagram-Viewer.html).

| Model | Document | What it shows |
|---|---|---|
| Journey maps | [FF-PM-001](../05_Process_Models/FF-PM-001_Journey_Maps.md) | Customer AS-IS and TO-BE, restaurant, rider and Ops journeys, with pain points |
| End-to-end order lifecycle | [FF-PM-002](../05_Process_Models/FF-PM-002_End_to_End_Order_Lifecycle.md) | Swimlane and sequence diagrams; where each KPI's clock starts and stops |
| AS-IS / TO-BE flowcharts | [FF-PM-003](../05_Process_Models/FF-PM-003_Business_Process_Flowcharts_AS-IS_TO-BE.md) | BP-01..05 |
| Activity diagrams | [FF-PM-004](../05_Process_Models/FF-PM-004_Activity_Diagrams.md) | AD-01..05 |
| Exception flows | [FF-PM-006](../05_Process_Models/FF-PM-006_Exception_Handling_Flows.md) | EX-01..08: failed payment, restaurant rejection, no rider, cancellation, refund, late delivery, customer unreachable, rider emergency |
| BPMN-style documentation | [FF-PM-007](../05_Process_Models/FF-PM-007_BPMN_Process_Documentation.md) | P1–P5 |

**Why "KPI clocks" matter:** each KPI is defined as the time between two system events (for example "rider arrived" → "picked up"). Marking these events on the lifecycle diagram turned each KPI into a data requirement. Without the events, the KPI could not be measured.

**Validation:** a simulated walkthrough ([FF-PM-009](../05_Process_Models/FF-PM-009_Process_Validation_and_Gap_Log_SIMULATED.md)) found gaps the SRS had missed:
- two new business rules (BRU-46, 47);
- the "Ops edits address before pickup" request, which later became change request CHG-02.

---

## 9. Wireframes

| Artefact | Content |
|---|---|
| [Screen inventory](../06_Design/FF-UX-001_Screen_Inventory.md) | 60 screens across the 4 parts of the platform |
| [Navigation structure](../06_Design/FF-UX-002_Navigation_Structure.md) | Information architecture per app |
| [Low-fidelity wireframes](../06_Design/FF-UX-003_Low_Fidelity_Wireframes.html) (HTML) | 31 key screens in 30 frames, each annotated with the stories and rules it serves |
| [High-level layouts](../06_Design/FF-UX-004_High_Level_UI_Layouts.html) (HTML) | 8 reusable templates |
| [Interaction specifications](../06_Design/FF-UX-005_UI_Interaction_Specifications.md) | States, errors, empty states and timers |
| [Design review checklist](../06_Design/FF-UX-006_Design_Review_Checklist.md) | 40 checks |

**The BA's role in design:** I prepared these wireframes to test the requirements, not to replace a designer. Design choices that came from requirements include:
- **The full price breakdown appears before payment**, the transparency differentiator (BR-03).
- **The restaurant's new-order alert repeats until someone acts**, because a missed order is the most expensive failure for a restaurant.
- **Drawing the screens exposed a rule conflict.** The login OTP rule said 6 digits and the delivery OTP wireframe showed 4. BRU-19 now defines the delivery OTP separately: 4 digits, easier to read aloud at the door (FB-07).

---

## 10. Requirement Traceability Matrix (RTM)

[FF-RTM-001 v3.0](../12_Closure/FF-RTM-001_Requirement_Traceability_Matrix_v3.md) (with CSV) follows each requirement from objective to UAT case in one row. [FF-RTT-001](../08_QA_Strategy/FF-RTT-001_Requirement_to_Test_Traceability.md) shows the same link at acceptance-criterion level:

```
Business objective → Business requirement → Functional requirement → User story → Use case
   → NFRs → Business rules → Screen → Sprint → Test cases → UAT → Status
```

**Worked chain for the differentiator:**

| Level | ID |
|---|---|
| Objective | **BO-03**: rider wait ≤ 8 min |
| Business requirement | **BR-18**: prep-time-aware assignment |
| Functional requirement | **FR-DSP-01** |
| Story and use case | **US-045**, UC-05 |
| Rules | **BRU-12, 15–18** |
| NFRs | PERF-04, REL-02 |
| Sprint | S2 |
| System tests | **TC-DSP-001** (positive), TC-DSP-002 (boundary) |
| Measured after launch | **KPI-06** |

**How the RTM was kept accurate**
- The RTM, backlog and test traceability are **generated by Python scripts** from the source documents rather than edited by hand. This was a deliberate choice: when a story changed, regenerating them updated every downstream count.
- The requirement-to-test view ([FF-RTT-001](../08_QA_Strategy/FF-RTT-001_Requirement_to_Test_Traceability.md)) shows **52/52 Must stories and 123 of 124 Must acceptance criteria covered by at least one system test case**. The last one, AC-039-05, came out of UAT and is covered by UAT-12 and a designed addendum test.
- **What the first version missed:** it checked that links existed, not that they made sense. The December audit found 23 non-functional requirements with no test link and seven wrong IDs in one process document. Both are corrected ([FF-TRACEABILITY-AUDIT-001](../00_Project_Management/FF-TRACEABILITY-AUDIT-001_Traceability_Audit.md)).

---

## 11. Test Cases

| Artefact | Count |
|---|---|
| [Test strategy](../08_QA_Strategy/FF-TST-001_Test_Strategy.md) and [test plan](../08_QA_Strategy/FF-TPL-001_Test_Plan.md) | Risk-based; severity vs priority defined; effort ≈ 86 h against ≈ 88 h capacity (flagged as risk R-22) |
| [Test scenarios](../08_QA_Strategy/FF-TSC-001_Test_Scenarios.md) | 39 |
| [Detailed test cases](../08_QA_Strategy/FF-TC-001_Detailed_Test_Cases.md) (+CSV) | **192**: 87 positive, 62 negative, 43 boundary |
| [Defect report template](../08_QA_Strategy/FF-DRT-001_Defect_Report_Template.md) and [prioritisation matrix](../08_QA_Strategy/FF-DPM-001_Defect_Prioritization_Matrix.md) | – |

**Test design that came from the analysis**
- **Boundary values come from the business-rule parameters.** Examples: a COD order at ₹800 against ₹801; OTP resend at 29 s (disabled) against 30 s (allowed); the cancellation grace window.
- **Money tests are a category of their own** (55 cases): refunds, payouts, commission and GST. An error in these cases costs real money and partner trust.
- **Race conditions were tested on purpose.** For example, two riders accept the same order within 100 ms (TC-DSP-016).

**Execution [SIMULATED – no software existed]** ([FF-TER-001](../09_QA_Validation/FF-TER-001_Test_Execution_Report.md)):
- 184 of 192 cases were run in 221 executions; 97 % of the executed cases passed on the final run.
- 26 defect records: 19 defects, 3 requirement gaps, 4 not defects.
- Recommendation: **conditional go to UAT**, with 4 conditions. The report says openly that 9 Must acceptance criteria were not yet verified.

---

## 12. User Acceptance Testing (UAT)

| Artefact | Content |
|---|---|
| [UAT strategy](../10_UAT/FF-UATS-001_UAT_Strategy.md) | Who tests what; critical vs cosmetic issues; how to resolve disagreements |
| [UAT plan](../10_UAT/FF-UATP-001_UAT_Test_Plan.md) | Three days; day-1 run sheet; triage rules |
| [Scenarios](../10_UAT/FF-UATSC-001_UAT_Scenarios.md) / [cases](../10_UAT/FF-UATC-001_UAT_Test_Cases.md) | 17 business scenarios, 46 cases, each traced to business requirements |
| [Completion report](../10_UAT/FF-UCR-001_UAT_Completion_Report.md) / [sign-off](../10_UAT/FF-USO-001_UAT_Sign_Off_Document.md) | Conditional sign-off with 5 conditions; no signatures |

**Simulated outcome** [SIMULATED]:
- **Panel:** 5 customers, 3 restaurants, 5 riders, plus the Ops, Support and Finance leads.
- **Cases:** 44 of 46 executed and passed after re-runs. 2 were **blocked because the business hadn't decided the expected result** (D-14 and D-16: who pays for COD shortfalls and for cancellations within the grace period).
- **Defects:** 8 UAT defects, including 2 Critical, all fixed before launch.
- **Feedback:** 30 items, each sorted into one of 5 categories: positive, defect or gap, change request, already-decided scope, or decision needed.

**The scripted insight:** in the simulated session, a rider couldn't find the customer's landmark. None of the 192 system test cases had caught it, because **system tests check what was specified, while users check what they need**. The fix was a new acceptance criterion, AC-039-05.

**How I resolved disagreements**
- **Severity is judged against an agreed rubric**, not by who argues hardest.
- **Out-of-scope requests are not refused.** They go to change control as a change request.

---

## 13. Change Management

| Register | Content |
|---|---|
| [Change request register](../07_Development_Support/FF-CHG-001_Change_Request_Register.md) | CHG-01..13: impact on objectives, effort, risk, workaround, decision |
| [Scope creep register](../07_Development_Support/FF-SCR-001_Scope_Creep_Register.md) | SC-01..06: requests that bypassed the process, and how each was redirected |
| [Developer clarification log](../07_Development_Support/FF-DCL-001_Developer_Clarification_Log.md) | 25 questions answered, 0 open |
| Decision log ([tracker](../00_Project_Management/FF-TRACKER-001_Project_Tracker.md)) | D-01..D-19, each with options, a recommendation, the owner and the outcome |

**How each change was assessed**
- Every change request was scored on objective impact (1–5), effort, technical risk and whether a workaround existed.
- **Result** [SIMULATED]: 13 change requests, **0 points added to release R1.0**. Three were approved for R1.1, one was handled by configuration alone (twice-weekly restaurant payouts), and two were deferred.
- **The hardest call was CHG-04**, scheduled orders ("order for later"), requested by the Sponsor in week 7. It would have changed the dispatch logic while it was still being built, and no pilot data showed demand. It was rejected for R1.0 and R1.1 and parked in the Phase 2 backlog with a trigger to reopen it: if ≥ 5 % of support contacts ask for it.

**Two decision papers I would show an interviewer**
- **D-15 (Gate 7).** After Sprint 1, velocity was 87 % of plan, which passed the trigger set at Gate 4. Yet the remaining scope still didn't fit: the gap was 33 points. My paper offered 10 story simplifications (−16 points) plus extending the contract developers (≈ ₹0.66 L). It also added a new trigger based on the *outcome* (does the remaining scope fit?) rather than the input (velocity).
- **D-18 (Gate 11).** Keep one contract developer through hypercare for ≈ ₹0.11 L, so that the dispatch knowledge doesn't leave on launch day. The paper stated a **default if not decided** ("contracts end 26-Feb"), and the decision was made.

---

## 14. Deployment & Handover

| Artefact | Content |
|---|---|
| [Deployment readiness checklist](../11_Deployment_Handover/FF-DRC-001_Deployment_Readiness_Checklist.md) | 54 checks; 0 blocking items open at the decision |
| [Production readiness assessment](../11_Deployment_Handover/FF-PRA-001_Production_Readiness_Assessment.md) | 11 dimensions: 7 green, 4 amber, each amber with a mitigation |
| [Payment gateway](../11_Deployment_Handover/FF-PGV-001_Payment_Gateway_Verification_Checklist.md) / [integration](../11_Deployment_Handover/FF-IVC-001_Integration_Verification_Checklist.md) checklists | 22 payment checks, including refunds, webhooks and settlement |
| [Go-live approval](../11_Deployment_Handover/FF-GLA-001_Go_Live_Approval_Document.md) | Go / no-go criteria and rollback triggers |
| [Release notes R1.0](../11_Deployment_Handover/FF-RN-001_Release_Notes_R1.0.md) | Known issues, with a message for each partner group |
| [Technical documentation](../11_Deployment_Handover/FF-TECH-001_Technical_Documentation.md) | Platforms, runbook, rollback, 44 configurable parameters |
| [Business user manual](../11_Deployment_Handover/FF-BUM-001_Business_User_Manual.md) | Restaurant, rider, Ops, Support and Finance procedures |
| [Knowledge transfer plan](../11_Deployment_Handover/FF-KTP-001_Knowledge_Transfer_Plan.md) | KT-01..08 sessions, each with **proof of understanding** criteria |

**Separating deployment from release.** The plan deployed to production a day early with the zone switched off. That made two things possible:
- **Production checks before launch,** including a live ₹10 payment.
- **A one-step rollback:** switching the zone back off is the first rollback step. [SIMULATED: deployment 25-Feb, go-live 26-Feb 11:00. **No actual deployment took place.**]

**Handover criteria were about outcomes, not attendance.** "KT done" meant two things: an in-house developer fixed and deployed a production issue without help, and Finance ran a payout cycle alone.

---

## 15. Project Closure

**Post-launch documents I prepared** ([12_Closure/](../12_Closure/))
- **[Monitoring plan](../12_Closure/FF-PLM-001_Post_Launch_Monitoring_Plan.md):** three layers (system, operations, business), 10 business alerts, a decision calendar and stop-the-line criteria.
- **[Ticket register](../12_Closure/FF-ISR-001_Issue_and_Support_Ticket_Register.md):** each ticket is linked to a rule, story or decision.
- **[SLA](../12_Closure/FF-SLA-001_SLA_Documentation.md):** internal response targets, partner commitments, and points to check in vendor contracts.
- **[Maintenance plan](../12_Closure/FF-MNT-001_Maintenance_Plan.md):** the R1.1 backlog re-ranked using hypercare evidence.
- **[KPI review](../12_Closure/FF-KPI-001_Business_KPI_Review.md)**.
- **[Closure report](../12_Closure/FF-PCR-001_Project_Closure_Report.md)**, **[lessons learned](../12_Closure/FF-LL-001_Lessons_Learned.md)** and **[final sign-off](../12_Closure/FF-FSO-001_Final_Project_Sign_Off.md)**.

**Project success: planned vs outcome** [SIMULATED outcomes]

| Criterion | Target | Outcome |
|---|---|---|
| On time | Live by 26-Feb | ✅ Live 26-Feb 11:00 |
| On budget | ≤ ₹35.89 L | ✅ ₹34.61 L forecast. Under budget only because contingency wasn't used up; staff costs rose 2.5 % |
| Scope | 100 % Must; ≥ 70 % Should | ⚠ Must 52/52; **Should 0/13**. This was decided at Gate 4 (D-13), but the success criterion was never updated |
| Quality | 0 Critical or High open | ✅ |
| Traceability | 100 % of Must requirements traced | ✅ |
| Approvals | G1–G12 | ✅ (all simulated) |
| Handover | 100 % | ✅ |
| Measurement ready | KPI dashboard | ⚠ KPIs calculated from data exports; the dashboard moved to R1.1 |

**Product success: not claimed.** After 7 simulated days:

| KPI status | Count | Notes |
|---|---|---|
| On track | 3 | |
| Watch | 4 | |
| Off track | 1 | Rider wait 9.5 min against ≤ 8 |
| Too early to judge | 6 | |

The objectives' own windows are 4 weeks to 6 months, and the closure report says so in plain words.

**The main finding from hypercare** [SIMULATED]: launch week was limited by **supply, not demand**. 42 riders were verified, but only 19 were online at dinner peak. So I moved promo codes *down* the next-release priority list: more demand would only make the 19:00–21:00 bottleneck worse.

**Handed over open:**
- 3 minor defects;
- D-19 (late-delivery compensation) and D-09 (rider wait pay), both due at week 4;
- 6 change requests;
- single-vendor risk for payments and SMS;
- no penetration test before a second city.

Every item has an owner and a date.

---

## 16. Key Learnings & Recommendations

### Lessons from producing these documents [ACTUAL]

| # | What happened | What I do now |
|---|---|---|
| LL-01 | The open-items (TBD) log wasn't reviewed after Gate 4. One rule value (restaurant penalty) was still undecided the day before launch. I only found it because a script generated the parameter table from the rules catalogue | Review the open-items log at **every gate** as a fixed agenda item |
| LL-06 | Hand-typed totals were wrong more than once (53 vs 54 checks; a stale "19 answered") | **Generate or script-check every count**; never type a total |
| LL-07 | Re-running an earlier generator pulled a later acceptance criterion into documents already approved at an earlier gate | Pin generated documents to the baseline version approved at their gate |
| LL-08 | Two simulated results were dated after the snapshot time they were reported in | Every status document states its "as at" time, and nothing after it is reported as done |
| LL-03 | A velocity trigger passed while the scope gap stayed open | Set triggers on the **outcome** (does the remaining scope fit?), not on an input |
| Deep audit | Every ID existed, but some pointed to the wrong thing, and two KPI targets contradicted the design | Check what a link **means**, and test each KPI against a worked example before baselining it |
| LL-16 | All gates were approved by one person on one date | In a real project: named approvers, review evidence and real dates. In interviews, I say plainly that the approvals were simulated |

### Lessons from the simulated project [SIMULATED events, real reasoning]
- **A decision request needs a deadline and a default.** Two payment-policy decisions arrived the day before launch, and a tester request lapsed because silence meant "no".
- **When a decision changes a success criterion, update the criterion in the same gate.**
- **Launch criteria should measure capacity when it is needed** (riders online at peak), not registrations.
- **Walk through Support and Finance operations in the rules workshop.** "What do we tell the customer when…" exposes missing rules.
- **Business alerts belong next to technical monitoring.** A system can be "up" while the business is failing.

### Recommendations for FoodFlow [RECOMMENDATION]
1. Improve **prep-time accuracy** first. It is the biggest lever on rider wait (KPI-06) and rider earnings.
2. Plan **rider supply** for the 19:00–21:00 peak before spending on customer acquisition.
3. Build the **KPI dashboard (US-060)** in R1.1: every week-4 decision depends on it.
4. Add a **backup payment route** and a **penetration test** before a second city.
5. Prove **BO-07b** by opening a second zone **through configuration only** before talking to investors about scale.

### What I would do differently on a real engagement
- Run the discovery interviews for real. My simulated sample was 3 restaurants, 6 riders and 60 synthetic survey answers, which is not market evidence.
- Get named approvers for each gate, with comments resolved on record.
- Agree the measurement plan with whoever owns the data before writing any targets.
