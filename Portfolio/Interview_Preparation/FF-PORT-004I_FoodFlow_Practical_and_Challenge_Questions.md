# Parts I and J – FoodFlow Practical (20) · Difficult and Challenge Questions (20)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004I |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: J2, J3, J8, J19, J20 (QI-05). Before that: v1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **Part I** is what an interviewer asks after reading your resume: "Tell me about FoodFlow." **Part J** is what a sceptical interviewer asks to test whether the project is real and whether you are honest about it. **Part J matters more.** A calm, honest answer to "was this real?" builds more trust than any document.
>
> **Format:** Answer · Example (what to show or say) · FoodFlow (document to open) · Avoid.

---

## Part I – FoodFlow Practical Questions (20)

**I1. Tell me about FoodFlow 360 in one minute.**
- **Answer:** Use the 60-second pitch:
  - a self-directed, end-to-end BA case study for a fictional multi-vendor food-delivery start-up;
  - 12 phases, from problem statement to closure;
  - real BA deliverables; simulated stakeholders and events, clearly labelled.
- **Example:** Open the README's lifecycle diagram while you speak, so the interviewer can see the 12 phases.
- **FoodFlow:** FF-PORT-005 §A.
- **Avoid:** Starting with the number of documents.

**I2. What was the business problem?**
- **Answer:** App-based food delivery for independent restaurants in Tier-2 cities suffers from unreliable fulfilment and poor economics:
  - customers get cancellations, late deliveries and refunds;
  - restaurants get thin or negative margins;
  - riders get unpaid waiting and unpredictable earnings.

  The pilot aimed for honest prices and ETAs, a lower-cost channel and right-time rider assignment.
- **Example:** Say it in the standard format: "The problem of… affects… the impact of which is… a successful solution would…"
- **FoodFlow:** FF-PS-001; FF-BRD-001 §3.
- **Avoid:** Saying "to build an app"; the app is the solution, not the problem.

**I3. What were the objectives, and how would you know they were met?**
- **Answer:** 8 business objectives (BO-01 to BO-07b), measured by 14 KPIs, each with a formula, target, source and owner.
- **Example:** KPI-07 order completion rate = delivered ÷ placed, target ≥ 94 %.
- **FoodFlow:** FF-OBJ-001.
- **Avoid:** KPIs without formulas or owners.

**I4. Walk me through your traceability.**
- **Answer:** Business objective → business requirement → functional requirement → user story → acceptance criterion → test case → UAT case. Show one chain end to end.
- **Example:** BR-18 (timed rider assignment) → FR-DSP-01 → dispatch stories → ACs → system tests → UAT.
- **FoodFlow:** RTM v3.0 (FF-RTM-001); FF-RTT-001.
- **Avoid:** Saying "everything is traced" without showing a single row.

**I5. How many requirements did you write, and how were they prioritised?**
- **Answer:**
  - 31 business requirements; 88 functional requirements; 66 user stories (243 points); 49 business rules in the current catalogue.
  - Must 52, Should 13, Could 1. MoSCoW backed by weighted scoring and a capacity check.
- **Example:** "52 of 66 stories were Must, but the Must scope alone was 142 % of capacity, so prioritisation had to go beyond labels."
- **FoodFlow:** FF-BRR-001, FF-SRS-001 §1.2, FF-RPM-001.
- **Avoid:** Leading with counts. Lead with how you decided.

**I6. What was the hardest requirement to specify?**
- **Answer:** Pick one with real complexity, such as dispatch timing. When should the rider search start so the rider arrives as the food is ready? Explain the formula, the edge cases and the race conditions.
- **Example:** "Accepted at 19:00, prep 20 min, rider travel 6 min: the search starts at 19:12, which is food-ready 19:20 minus travel minus a 2-minute buffer (AC-045-01). Then: what if the restaurant revises its prep time?"
- **FoodFlow:** FR-DSP-01; FF-SRS-001 §5.2; RCD-01, RCD-03.
- **Avoid:** Picking an easy requirement.

