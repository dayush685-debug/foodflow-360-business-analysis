# Interview Presentation – FoodFlow 360

| Document Control | |
|---|---|
| Document ID | FF-PORT-003 |
| Version | 2.1 – deep-audit corrections, 24-Dec-2026: deck text (QI-01, 04, 06, 29). Before that: v2.0 final release, restructured to the 12-slide outline for a 5–7 minute talk (v1.0: 12 slides, about 10 minutes) |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Files | Deck: [FoodFlow_360_Interview_Presentation.pptx](FoodFlow_360_Interview_Presentation.pptx) · PDF: [pdf/FoodFlow_360_Interview_Presentation.pdf](pdf/FoodFlow_360_Interview_Presentation.pdf) · built by `00_Project_Management/tools/build_presentation.js` |

> **Simulated engagement.** The company, stakeholders, approvals, test results and launch are fictional. The documents are real and AI-assisted. Slide 1 says so, and the footer on every slide carries the reminder.

**How to use this script**
- The deck holds about 25 words per slide; everything else is in what you say.
- The speaker notes in the .pptx match the "Say" text below.
- Target: **about 30 seconds per slide, 6 minutes in total.**

---

| # | Slide | On screen | Say (≈ 30 s each) |
|---|---|---|---|
| 1 | **Title** | FOODFLOW 360 – End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform · Ayush Dubey, Business Analyst · 12-week simulated engagement · 142 tracked deliverables, AI-assisted | "FoodFlow 360 is a case study simulating a 12-week engagement, in which I acted as Business Analyst for a fictional food delivery start-up, from charter to closure. To be clear up front: the company, stakeholders, approvals and launch are simulated. The documents are real, and I produced them with AI assistance." |
| 2 | **Business Problem** | Three cards: customers (cancellations, hidden fees) · restaurants (high commission, missed orders at peak) · riders (unpaid waiting, unclear pay) | "In a Tier-2 city, independent restaurants depend on the big apps. I wrote six problem hypotheses, one per pain point, each with a way to test it. A 5 Whys on cancellations traced them to a manual stock process, so a one-tap out-of-stock button became a priority. I also pushed back on 'build an app like Swiggy': that's a solution, not a problem." |
| 3 | **Business Objectives** | Vague goal → SMART objective (3 examples) · 8 objectives · 14 KPIs · targets labelled as assumptions | "Seven vague goals became eight SMART objectives and 14 KPIs, each with a formula, data source and owner. 'Simplify ordering' became 60 % checkout conversion and a 3-minute median time to order. It was a new platform with no baseline, so I labelled the targets as assumptions and planned a recalibration at week 4 instead of inventing numbers." |
| 4 | **Stakeholder Ecosystem** | Power/interest grid: Sponsor, CTO, Ops, Finance (manage closely); investors and regulators (keep satisfied); customers, riders and staff (keep informed); vendors (monitor) | "I mapped 21 stakeholders and a RACI. The key insight: customers, riders and restaurants have little power individually but decide everything collectively, so I treated them as 'manage closely' during discovery and UAT. I also named five tensions up front, such as commission against revenue." |
| 5 | **Project Scope and MVP** | Title: "Must-have scope was 142 % of capacity" · one zone of about 5 km · 25–40 restaurants · 52 Must / 13 Should / 1 Could stories · 204 pts against ≈ 144 | "The scope was a pilot: one zone, four apps, Android first. Must scope came to 204 points against about 144 points of capacity. Instead of hiding the gap, I wrote a decision paper with costed options. In the simulation the Sponsor added two contractors and simplified six stories, which protected the date but left no room for the Should stories. Looking back, I would also have asked which Must stories could wait: filters, ratings and the refund screen could have made room for the rider SOS button and Hindi." |
| 6 | **Requirement Gathering and BRD** | Flow: hypotheses → discovery (simulated: 3 restaurants, 6 riders, 60 survey answers) → 31 business requirements → MoSCoW → 18-section BRD · example: "Riders shouldn't waste time" → BR-18, BR-25, BR-29 | "I planned interviews, a survey, timed observation and a rules workshop. The answers were simulated, so I marked the findings as low-confidence. The BRD holds 31 business requirements, each traced to an objective and a source. One example: 'riders shouldn't waste time' became timed assignment, measured wait time and a compensation option." |
| 7 | **SRS and User Stories** | 88 functional · 38 non-functional · 49 business rules · 66 stories · 133 acceptance criteria · US-045 example | "The SRS turns business needs into system behaviour. One design choice I'd highlight: business rules such as the COD cap and the dispatch buffer are parameters, not text inside requirements, so Ops can tune them without a release. Acceptance criteria use real numbers: accepted at 19:00 with 20 minutes' prep, the rider search starts at 19:12." |
| 8 | **Business Process and User Flows** | Order lifecycle: placed → accepted → dispatch starts → rider arrives → picked up → delivered, with each KPI clock drawn under the steps it measures; KPI-05 starts at dispatch | "I modelled AS-IS and TO-BE flows, swimlanes and eight exception flows. On the lifecycle I marked where each KPI's clock starts and stops, which turned every KPI into a data requirement. Drawing the flows also exposed gaps in the SRS, such as what happens when a refund keeps failing." |
| 9 | **QA and UAT** | 192 test cases (87 positive / 62 negative / 43 boundary) · 46 UAT cases · results simulated · simulated lesson: a rider couldn't find the landmark | "I designed 192 test cases, including boundaries taken directly from rule parameters, such as COD at ₹800 against ₹801. In the simulated UAT, I scripted a case where a rider couldn't find the customer's landmark, which no system test had caught: system tests check the specification, users check what they need. The UAT sign-off was conditional, and the conditions were written down." |
| 10 | **KPI and Traceability** | BO-03 → BR-18 → FR-DSP-01 → US-045 → AC-045-01 → TC-DSP-001 → UAT-10 → KPI-06 · 52/52 Must stories and 123/124 Must criteria have a system test · 47/52 Must stories have a UAT case | "Every Must story traces from objective to test. Here is the core differentiator end to end, through to the KPI measured after launch. The matrices are generated by script. A later audit taught me to check what a link means, not only that it exists." |
| 11 | **Project Risks and Learnings** | Risks: capacity gap · late decisions · rider supply at peak · Lessons: deadline and default on every decision · check what a link means · measure capacity when it's needed | "Three risks shaped the project: the capacity gap, decisions arriving the day before launch, and too few riders at peak in the simulated launch week. The lessons: give every decision a deadline and a default; check what a trace link means, not only that it exists, which I learned when an audit found wrong links here; and measure capacity when it's needed, not registrations." |
| 12 | **Conclusion and BA Responsibilities** | What I did as BA: elicit · analyse · document · model · trace · validate · manage change · hand over · Honest result: project on time and on budget (simulated); business objectives not yet judged | "My responsibilities ran the full lifecycle, from elicitation to handover. I reported the result honestly: the project met its time and budget targets in the simulation, but missed the Should-story target, and the business objectives couldn't be judged after one week. I'd be happy to open any document." |

## Timing
| Slides | Target |
|---|---|
| 1–4 | 2 min |
| 5–8 | 2 min |
| 9–12 | 2 min |
| **Total** | **≈ 6 min**, within the 5–7 minute slot |

## Likely Follow-up Questions
| Slide | Expect | Where your answer is |
|---|---|---|
| 3 | "How did you pick 60 %?" | It's an assumption, recalibrated at week 4 (FF-OBJ-001 §1) |
| 5 | "Why not just cut scope?" | I would now: FF-RPM-001 §6 shows 8 points of Must stories that could have waited |
| 7 | "Show me another trace" | RTM v3.0 CSV: filter any business requirement |
| 9 | "Did the tests really pass?" | No. Execution was simulated; the test design is real (FF-TER-001 banner) |
| 12 | "Was it a success?" | Separate project success from product success (FF-PCR-001 §1) |
