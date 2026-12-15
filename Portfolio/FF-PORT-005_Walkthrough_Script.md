# Project Pitch and Walkthrough Scripts – FoodFlow 360

| Document Control | |
|---|---|
| Document ID | FF-PORT-005 |
| Version | 2.0 – final release: 60-second, 2-minute and 5-minute versions; screen-share kept as an appendix (v1.0: 60 s / 3 min / 12 min) |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Related | FF-PORT-001 (case study), FF-PORT-003 (slides) |

> **Simulated engagement.** Every version below says early that the company and outcomes were simulated, and never claims software, a real client or a real launch. Rehearse them aloud: they are written to be spoken, so the sentences are short.

| Version | Use it when | Length |
|---|---|---|
| A | "Tell me about a project" | ≈ 150 words / 60 s |
| B | Phone screen, or "tell me more" | ≈ 290 words / 2 min |
| C | Case-study round, or "walk me through it" | ≈ 720 words / 5 min |
| D (appendix) | Live screen-share of the repository | 12 min |

---

## A. 60-Second Pitch

> "My main portfolio project is FoodFlow 360. It's a 12-week business analysis case study for a fictional food delivery start-up launching a pilot in one Tier-2 city. The company and stakeholders were simulated; the analysis and every document are my own work.
>
> The business problem was reliability: cancelled orders for customers, high commission for restaurants, and unpaid waiting for riders.
>
> As the Business Analyst, I took it through 12 phases with a gate review at each. I planned the interviews, a survey and a rules workshop, then wrote a BRD with 31 business requirements and an SRS with 88 functional requirements, 66 user stories and 133 acceptance criteria. After that came process models, wireframes, a traceability matrix, 192 test cases, UAT, go-live and a closure report.
>
> The biggest lesson: a decision request needs a deadline and a default. Otherwise silence becomes the decision."

---

## B. 2-Minute Explanation

> "FoodFlow 360 is a self-directed case study. I acted as the Business Analyst for a fictional start-up building a food delivery platform: a customer app, a restaurant dashboard, a rider app and an admin panel, piloting in one zone of a Tier-2 city. I'll be upfront that the stakeholders, approvals and launch were simulated. What's real is the analysis and the 142 documents, which are on GitHub.
>
> **The problem.** I wrote it as six hypotheses, one for each stakeholder pain. A 5 Whys on cancellations showed that items stayed on sale after they ran out, because stock was updated by hand. So a one-tap out-of-stock button became a priority.
>
> **How I gathered and documented requirements.**
> - I planned interviews, a survey, timed observation and a rules workshop. The answers were role-played, so I labelled the findings as low-confidence.
> - The BRD holds 31 business requirements, each traced to an objective.
> - The SRS has 88 functional and 38 non-functional requirements and 49 business rules, which I kept as configurable parameters.
> - There are 66 user stories, with acceptance criteria that use real numbers.
>
> **How I worked through the phases.** It ran Hybrid Agile: requirements and sign-off first, then sprints. When the Must scope came to 204 points against about 144 points of capacity, I wrote a decision paper with costed options instead of hiding the gap. Change requests went through a register, and none added scope to the launch.
>
> **What I delivered.** Process models with KPI clocks, wireframes, a traceability matrix, 192 test cases, UAT, a go-live pack and a closure report. The closure report says plainly that the business objectives couldn't be judged after one week.
>
> **What I learned.** Decisions need deadlines and defaults. And never type a total by hand: my own scripts caught wrong counts in my documents."

---

## C. 5-Minute Walkthrough

**1. What it is (30 s)**
"FoodFlow 360 is a 12-week, end-to-end BA case study. The client is a fictional start-up launching a food delivery pilot in one zone of a Tier-2 city, with four apps: customer, restaurant, rider and admin. It's a simulated engagement. The company, stakeholders, approvals, test results and launch are fictional, and the repository labels them. The analysis and the 142 documents are my real work."

**2. The problem and objectives (45 s)**
"Three groups had the same root problem, reliability. Customers saw cancellations and surprise fees, restaurants lost margin and missed orders at peak, and riders waited unpaid. I wrote six problem hypotheses and challenged the brief: 'build an app like Swiggy' is a solution, not a problem.

Competitor research found a zero-commission entrant, so I recommended competing on reliability rather than price. Then I turned seven vague goals into eight SMART objectives and 14 KPIs. There was no baseline, so the targets were labelled as assumptions, to be recalibrated after four weeks."

**3. Stakeholders and requirement gathering (45 s)**
"I mapped 21 stakeholders on a power/interest grid with a RACI. Customers, riders and restaurants are weak individually but decisive together, so I involved them closely.

For discovery I planned interviews, a survey, timed pickups and a business-rules workshop with Ops, Finance and Support. The answers were simulated, so findings were marked low-confidence. 'Riders shouldn't waste time' is a good example: it became three requirements — timed assignment, capturing wait time, and a compensation option."

**4. BRD, SRS and user stories (50 s)**
"The BRD has 31 business requirements with MoSCoW priorities, compliance items such as data protection and GST, and an open-decisions table for the Sponsor.

The SRS breaks these into 88 functional and 38 non-functional requirements, 12 use cases and 49 business rules. The rules are parameters, such as the COD cap or the dispatch buffer, so Ops can tune them without a release.

I wrote 66 user stories with 133 acceptance criteria. For example: if an order is accepted at 19:00 with 20 minutes of prep and 6 minutes of travel, the rider search starts at 19:12.

At Gate 4 the Must scope was 204 points against about 144 of capacity, and I took that to the Sponsor as a costed decision."

**5. Process, design and traceability (40 s)**
"I modelled AS-IS and TO-BE flows, swimlanes and eight exception flows. I also marked where each KPI's clock starts and stops on the order lifecycle. The walkthroughs and design review found gaps the SRS had missed, such as a delivery OTP.

I wrote wireframes for 31 screens. The traceability matrix links every requirement from objective to sprint, and a second matrix links every Must acceptance criterion to at least one test."

**6. Delivery, QA and UAT (50 s)**
"In the sprint phases I kept a clarification log, a change register and a scope-creep register. When the velocity trigger passed but the scope still didn't fit, I changed the trigger to measure the outcome.

I designed 192 test cases, with boundaries taken directly from rule parameters, and 46 UAT cases. In the simulated UAT, a rider couldn't find the landmark. No system test had caught it, because tests check the specification while users check what they need. The UAT sign-off was conditional, and the conditions were written down."

**7. Go-live and closure (30 s)**
"For go-live I wrote a readiness checklist, a runbook, a user manual and a knowledge-transfer plan, and deployed a day early with the zone switched off. At closure I separated project success from product success. The project was on time and on budget in the simulation, but delivered no Should stories, and the business objectives were too early to judge."

**8. What I learned (30 s)**
"Three lessons. First, every decision request needs a deadline and a default. Second, never type a total by hand: my scripts caught wrong counts in my own documents, and that's a real lesson, not a simulated one. Third, measure capacity when it's needed. Riders online at peak matter more than riders registered. Happy to open any document."

---

## D. Appendix – 12-Minute Screen-Share Walkthrough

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
| 7:30 | `05_Process_Models/FF-PM-002` (renders on GitHub) → lifecycle | KPI clocks on the lifecycle diagram. |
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
