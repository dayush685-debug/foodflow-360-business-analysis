# Part A – Business Analysis Fundamentals (50 Questions)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004A |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **Format.**
> - **Answer:** what to say, in your own words.
> - **Example:** a general workplace situation.
> - **FoodFlow:** where you can show it in your case study (simulated engagement; real documents).
> - **Avoid:** the common mistake.
>
> Don't memorise the answers; learn the reasoning, then say it your way.

---

**A1. What does a Business Analyst do?**
- **Answer:** Helps an organisation change in a way that delivers value. A BA:
  - finds and clarifies the real problem;
  - works out what the business needs;
  - documents it so it can be built and tested;
  - checks that what is delivered meets the need.

  The core skill is closing the gap between what people say and what they actually need.
- **Example:** A manager asks for "a report"; the BA finds that the real need is to know which orders are late *before* customers complain.
- **FoodFlow:** The problem statement and objectives (FF-PS-001, FF-OBJ-001) came before any feature.
- **Avoid:** "A BA writes documents." Documents are the output, not the purpose.

**A2. What is a requirement?**
- **Answer:** A usable statement of a need or condition that a solution must meet. Good requirements are clear, testable, traceable to a reason, and free of design detail unless the design *is* the constraint.
- **Example:** "Refund is initiated within 2 hours of a cancellation" is a requirement; "make refunds fast" is a wish.
- **FoodFlow:** The BRD §10.4 refund-timing rule (under BR-07).
- **Avoid:** Confusing a requirement with a solution ("add a button").

**A3. What types of requirements are there?**
- **Answer:** Following BABOK:
  - **Business** requirements: why, at organisation level.
  - **Stakeholder** requirements: what each group needs.
  - **Solution** requirements: functional and non-functional.
  - **Transition** requirements: what's needed only to move to the new state.
- **Example:** Data migration or training are transition requirements.
- **FoodFlow:** BRs in FF-BRR-001; FRs and NFRs in FF-FRD-001 and FF-NFRD-001; the KT plan and user manual are transition work (FF-KTP-001, FF-BUM-001).
- **Avoid:** Forgetting transition requirements. They are where go-lives fail.

**A4. Functional vs non-functional requirements?**
- **Answer:** Functional requirements describe what the system *does*. Non-functional requirements describe how well it does it: performance, security, availability, usability. Both must be measurable.
- **Example:** "Customer can track the rider" is functional; "Location updates every 10 s" is non-functional.
- **FoodFlow:** 88 FRs and 38 NFRs (FF-NFRD-001 has a verification method for each NFR).
- **Avoid:** NFRs like "the system should be fast".

**A5. What is a business rule?**
- **Answer:** A policy or constraint the business sets, which the system must enforce. Rules change more often than features, so keep them separate and parameterised.
- **Example:** "Cash on delivery only up to ₹800."
- **FoodFlow:** 49 rules in FF-BRC-001, each with a type, parameter and owner.
- **Avoid:** Hard-coding rule values into requirement text.

**A6. What is the BA's role in a project vs in an organisation?**
- **Answer:** On a project, the BA defines and validates the requirements for a specific change. In an organisation, a BA also spots improvement opportunities, maintains business architecture and supports decisions after go-live.
- **Example:** After launch, a BA reads support tickets as requirement evidence.
- **FoodFlow:** Phase 12: tickets traced to rules and decisions (FF-ISR-001).
- **Avoid:** Thinking the BA's job ends at sign-off.

**A7. BA vs Product Owner vs Project Manager?**
- **Answer:**
  - **PO:** owns the value and the backlog priority.
  - **PM:** owns delivery: schedule, budget, resources, risk.
  - **BA:** owns the quality of understanding: requirements, analysis, traceability.

  On small teams one person may hold two roles; the responsibilities still differ.
- **Example:** The BA recommends scope options; the PO or Sponsor decides; the PM re-plans.
- **FoodFlow:** The RACI (FF-RACI-001); decision D-13 (BA recommendation, Sponsor decision).
- **Avoid:** Saying the BA "decides priorities". The BA informs them.

**A8. What is BABOK?**
- **Answer:** The IIBA's Business Analysis Body of Knowledge. It has 6 knowledge areas:
  - planning and monitoring;
  - elicitation and collaboration;
  - requirements life-cycle management;
  - strategy analysis;
  - requirements analysis and design definition;
  - solution evaluation.

  It's a reference, not a method.
- **Example:** Use it to check you haven't skipped a task, such as solution evaluation after launch.
- **FoodFlow:** The 12 phases cover all 6 areas: for example Phase 12 is solution evaluation.
- **Avoid:** Reciting all the knowledge areas without linking them to work you did.

