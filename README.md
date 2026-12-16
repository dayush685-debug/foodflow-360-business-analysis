# FoodFlow 360

### End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform

**A 12-phase business analysis case study, from project charter to closure, for a fictional food-delivery start-up launching a pilot in a Tier-2 Indian city.**

`Business Analysis` · `BRD` · `SRS` · `User Stories` · `Acceptance Criteria` · `RTM` · `BPMN-style / Mermaid` · `Wireframes` · `Test Design` · `UAT` · `Change Control` · `Hybrid Agile` · `SQL`

> ## ⚠ Simulation notice (read first)
> **FoodFlow Technologies Pvt. Ltd. is fictional.** This is a self-directed, **simulated** engagement.
> - **Real:** every document here and the analysis in it, plus the scripts that generate and check the traceability.
> - **Simulated:** stakeholders, interviews, approvals, sprints, test results, UAT sessions, deployment and pilot data.
>
> **No software was built, tested or deployed. No real client approved anything. The portfolio has not yet been reviewed by an external BA.** Every document carries labels (see [How content is labelled](#17-simulation-disclaimer-and-labels)), and simulated documents carry a warning banner.

---

## Contents
1. [Project overview](#1-project-overview) · 2. [Business problem](#2-business-problem) · 3. [Objectives](#3-objectives) · 4. [Scope](#4-scope) · 5. [Stakeholders](#5-stakeholders) · 6. [12-week lifecycle](#6-12-week-lifecycle) · 7. [Methodology](#7-methodology) · 8. [Deliverables overview](#8-deliverables-overview) · 9. [Key diagrams](#9-key-diagrams) · 10. [Traceability example](#10-traceability-example) · 11. [QA and UAT approach](#11-qa-and-uat-approach) · 12. [KPIs](#12-kpis) · 13. [Tools](#13-tools) · 14. [Key learnings](#14-key-learnings) · 15. [Limitations](#15-limitations) · 16. [Important documents](#16-important-documents) · 17. [Simulation disclaimer and labels](#17-simulation-disclaimer-and-labels) · 18. [Author](#18-author)

**Short on time?** Read the [case study](Portfolio/FF-PORT-001_Case_Study.md) §1 and §15–16 (5 minutes), or open the [interview deck (PDF)](Portfolio/pdf/FoodFlow_360_Interview_Presentation.pdf).

---

## 1. Project Overview

FoodFlow, a fictional start-up, wants to launch an Android food-delivery pilot in one ~5 km zone of a Tier-2 city: a customer app, a restaurant dashboard, a rider app and an admin panel. I acted as the business analyst across a 12-week, 12-phase engagement:
- discovery, BRD and SRS;
- process models and wireframes;
- sprint support and change control;
- test strategy and UAT;
- go-live readiness and closure.

Every phase ends at a gate, and every deliverable is traced.

## 2. Business Problem

App-based food delivery for independent restaurants in Tier-2 cities suffers from **unreliable fulfilment and unfavourable economics**:
- **Customers:** cancelled orders, late deliveries, refunds and lost trust.
- **Restaurants:** thin or negative margins on delivery orders.
- **Riders:** unpaid waiting and unpredictable earnings.

A successful solution would:
- let customers order in a few steps with honest prices and ETAs;
- give restaurants a lower-cost channel with simple order control;
- assign riders at the right moment, so food moves from kitchen to door with fewer cancellations.

Source: [FF-PS-001](01_Initiation/FF-PS-001_Business_Problem_Statement.md). The positioning later moved from "cheapest" to **"most reliable and transparent"** (decision D-12, after the [competitor analysis](02_Requirements/FF-COMP-001_Competitor_Analysis.md)).

## 3. Objectives

**8 business objectives (BO-01 to BO-07b)** are measured by 14 KPIs. Each KPI has a formula, data source and owner, and every target is labelled **[ASSUMPTION]**, to be recalibrated after 4 weeks of pilot data. Examples:
- **BO-01:** easy ordering and conversion.
- **BO-02:** restaurant reliability.
- **BO-03:** right-time rider assignment and lower rider wait.
- **BO-04/05:** completed orders, fewer cancellations.
- **BO-06:** customer trust and repeat use.
- **BO-07a/b:** unit economics and launching a new zone by configuration only.

Source: [FF-OBJ-001](01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md).

## 4. Scope

| In scope (pilot MVP) | Out of scope (recorded explicitly) |
|---|---|
| Customer app (Android): search, menu, cart, transparent bill, online payment and COD (cap ₹800), tracking, cancellation and refunds, ratings | iOS apps (D-02), multi-city, grocery, subscriptions |
| Restaurant dashboard: accept/reject, prep time, menu and stock, statements | Multi-brand logins (BR-28), KOT printing (CHG-03, under assessment) |
| Rider app: offers, navigation, OTP delivery, COD, earnings | Rider tipping (BR-30), Hindi UI (BR-21 → R1.1) |
| Admin panel: live ops board, refunds, configuration, finance exports | Scheduled orders (CHG-04 → Phase 2), dark mode |
| Integrations: payment gateway, maps, SMS (DLT), push | Real-time KPI dashboard (exports used instead, PSC-09) |

Source: [FF-SCOPE-001](01_Initiation/FF-SCOPE-001_Project_Scope_Document.md), [FF-MVP-001](04_SRS/FF-MVP-001_MVP_vs_Phase2_Feature_Matrix.md).

## 5. Stakeholders

**21 stakeholders** (fictional):
- **Sponsor, PM, CTO and the Ops, Finance and Support leads:** manage closely.
- **Customers, restaurant owners and staff, riders:** low individual but high *collective* power.
- **Vendors, Google Play, regulators and legal:** keep satisfied or monitor.

The register names 5 stakeholder tensions and how each was handled, for example low commission vs revenue, and strict cancellation rules vs customer experience.

Sources: [FF-STK-001](01_Initiation/FF-STK-001_Stakeholder_Matrix_and_Register.md), [FF-RACI-001](01_Initiation/FF-RACI-001_RACI_Matrix.md).

## 6. 12-Week Lifecycle

```mermaid
flowchart LR
  P1["1 Initiation<br/>W1"] --> P2["2 Requirements<br/>W2"] --> P3["3 BRD<br/>W3"] --> P4["4 SRS<br/>W4"]
  P4 --> P5["5 Process models<br/>W5"] --> P6["6 Wireframes<br/>W6"] --> P7["7 Dev support<br/>W7–8"]
  P7 --> P8["8 QA strategy<br/>W9"] --> P9["9 QA validation<br/>W10"] --> P10["10 UAT<br/>W11"]
  P10 --> P11["11 Deployment<br/>W11"] --> P12["12 Closure<br/>W12"]
  classDef sim fill:#fbf3ef,stroke:#D9532B;
  class P9,P10,P11,P12 sim;
```
*Each arrow is a gate review (G1–G12). Shaded phases contain simulated execution results. Gate approvals were recorded by the author on the fictional sponsor's behalf, and are labelled as simulated.*

| Phase | Key outputs |
|---|---|
| 1 Initiation | Charter, problem statement, objectives and KPIs, scope, stakeholders, RACI, risks, budget (₹35.9 L ROM) |
| 2 Requirements | Interview guides, simulated interviews and survey, 31 business requirements, MoSCoW, competitor and gap analysis |
| 3 BRD | 18-section BRD with compliance (DPDP, FSSAI, GST), open decisions and review log |
| 4 SRS | SRS, FRD (88 FRs), NFRD (38 NFRs), business rules catalogue, 66 user stories, acceptance criteria, 12 use cases, RTM |
| 5 Process models | Journey maps, end-to-end lifecycle, AS-IS/TO-BE, activity, exception and BPMN-style flows, validation gap log |
| 6 Design | Screen inventory, navigation, low-fidelity wireframes (31 screens), layouts, interaction specs |
| 7 Development support | Backlog, sprint plans, clarification log, change and scope-creep registers, RTM v2.0, decision paper D-15 |
| 8 QA strategy | Risk-based test strategy and plan, 39 scenarios, 192 test cases, requirement-to-test traceability |
| 9 QA validation | Execution log, defect register, triage, coverage, regression *[simulated results]* |
| 10 UAT | UAT strategy, plan, 46 cases, feedback register, defect log, conditional sign-off *[simulated sessions]* |
| 11 Deployment | Readiness checklists, go-live approval, release notes, technical docs, user manual, KT plan *[simulated]* |
| 12 Closure | Monitoring, hypercare tickets, SLA, KPI review, closure report, lessons learned *[simulated pilot data]* |

## 7. Methodology

**Hybrid Agile**, with a gate review at the end of every phase:
- **Weeks 1–4: gated requirements.** Charter, BRD and SRS were approved before funding the build, because of a fixed investor date and compliance needs.
- **From week 5: Scrum sprints S0–S3** for the build. The BA's role included:
  - backlog refinement against a Definition of Ready;
  - sprint review demos scripted from the acceptance criteria;
  - a developer clarification log;
  - change control with impact analysis.
- **Prioritisation:** MoSCoW, backed by weighted scoring and a capacity check. The Must scope was 142 % of capacity, so decisions D-13 and D-15 recorded the trade-offs.
- **Quality:** risk-based testing; every Must acceptance criterion is traced to at least one test.

## 8. Deliverables Overview

| Area | Output |
|---|---|
| Objectives | 8 business objectives, 14 KPIs with formula, source and owner |
| Stakeholders | 21 stakeholders: power/interest grid, register, RACI, named tensions |
| Requirements | 31 business requirements · 88 functional · 38 non-functional · 49 business rules · 12 use cases |
| Agile artefacts | 66 user stories (243 pts) · 133 acceptance criteria · product and sprint backlogs |
| Models and design | Journey maps, swimlanes, activity diagrams, 8 exception flows, BPMN-style processes · 60-screen inventory · 31 wireframed screens |
| Quality | 39 test scenarios · 192 test cases · 17 UAT scenarios · 46 UAT cases · 100 % of Must acceptance criteria traced to tests |
| Governance | 12 gate reviews · 19 decisions · 13 change requests · scope-creep register · risk register (R-01..R-29) |
| Launch and closure | Readiness and go-live documents, runbook, user manual, KT plan, monitoring plan, SLA, KPI review, closure report, lessons learned |
| Automation | 8 Python scripts that generate traceability, backlogs, test cases and checklists, and cross-check counts. Portfolio tools: SQL example checker, PDF export, deck builder |

**142 tracked deliverables** (130 separate files, 12 revisions of existing documents), each checked against the file system in the [Final Deliverables Checklist](12_Closure/FF-FDC-001_Final_Deliverables_Checklist.md). A [final audit](00_Project_Management/FF-FINAL-AUDIT-001_Final_Portfolio_Audit.md) checked IDs, links, counts and labels, and lists every defect found and corrected.

## 9. Key Diagrams

- **[End-to-end order lifecycle](05_Process_Models/FF-PM-002_End_to_End_Order_Lifecycle.md):** Mermaid diagrams that render directly on GitHub.
- **[All process diagrams (HTML viewer)](05_Process_Models/FF-PM-Diagram-Viewer.html):** download and open in a browser; needs internet for Mermaid.
- **[BPMN-style process documentation](05_Process_Models/FF-PM-007_BPMN_Process_Documentation.md):** pools, lanes, events and gateways for 5 L1 processes.
- **[Low-fidelity wireframes (HTML)](06_Design/FF-UX-003_Low_Fidelity_Wireframes.html):** 31 screens linked to stories.

## 10. Traceability Example

The differentiator, *right-time rider assignment*, traced end to end:

```mermaid
flowchart LR
  BO["BO-03<br/>rider wait ≤ 8 min"] --> BR["BR-18<br/>assign riders near<br/>food-ready time"] --> FR["FR-DSP-01<br/>start search at<br/>ready − travel"]
  FR --> US["US-045<br/>Ops head story"] --> AC["AC-045-01<br/>accepted 19:00, prep 20,<br/>travel 6 → search 19:12"]
  AC --> RU["BRU-15<br/>buffer = 2 min<br/>(configurable)"] --> TC["TC-DSP-001<br/>system test"] --> UAT["UAT-10<br/>business test"] --> KPI["KPI-06<br/>rider wait at pickup"]
```

Full matrices: [RTM v2.0](07_Development_Support/FF-RTM-001_Requirement_Traceability_Matrix_v2.md) and [requirement-to-test traceability](08_QA_Strategy/FF-RTT-001_Requirement_to_Test_Traceability.md).

## 11. QA and UAT Approach

**System testing**
- [Risk-based strategy](08_QA_Strategy/FF-TST-001_Test_Strategy.md): payments, bills and refunds were rated Critical and tested first and deepest.
- Boundary values on every configurable rule.
- Severity and priority kept separate.
- Defects triaged as defect, requirement gap or change request.

**UAT**
- [Strategy](10_UAT/FF-UATS-001_UAT_Strategy.md) and [plan](10_UAT/FF-UATP-001_UAT_Test_Plan.md): business scenarios run by role-based panels on their own devices.
- [Conditional sign-off](10_UAT/FF-UCR-001_UAT_Completion_Report.md): open business decisions blocked cases rather than being guessed.

*In the simulation:*
- 184 of 192 test cases were executed, with an 87 % first-run pass rate.
- 44 of 46 UAT cases passed; 2 were blocked pending business decisions.
- Real users found a requirement gap that system tests missed (the landmark field, AC-039-05).

These results are simulated; the test design is real.

## 12. KPIs

| KPI | Formula | Target [ASSUMPTION] |
|---|---|---|
| KPI-01 Checkout conversion | Orders placed ÷ checkout sessions | ≥ 60 % |
| KPI-03 Restaurant acceptance time | Median (accepted − received) | ≤ 2 min |
| KPI-06 Rider wait at pickup | Median (picked up − arrived at restaurant) | ≤ 8 min |
| KPI-07 Order completion rate | Delivered ÷ placed | ≥ 92 % |
| KPI-08 Cancellation rate (by cause) | Cancelled ÷ placed | ≤ 6 % |
| KPI-12 Payment success rate | Successful ÷ attempted online payments | ≥ 95 % |
| KPI-13 Contribution margin per order | Commission + fees − rider, gateway, refund, support and discount costs | > ₹0 |

All 14 KPIs: [FF-OBJ-001](01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md). The simulated week-1 review ([FF-KPI-001](12_Closure/FF-KPI-001_Business_KPI_Review.md)) deliberately does **not** claim the objectives were achieved.

## 13. Tools

| Used | For |
|---|---|
| Markdown + Git | All documents, version history |
| Mermaid | Process and lifecycle diagrams (render on GitHub) |
| HTML/CSS | Wireframes, layouts, diagram viewer |
| CSV | RTM, backlog, test cases, registers (open in Excel or Google Sheets) |
| Python 3.13 (standard library) | Generating and cross-checking traceability, counts and checklists |
| SQLite | [SQL practice database](Portfolio/Interview_Preparation/sql/foodflow_practice.sql) for the interview package |
| PowerPoint | [Interview presentation](Portfolio/FoodFlow_360_Interview_Presentation.pptx) |

**Not used:** Jira, Confluence, Power BI, Figma, Visio or a BPMN modelling tool, and no Excel features beyond opening CSVs. See the [skill-gap assessment](Portfolio/FF-PORT-006_Skill_Gap_Assessment.md).

## 14. Key Learnings

1. **Test the forecast, not just the velocity.** A velocity check passed at 87 % while the remaining scope was 33 points over capacity (LL-03, decision paper D-15).
2. **Decide money rules before testing.** Two "who pays?" decisions were raised in Phases 6–7 but decided only the day before launch, which blocked UAT (LL-02).
3. **Real users find what specification-based tests can't.** The missing landmark on the rider's drop card was a requirement gap, not a coding bug (LL-13).
4. **Hand-typed counts drift; generate them.** Several self-review corrections came from scripted checks (LL-06, [final audit](00_Project_Management/FF-FINAL-AUDIT-001_Final_Portfolio_Audit.md)).

All lessons: [FF-LL-001](12_Closure/FF-LL-001_Lessons_Learned.md).

## 15. Limitations

- **No real stakeholders.** Interviews, surveys and workshops are role-played or synthetic (for example, 3 simulated restaurant interviews against a plan of 8–10).
- **No software.** Sprints, defects, test results, UAT, deployment and pilot KPIs are simulated.
- **Approvals are not independent.** All 12 gates were recorded by one person on the fictional sponsor's behalf (LL-16).
- **Not externally reviewed yet.** A [review request](Portfolio/FF-MENTOR-REVIEW-001_External_Review_Request.md) is prepared; no reviewer has responded.
- **Documentation volume** is deliberately higher than a real team of this size would produce, to practise each artefact.
- **Market figures** are labelled [SOURCED] or [PUBLIC-UNVERIFIED], and were not independently verified.

## 16. Important Documents

| Document | Phase | Link |
|---|---|---|
| Portfolio case study (start here) | Portfolio | [FF-PORT-001](Portfolio/FF-PORT-001_Case_Study.md) |
| Project tracker: gates, decisions, risks | All | [FF-TRACKER-001](00_Project_Management/FF-TRACKER-001_Project_Tracker.md) |
| Business problem statement | 1 | [FF-PS-001](01_Initiation/FF-PS-001_Business_Problem_Statement.md) |
| Objectives and KPIs | 1 | [FF-OBJ-001](01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md) |
| Business requirement register | 2 | [FF-BRR-001](02_Requirements/FF-BRR-001_Business_Requirement_Register.md) |
| Business Requirements Document | 3 | [FF-BRD-001](03_BRD/FF-BRD-001_Business_Requirements_Document.md) |
| Software Requirements Specification | 4 | [FF-SRS-001](04_SRS/FF-SRS-001_Software_Requirements_Specification.md) |
| User stories | 4 | [FF-US-001](04_SRS/FF-US-001_User_Stories.md) |
| Acceptance criteria | 4 | [FF-AC-001](04_SRS/FF-AC-001_Acceptance_Criteria.md) |
| Business rules catalogue | 4 | [FF-BRC-001](04_SRS/FF-BRC-001_Business_Rules_Catalogue.md) |
| Prioritisation and capacity (D-13) | 4 | [FF-RPM-001](04_SRS/FF-RPM-001_Requirement_Prioritization_Matrix.md) |
| End-to-end order lifecycle | 5 | [FF-PM-002](05_Process_Models/FF-PM-002_End_to_End_Order_Lifecycle.md) |
| Wireframes (HTML) | 6 | [FF-UX-003](06_Design/FF-UX-003_Low_Fidelity_Wireframes.html) |
| RTM v2.0 | 7 | [FF-RTM-001](07_Development_Support/FF-RTM-001_Requirement_Traceability_Matrix_v2.md) |
| Change request register | 7 | [FF-CHG-001](07_Development_Support/FF-CHG-001_Change_Request_Register.md) |
| Sprint reviews and decision paper D-15 | 7 | [FF-SRN-001](07_Development_Support/FF-SRN-001_Sprint_Review_Notes_SIMULATED.md) |
| Test strategy | 8 | [FF-TST-001](08_QA_Strategy/FF-TST-001_Test_Strategy.md) |
| Test cases | 8 | [FF-TC-001](08_QA_Strategy/FF-TC-001_Detailed_Test_Cases.md) |
| Test execution report | 9 | [FF-TER-001](09_QA_Validation/FF-TER-001_Test_Execution_Report.md) |
| UAT completion report | 10 | [FF-UCR-001](10_UAT/FF-UCR-001_UAT_Completion_Report.md) |
| Go-live approval | 11 | [FF-GLA-001](11_Deployment_Handover/FF-GLA-001_Go_Live_Approval_Document.md) |
| Project closure report | 12 | [FF-PCR-001](12_Closure/FF-PCR-001_Project_Closure_Report.md) |
| Lessons learned | 12 | [FF-LL-001](12_Closure/FF-LL-001_Lessons_Learned.md) |
| Final deliverables checklist | 12 | [FF-FDC-001](12_Closure/FF-FDC-001_Final_Deliverables_Checklist.md) |
| Final portfolio audit | Release | [FF-FINAL-AUDIT-001](00_Project_Management/FF-FINAL-AUDIT-001_Final_Portfolio_Audit.md) |
| Final release record | Release | [FF-FINAL-RELEASE-001](00_Project_Management/FF-FINAL-RELEASE-001_Final_Release.md) |
| Interview presentation (PDF) | Portfolio | [Deck](Portfolio/pdf/FoodFlow_360_Interview_Presentation.pdf) |
| Interview preparation package | Portfolio | [FF-PORT-004](Portfolio/FF-PORT-004_Interview_Question_Bank.md) |

### Repository structure

```
foodflow-360-business-analysis/
├── README.md                     ← you are here
├── LICENSE
├── Portfolio/                    ← case study, resume/LinkedIn text, deck (pptx + pdf), pitches,
│   ├── Interview_Preparation/      interview package (270 questions, exercises, SQL practice DB),
│   └── pdf/                        skill-gap assessment, external review request, PDF copies
├── 00_Project_Management/        ← tracker (gates, decisions, risks), final audit, final release, tools/
├── 01_Initiation/                ← Phase 1: charter, problem, objectives & KPIs, scope, stakeholders, RACI, risks, budget
├── 02_Requirements/              ← Phase 2: interview guides, simulated interviews, BR register, MoSCoW, competitor & gap analysis
├── 03_BRD/                       ← Phase 3: BRD + review log
├── 04_SRS/                       ← Phase 4: SRS, FRD, NFRD, rules, user stories, acceptance criteria, use cases, RTM
├── 05_Process_Models/            ← Phase 5: journey maps, lifecycle, AS-IS/TO-BE, activity, exception & BPMN-style flows
├── 06_Design/                    ← Phase 6: screen inventory, navigation, wireframes & layouts (HTML), interaction specs
├── 07_Development_Support/       ← Phase 7: backlog, sprints, clarifications, change & scope-creep registers, RTM v2.0
├── 08_QA_Strategy/               ← Phase 8: test strategy & plan, scenarios, test cases, requirement-to-test traceability
├── 09_QA_Validation/             ← Phase 9: execution log, defects, triage, coverage, regression   [SIMULATED results]
├── 10_UAT/                       ← Phase 10: UAT strategy, plan, scenarios, cases, feedback, sign-off   [SIMULATED sessions]
├── 11_Deployment_Handover/       ← Phase 11: readiness, go-live approval, release notes, tech docs, user manual, KT plan
├── 12_Closure/                   ← Phase 12: monitoring, tickets, SLA, maintenance, KPI review, closure, lessons, sign-off
└── 99_Learning_Notes/            ← per-phase notes: concepts, interview Q&A, common mistakes, exercises
```

**Why phase-numbered folders?** Documents are organised by the phase that produced them, so the folder order mirrors the lifecycle. Hundreds of cross-links and the generator scripts depend on these paths, so they weren't renamed for publication.

**Naming convention:** `FF-<TYPE>-<NNN>_<Title>.md` (for example `FF-BRD-001`). Every document starts with a control table: ID, version, owner, reviewers, status and related documents. Files with `SIMULATED` in the name record role-played events.

### Viewing and regenerating

- **Markdown and Mermaid** render directly on GitHub. **HTML files** (diagram viewer, wireframes): download and open in a browser. **CSV files** open in Excel or Google Sheets.
- **Generator scripts** are in `00_Project_Management/tools/`. They use only the Python standard library and take the repository root as their argument:
  ```
  python -I 00_Project_Management/tools/generate_phase12_artifacts.py "<repository root>"
  ```
- ⚠ **Re-running a Phase 7–11 generator rewrites documents already approved at their gate** (lesson LL-07). Those scripts are kept as a record. Only the Phase 12 script is safe to re-run; it checks the deliverables list against the files.
- **Portfolio tools:**
  - `check_sql_examples.py` runs every SQL example in the interview package.
  - `export_portfolio_pdfs.py` rebuilds `Portfolio/pdf/` (needs the `markdown` and `pymdown-extensions` packages and Microsoft Edge).
  - `build_presentation.js` rebuilds the deck (needs Node.js and `pptxgenjs`).

## 17. Simulation Disclaimer and Labels

FoodFlow Technologies Pvt. Ltd., its people and its data are **fictional**. Competitor names appear only in the market analysis, as public context. Nothing in this repository describes a real client, a real product or a real launch.

| Label | Meaning |
|---|---|
| **[ACTUAL]** | Work actually performed: documents written, analysis, script output |
| **[SIMULATED]** | Role-played activity: meetings, stakeholder answers, approvals, test results, launch data |
| **[ASSUMPTION]** | A figure believed true for planning but not validated |
| **[RECOMMENDATION]** | The BA's proposed course of action |
| **[SOURCED] / [PUBLIC-UNVERIFIED]** | Market facts: cited from a source / widely reported but not verified |

## 18. Author

**Ayush Dubey**, aspiring Business Analyst · GitHub [@dayush685-debug](https://github.com/dayush685-debug). The case study was written in December 2026.

**Licence:** [CC BY 4.0](LICENSE). You may share and adapt this work with credit to the author.

Feedback is welcome. If you're a practising BA or product manager willing to review it, see the [review request](Portfolio/FF-MENTOR-REVIEW-001_External_Review_Request.md).
