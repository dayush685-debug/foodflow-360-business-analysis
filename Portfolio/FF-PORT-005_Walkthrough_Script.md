# Walkthrough Script – FoodFlow Case Study

| Document Control | |
|---|---|
| Document ID | FF-PORT-005 |
| Version | 1.0 |
| Author | Ayush Dubey |
| Written | 15-Dec-2026 |

Three versions:
- **A.** 60-second pitch, for "tell me about a project".
- **B.** 3-minute story, for a phone screen.
- **C.** 12-minute screen-share walkthrough of the repository, for a case-study round.

Rehearse A until it is natural. Use B and C as scripts to adapt, not to read out.

---

## A. 60-Second Pitch

> "My main portfolio project is FoodFlow, a 12-week, end-to-end business analysis case study for a fictional food delivery start-up launching a pilot in a Tier-2 city. To be clear, the company and stakeholders were simulated; the analysis and documents are my real work.
>
> I took it from charter to closure:
> - SMART objectives and 14 KPIs;
> - a BRD with 31 business requirements;
> - an SRS with 88 functional and 38 non-functional requirements;
> - 66 user stories with testable acceptance criteria;
> - process models and wireframes;
> - a traceability matrix and 192 test cases;
> - then UAT, go-live and a closure report.
>
> Two things I'm proud of. First, I kept business rules as configurable parameters, which made the 'scale by configuration' objective testable. Second, I wrote Python scripts that generate the traceability and catch wrong counts; they caught several of my own mistakes.
>
> The biggest lesson: a decision request needs a deadline and a default, or silence becomes the decision."

*(≈ 150 words, about 60 seconds.)*

---

## B. 3-Minute Story (Situation → Task → Action → Result → Learning)

**Situation (30 s)**
"FoodFlow is a fictional start-up competing with the big food delivery apps in one zone of a Tier-2 city. Restaurants complained about commission, riders about unpaid waiting, and customers about cancellations and hidden fees. It's a simulated engagement: I played the BA, and the stakeholders were role-played."

**Task (20 s)**
"My job was to take it from a vague brief to a launched and handed-over pilot in 12 weeks, through 12 gated phases, in a Hybrid Agile model."

**Action (80 s)**
"Four things I'd highlight.
1. **I changed the positioning.** Competitor research found a zero-commission entrant. My unit-economics model showed FoodFlow couldn't match that, so I recommended competing on reliability and transparency instead.
2. **I built testable requirements.** For example, the core dispatch story says: if an order is accepted at 19:00 with 20 minutes of prep and 6 minutes of travel, the rider search starts at 19:12. That traces from the objective through the rule and the test case to the KPI measured after launch.
3. **I surfaced the capacity gap instead of hiding it.** The Must scope was 204 points against about 144 of capacity. I wrote a decision paper with costed options, and later another when a velocity trigger passed but the scope still didn't fit.
4. **I protected scope through change control.** In the simulation, 13 change requests added zero points to the launch scope."

**Result (30 s)**
"In the simulation, the pilot launched on time and under budget with all 52 Must stories. I reported honestly that no Should stories were delivered. I also did not claim the business objectives were met after only one week; seven of the 14 KPIs were too early to judge."

**Learning (20 s)**
"The real lesson came from my own work: hand-typed totals were wrong several times, so now every count is generated or checked by a script. From the simulation: give every decision request a deadline and a default."

---

## C. 12-Minute Screen-Share Walkthrough

**Before the call**
- Open the GitHub repository in one tab.
- Open the case study in a second tab.
- Download the HTML wireframes and diagram viewer, and open them locally.

| Min | Open | Say / show |
|---|---|---|
| 0:00 | `README.md` | Read out the honesty notice. "Here's how the repository is organised: one folder per phase, the tracker in 00, the portfolio on top." |
| 1:00 | `00_Project_Management/FF-TRACKER-001` → Gate Status, Decision Log | "Twelve gates, nineteen decisions. Each decision has options, a recommendation and an owner. The approvals were recorded by me on the Sponsor's behalf, and the tracker says so." |
| 2:00 | `01_Initiation/FF-OBJ-001` §2–3 | Vague goal → SMART objective → KPI with formula, source and owner. Point out the [ASSUMPTION] labels: "no baseline existed, so I didn't invent one." |
| 3:00 | `02_Requirements/FF-COMP-001` §5 | The positioning change from "cheapest" to "most reliable and transparent", and why. |
| 4:00 | `03_BRD/FF-BRD-001` §9 and §17 | Business requirements with MoSCoW and their source; the open-decisions table. |
| 5:00 | `04_SRS/FF-US-001` → US-045, then `FF-AC-001` → AC-045-01, then `FF-BRC-001` → BRU-15 | **The trace.** "Story, testable criterion, rule as a parameter." |
| 6:30 | `07_Development_Support/FF-RTM-001_v2` (CSV in Excel, filter BR-18), then `08_QA_Strategy/FF-TC-001` → TC-DSP-001/002 | "Generated, not hand-edited. Here's the boundary test." |
| 7:30 | `05_Process_Models/FF-PM-Diagram-Viewer.html` → lifecycle | KPI clocks on the lifecycle diagram. |
| 8:00 | `06_Design/FF-UX-003…html` → checkout and restaurant alert frames | Full price breakdown before payment; the alert that repeats until someone acts. |
| 8:45 | `07_Development_Support/FF-CHG-001` → CHG-04, CHG-07 | One change request rejected with a reopen trigger; one simplification set to protect the date. |
| 9:30 | `10_UAT/FF-UCR-001` §1 | Conditional sign-off; the landmark lesson. "Simulated session, real reasoning." |
| 10:15 | `12_Closure/FF-PCR-001` §1–3 | Project vs product success; Should 0/13 reported, not hidden. |
| 11:00 | `12_Closure/FF-LL-001` §2 | The real lessons (LL-01, LL-06). |
| 11:45 | `00_Project_Management/tools/` | "These scripts generate the matrices and check every total. Happy to open one." Stop and invite questions. |

**Recovery lines**
| If… | Say |
|---|---|
| A link or file won't open | "Let me show you the same thing in the case study, section X." Every case study section links to its source. |
| You're asked something you didn't do | "I didn't do that here. Here's how I would approach it…" Never improvise a fact about the simulation. |
| You're challenged on "it's not real" | "Right: the outcomes are simulated, and I label them. What I'm showing is how I analyse, document and decide. Every document is open for you to check." |
| You run short of time | Skip 3:00 and 7:30; never skip the trace (5:00) or the closure honesty (10:15). |
