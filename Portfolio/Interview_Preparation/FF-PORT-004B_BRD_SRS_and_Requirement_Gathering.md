# Parts B and H – BRD and SRS (30) · Requirement Gathering (20)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004B |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **Format:** Answer · Example · FoodFlow (where to show it; the engagement is simulated, the documents are real) · Avoid.

---

## Part B – BRD and SRS (30 Questions)

**B1. What are the main sections of a BRD?**
- **Answer:** Executive summary, background, problem, objectives, scope (in and out), stakeholders, current and future state, business requirements, business rules, compliance, assumptions, constraints, risks, dependencies, success metrics, open decisions, approval.
- **Example:** A sponsor reads the executive summary, objectives, scope and open decisions; specialists read their own sections.
- **FoodFlow:** FF-BRD-001 has 18 sections plus traceability appendices.
- **Avoid:** Reciting headings without saying why each exists.

**B2. Who approves a BRD, and what does approval mean?**
- **Answer:** The sponsor or business owner approves it, after review by key stakeholders. Approval means "this is the problem and scope we are funding, and changes now go through change control". It doesn't mean every detail is final.
- **Example:** Approval with open decisions listed and due dates attached.
- **FoodFlow:** Gate 3 accepted §17's working assumptions (simulated approval).
- **Avoid:** Waiting for a perfect BRD before anyone signs.

**B3. How detailed should business requirements be?**
- **Answer:** Detailed enough to show *what* the business needs and *why*, and to judge whether a solution meets it. Not so detailed that they fix the design.
- **Example:** "Customers see the full price before paying" (business level), not "a fee table under the cart button".
- **FoodFlow:** BR-03 (transparent bill); the screen design came later (FF-UX-003).
- **Avoid:** Screen-level detail in a BRD.

**B4. How do you write a business requirement?**
- **Answer:** As a need, with a reason, an owner, a source and a priority. One requirement per statement, using "must" or "should" consistently.
- **Example:** "BR-18: Riders must be assigned at a time based on expected food-ready time (Ops; source: rider timing study; Must)."
- **FoodFlow:** FF-BRR-001: 31 BRs, each with an objective and a source.
- **Avoid:** Compound requirements joined by "and".

**B5. What goes in the "out of scope" section, and why?**
- **Answer:** Anything a reasonable stakeholder might assume is included. It prevents scope creep and wrong expectations later.
- **Example:** "No iOS app in the pilot; no grocery; no subscriptions."
- **FoodFlow:** FF-SCOPE-001; BR-28/BR-30 recorded as "Won't (this release)".
- **Avoid:** An empty out-of-scope list.

**B6. How do you handle open questions in a BRD?**
- **Answer:** List each one with an owner, a due date, options, a recommendation and a working assumption, so work can continue.
- **Example:** "D-09 rider wait compensation: measure first, decide after 4 pilot weeks."
- **FoodFlow:** BRD §17 (D-01..D-10).
- **Avoid:** Hiding open questions so the document looks finished.

**B7. How do compliance requirements fit into a BRD?**
- **Answer:** As explicit requirements with an owner, not footnotes: data protection, tax, sector licences, accessibility.
- **Example:** Consent capture and data-rights handling under India's DPDP Act.
- **FoodFlow:** BR-27; BRD §11 (DPDP, FSSAI, GST).
- **Avoid:** Assuming legal will "handle it later".

**B8. What is the structure of an SRS?**
- **Answer:** Introduction (purpose, scope, definitions), overall description, interfaces, system features or functional requirements, non-functional requirements, data, and other requirements. IEEE 29148 is a common reference.
- **Example:** A cross-module section for logic that spans features, such as pricing.
- **FoodFlow:** FF-SRS-001: dispatch, ETA, refund and notification logic in §5; the state model in §6.
- **Avoid:** One giant list with no cross-cutting logic.

**B9. How do you go from a BRD to an SRS?**
- **Answer:**
  - Decompose each business requirement into the system behaviours needed.
  - Add non-functional requirements and rules.
  - Specify interfaces and data.
  - Keep the trace from every functional requirement back to its business requirement.
- **Example:** BR-18 → FR-DSP-01 (dispatch timing) plus NFR-PERF-04 (offer delivered ≤ 3 s).
- **FoodFlow:** RTM v2.0.
- **Avoid:** Writing the SRS from scratch and losing the "why".

