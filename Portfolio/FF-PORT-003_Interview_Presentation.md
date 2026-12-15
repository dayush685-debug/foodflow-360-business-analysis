# Interview Presentation – FoodFlow Case Study

| Document Control | |
|---|---|
| Document ID | FF-PORT-003 |
| Version | 1.0 |
| Author | Ayush Dubey |
| Written | 15-Dec-2026 |
| Format | 12 slides, about 10 minutes plus questions. Each slide has its on-screen content and speaker notes. Copy it into PowerPoint or Google Slides, or present it from this page |

**Design guidance for building the slides**
- No more than 25 words of text per slide; the detail goes in what you say.
- One artefact screenshot per slide where marked 📷.
- Put a small "Simulated engagement" tag in the footer of **every** slide.

---

## Slide 1 – Title
**On screen**
> **FoodFlow: End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform**
> 12-week case study · Charter → Closure · Hybrid Agile
> Ayush Dubey · *Self-directed, simulated engagement*

**Say (20 s)**
"This is a 12-week case study in which I acted as the Business Analyst for a fictional food delivery start-up, from charter to closure.

Before anything else: the company, the stakeholders, the approvals and the launch are simulated. The documents and the analysis are real work, and I'll keep the two apart throughout."

---

## Slide 2 – The Business Problem
**On screen**
- Tier-2 city · independent restaurants · 3 sides of the market
- Customers: cancellations, late food, hidden fees
- Restaurants: high commission, missed orders at peak
- Riders: unpaid waiting, unclear pay

**Say (45 s)**
"I wrote the problem as six hypotheses, one per stakeholder pain, each with a symptom and a way to test it.

A 5 Whys on cancellations traced 'item out of stock but still shown' to a manual process with no system prompt. That turned a dull feature, a one-tap out-of-stock button, into a priority.

I also challenged the brief. 'Build an app like Swiggy' is a solution, not a problem."

---

## Slide 3 – Positioning Decision
**On screen**
- From: *"lower commission"*
- To: *"most reliable and transparent local delivery"*
- Why: a funded zero-commission entrant can always undercut on price

**Say (40 s)**
"Competitor desk research changed the strategy. A zero-commission entrant and ONDC apps meant price was not a moat. My unit-economics model also showed that matching zero commission would leave no margin.

So I recommended positioning on reliability and transparency, which can be measured through KPIs. The Sponsor accepted that as decision D-12."

---

## Slide 4 – Objectives and KPIs  📷 KPI register
**On screen**
- 7 vague goals → 7 SMART objectives → 14 KPIs
- Each KPI: formula · source · frequency · owner
- No baseline existed → targets labelled as assumptions; recalibrate at week 4

**Say (45 s)**
"'Simplify ordering' became 60 % checkout conversion and a 3-minute median time to order.

Because this was a new platform, there was no baseline. So I labelled every target as an assumption and planned a recalibration after four weeks, rather than inventing numbers.

I also separated project success, meaning on time and on budget, from product success, meaning the business objectives."

---

## Slide 5 – Stakeholders
**On screen** 📷 power/interest grid
- 21 stakeholders · RACI
- Customers, riders, restaurants: low power individually, high power collectively
- 5 named tensions, each with a handling approach

**Say (35 s)**
"The insight here is about customers, riders and restaurants. They sit low on the grid individually, but if they don't adopt the platform, it fails. So I engaged them like 'manage closely' stakeholders during discovery and UAT.

I also named the tensions up front: commission against revenue, and who pays for food when an order is cancelled."

---

## Slide 6 – Requirements: BRD → SRS
**On screen**
- BRD: 31 business requirements (MoSCoW)
- SRS: 88 functional · 38 non-functional · 49 business rules · 12 use cases
- Rules kept out of the requirements, as configurable parameters

**Say (50 s)**
"The BRD set out *what* the business needs; the SRS set out *what the system must do*.

One design choice I'd highlight: business rules such as the COD cap, the rider offer timeout and the dispatch buffer live in a catalogue as named parameters, not inside the requirement text. Ops can tune them without a release. That also made the scalability objective testable: a new zone should need configuration only.

At Gate 4 the Must scope was 204 points against about 144 points of capacity. I wrote a decision paper rather than hide the gap."

---

## Slide 7 – From Objective to Test: One Trace  📷 trace chain
**On screen**
`BO-03 rider wait ≤ 8 min → BR-18 → FR-DSP-01 → US-045 → AC-045-01 → BRU-15 → TC-DSP-001 → KPI-06`
> *AC-045-01: accepted 19:00, prep 20 min, travel 6 min → rider search starts 19:12 ± 1 min*

