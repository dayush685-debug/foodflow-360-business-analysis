# FoodFlow 360

**A business analysis case study: taking a food delivery pilot from problem statement to closure, for a fictional start-up in a Tier-2 Indian city.**

> **Simulated project.** FoodFlow, its stakeholders, approvals, test results and launch are fictional. No software was built, and no practising BA has reviewed this work yet. The documents are real and were produced with AI assistance. [Details below](#what-is-real-and-what-is-simulated).

## In 60 seconds

| | |
|---|---|
| **Problem** | Customers get late and cancelled orders. Restaurants keep thin margins. Riders wait unpaid for food that isn't ready |
| **Idea** | Send the rider when the food will be ready, not when the order is placed. Compete on reliability and clear prices, not on the lowest commission |
| **Product** | Customer app, restaurant dashboard, rider app and admin panel, for one 5 km zone |
| **My role** | Business Analyst across 12 phases: requirements, process models, traceability, change control, test design, UAT planning and closure |
| **Method** | Hybrid: gated requirements in weeks 1–4, then Scrum sprints for the build |
| **Hardest call** | Must-have scope came to 142 % of team capacity. I set out the options with costs instead of hiding the gap |

### Start with these five

| Read | Why |
|---|---|
| [Case study](Portfolio/FF-PORT-001_Case_Study.md) | The whole project in one document |
| [Business Requirements Document](03_BRD/FF-BRD-001_Business_Requirements_Document.md) | 31 requirements, and who pays when an order is cancelled |
| [Capacity decision D-15](07_Development_Support/FF-SRN-001_Sprint_Review_Notes_SIMULATED.md) (§3) | Four costed options and a recommendation |
| [Traceability matrix v3.0](12_Closure/FF-RTM-001_Requirement_Traceability_Matrix_v3.md) | Every requirement followed to its tests and UAT cases |
| [Deep audit](00_Project_Management/FF-DEEP-AUDIT-001_Deep_Audit.md) | 33 problems found in this project (7 more turned up while fixing them), and [what was done about each](00_Project_Management/FF-QUALITY-ISSUE-REGISTER-001_Quality_Issue_Register.md) |

Prefer slides? Open the [12-slide deck (PDF)](Portfolio/pdf/FoodFlow_360_Interview_Presentation.pdf).

## One requirement, end to end

Riders in the (simulated) interviews complained most about unpaid waiting. This is how that became something a team can build, test and measure:

```mermaid
flowchart LR
  BO["BO-03<br/>rider wait ≤ 8 min"] --> BR["BR-18<br/>arrive near<br/>food-ready time"] --> FR["FR-DSP-01<br/>when to start<br/>the rider search"]
  FR --> US["US-045<br/>user story"] --> AC["AC-045-01<br/>accepted 19:00, prep 20,<br/>travel 6 → search 19:12"]
  AC --> TC["TC-DSP-001<br/>system test"] --> UAT["UAT-10<br/>business test"] --> KPI["KPI-06<br/>rider wait,<br/>with food-wait guardrail"]
```

The 2-minute buffer behind that 19:12 is a setting (BRU-15), so Ops can change it without a release.

## Objectives

| Objective | Main measure | Target [ASSUMPTION] |
|---|---|---|
| BO-01 Easy ordering | Checkout conversion | ≥ 60 % |
| BO-02 Reliable restaurants | Median acceptance time | ≤ 2 min |
| BO-03 Right-time riders | Rider accepts after search starts · rider wait | ≤ 3 min · ≤ 8 min |
| BO-04 / 05 Orders completed | Delivered · cancelled | ≥ 94 % · ≤ 6 % |
| BO-06 Repeat customers | Order again within 30 days | ≥ 25 % |
| BO-07a / b Viable, repeatable | Margin per order · developer days to open a zone | > ₹0 by month 6 · 0 |

There was no baseline, so every target is a labelled assumption to be recalibrated after four pilot weeks. All 14 KPIs with formulas: [FF-OBJ-001](01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md).

## Scope

| In the pilot (R1.0) | Next release (R1.1) | Out |
|---|---|---|
| Search, itemised bill, online payment, cash up to ₹800, tracking, cancellations and refunds, ratings | Promo codes, reorder, saved addresses | iOS, multi-city, grocery, subscriptions |
| Accept with prep time, stock toggle, food ready | Item unavailable in an order, dashboard statements | Kitchen printer support (under assessment) |
| Rider offers with pay and distance, OTP delivery, cash limits | Hindi, SOS button, masked calling | Tipping, batched deliveries |
| Live order list, refunds, configuration, payout exports | KPI dashboard | Dynamic pricing |

Release plan: [FF-MVP-001](04_SRS/FF-MVP-001_MVP_vs_Phase2_Feature_Matrix.md).

## The 12 phases

```mermaid
flowchart LR
  P1["1 Initiation"] --> P2["2 Discovery"] --> P3["3 BRD"] --> P4["4 SRS"] --> P5["5 Process"] --> P6["6 Wireframes"]
  P6 --> P7["7 Dev support"] --> P8["8 QA design"] --> P9["9 QA results"] --> P10["10 UAT"] --> P11["11 Go-live"] --> P12["12 Closure"]
  classDef sim fill:#fbf3ef,stroke:#D9532B;
  class P9,P10,P11,P12 sim;
```
*Shaded phases contain simulated results.*

| Phase | Folder | Best document |
|---|---|---|
| 1 Initiation | [01_Initiation](01_Initiation) | [Objectives and KPIs](01_Initiation/FF-OBJ-001_Business_Objectives_and_KPIs.md) |
| 2 Discovery | [02_Requirements](02_Requirements) | [Competitor analysis](02_Requirements/FF-COMP-001_Competitor_Analysis.md) |
| 3 BRD | [03_BRD](03_BRD) | [BRD v1.1](03_BRD/FF-BRD-001_Business_Requirements_Document.md) |
| 4 SRS | [04_SRS](04_SRS) | [Acceptance criteria](04_SRS/FF-AC-001_Acceptance_Criteria.md) · [Business rules](04_SRS/FF-BRC-001_Business_Rules_Catalogue.md) |
| 5 Process models | [05_Process_Models](05_Process_Models) | [Order lifecycle](05_Process_Models/FF-PM-002_End_to_End_Order_Lifecycle.md) · [Exception flows](05_Process_Models/FF-PM-006_Exception_Handling_Flows.md) |
| 6 Wireframes | [06_Design](06_Design) | [31 low-fidelity screens](06_Design/FF-UX-003_Low_Fidelity_Wireframes.html) (download, open in a browser) |
| 7 Development support | [07_Development_Support](07_Development_Support) | [Change requests](07_Development_Support/FF-CHG-001_Change_Request_Register.md) |
| 8 QA design | [08_QA_Strategy](08_QA_Strategy) | [192 test cases](08_QA_Strategy/FF-TC-001_Detailed_Test_Cases.md) |
| 9 QA results *(simulated)* | [09_QA_Validation](09_QA_Validation) | [Execution report](09_QA_Validation/FF-TER-001_Test_Execution_Report.md) |
| 10 UAT *(simulated)* | [10_UAT](10_UAT) | [Completion report](10_UAT/FF-UCR-001_UAT_Completion_Report.md) |
| 11 Go-live *(simulated)* | [11_Deployment_Handover](11_Deployment_Handover) | [Go-live approval](11_Deployment_Handover/FF-GLA-001_Go_Live_Approval_Document.md) |
| 12 Closure *(simulated)* | [12_Closure](12_Closure) | [Closure report](12_Closure/FF-PCR-001_Project_Closure_Report.md) · [Lessons](12_Closure/FF-LL-001_Lessons_Learned.md) |

Also here: [Portfolio](Portfolio/README.md) (case study, deck, interview preparation), [00_Project_Management](00_Project_Management) (tracker, audits, scripts) and [99_Learning_Notes](99_Learning_Notes) (study notes).

## What I learned

From producing the documents:

- **A link can exist and still be wrong.** An early check confirmed that every ID existed. The later audit found seven that pointed to the wrong requirement or KPI.
- **Test a KPI with a worked example first.** The rider-assignment KPI started its clock at restaurant acceptance, while the dispatch rule deliberately waits. The two could never both succeed.
- **An approved BRD still needs maintaining.** Mine stopped at Gate 3 and later disagreed with the rules catalogue about who pays for some cancellations.
- **Generate totals, don't type them.** Hand-typed counts were wrong more than once.

From the simulated project: every decision request needs a deadline and a default, and a launch check should count riders online at peak, not riders registered.

## What is real and what is simulated

| Real | Simulated |
|---|---|
| The documents, analysis, models and test design in this repository | FoodFlow Technologies Pvt. Ltd. and everyone named in it |
| The scripts that build and check the matrices | Interviews, survey, workshops and reviews |
| The published repository and its history | Approvals: the author recorded them for a fictional sponsor |
| Market facts marked [SOURCED], not independently verified | Sprints, defects, test and UAT results, launch and pilot figures |

- **Labels used in the documents:** [ACTUAL], [SIMULATED], [ASSUMPTION], [RECOMMENDATION], [SOURCED], [PUBLIC-UNVERIFIED].
- **AI assistance:** AI tools helped draft, structure and check the documents, write the scripts, and carry out the December 2026 audit and corrections (Claude, by Anthropic). Ayush Dubey directed the project, reviewed the deliverables and is responsible for them.
- **Time:** the 12 weeks are the project's simulated calendar, not the time spent.
- **Limits:** no real stakeholders, no developer feedback, and more documentation than a team this size would write.

## Tools

Markdown, Git, Mermaid, HTML/CSS wireframes, CSV, Python (standard library), SQLite and PowerPoint. **Not used:** Jira, Confluence, Figma, Power BI or a BPMN tool; see the [skill-gap assessment](Portfolio/FF-PORT-006_Skill_Gap_Assessment.md).

<details>
<summary>Naming, scripts and regeneration</summary>

- Files follow `FF-<TYPE>-<NNN>_<Title>`. `SIMULATED` in a file name marks a role-played event.
- Folders follow the phase that produced each document. The traceability matrix has three versions; [v3.0](12_Closure/FF-RTM-001_Requirement_Traceability_Matrix_v3.md) is current.
- Scripts are in `00_Project_Management/tools/` and take the repository root as their argument. Safe to re-run: `generate_phase12_artifacts.py`, `generate_rtm_v3.py`, `build_diagram_viewer.py`, `check_repository.py`.
- **Don't re-run the Phase 4 and 7–11 generators.** They are kept as a record and would overwrite later corrections.
</details>

## Author and licence

**Ayush Dubey**, aspiring Business Analyst · [@dayush685-debug](https://github.com/dayush685-debug)

[CC BY 4.0](LICENSE): share and adapt with credit. If you're a practising BA or product manager, honest criticism is welcome through the [review request](Portfolio/FF-MENTOR-REVIEW-001_External_Review_Request.md).