**A9. What is stakeholder analysis?**
- **Answer:** Identifying who is affected by or can affect the change, then understanding their interest, influence and needs, and planning how to engage each one.
- **Example:** A power/interest grid shows who to manage closely.
- **FoodFlow:** 21 stakeholders in FF-STK-001, with named tensions.
- **Avoid:** Listing only the people in meetings. Regulators and gig workers are stakeholders too.

**A10. What is a RACI matrix?**
- **Answer:** For each activity or deliverable, it shows who is Responsible (does it), Accountable (one owner who signs off), Consulted (two-way input) and Informed (kept updated).
- **Example:** The BRD is Responsible: BA; Accountable: Sponsor; Consulted: Ops, Finance, CTO; Informed: devs.
- **FoodFlow:** FF-RACI-001.
- **Avoid:** Two Accountable people on one row.

**A11. What is a business case?**
- **Answer:** The justification for an investment: problem, options, costs, benefits, risks and a recommendation. It is revisited when assumptions change.
- **Example:** Comparing build vs buy over three years.
- **FoodFlow:** The charter and budget (FF-CHARTER-001, FF-BUDGET-001) and the unit-economics model (FF-OBJ-001 §5–6) played this role.
- **Avoid:** Treating the business case as a formality written after the decision.

**A12. What is scope, and how do you control it?**
- **Answer:** Scope is what is in and out. It is controlled by an explicit in/out list, a baseline at sign-off, and change control for anything new, assessed for impact.
- **Example:** "Scheduled orders" requested mid-build goes to change control, not straight to a developer.
- **FoodFlow:** FF-SCOPE-001; CHG-04 rejected with a trigger to reopen; scope-creep register FF-SCR-001.
- **Avoid:** Saying no without assessing, or yes without recording.

**A13. What is a gap analysis?**
- **Answer:** A comparison of the current state with the desired state, to list what must change: process, people, data, technology.
- **Example:** Restaurants manage stock by hand today; the target is a one-tap out-of-stock button, so the gap is a feature plus a habit change.
- **FoodFlow:** FF-GAP-001.
- **Avoid:** Listing only technology gaps.

**A14. AS-IS vs TO-BE process?**
- **Answer:** The AS-IS models how work happens now, including the workarounds. The TO-BE models how it should work after the change. The difference drives the requirements and the training.
- **Example:** AS-IS: a rider waits at the restaurant. TO-BE: the rider arrives when the food is ready.
- **FoodFlow:** FF-PM-003 (BP-01..05).
- **Avoid:** Modelling the AS-IS from the procedure manual instead of watching the real work.

**A15. What is a use case?**
- **Answer:** A description of how an actor achieves a goal with the system: main flow, alternative flows and exceptions, with pre- and post-conditions.
- **Example:** "Cancel an order", including what happens after the restaurant has accepted.
- **FoodFlow:** 12 use cases (FF-UC-001).
- **Avoid:** Writing only the happy path.

**A16. What is a user story?**
- **Answer:** A short statement of value from a user's perspective: *As a [role], I want [capability], so that [benefit]*. It is a placeholder for a conversation, made concrete by acceptance criteria.
- **Example:** "As a rider, I want to see both distances before accepting, so I can judge the trip."
- **FoodFlow:** 66 stories (FF-US-001).
- **Avoid:** Leaving out the "so that", which is where the value is.

**A17. What does INVEST mean?**
- **Answer:** Independent, Negotiable, Valuable, Estimable, Small, Testable. It is a quality check for stories.
- **Example:** "Build the payments module" fails Small and Estimable, so it needs splitting.
- **FoodFlow:** At Gate 4, typo-tolerant search was split out of a Must search story into its own Should story, US-066, so the Must part could be smaller (D-13, FF-RPM-001).
- **Avoid:** Treating INVEST as a rule. It is a checklist.

**A18. What are acceptance criteria?**
- **Answer:** The conditions a story must meet to be accepted, written so they can be tested, often as Given/When/Then.
- **Example:** "Given 5 wrong OTP attempts, when a 6th is tried, then entry is locked for 15 minutes."
- **FoodFlow:** AC-001-03 in FF-AC-001 (133 criteria).
- **Avoid:** Restating the story as its own criterion.

**A19. Acceptance criteria vs Definition of Done?**
- **Answer:** Acceptance criteria are specific to one story. The Definition of Done applies to every story: code reviewed, tested, documented, accepted.
- **Example:** "Lock after 5 attempts" is a criterion; "no open High defects" is part of the DoD.
- **FoodFlow:** The DoD is written once at the top of FF-AC-001.
- **Avoid:** Repeating DoD items in every story.

