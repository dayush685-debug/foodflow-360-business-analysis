# FoodFlow: End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform

**A 12-phase business analysis case study, from project charter to closure, for a fictional food delivery start-up launching a pilot in a Tier-2 Indian city.**

`Business Analysis` · `BRD` · `SRS` · `User Stories` · `BPMN / Mermaid` · `Wireframes` · `RTM` · `Test Design` · `UAT` · `Change Control` · `Hybrid Agile`

> ## ⚠ Honesty notice
> **FoodFlow Technologies Pvt. Ltd. is fictional.** This is a self-directed, **simulated** engagement.
> - **Real:** every document here, and the analysis in it, written by me. Also the Python scripts that generate and check the traceability.
> - **Simulated:** stakeholders, interviews, approvals, sprints, test results, UAT sessions, deployment and pilot data.
>
> **No software was built, tested or deployed, and no real client approved anything.** Every document carries labels (table below), and simulated documents carry a warning banner.

---

## Start Here

| If you have… | Read |
|---|---|
| **5 minutes** | [Portfolio case study](Portfolio/FF-PORT-001_Case_Study.md), §1 and §15–16 |
| **20 minutes** | The whole [case study](Portfolio/FF-PORT-001_Case_Study.md) (16 sections, each linking to the source documents) |
| **A specific artefact in mind** | The [Final Deliverables Checklist](12_Closure/FF-FDC-001_Final_Deliverables_Checklist.md) lists all 142 deliverables, each with a file check |
| **Interest in how it was run** | The [Project Tracker](00_Project_Management/FF-TRACKER-001_Project_Tracker.md): gates, decisions D-01..D-19, risks |

**Recommended artefacts to open first**
- [BRD](03_BRD/FF-BRD-001_Business_Requirements_Document.md)
- [SRS](04_SRS/FF-SRS-001_Software_Requirements_Specification.md)
- [User stories](04_SRS/FF-US-001_User_Stories.md)
- [Business rules catalogue](04_SRS/FF-BRC-001_Business_Rules_Catalogue.md)
- [Process diagrams (HTML viewer)](05_Process_Models/FF-PM-Diagram-Viewer.html)
- [Wireframes (HTML)](06_Design/FF-UX-003_Low_Fidelity_Wireframes.html)
- [RTM v2.0](07_Development_Support/FF-RTM-001_Requirement_Traceability_Matrix_v2.md)
- [Test cases](08_QA_Strategy/FF-TC-001_Detailed_Test_Cases.md)
- [UAT completion report](10_UAT/FF-UCR-001_UAT_Completion_Report.md)
- [Closure report](12_Closure/FF-PCR-001_Project_Closure_Report.md)

## At a Glance

| Area | Output |
|---|---|
| Objectives | 7 SMART business objectives, 14 KPIs with formula, source and owner |
| Stakeholders | 21 stakeholders: power/interest grid, register, RACI, named tensions |
| Requirements | 31 business requirements · 88 functional · 38 non-functional · 49 business rules · 12 use cases |
| Agile artefacts | 66 user stories (243 pts) · 133 acceptance criteria · product and sprint backlogs |
| Models and design | Journey maps, swimlanes, activity diagrams, 8 exception flows, BPMN-style processes · 60-screen inventory · 31 wireframed screens |
| Quality | 39 test scenarios · 192 test cases · 17 UAT scenarios · 46 UAT cases · 100 % of Must acceptance criteria traced to tests |
| Governance | 12 gate reviews · 19 decisions · 13 change requests · scope creep register · risk register (R-01..R-29) |
| Launch and closure | Readiness and go-live documents, runbook, user manual, knowledge-transfer plan, monitoring plan, SLA, KPI review, closure report, lessons learned |
| Automation | 8 Python scripts that generate traceability, backlogs, test cases and checklists, and cross-check counts |

## Repository Structure