**Say (50 s)**
"This is the core differentiator: assign the rider so they arrive when the food is ready. It traces from the objective through the requirement, story and acceptance criterion to the rule, the test case and finally the KPI measured after launch.

The acceptance criterion has concrete numbers, so a tester never has to ask me what 'on time' means.

Across the project, 100 % of the Must acceptance criteria trace to at least one test. I generated the traceability matrix with Python so that it can't silently drift."

---

## Slide 8 – Process and Design
**On screen** 📷 swimlane + one wireframe
- AS-IS / TO-BE · swimlanes · 8 exception flows · KPI "clocks" on the lifecycle diagram
- 60-screen inventory · 31 wireframed screens
- The design review found a missing rule: a delivery OTP

**Say (40 s)**
"I marked on the lifecycle diagram where each KPI's clock starts and stops. That turned every KPI into a data requirement.

The walkthroughs and the design review found gaps the SRS had missed. One example: without a delivery OTP, anyone could mark an order delivered."

---

## Slide 9 – Change Control and Decisions
**On screen**
- 13 change requests → **0 points added to launch scope** [simulated]
- 19 decisions, each with options, cost and a recommendation
- D-15: velocity looked fine; the scope still didn't fit → changed the trigger to measure the outcome

**Say (50 s)**
"Scope was protected by a process, not by saying no. Every request went to the change register with its objective impact, effort and any workaround.

My favourite lesson came from decision D-15. The Sprint 1 trigger measured velocity, which passed at 87 %, but the remaining scope still didn't fit. So I reframed the trigger: 'does the remaining work fit the remaining capacity?'

Another lesson: every decision request needs a deadline and a default. Two decisions arrived the day before launch because they had neither."

---

## Slide 10 – Testing and UAT
**On screen**
- 192 test cases (positive, negative, boundary) · 46 UAT cases
- UAT [simulated]: a rider couldn't find the landmark, which 192 system tests missed
- Conditional sign-off: conditions stated, not hidden

**Say (45 s)**
"I designed boundary tests straight from the rule parameters, for example COD at ₹800 and ₹801.

The simulated UAT taught the classic lesson: system tests check what was specified, while users check what they need. A rider couldn't find the customer's landmark, so a new acceptance criterion was added.

The UAT sign-off was conditional, with the conditions written down."

---

## Slide 11 – Launch, Closure and Honest Results
**On screen**
- Project: on time, ₹34.61 L of ₹35.89 L, Must 52/52, **Should 0/13** [simulated]
- Product: **not claimed** – 7 of 14 KPIs too early to judge after week 1
- Main finding: supply limits growth, not demand → promo codes moved down

**Say (50 s)**
"For go-live, I separated deployment from release. We deploy with the zone switched off, and switching it off again is the first rollback step.

At closure I reported a mixed result honestly. The Should-story target was missed by an earlier decision that nobody reflected in the success criteria. And I did not claim the business objectives were met after one week.

The simulated week-1 data said we were short of riders at peak, not short of customers. So I moved promo codes down the backlog."

---

## Slide 12 – What I Learned
**On screen**
1. Decisions need a deadline and a default
2. Never type a total: generate it or check it with a script
3. Walk through Support and Finance operations before launch

**Say (30 s)**
"Three lessons I'll take to a real project. The second one is real, not simulated: my scripts caught wrong counts in my own documents several times.

On a real project I'd also have named approvers at every gate. Here, the approvals were mine, and I want to be upfront about that. Happy to go deeper into any artefact."

---

## Timing Summary
| Slides | Time |
|---|---|
| 1–3 (problem and strategy) | ≈ 1 min 45 s |
| 4–8 (analysis core) | ≈ 3 min 40 s |
| 9–12 (delivery and closure) | ≈ 2 min 55 s |
| **Total** | **≈ 8 min 20 s**, leaving buffer for a 10-minute slot |

## Likely Follow-up Questions per Slide
| Slide | Expect | Where your answer is |
|---|---|---|
| 3 | "How do you know reliability matters to customers?" | FF-MOM-004 (synthetic n = 60, so say so); it is a hypothesis to validate in the pilot |
| 6 | "Why not cut scope instead of hiring contractors?" | D-13 paper in FF-RPM-001: both were done (A + B) |
| 7 | "Show me another trace" | RTM v2.0 CSV: filter any BR |
| 9 | "What did you reject?" | CHG-04 scheduled orders, parked with a trigger to reopen |
| 11 | "Was it a success?" | Separate project success from product success (FF-PCR-001 §1) |