**B10. Why separate the FRD, NFRD and rules catalogue instead of one SRS?**
- **Answer:** Each has a different audience and rate of change. Rules change most often; NFRs are owned by architecture and QA. Separate, linked documents are easier to maintain.
- **Example:** A COD cap change edits one rule row, not three documents.
- **FoodFlow:** The SRS document map in §1.2.
- **Avoid:** Splitting without links, which creates silos.

**B11. How do you write a functional requirement?**
- **Answer:** "The system shall…" plus one behaviour, a trigger and an outcome; testable and traced.
- **Example:** "The system shall start searching for a rider at expected food-ready time minus rider travel time, or immediately if that time has passed."
- **FoodFlow:** FR-DSP-01 (traced to BR-18), with rule BRU-15 adding a 2-minute buffer (`dispatch.buffer_min`); details in FF-SRS-001 §5.2.
- **Avoid:** "The system shall be able to…" without saying when.

**B12. How do you write a measurable NFR?**
- **Answer:** Quality attribute + measure + threshold + conditions + verification method.
- **Example:** "Home, restaurant list and menu load in ≤ 2.0 s at p90 on 4G after first launch; verified by performance test."
- **FoodFlow:** NFR-PERF-01.
- **Avoid:** Averages for user experience (use percentiles), or no test conditions.

**B13. Which NFR categories do you check?**
- **Answer:** Performance, availability, reliability, security, privacy, usability, accessibility, compatibility, scalability, maintainability, observability, compliance, cost.
- **Example:** Cost: "at most 15 maps API calls per order" stops a vendor bill from surprising Finance.
- **FoodFlow:** NFR-PERF-05; 17 categories in FF-NFRD-001.
- **Avoid:** Stopping at performance and security.

**B14. What is the difference between a use case and a functional requirement?**
- **Answer:** A use case tells the story of an interaction, including alternatives. Functional requirements are the individual testable behaviours that story needs. Use cases help you find missing requirements.
- **Example:** Walking through the cancel flow step by step showed that, after acceptance, the restaurant would learn of a cancellation only through a silent status change. That became a repeating alert.
- **FoodFlow:** UC-07 (cancel an order); gap G-PM-06 (FF-PM-009) → AC-019-06.
- **Avoid:** Duplicating the same text in both.

**B15. How do you specify a complex calculation?**
- **Answer:** A formula, defined inputs, rounding rules, worked examples and boundary cases, owned by the business, not invented by the BA.
- **Example:** A bill with item total, fees, discount, GST and rounding to the rupee.
- **FoodFlow:** FF-SRS-001 §5.1 (bill calculation), §5.4 (refund computation).
- **Avoid:** Leaving rounding rules out; money defects come from them.

**B16. What is an order state model, and why put it in an SRS?**
- **Answer:** It lists the states, the allowed transitions and who can trigger each one. It prevents impossible actions and makes the money rules exact.
- **Example:** Customer cancellation is allowed until the restaurant accepts, then only within grace.
- **FoodFlow:** FF-SRS-001 §6 (transition table).
- **Avoid:** Describing status rules only inside stories.

**B17. How do you handle integrations in an SRS?**
- **Answer:** For each external system: purpose, data exchanged, trigger, failure behaviour, idempotency, SLA and owner.
- **Example:** A payment webhook arrives twice, so the idempotency key prevents a double order.
- **FoodFlow:** FF-SRS-001 §3.3 and §8.
- **Avoid:** Specifying only the happy path of an integration.

**B18. What is a TBD log, and why does it matter?**
- **Answer:** A list of undecided items with an owner and a due date. If nobody reviews it, undecided values reach production.
- **Example:** A penalty value still blank on launch eve.
- **FoodFlow:** FF-SRS-001 §9. A **real** lesson: the log wasn't reviewed after Gate 4 (LL-01).
- **Avoid:** Keeping a TBD log nobody reviews at the gates.

**B19. How do you get an SRS reviewed effectively?**
- **Answer:** Use targeted reviews:
  - the CTO checks feasibility;
  - QA checks testability;
  - the business checks the rules;
  - UX checks the flows.

  Track the comments to resolution in a review log.
- **Example:** QA flags "acknowledge promptly" as untestable, and it becomes a number.
- **FoodFlow:** FF-BRD-RVW-001 (review log pattern).
- **Avoid:** Sending 80 pages with "any comments?".