```
FoodFlow-360/
├── README.md                     ← you are here
├── Portfolio/                    ← case study, resume/LinkedIn text, interview deck, Q&A, walkthrough
├── 00_Project_Management/        ← central tracker (gates, decisions, risks) + tools/ (Python scripts)
├── 01_Initiation/                ← Phase 1: charter, problem, objectives & KPIs, scope, stakeholders, RACI, risks, budget
├── 02_Requirements/              ← Phase 2: interview guides, simulated interviews, BR register, MoSCoW, competitor & gap analysis
├── 03_BRD/                       ← Phase 3: Business Requirements Document + review log
├── 04_SRS/                       ← Phase 4: SRS, FRD, NFRD, business rules, user stories, acceptance criteria, use cases, RTM
├── 05_Process_Models/            ← Phase 5: journey maps, lifecycle, AS-IS/TO-BE, activity, exception & BPMN flows (+ HTML viewer)
├── 06_Design/                    ← Phase 6: screen inventory, navigation, wireframes & layouts (HTML), interaction specs
├── 07_Development_Support/       ← Phase 7: backlog, sprints, clarification log, change & scope-creep registers, RTM v2.0
├── 08_QA_Strategy/               ← Phase 8: test strategy & plan, scenarios, test cases, requirement-to-test traceability
├── 09_QA_Validation/             ← Phase 9: execution log, defects, triage, coverage, regression   [SIMULATED results]
├── 10_UAT/                       ← Phase 10: UAT strategy, plan, scenarios, cases, feedback, sign-off   [SIMULATED session]
├── 11_Deployment_Handover/       ← Phase 11: readiness, go-live approval, release notes, tech docs, user manual, KT plan
├── 12_Closure/                   ← Phase 12: monitoring, tickets, SLA, maintenance, KPI review, closure, lessons, sign-off
└── 99_Learning_Notes/            ← per-phase notes: concepts, interview Q&A, common mistakes, exercises
```

**Naming convention:** `FF-<TYPE>-<NNN>_<Title>.md`, for example `FF-BRD-001`. Every document starts with a control table: ID, version, owner, reviewers, status and related documents. Files with `SIMULATED` in the name record role-played events.

## How Content Is Labelled

| Label | Meaning |
|---|---|
| **[ACTUAL]** | Work actually performed: documents written, analysis, script output |
| **[SIMULATED]** | Role-played activity: meetings, stakeholder answers, approvals, test results, launch data |
| **[ASSUMPTION]** | A figure believed true for planning but not validated |
| **[RECOMMENDATION]** | The BA's proposed course of action |
| **[SOURCED] / [PUBLIC-UNVERIFIED]** | Market facts: cited from a source / widely reported but not verified |

## Method

**Hybrid Agile:**
- **Weeks 1–4:** requirements and sign-off in a Waterfall style (charter, BRD, SRS), so the scope and budget could be approved.
- **From week 5:** Scrum sprints S0–S3 for the build.
- **Throughout:** each of the 12 phases ends in a **gate review**, which acts as the governance checkpoint.

## Viewing and Regenerating

**Viewing**
- **Markdown** renders directly on GitHub.
- **HTML files** (diagram viewer, wireframes, layouts): download them and open in a browser. The diagram viewer loads Mermaid from a CDN, so it needs internet access.
- **CSV files** (RTM, backlog, test cases, registers) open in Excel or Google Sheets.

**Regenerating**
- Scripts live in `00_Project_Management/tools/` and use only the Python standard library (run with Python 3.13).
- Each takes the project root as its only argument:
  ```
  python -I 00_Project_Management/tools/generate_phase12_artifacts.py "<path to repository root>"
  ```
- ⚠ **Re-running a Phase 7–11 generator rewrites documents that were already approved at their gate** (lesson LL-07). Those scripts are kept as the record of how the documents were built. Only the Phase 12 script is safe to re-run: it checks the deliverables list against the files.

## Author
**Ayush Dubey**, Business Analyst. The case study was written in December 2026.

*The company, people and data are fictional. Competitor names appear only in the market analysis, as public context.*