**I7. Show me a user story with good acceptance criteria.**
- **Answer:** US-019, cancel an order. The customer sees the refund before confirming. The ACs cover each order stage and the grace period, including the alert to the restaurant after acceptance.
- **Example:** "AC-019-06 exists because a cancelled order the kitchen has already started is wasted food. So the restaurant gets a repeating alert, not a silent status change."
- **FoodFlow:** FF-US-001, FF-AC-001 (AC-019-01 to AC-019-07).
- **Avoid:** Reading the whole story aloud; explain why each AC exists.

**I8. What decisions did you prepare for the sponsor?**
- **Answer:** Decision papers with options:
  - D-12: repositioning;
  - D-13: scope against capacity;
  - D-15: forecast gap;
  - D-14 and D-16: who pays in money edge cases.
- **Example:** D-15 in three sentences: the problem (a 33-point gap), the options (A–D), the recommendation (A + B with a guardrail).
- **FoodFlow:** FF-RPM-001 §5; FF-SRN-001 §3; FF-UCR-001 §8.
- **Avoid:** Implying you made the decisions. The sponsor decides. (In the simulation, the learner recorded them on the sponsor's behalf.)

**I9. How did you handle the capacity problem?**
- **Answer:** Must scope was 142 % of capacity. D-13 combined simplification, contract developers and deferring Should items. Later, D-15 closed a 33-point forecast gap with further simplification, an extension and a guardrail.
- **Example:** "Velocity passed at 87 %, but the forecast gap was 33 points. Here's the table."
- **FoodFlow:** FF-RPM-001 §3; D-15.
- **Avoid:** Calling it "managed" without the numbers.

**I10. What process models did you create?**
- **Answer:** AS-IS and TO-BE flows, swimlanes, an order state model, plus exception flows. They were validated in a walkthrough that found gaps.
- **Example:** The process walkthrough found that Ops needed to edit addresses before pickup (G-PM-01 → CHG-02).
- **FoodFlow:** FF-PM-002 (renders on GitHub as Mermaid), FF-PM-003, FF-PM-009.
- **Avoid:** Showing diagrams without saying what they changed.

**I11. What did the wireframes contribute?**
- **Answer:** They made the requirements visible to stakeholders before build, and each screen was linked to its stories and ACs.
- **Example:** The bill breakdown screen shows how the transparent-fees requirement (BR-03) looks on screen.
- **FoodFlow:** FF-UX-003 (low fidelity; 31 screens).
- **Avoid:** Claiming you're a UX designer.

**I12. How did you approach testing as a BA?**
- **Answer:** Risk-based strategy, test cases derived from ACs, boundary values on every rule, defect triage (defect, gap or change), and UAT with role-based panels.
- **Example:** Payments, bills and refunds were tested most deeply, because a defect there costs money.
- **FoodFlow:** FF-TST-001 §4; FF-TER-001; FF-UCR-001 (simulated execution).
- **Avoid:** Claiming real test execution.

**I13. What was the most valuable defect found?**
- **Answer:** The missing landmark on the rider's drop card (UDEF-02). It wasn't a coding bug; no AC said which address fields riders should see. In the simulation, a user found what 184 test cases had not.
- **Example:** Tell it in order: what the rider saw, why the tests missed it, what changed (AC-039-05), what you learned.
- **FoodFlow:** UDEF-02; AC-039-05; LL-13.
- **Avoid:** Picking a defect without a lesson.

**I14. How did the go-live decision work?**
- **Answer:** Readiness checklists, an assessment, and go-live approval with conditions: decisions D-14/D-16 and acceptance of the performance variance. Deployed a day early with the zone switched off, for production checks.
- **Example:** "Go-live was conditional on two money decisions and one accepted performance variance. Here's the approval document."
- **FoodFlow:** FF-DRC-001, FF-PRA-001, FF-GLA-001; LL-12 (all simulated events).
- **Avoid:** "We launched successfully"; it's a simulation.

**I15. What happened after launch?**
- **Answer:** Simulated hypercare tickets showed realistic problems:
  - a tablet went to sleep;
  - riders were short at peak;
  - a gateway incident;
  - a connection pool was sized for staging.

  After 7 days, only 3 of 14 KPIs were on track, and the closure report says objectives are "not known yet".
- **Example:** "Tablet sleep happened on day one even though we'd accepted it as a risk with a mitigation. Business alerts caught it."
- **FoodFlow:** FF-PCR-001 §1; LL-09–LL-11, LL-15.
- **Avoid:** Claiming business results.

**I16. Was it on budget?**
- **Answer:** In the simulation, 3.6 % under the approved ₹35.9 L. But only because contingency wasn't fully used; people costs rose 2.5 % over the Gate 4 figure. The report says so.
- **Example:** "₹34.6 L spent of ₹35.9 L, but only because ₹1.28 L of contingency wasn't used."
- **FoodFlow:** FF-PCR-001 §5.
- **Avoid:** Presenting "under budget" as a success without the explanation.

**I17. What tools did you use?**
- **Answer:**
  - Markdown documents.
  - Mermaid and HTML for diagrams and wireframes.
  - CSV for backlog, RTM and test cases.
  - Python scripts to generate and cross-check counts and traceability.
  - SQLite for SQL practice.
  - PowerPoint for the deck.
  - Git for version control.

  No Jira, Power BI or Figma were used.
- **Example:** Show the tools folder and explain one script, for example the one that runs every SQL example and writes its result.
- **FoodFlow:** `00_Project_Management/tools/`; FF-PORT-006 (skill gaps).
- **Avoid:** Listing tools you didn't use.

**I18. What did you learn?**
- **Answer:** Three lessons (the events behind them were simulated, so say so):
  - Test the forecast, not just velocity (LL-03).
  - Decide money rules before testing (LL-02).
  - Plan UAT around real tasks, because specification-based tests only check the specification (LL-13, simulated).

  Plus one about your own work: counts typed by hand drift, so generate them (LL-06).
- **Example:** "In D-13 the trigger tested velocity. In D-15 I made the guardrail test the forecast gap."
- **FoodFlow:** FF-LL-001.
- **Avoid:** Generic lessons like "communication is key".

**I19. What would you do differently?**
- **Answer:**
  - Interview real people, even 5 restaurant owners.
  - Get a second reviewer.
  - Use Jira and a BI tool for the backlog and KPIs.
  - Keep the TBD log alive at every gate.
- **Example:** "Next time, I'd interview at least five real restaurant owners before writing a single requirement."
- **FoodFlow:** LL-01; FF-PORT-006.
- **Avoid:** Pretending it's perfect.

**I20. Can you show me one document you're proudest of?**
- **Answer:** Choose one and explain it in 90 seconds: what decision it enabled, and how you made sure it was correct.
- **Example:** D-15, because it shows analysis that changed a decision.
- **FoodFlow:** FF-SRN-001 §3.
- **Avoid:** Scrolling aimlessly through a long document.

---

## Part J – Difficult and Challenge Questions (20)

**J1. "So this project wasn't real?"**
- **Answer:** "The company and stakeholders are fictional, and every simulated event is labelled. The BA documents are real: requirements, models, analysis, test design and decision papers. I produced them with AI assistance, and I can explain any of them. I built it to practise the full lifecycle before doing it in a job."
- **Example:** Offer straight away: "Would you like to see the table that separates real work from simulated events?"
- **FoodFlow:** FF-PCR-001 §2 (real vs simulated table); the simulation disclaimer in the README.
- **Avoid:** Being defensive, or blurring the line.

**J2. "Who approved your documents?"**
- **Answer:** "Nobody external. Approvals are simulated. I recorded them on the sponsor's behalf, and the tracker says so. No practising BA has reviewed the portfolio yet, so I don't call it validated."
- **Example:** In a real job, sign-off comes from the sponsor or business owner after a review meeting, and you should expect comments and rework.
- **FoodFlow:** LL-16; FF-MENTOR-REVIEW-001.
- **Avoid:** Implying a real sign-off.

**J3. "Did you use AI to write this?"**
- **Answer:** "Yes. AI tools helped draft and structure documents, write the checking scripts and audit the result. The README says so. I directed the work, reviewed the documents and can defend the decisions. Test me on any of them." Add your own specifics, and only what is true.
- **Example:** "An AI audit found that my KPI-05 contradicted my own dispatch rule. The clock started at restaurant acceptance, but the rule deliberately waits 12 minutes. I can draw that timeline for you and show why the clock now starts at the search."
- **FoodFlow:** Any decision paper, e.g. D-15 (FF-SRN-001 §3), as your depth test.
- **Avoid:** Denying it if it's true. Interviewers test depth; if you can't explain your own document, it fails.

**J4. "142 deliverables? Nobody reads that much. Isn't this overkill?"**
- **Answer:** "Yes, for a real project of this size, many would be lighter or combined. I produced the full set to learn each artefact. In a job I'd tailor the documentation to the team, and I can show you the 5 that matter most."
- **Example:** A small real team might combine the BRD, SRS and backlog into one linked wiki space.
- **FoodFlow:** Flagship documents listed in the README.
- **Avoid:** Defending volume as value.

**J5. "Your interviews had 3 people. How is that requirements gathering?"**
- **Answer:** "It isn't valid market evidence, and the document says so on line one. The plan called for 8–10 interviews plus peak observations. The simulation shows how I'd capture and use findings, not that the findings are true."
- **Example:** A real discovery phase would target 8–10 restaurants plus peak observations, 10 riders plus 20 timed pickups, and a survey of at least 50.
- **FoodFlow:** FF-MOM-002 banner; FF-IQ-001 §2.
- **Avoid:** Defending the sample size.

**J6. "You've never worked with real developers, so how do you know your stories are buildable?"**
- **Answer:** "I don't know for certain, and that's a real gap. I mitigated it with DoR checks, worked examples and a clarification log. But real developer feedback is what I most want next."
- **Example:** Developers often push back on stories that hide integration work. "Notify the restaurant" needs push, SMS fallback and retries.
- **FoodFlow:** FF-PORT-006.
- **Avoid:** Overclaiming.

**J7. "Why should we hire you over someone with one year of BA experience?"**
- **Answer:** Be honest about the gap, then show what you offer: end-to-end understanding, traceability discipline, honesty about evidence, and willingness to learn the team's tools quickly.
- **Example:** "I can't match a year of delivery experience. What I can show is that I know what good looks like end to end, and I'll tell you honestly what I don't know."
- **FoodFlow:** FF-PORT-006 (skill-gap assessment).
- **Avoid:** Claiming the portfolio equals experience.

**J8. "What's wrong with your BRD?"**
- **Answer:** Name real weaknesses:
  - Some targets are assumptions that still need validating.
  - It stopped being updated after Gate 3, so by launch it disagreed with the rules catalogue about who pays for grace-period cancellations. v1.1 fixes that.
  - Some sources are simulated.
  - At Gate 3 it relied on working assumptions for open decisions.
- **Example:** "The checkout conversion target of ≥ 60 % is an assumption, to be recalibrated after 4 weeks of pilot data."
- **FoodFlow:** BRD §17; [ASSUMPTION] labels.
- **Avoid:** "Nothing."

**J9. "Your velocity and test numbers look made up."**
- **Answer:** "They are simulated, and labelled. What's real is the method: the capacity formula, the forecast arithmetic and the decision paper. Change the inputs and the method still holds."
- **Example:** "If Sprint 1 had delivered 70 %, the same method would show a bigger gap and would favour the launch-slip option."
- **FoodFlow:** FF-RPM-001 §3; FF-SRN-001 §3.
- **Avoid:** Arguing that they're realistic.

**J10. "Explain this RTM row to me." (They point to a random row.)**
- **Answer:** Read the row left to right and explain each link and why it exists. If you don't remember a detail, open the source document; don't guess.
- **Example:** "BR-18 comes from rider findings about waiting; FR-DSP-01 defines when the search starts; the tests check that timing at the boundaries."
- **FoodFlow:** RTM v3.0 (FF-RTM-001).
- **Avoid:** Bluffing.

**J11. "What's the difference between your FR and your user story? They look the same."**
- **Answer:** The FR states what the system must do (the contract); the story frames it as user value for planning. Sometimes the wording overlaps; the story adds ACs and the conversation. Admit where the overlap shows.
- **Example:** FR-CUS-20 says the system lets the customer cancel per policy and shows the refund first. US-019 says why the customer wants that: to decide under a clear, fair policy.
- **FoodFlow:** FF-SRS-001 (FR-CUS-20); FF-US-001 (US-019).
- **Avoid:** Pretending they're completely different.

**J12. "Why Agile *and* gates? Pick one."**
- **Answer:** Funding and compliance decisions needed gates (an investor date, the DPDP Act). Delivery needed sprints. Many organisations run hybrid models. Explain what each part gave the project.
- **Example:** Many banks fund in phases with gate reviews but build in sprints.
- **FoodFlow:** Gate table in FF-TRACKER-001; sprints in FF-SB-001.
- **Avoid:** Treating the methodologies as religion.

**J13. "If the KPIs after a week were mostly not on track, was the project a failure?"**
- **Answer:** "A week is too early to judge. The closure report doesn't claim success. It defines when to judge and what we'd do if KPI-06 stays off track. Delivering the project and achieving the objectives are different questions."
- **Example:** Week-1 numbers from any real launch are noisy. Most teams judge at week 4 against a baseline.
- **FoodFlow:** FF-PCR-001 §1.
- **Avoid:** Spinning it as success.

**J14. "You flagged your own mistakes in the documents. Doesn't that look bad?"**
- **Answer:** "Finding and fixing your own errors is part of the job. The audit found stale counts and wording problems; I corrected them and recorded how. I'd rather you see that than discover them yourself."
- **Example:** Mature engineering teams publish blameless post-incident reviews for the same reason.
- **FoodFlow:** FF-FINAL-AUDIT-001.
- **Avoid:** Apologising excessively.

**J15. "What's one thing in this portfolio you're not confident about?"**
- **Answer:** Be specific.
- **Example:** "The financial calculations, such as the GST treatment of refunds. I specified them carefully, but I'd want a real finance person to check them."
- **FoodFlow:** FF-SRS-001 §5.4; RCD-02 example E (labelled illustrative); DEF-012 / DQ-20.
- **Avoid:** "I'm confident about everything."

**J16. "Can you write SQL, or just describe it?"**
- **Answer:** "I've practised on a small synthetic database. Every query in my prep file runs, and the results are checked by a script. I'm comfortable with joins, aggregates and window functions; less so with performance tuning on large data."
- **Example:** Be ready to write, on a whiteboard, a GROUP BY with HAVING, or a LEFT JOIN that finds restaurants with no orders.
- **FoodFlow:** FF-PORT-004D; `sql/foodflow_practice.sql`.
- **Avoid:** Claiming production SQL experience.

**J17. "Have you used Jira?"**
- **Answer:** "Not in this project. The backlog is a CSV and markdown file with the same fields. I understand the concepts (epics, stories, sprints, workflows) and plan to practise in Jira's free tier." Only claim more if it's true.
- **Example:** Map your backlog CSV to Jira fields: epic, story, story points, sprint, status, acceptance criteria.
- **FoodFlow:** FF-PORT-006.
- **Avoid:** Bluffing about tools.

**J18. "What would a real sponsor have pushed back on?"**
- **Answer:** Good self-critique: "The cost of the extra contract developers. The idea of deferring all Should stories, since marketing wanted promos. And my targets, which were assumptions."
- **Example:** Sponsors usually question extra cost first. The D-15 extension needed about ₹0.66 L from contingency.
- **FoodFlow:** D-13; D-15; FF-OBJ-001 [ASSUMPTION].
- **Avoid:** "They'd have agreed with everything."

**J19. "You put a lot into this. Why not just get a job and learn there?"**
- **Answer:** Explain your situation honestly. For example: "I'm applying. This shows what I can already do, and it gives interviewers something concrete to test me on."
- **Example:** "I'm applying in parallel. This gave me something concrete to show, and to be tested on, while I do."
- **FoodFlow:** FF-PORT-002 (how the project is described on your resume).
- **Avoid:** Suggesting it took 12 weeks or months. The 12 weeks are the simulated calendar; say how long it really took.

**J20. "Explain your project to someone who has never heard of a BA."**
- **Answer:** "A small company wanted to launch a food-delivery app. Before anyone wrote code, I worked out what problem it should solve, who it was for, exactly what it must do, and how we'd know it worked. Then I planned how it would be tested against that. It was a practice project, so the app itself was never built."
- **Example:** It's like an architect's brief before builders start: what the family needs, the budget, and how you'll know the house works.
- **FoodFlow:** FF-PORT-005 §A (60-second pitch).
- **Avoid:** Jargon (BRD, RTM, MoSCoW) in this answer.