**B20. How do you keep the BRD and SRS aligned when things change?**
- **Answer:** Change control, version numbers, traceability and a change log in each document. Check alignment with a script or an RTM filter, not by memory.
- **Example:** A count in the SRS document map was stale. A final audit found it and fixed it in v1.3.
- **FoodFlow:** FF-FINAL-AUDIT-001 (a real finding).
- **Avoid:** Editing one document and forgetting the others.

**B21. What is requirements baselining, and when do you do it?**
- **Answer:** Freezing an approved version as the reference for change. Do it when enough is agreed to plan and estimate, usually at a gate or before sprint planning.
- **Example:** SRS v1.1 baselined at Gate 4.
- **FoodFlow:** The gate table in FF-TRACKER-001.
- **Avoid:** Baselining too early (churn) or never (chaos).

**B22. How do you document assumptions in requirements?**
- **Answer:** Next to the requirement they affect, tagged, and in the assumptions log with a validation owner.
- **Example:** "Target ≥ 60 % [ASSUMPTION], recalibrated at week 4."
- **FoodFlow:** The [ASSUMPTION] labels in FF-OBJ-001.
- **Avoid:** Presenting assumptions as facts.

**B23. What should NOT go into an SRS?**
- **Answer:** Project management content (schedules, staffing), detailed design (database indexes, class names) unless it is a constraint, and marketing copy.
- **Example:** "Use PostgreSQL" belongs in the SRS only if it's a constraint, for example a company standard.
- **FoodFlow:** §2.5 lists design constraints explicitly.
- **Avoid:** Specifying the solution's internals.

**B24. How do you specify reports?**
- **Answer:** Purpose and decision supported, audience, fields with definitions, filters, frequency, delivery, data latency and access rights.
- **Example:** "Weekly restaurant statement: per-order GST breakdown, for restaurant owners, by Monday 10:00."
- **FoodFlow:** FF-SRS-001 §7.3; CHG-09.
- **Avoid:** "Provide a sales report."

**B25. How do you specify notifications?**
- **Answer:** As a matrix: event × recipient × channel × content × timing × failure fallback.
- **Example:** Customer cancels after acceptance, so the restaurant gets a repeating alert until it's acknowledged.
- **FoodFlow:** The notifications matrix in FF-SRS-001 §5.5.
- **Avoid:** Scattering notification rules across stories.

**B26. How do you prove an SRS is complete?**
- **Answer:** You can't prove it, but you can test for completeness:
  - every business requirement has functional requirements;
  - every state transition has a rule;
  - every exception path has handling;
  - every KPI has its data events.

  Walkthroughs with users find the rest.
- **Example:** A process walkthrough found two rules missing from the SRS.
- **FoodFlow:** FF-PM-009 (BRU-46/47).
- **Avoid:** Claiming an SRS is complete. Gaps were found at every stage (FF-PCR-001 §7).

**B27. What's the relationship between an SRS and user stories in Agile?**
- **Answer:** Stories plus acceptance criteria are the working form; the SRS holds the cross-cutting logic, NFRs, data and rules that stories can't carry alone. In a hybrid model both exist, linked by IDs.
- **Example:** The refund formula lives in the SRS; stories reference it.
- **FoodFlow:** US-019 → FF-SRS-001 §5.4.
- **Avoid:** "Agile means no documentation."

**B28. How do you handle a requirement that conflicts with another?**
- **Answer:** Make the conflict explicit, trace both to their objectives and owners, present the options with their consequences, and get a decision recorded.
- **Example:** Strict cancellation rules (Finance) against customer experience (Support).
- **FoodFlow:** D-16 (who bears grace-period cost).
- **Avoid:** Quietly picking a winner.

**B29. What is a requirement's "source" and why record it?**
- **Answer:** Where it came from: a person, document, regulation or finding. It lets you go back and ask, judge how strong the evidence is, and defend the requirement.
- **Example:** "MoM-003 F-D1" shows it came from rider interviews (simulated, so low confidence).
- **FoodFlow:** The source column in FF-BRR-001.
- **Avoid:** Requirements with no source.

**B30. Walk me through your BRD's most important decision.**
- **Answer:** Choose one and tell it as context → options → recommendation → decision → consequence.
- **Example:** "Positioning moved from 'cheapest' to 'most reliable', because a zero-commission entrant could always undercut us, and our unit economics couldn't survive zero commission."
- **FoodFlow:** D-12; FF-COMP-001 §5.
- **Avoid:** A decision with no alternatives considered.

---

## Part H – Requirement Gathering (20 Questions)