**A20. What is MoSCoW prioritisation?**
- **Answer:** Must (the release fails without it), Should (important, with a workaround), Could (nice to have), Won't (not this time, recorded). It only works with a capacity check.
- **Example:** 74 % of the effort was Must, which left no contingency, so it was flagged as a risk.
- **FoodFlow:** FF-PRIO-001; the capacity check in FF-RPM-001.
- **Avoid:** Everything being a Must.

**A21. Name other prioritisation techniques.**
- **Answer:** Kano (basic, performance and delight features), value vs effort, WSJF (cost of delay ÷ job size), weighted scoring, and opportunity scoring. Pick one the decision-makers understand.
- **Example:** Use WSJF in SAFe portfolios, and a value/effort grid for a quick backlog triage.
- **FoodFlow:** Change requests were scored on objective impact (1–5), effort and risk (FF-CHG-001).
- **Avoid:** Using a sophisticated method nobody trusts.

**A22. What is requirements traceability and why does it matter?**
- **Answer:** Linking each requirement backward to its reason and forward to design, build and tests. It answers "why does this exist?", "what breaks if it changes?" and "is it tested?".
- **Example:** Impact analysis of a rule change in minutes rather than days.
- **FoodFlow:** RTM v3.0 plus FF-RTT-001: 123 of 124 Must criteria have a system test.
- **Avoid:** Building an RTM at the end just to tick a box.

**A23. What is impact analysis?**
- **Answer:** Assessing what a proposed change affects before deciding: requirements, design, code, tests, process, people, cost and schedule.
- **Example:** Changing the COD cap touches a rule, 3 tests, a UAT case and the user manual.
- **FoodFlow:** The change register's impact columns (FF-CHG-001).
- **Avoid:** Estimating only development effort.

**A24. What is a KPI, and how is it different from a metric?**
- **Answer:** A metric is any measure. A KPI is a metric tied to an objective, with a target, an owner and a decision it informs.
- **Example:** Page views is a metric; checkout conversion of at least 60 % is a KPI for the "simplify ordering" objective.
- **FoodFlow:** 14 KPIs with formula, source, frequency and owner (FF-OBJ-001 §3).
- **Avoid:** Defining KPIs that no one will act on.

**A25. What makes an objective SMART?**
- **Answer:** Specific, Measurable, Achievable, Relevant, Time-bound. The hard part is Measurable when no baseline exists.
- **Example:** "Improve satisfaction" → rating ≥ 4.2 and ≥ 25 % repeat customers within 30 days, measured at week 8.
- **FoodFlow:** BO-06 in FF-OBJ-001; targets labelled as assumptions pending a baseline.
- **Avoid:** Inventing a baseline to make a target look precise.

**A26. Leading vs lagging indicators?**
- **Answer:** Leading indicators move early and predict outcomes, such as acceptance time. Lagging indicators confirm the outcome later, such as repeat rate or margin. You manage with leading indicators and judge with lagging ones.
- **Example:** Week-1 completion rate is an early signal; month-6 margin is the verdict.
- **FoodFlow:** FF-OBJ-001 §4; the "early signal" status in FF-KPI-001.
- **Avoid:** Declaring success on a leading indicator.

**A27. What is a root cause analysis technique you use?**
- **Answer:** The 5 Whys for a single causal chain; a fishbone (Ishikawa) diagram when causes come from several areas: people, process, technology, data.
- **Example:** Cancellations → item out of stock → availability updated by hand → no one responsible at peak → no system prompt.
- **FoodFlow:** FF-PS-001 §3.
- **Avoid:** Stopping at the first "why", which is usually a symptom.

**A28. What is an assumption, and why log it?**
- **Answer:** Something treated as true for planning without proof. Logging it with an owner and a validation date turns hidden risk into managed risk.
- **Example:** "Restaurants will enter honest prep times" is an assumption, and if it is wrong the dispatch design weakens.
- **FoodFlow:** FF-ACL-001; R-15 later materialised (simulated).
- **Avoid:** Leaving assumptions undated and unowned.

**A29. Constraint vs assumption vs dependency?**
- **Answer:**
  - **Constraint:** a limit you must work within (budget, date, regulation).
  - **Assumption:** believed true but unproven.
  - **Dependency:** something you need from someone else.
- **Example:** The launch date is a constraint; rider supply is an assumption; payment gateway onboarding is a dependency.
- **FoodFlow:** FF-ACL-001; BRD §12–15.
- **Avoid:** Lumping them into one list without owners.

**A30. What is a risk, and how do you manage it?**
- **Answer:** An uncertain event that would affect objectives. Score it on probability × impact, then choose a response: avoid, reduce, transfer or accept. Name the owner and the trigger.
- **Example:** "Must scope exceeds capacity" (score 20) was mitigated with contractors plus simplification.
- **FoodFlow:** The risk register (R-01..R-29); R-20 and D-13.
- **Avoid:** Risks with no owner or response.

**A31. What is a feasibility study?**
- **Answer:** Checking whether a solution is viable before committing: technical, economic, operational, legal and schedule feasibility.
- **Example:** Prep-time-aware dispatch is technically easy, but operationally it depends on restaurants' behaviour.
- **FoodFlow:** CTO review of the SRS; unit economics; capacity check.
- **Avoid:** Checking only the technology.

**A32. What is a context diagram?**
- **Answer:** A diagram showing the system as one box and every external actor and system it exchanges information with. It defines the boundary early.
- **Example:** FoodFlow ↔ payment gateway, maps, SMS, Google Play, banks.
- **FoodFlow:** Product perspective and integrations (FF-SRS-001 §2.1, §3.3).
- **Avoid:** Drawing internal components in it.

**A33. What is a data dictionary?**
- **Answer:** A definition of each data element: name, meaning, format, allowed values, source and owner. It prevents two teams meaning different things by "order date".
- **Example:** "placed_at = time the payment succeeded (prepaid) or the order was confirmed (COD)".
- **FoodFlow:** Definitions in FF-SRS-001 §1.4 and §7; the event list in AC-056-01.
- **Avoid:** Assuming the obvious definition is shared.

**A34. What is an ER diagram, and why would a BA read one?**
- **Answer:** It shows entities, their attributes and relationships with cardinality. A BA reads one to check business rules, such as "can an order have two riders?" or "one rating per order?".
- **Example:** `ORDER ||--o| RATING` means at most one rating per order.
- **FoodFlow:** FF-SRS-001 §7.1.
- **Avoid:** Leaving cardinality to developers, because it is business logic.

**A35. What is a state model, and when is it useful?**
- **Answer:** It shows the states an object moves through and the allowed transitions. It is essential wherever money or customer promises depend on status.
- **Example:** An order can be cancelled freely before acceptance but not after pickup.
- **FoodFlow:** The order state model and transition table (FF-SRS-001 §6).
- **Avoid:** Describing status rules only in prose, where impossible transitions slip through.

**A36. What is a wireframe, and why does a BA use one?**
- **Answer:** A low-fidelity layout of a screen. A BA uses wireframes to test whether the requirements are complete ("where does this data come from?") and to get faster feedback than text gives.
- **Example:** Drawing the checkout revealed the need for a full fee breakdown before payment.
- **FoodFlow:** 31 wireframed screens (FF-UX-003), each annotated with stories and rules.
- **Avoid:** Polishing visuals; that's the designer's job.

**A37. What is a prototype vs a mock-up?**
- **Answer:** A mock-up is a static visual. A prototype is clickable or interactive and is used to test flows. Use the lowest fidelity that answers the question.
- **Example:** A paper sketch is enough to test the information order on a restaurant alert.
- **FoodFlow:** Low-fidelity HTML wireframes and layout templates (FF-UX-003/004).
- **Avoid:** Showing high fidelity too early: people then comment on colours, not flow.

**A38. What is solution evaluation?**
- **Answer:** Measuring whether the delivered solution achieves the intended value, then recommending actions: keep, change or retire.
- **Example:** A KPI review after go-live that re-ranks the next release.
- **FoodFlow:** FF-KPI-001 and the R1.1 re-rank in FF-MNT-001 (simulated data).
- **Avoid:** Treating launch as the finish line.

**A39. What is change management (organisational) vs change control?**
- **Answer:** Change *control* governs changes to scope or baseline. Organisational change *management* helps people adopt the new way of working: communication, training, support.
- **Example:** Training restaurant staff on a new alert is change management.
- **FoodFlow:** FF-CHG-001 (control); FF-BUM-001 and FF-KTP-001 (adoption).
- **Avoid:** Using one term for both.

**A40. Waterfall vs Agile: which is better for a BA?**
- **Answer:** Neither in general. Waterfall suits fixed, regulated scope; Agile suits learning as you go. Hybrid models are common: up-front requirements and governance, then iterative delivery.
- **Example:** Payments compliance needed up-front rules; the UI benefited from iteration.
- **FoodFlow:** Hybrid model (D-04): weeks 1–4 sign-off, then sprints S0–S3.
- **Avoid:** Calling one approach "wrong".