**H1. How do you prepare for a requirements interview?**
- **Answer:**
  1. Read what exists.
  2. Define what you need to learn.
  3. Write open questions grouped by topic.
  4. Plan follow-ups.
  5. Book the right person for the right length of time.
  6. Share the agenda in advance.
- **Example:** A 45-minute restaurant-owner interview with 12 core questions.
- **FoodFlow:** FF-IQ-001 (questionnaire by stakeholder group).
- **Avoid:** Arriving with a feature list to confirm.

**H2. Open vs closed questions: when do you use each?**
- **Answer:** Open questions explore ("walk me through dinner rush"). Closed questions confirm ("is ₹800 the right COD cap?"). Start open and finish closed.
- **Example:** "What happens when an item runs out mid-shift?", then "Would one tap to mark it out of stock work?"
- **FoodFlow:** FF-IQ-001 structure.
- **Avoid:** Leading questions ("You'd like faster payouts, right?").

**H3. How do you run a requirements workshop?**
- **Answer:**
  - Before: set a clear goal, invite the right people, prepare the materials.
  - During: a facilitator who isn't the decision-maker, timeboxes, a visible "parking lot", and decisions recorded live.
  - After: send the minutes with actions within 24 hours.
- **Example:** A business-rules workshop with Ops, Finance and Support.
- **FoodFlow:** FF-MOM-005 (simulated).
- **Avoid:** A workshop without a decision-maker present.

**H4. When is observation better than interviewing?**
- **Answer:** When the work is tacit, fast or full of workarounds people don't notice. People describe the ideal process; observation shows the real one.
- **Example:** Watching a kitchen at peak shows the tablet being ignored under pressure.
- **FoodFlow:** Peak-hour observation planned for PH-02 (FF-PS-001 §2; FF-IQ-001 §2); the timed pickups in FF-MOM-003 were synthetic.
- **Avoid:** Observing without permission or without telling people why.

**H5. When do you use a survey?**
- **Answer:** For breadth and frequency questions with known answer options, once interviews have shown what to ask. Keep it short and pilot it first.
- **Example:** "How often do you abandon a checkout because of fees?"
- **FoodFlow:** FF-MOM-004: n = 60, synthetic, flagged as too small for segmentation.
- **Avoid:** Surveys for "why" questions.

**H6. How many interviews are enough?**
- **Answer:** Until new interviews stop producing new themes (saturation), often 5–10 per homogeneous group. Record your confidence honestly.
- **Example:** 3 restaurant interviews gives low confidence.
- **FoodFlow:** FF-MOM-002 says so on its first line.
- **Avoid:** Treating 3 conversations as market evidence.

**H7. How do you handle a stakeholder who only talks about solutions?**
- **Answer:** Accept the idea, then ask "what would that let you do?" and "what happens today without it?" until you reach the need. Then test other solutions against that need.
- **Example:** "We need a chatbot" → the need is fewer "where is my order" calls → proactive status alerts.
- **FoodFlow:** 90 of 112 routine contacts were status questions (simulated) → self-service status recommendation.
- **Avoid:** Dismissing the idea; it signals the real pain.

**H8. How do you elicit non-functional requirements?**
- **Answer:** Business users rarely volunteer them, so ask scenario questions:
  - "What happens to you if this is down for 10 minutes at dinner?"
  - "How long would you wait for this screen?"
  - "Who must never see this data?"
- **Example:** "Down 10 minutes at peak = lost orders and angry restaurants" becomes an availability target.
- **FoodFlow:** FF-NFR-001 (collection) → FF-NFRD-001.
- **Avoid:** Asking "what are your NFRs?".

**H9. How do you capture tacit knowledge from experts?**
- **Answer:** Ask for stories of recent real cases ("tell me about the last time…"), have them walk through an example, and observe them. Experts can't list rules they apply automatically.
- **Example:** "Tell me about the last COD order that went wrong."
- **FoodFlow:** The COD-shortfall policy surfaced only when Finance reviewed a concrete admin payout screen and said "block the payout until settled" (FB-09, FF-UX-007, simulated). That became decision D-14 and rule BRU-49. Concrete artefacts draw out tacit rules.
- **Avoid:** Asking experts for a complete list of rules.

**H10. How do you document an interview?**
- **Answer:** Minutes of meeting with the date, participants, key findings (each with evidence), quotes, open questions and actions. Share them for correction within 24 hours.
- **Example:** Finding → evidence → hypothesis impact → requirement implication.
- **FoodFlow:** The findings table in FF-MOM-002.
- **Avoid:** Writing your interpretation as if it were their words.