**A41. What is a BRD, and who reads it?**
- **Answer:** A Business Requirements Document records the business need: objectives, scope, business requirements, rules, assumptions and risks. It is read by sponsors and business owners, then used by the solution team.
- **Example:** A sponsor signs the BRD to approve scope and budget.
- **FoodFlow:** FF-BRD-001 (18 sections).
- **Avoid:** Filling it with screen-level detail.

**A42. What is an SRS?**
- **Answer:** A Software Requirements Specification describes what the system must do and how well: functional and non-functional requirements, interfaces, data, states and constraints. It is often structured on IEEE 29148.
- **Example:** The dispatch algorithm and the refund computation are specified precisely.
- **FoodFlow:** FF-SRS-001 (umbrella document) with the FRD, NFRD, rules, stories and use cases.
- **Avoid:** Writing design decisions that belong to the architects.

**A43. How do you know a requirement is good?**
- **Answer:** Check it against these questions:
  - Is it necessary, unambiguous, testable, feasible and traceable?
  - Does it describe the need without prescribing a solution?
  - Is it consistent with the other requirements?

  A quick test: can a tester write a pass/fail test without asking you?
- **Example:** "Status updates promptly" fails; "within 5 s at p95" passes.
- **FoodFlow:** NFR-PERF-03 (new-order alert ≤ 5 s p95).
- **Avoid:** Words like "user-friendly", "fast" or "etc.".

**A44. What is ambiguity, and how do you remove it?**
- **Answer:** A statement that can be read two ways. Remove it with concrete examples, numbers, defined terms and boundary cases.
- **Example:** "Cancel within a few minutes" → "within the grace window (parameter, default 60 s)".
- **FoodFlow:** The grace-window rule and the CHG-10 countdown request.
- **Avoid:** Assuming developers will ask. Many won't.

**A45. What is elicitation, and how is it different from "gathering"?**
- **Answer:** Requirements are not lying around to be gathered; they are drawn out, tested and refined through interaction. Elicitation covers interviews, workshops, observation, surveys, document analysis and prototyping.
- **Example:** Observing a kitchen at peak shows what interviews miss.
- **FoodFlow:** Elicitation plan in FF-IQ-001; simulated sessions FF-MOM-002..005.
- **Avoid:** Writing down requests as requirements.

**A46. What is validation vs verification?**
- **Answer:** Verification asks whether we built the thing right, against the specification. Validation asks whether we built the right thing, against the need. QA leans to verification; UAT and post-launch review lean to validation.
- **Example:** The landmark gap passed verification but failed validation.
- **FoodFlow:** AC-039-05 came out of UAT (simulated).
- **Avoid:** Using the words interchangeably.

**A47. What are the BA's key soft skills?**
- **Answer:** Active listening, asking good questions, facilitation, neutral challenge, clear writing, and managing disagreement without taking sides.
- **Example:** Restating a request back: "So the problem is X; if we solved it differently, would that work?"
- **FoodFlow:** The positioning challenge (D-12) and the decision papers.
- **Avoid:** Naming skills without a story behind them.

**A48. What tools do BAs commonly use?**
- **Answer:**
  - **Backlog and tracking:** Jira or Azure DevOps.
  - **Documentation:** Confluence or SharePoint.
  - **Modelling:** Visio, Lucidchart, draw.io, Mermaid.
  - **Wireframing:** Figma or Balsamiq.
  - **Analysis:** Excel, SQL, Power BI or Tableau.

  Tools are learnable; the analysis is the skill.
- **Example:** An RTM in Excel or a Jira traceability plug-in.
- **FoodFlow:** Markdown, Mermaid, HTML wireframes, CSV matrices, Python. Be honest that Jira and Figma were not used.
- **Avoid:** Listing tools you can't demonstrate.

**A49. What is a requirements baseline?**
- **Answer:** An agreed, versioned set of requirements against which changes are controlled. After baselining, changes go through change control.
- **Example:** "SRS v1.1 baselined at Gate 4."
- **FoodFlow:** Gate approvals in FF-TRACKER-001; version history in each document.
- **Avoid:** Editing approved documents without a version and a change note.

**A50. Why do you want to be a Business Analyst?**
- **Answer:** Make it specific and honest. Talk about the part of the work you enjoy (turning ambiguity into something testable, or bringing people to a decision) and give evidence you've done it.
- **Example:** "I enjoy finding the real question behind a request. In my case study, the brief was 'an app like Swiggy'. I traced it to a reliability problem and changed the positioning."
- **FoodFlow:** FF-PS-001, FF-COMP-001 §5.
- **Avoid:** Generic answers ("I like working with people") with no evidence.