**H11. How do you turn interview notes into requirements?**
- **Answer:**
  1. Group the findings into themes (affinity mapping).
  2. Count how often each appears, and how strongly.
  3. Turn each theme into a need statement.
  4. Write the business requirement with its source.
  5. Validate it with the stakeholders.
- **Example:** Several riders mentioning waiting → BR-25 measure wait, BR-18 timed assignment.
- **FoodFlow:** FF-MOM-003 → FF-BRR-001.
- **Avoid:** One requirement per quote.

**H12. How do you validate elicited requirements?**
- **Answer:** Play them back in the stakeholders' language: walkthroughs, prototypes, examples ("so if X happens, the system does Y. Right?").
- **Example:** A process walkthrough with Ops found a missing address-edit capability.
- **FoodFlow:** FF-PM-009; CHG-02.
- **Avoid:** Asking stakeholders to "approve the document" as validation.

**H13. How do you deal with conflicting requirements from two stakeholders?**
- **Answer:** Get both into the same conversation with the shared objective and the cost of each option. Escalate to the decision-maker with a recommendation if needed.
- **Example:** Riders want higher pay per trip; Finance wants margin. Use the unit-economics model as the shared fact base.
- **FoodFlow:** Stakeholder tensions table (FF-STK-001 Part C).
- **Avoid:** Being the go-between who carries messages back and forth.

**H14. What if the stakeholder doesn't know what they want?**
- **Answer:** Normal. Use examples, prototypes, competitor walkthroughs and "what would good look like next month?". Iterate.
- **Example:** Show two wireframe options and ask which fits their peak-hour reality.
- **FoodFlow:** Low-fidelity wireframes (FF-UX-003).
- **Avoid:** Writing requirements for them and calling them confirmed.

**H15. How do you use document analysis?**
- **Answer:** Read the existing policies, contracts, reports and regulations to extract rules and constraints *before* the interviews, so you can ask better questions.
- **Example:** Reading a gateway contract shows the refund timelines you can't promise to beat.
- **FoodFlow:** Competitor and regulatory desk research (FF-COMP-001; BRD §11).
- **Avoid:** Treating documents as the truth; processes drift from policy.

**H16. How do you use competitor analysis in requirements?**
- **Answer:** To decide what is table stakes (copy), what differentiates (invest) and what to avoid. Use public, cited sources and label how strong each is.
- **Example:** OTP login and live tracking are table stakes; transparent fees differentiate.
- **FoodFlow:** FF-COMP-001 §4 (copy / don't copy).
- **Avoid:** Copying a competitor's feature list.

**H17. How do you elicit requirements remotely?**
- **Answer:** Video calls with screen-share, a shared whiteboard, shorter sessions, written pre-reads, and recordings with permission. Observation becomes "show me on your screen".
- **Example:** A restaurant owner shares their aggregator dashboard over video (with consent).
- **FoodFlow:** The interview protocol in FF-IQ-001 §1 applies to remote sessions too.
- **Avoid:** Long workshops on video without breaks.

**H18. What's an elicitation plan?**
- **Answer:** Who you'll engage, using which technique, when, for what question, and how you'll know you're done.
- **Example:** 8–10 restaurant interviews, 10 rider interviews plus 20 timed pickups, a customer survey of 50 or more, one rules workshop.
- **FoodFlow:** FF-IQ-001 §2–4 (targets per group); validation methods per hypothesis in FF-PS-001 §2.
- **Avoid:** Starting interviews without knowing which decisions they inform.

**H19. How do you know you've gathered enough requirements to start?**
- **Answer:** When the objectives are clear, the scope is agreed, the Musts are understood well enough to estimate, the big risks are known, and the open questions have owners. In Agile, "enough" for the next sprints, not everything.
- **Example:** Sprint 0 started with Must stories and rules agreed, while open decisions had dates.
- **FoodFlow:** Gate 4 → Sprint 0 (D-04).
- **Avoid:** Waiting for 100 % certainty.

**H20. Tell me about a requirement you discovered late. What did you do?**
- **Answer:** Use STAR (Situation, Task, Action, Result), honestly.
- **Example:** In the simulated UAT, a rider couldn't see the landmark in the address. I logged it as a requirement gap, added AC-039-05, and it was fixed before launch. Lesson: involve real users on real tasks.
- **FoodFlow:** UDEF-02; AC-039-05; LL-13.
- **Avoid:** Claiming you never miss requirements.
