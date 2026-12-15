# Parts C and G – Agile / Scrum (30) · UAT and QA (20)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004C |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **Format:** Answer · Example · FoodFlow (where to show it) · Avoid.
>
> **Honesty note:** The sprints, sprint reviews, test runs and UAT sessions in FoodFlow are **simulated**. No software was built. What is real is the BA work: the planning arithmetic, decision papers, test design, traceability and defect analysis. Say "in my case study…", never "in my project at work…".

---

## Part C – Agile and Scrum (30 Questions)

**C1. What does a BA do in a Scrum team?**
- **Answer:** Scrum has no BA role, so the BA supports the Product Owner:
  - refines the backlog and writes stories and acceptance criteria;
  - clarifies rules for developers;
  - does impact analysis for changes;
  - prepares demo scripts and keeps traceability.

  The PO decides; the BA makes the decisions well-informed.
- **Example:** In refinement, the BA brings the next sprint's stories to Ready.
- **FoodFlow:** FF-SPP-001 §1.3, the "BA's role" column for each ceremony.
- **Avoid:** Calling yourself the PO, or saying the BA "just writes documents".

**C2. What is a Definition of Ready?**
- **Answer:** The conditions a story must meet before it can enter a sprint, so the team doesn't start on something unclear.
- **Example:** INVEST form; ACs approved; screens available; dependencies stubbed; estimated at ≤ 8 points; open questions logged with an owner.
- **FoodFlow:** DoR R1–R6 (FF-SPP-001 §1.1). R6 deliberately allows open questions *if they have an owner and a date*.
- **Avoid:** A DoR so strict that nothing is ever Ready.

**C3. What is a Definition of Done, and how does it differ from acceptance criteria?**
- **Answer:** The DoD applies to *every* story (quality bar); ACs are specific to *one* story (behaviour). A story is done when its ACs pass *and* the DoD is met.
- **Example:** DoD: "rule values read from configuration, not hard-coded". AC: "the COD option is hidden above ₹800".
- **FoodFlow:** DoD D1–D7 (FF-SPP-001 §1.2).
- **Avoid:** Using the two terms interchangeably.

**C4. What does INVEST mean, and which letter is hardest in practice?**
- **Answer:** Independent, Negotiable, Valuable, Estimable, Small, Testable. "Small" and "Independent" are hardest. Splitting creates dependencies, and integrations make stories depend on each other.
- **Example:** Payment, dispatch and tracking stories all depend on the order state model.
- **FoodFlow:** Sprint 0 built the shared foundations first (US-056, 061, 062, 064) so later stories could be independent.
- **Avoid:** Claiming every story was perfectly independent.

**C5. How do you split a large story?**
- **Answer:** By workflow step, business rule, data variation, happy path vs exceptions, or interface. Each slice must still deliver value and be testable.
- **Example:** Split "search" into basic search (Must) and typo-tolerant search (Should).
- **FoodFlow:** US-066 split out at Gate 4 (D-13).
- **Avoid:** Splitting by technical layer (a "backend story" and a "frontend story").

**C6. What are story points, and why not hours?**
- **Answer:** A relative measure of size, covering effort, complexity and uncertainty. Teams calibrate against their own velocity. Points avoid false precision and arguments about individual speed.
- **Example:** A reference story is set at 3 points, and others are sized relative to it.
- **FoodFlow:** US-010 = 3 points ≈ 1.5 days was the CTO's calibration (FF-RPM-001 §3.1, simulated).
- **Avoid:** Converting points into a deadline promise.

**C7. How do you check whether the scope fits the time?**
- **Answer:** Capacity = people × days × focus factor, converted to points with the team's calibration. Compare it with the prioritised backlog, show the gap, and offer options.
- **Example:** Must scope of 204 points against capacity of ≈ 144 points shows a gap of 60 points (142 %).
- **FoodFlow:** FF-RPM-001 §3, which led to decision D-13.
- **Avoid:** Hiding the gap and hoping velocity improves.

**C8. What is velocity and how should it be used?**
- **Answer:** Points completed per sprint. It's a forecasting tool for the team, not a performance target. Use a range, and re-forecast every sprint.
- **Example:** Sprint 1: 54 done of 62 committed = 87 %.
- **FoodFlow:** FF-SRN-001 §2.2 (simulated).
- **Avoid:** Comparing velocity between teams.

**C9. Velocity was fine, but you still had a problem. How?**
- **Answer:** Velocity shows the *rate*; the forecast shows whether the *remaining scope* fits. A trigger based only on velocity can pass while the gap grows.
- **Example:** The trigger (≥ 46 points) passed, but 126 Must points remained against 93 points of forecast capacity: a 33-point gap.
- **FoodFlow:** D-15 (FF-SRN-001 §3); lesson LL-03.
- **Avoid:** Treating a passed check as proof of success.

**C10. How did you present that gap to the sponsor?**
- **Answer:** As a decision paper:
  - the problem, with the arithmetic;
  - four options, each with its effect, cost and other impact;
  - a recommendation with a guardrail and a decision date.
- **Example:** A + B: simplify 10 stories (−16 points) and extend the contract developers (≈ ₹0.66 L). Guardrail: if Sprint 2 delivers fewer than 75 points, decide on a launch slip that day.
- **FoodFlow:** D-15 §3.2–3.3.
- **Avoid:** Presenting a problem without options.

**C11. What happens in sprint planning, and what does the BA bring?**
- **Answer:** The team agrees a sprint goal and pulls Ready stories up to capacity. The BA explains each story's goal, ACs and rules, and flags dependencies.
- **Example:** "A customer can log in, find an open restaurant, build a cart and see the full bill…"
- **FoodFlow:** The Sprint 1 goal (FF-SPP-001 §3).
- **Avoid:** A sprint goal that is just a list of story IDs.

**C12. What makes a good sprint goal?**
- **Answer:** One outcome, in business language, that the team can demo, and that gives flexibility in *how* it's achieved.
- **Example:** "An order can be paid online, dispatched at the right time, tracked and delivered with OTP."
- **FoodFlow:** The Sprint 2 goal (FF-SPP-001 §4).
- **Avoid:** Goals that can't be demonstrated.

**C13. What's the BA's role in a daily stand-up?**
- **Answer:** Mostly listen. Blockers that are requirement questions get logged, answered quickly, and any baseline change is recorded.
- **Example:** "What does 'categories' mean here, one level or nested?" becomes a logged question with an owner.
- **FoodFlow:** FF-DCL-001: 25 questions, 19 answered within one working day, 7 led to baseline changes (simulated questions; real answers).
- **Avoid:** Turning the stand-up into a requirements meeting.

**C14. How do you run backlog refinement?**
- **Answer:**
  - Bring the next 1–2 sprints' stories.
  - Walk through the goal and ACs.
  - Collect questions, split or re-estimate stories, and check them against the DoR.
- **Example:** A refinement session reveals a hidden sub-requirement (nested categories), so the story is re-estimated.
- **FoodFlow:** US-025, +3 points; SC-05 (FF-SCR-001).
- **Avoid:** Refining stories that are about to start, with no time left to answer questions.

**C15. How do you prepare a sprint review demo?**
- **Answer:** Build the demo script from the acceptance criteria, so the demo is an acceptance test and anything unplanned is visible. Record PO acceptance and route feedback.
- **Example:** An unplanned "favourites" icon showed up in the demo and was flagged as scope creep.
- **FoodFlow:** FF-SRN-001 §2.1; SC-01.
- **Avoid:** Letting developers demo whatever they like.

**C16. How do you handle feedback from a sprint review?**
- **Answer:** Classify each item: defect, clarification within scope, change request or idea. Route each to its process with an owner.
- **Example:** The sponsor asked for scheduled orders. That became CHG-04 and was rejected for R1.0 and R1.1.
- **FoodFlow:** The feedback table in FF-SRN-001 §2.3.
- **Avoid:** Saying yes in the room.

**C17. What is scope creep, and how did you control it?**
- **Answer:** Unapproved additions that consume capacity. Control comes from one entry point (PO/BA), demos built from the ACs, and "not in the AC = ask, don't build".
- **Example:** 6 incidents used ≈ 4 points + 2 h of design (≈ 7 % of Sprint 1); one was turned into a formal change request.
- **FoodFlow:** FF-SCR-001 (simulated incidents).
- **Avoid:** Blaming developers or stakeholders; fix the entry points.

**C18. What's the difference between scope creep and a change request?**
- **Answer:** A change request is evaluated and decided through change control; scope creep bypasses it. The same idea can be either, depending on the route it takes.
- **Example:** "GST summary report while you're building invoices" was split out as CHG-08 for R1.1.
- **FoodFlow:** SC-04 → CHG-08.
- **Avoid:** Saying change is bad. Agile welcomes change; it just has to be decided.

**C19. How do you do impact analysis for a change request?**
- **Answer:** Check what it affects: objectives, requirements and rules, stories and points, tests, UX, data, cost, risk and schedule. Then recommend: approve, defer, reject or approve as configuration only.
- **Example:** Ops address edit: within the zone, ≤ 1 km from the original, ETA and fee recalculated. About 3 points; R1.1.
- **FoodFlow:** CHG-02; FF-CHG-001 §1 (evaluation method). In total, 0 points were added to R1.0.
- **Avoid:** Impact analysis that only counts developer effort.

**C20. What did you do when a requirement wasn't clear to developers?**
- **Answer:** Answer it in writing with worked examples, then update the baseline document if the answer changed something.
- **Example:** Worked timelines for dispatch timing; worked bill and refund calculations; race-condition rules.
- **FoodFlow:** RCD-01, RCD-02, RCD-03 (FF-RCD-001).
- **Avoid:** Verbal answers that live only in one developer's head.

**C21. What is a product backlog, and who owns it?**
- **Answer:** An ordered list of everything that might be built, owned by the PO. The BA helps keep it refined, estimated and traced.
- **Example:** Ranked by value, risk and dependencies, not just MoSCoW.
- **FoodFlow:** FF-PB-001: Must 52 stories, 178 points after D-15.
- **Avoid:** A backlog that is just a wish list with no order.

**C22. How do MoSCoW and backlog ordering work together?**
- **Answer:** MoSCoW sets the release boundary (what must ship). Ordering within Must follows dependencies, risk and value.
- **Example:** Integrations and event logging come first in Sprint 0 because everything depends on them.
- **FoodFlow:** FF-RPM-001 §2 (build sequence); FF-PB-001 ranks 1–4.
- **Avoid:** Treating every Must as equally urgent.

**C23. What is Sprint 0 and is it legitimate?**
- **Answer:** A setup sprint for environments, integrations and foundations. It's debated: legitimate if it still produces something testable, but a warning sign if it becomes a long "design phase".
- **Example:** 14 points delivered: SMS/OTP, push, maps, event logging.
- **FoodFlow:** FF-SB-001 S0.
- **Avoid:** Using Sprint 0 to postpone delivering value.

**C24. How do you run a hybrid (gated + Agile) project?**
- **Answer:** Gates for funding, scope and compliance decisions; sprints for delivery. Baselines approved at the gates become the backlog; change control connects the two.
- **Example:** Gates 1–4 produced the BRD, SRS and backlog; sprints ran from week 5.
- **FoodFlow:** The 12-phase lifecycle; FF-TRACKER-001 gate table.
- **Avoid:** Calling it "Agile" when it isn't, or "waterfall" as an insult.

**C25. What happens in a retrospective, and what was your contribution?**
- **Answer:** Inspect the process and agree concrete improvement actions. The BA raises process issues such as requirement entry points and unclear ACs.
- **Example:** "All requests go to the PO/BA, never directly to a developer."
- **FoodFlow:** Prevention actions in FF-SCR-001 (agreed at the simulated Sprint 1 retrospective).
- **Avoid:** Retrospectives that produce complaints but no actions.

**C26. A sponsor asks for a feature mid-sprint. What do you do?**
- **Answer:**
  1. Thank them and capture it.
  2. Explain that the sprint goal is protected.
  3. Do a quick impact analysis.
  4. Take it to the PO or the change board for the next sprint or release, unless it's urgent enough to change the sprint goal (rare; the PO's call).
- **Example:** Dark mode, requested by the sponsor during the hi-fi review, was deferred to Phase 2.
- **FoodFlow:** SC-03.
- **Avoid:** Saying "no" flatly, or saying "yes" quietly.

**C27. How do you keep traceability in Agile without heavy documents?**
- **Answer:** Use IDs: story → FR → BR, and AC → test case. Keep a living RTM, updated as part of the DoD.
- **Example:** DoD item D7: "RTM updated (sprint, status)".
- **FoodFlow:** RTM v2.0 (FF-RTM-001).
- **Avoid:** Building the RTM at the end for audit.

**C28. What are Agile estimation techniques you know?**
- **Answer:** Planning poker (Fibonacci), T-shirt sizing, affinity estimation. Use T-shirt sizes early, points for sprint-ready stories.
- **Example:** T-shirt sizes on business requirements (S/M/L), points on stories.
- **FoodFlow:** BR size column (FF-BRR-001); 243 story points (FF-US-001).
- **Avoid:** Pretending the BA estimates development effort alone.

**C29. What would you change if you ran the FoodFlow sprints again?**
- **Answer:** Make the early trigger test the forecast gap, not velocity alone, and decide money-related rules before system test.
- **Example:** D-14 and D-16 were raised in Phases 6 and 7, but only decided the day before launch.
- **FoodFlow:** LL-02, LL-03 (FF-LL-001).
- **Avoid:** "Nothing", or "everything".

**C30. Is documentation anti-Agile?**
- **Answer:** No. The Agile Manifesto values working software *more*, not documentation *never*. Document what is costly to rediscover: rules, calculations, compliance and decisions.
- **Example:** A one-page refund calculation with worked examples saves hours of developer questions.
- **FoodFlow:** RCD-02.
- **Avoid:** Defending huge documents nobody reads.

---

## Part G – UAT and QA (20 Questions)

**G1. What's the difference between system testing and UAT?**
- **Answer:**
  - System testing checks the system against the *specification* (done by QA).
  - UAT checks that it supports the *business* in realistic work (done by real users).

  They find different defects.
- **Example:** 184 system test cases didn't catch the missing landmark; a rider in UAT did.
- **FoodFlow:** LL-13; UDEF-02.
- **Avoid:** Calling UAT "the final round of QA".

**G2. What is the BA's role in testing?**
- **Answer:**
  - Make the requirements testable.
  - Review test cases against the ACs.
  - Triage defects (defect, requirement gap or change?).
  - Plan and facilitate UAT.
  - Keep traceability.
  - Write the go/no-go recommendation.
- **Example:** Classifying "per-order GST column" as a change request, not a defect.
- **FoodFlow:** DEF-013 → CHG-09.
- **Avoid:** Saying the BA "just writes UAT scripts".

**G3. What is risk-based testing?**
- **Answer:** Risk = likelihood × impact. Higher-risk areas get more tests, more negative and boundary cases, and run first.
- **Example:** Payments, bills and refunds are Critical; search is Low–Medium.
- **FoodFlow:** FF-TST-001 §4.
- **Avoid:** Spreading testing evenly across everything.

**G4. Severity vs priority?**
- **Answer:** Severity is how badly the defect breaks things (set by QA). Priority is how soon we fix it (a business decision). *Severity describes the bug; priority describes our decision about it.*
- **Example:** A misspelled restaurant name on the Home banner is low severity but high priority.
- **FoodFlow:** FF-TST-001 §13, the four-corners table.
- **Avoid:** Treating them as the same scale.

**G5. How do you write a test case from an acceptance criterion?**
- **Answer:** Given → preconditions and test data; When → steps; Then → expected result. Add negative and boundary cases around each rule value.
- **Example:** COD cap ₹800: test a payable of ₹800 and ₹801. Also test subtotals of ₹800.40 and ₹800.50, because the cap applies to the *rounded* amount.
- **FoodFlow:** TC-PAY-014, TC-PAY-015 (FF-TC-004 boundary value cases).
- **Avoid:** Testing only the happy path.

**G6. What's a requirement gap vs a defect?**
- **Answer:** A defect means the system doesn't do what was specified. A gap means the specification itself was missing or ambiguous. Gaps go back to the BA and the business for a decision.
- **Example:** The restaurant statement net was off by the GST portion of item refunds, because the rule had never been decided.
- **FoodFlow:** DEF-012 (open until Finance answered DQ-20).
- **Avoid:** Making developers guess the fix for a requirement gap.

**G7. Give an example of a critical defect and why it mattered.**
- **Answer:** Explain the business impact first, then the cause, then the prevention.
- **Example:** A late payment-success webhook revived an order that had already auto-failed. That risks food being cooked for a cancelled order and money mismatches. Cause: no state guard on the webhook handler.
- **FoodFlow:** DEF-002 (S1, found and fixed in cycle 1; simulated).
- **Avoid:** Technical detail without the business consequence.

**G8. What are entry and exit criteria?**
- **Answer:** Entry: conditions to start testing (build deployed, data ready, test cases approved). Exit: conditions to stop (coverage, pass rate, no open Critical/High defects). They make "are we done?" objective.
- **Example:** Exit criteria not fully met; the report says so openly and sets conditions.
- **FoodFlow:** FF-TST-001 §11; FF-TER-001 §5.
- **Avoid:** Quietly lowering the bar to hit a date.

**G9. What is a conditional go?**
- **Answer:** Proceeding with named conditions, each with an owner and a deadline, and a clear consequence if a condition isn't met.
- **Example:** Conditional go to UAT with 4 conditions (DEF-012 fix, tax rates, Home-load variance decision, untested Must ACs covered in UAT).
- **FoodFlow:** FF-TER-001 §1.
- **Avoid:** Conditions with no owner, so they're forgotten.

**G10. What's regression testing, and how do you choose the scope?**
- **Answer:** Re-checking that changes haven't broken what worked. Scope it by risk and by traceability: the cases that share the changed rule.
- **Example:** After a fix: retest the failed case, the scenario's P1 cases, and every case sharing the same rule.
- **FoodFlow:** FF-TST-001 §10; FF-RGC-001.
- **Avoid:** "Run everything" or "run nothing".

**G11. How do you plan UAT?**
- **Answer:**
  - Who: real users of every role.
  - What: business scenarios, not system functions.
  - Where: the users' own devices.
  - Data: realistic.
  - Expected results: agreed in advance.
  - Defect process: in place.
  - Sign-off criteria: defined.
- **Example:** 5 customers, 3 restaurants, 5 riders and the Ops, Support and Finance leads; 46 cases over 3 days.
- **FoodFlow:** FF-UATP-001; FF-UCR-001 §1 (simulated sessions).
- **Avoid:** Using QA testers as stand-in users.

**G12. Why was a UAT case blocked, and what did you do?**
- **Answer:** A case is blocked when the business hasn't decided the expected result. You can't accept what hasn't been defined. Escalate the decision with options and a recommendation.
- **Example:** Who pays when a COD rider's cash is short, and who bears food cost for grace-period cancellations.
- **FoodFlow:** UAT-36, UAT-43 blocked on D-14 and D-16; FF-UCR-001 §8.
- **Avoid:** Marking blocked cases as passed.

**G13. How do you handle disagreement between users during UAT?**
- **Answer:** Record both positions, link them to rules and objectives, bring evidence, and escalate to the decision owner with a recommendation. Sometimes evidence resolves it without escalation.
- **Example:** Riders asked for Hindi now. All 5 completed every task in English after orientation, so it was kept in R1.1.
- **FoodFlow:** DIS-03 (FF-UCR-001 §7).
- **Avoid:** Picking the loudest side.

**G14. What did UAT teach you about test design?**
- **Answer:** Test the way users really work: their own device, across time, and through the next step after the screen.
- **Example:** A sleeping tablet stopped alerts. Amounts were exported as text. A filter reset on every refresh. A UTC date was printed on night orders.
- **FoodFlow:** The lessons table in FF-UDL-001 (UDEF-01, 03, 04, 05).
- **Avoid:** Assuming system tests made UAT a formality.

**G15. What is a UAT sign-off, and who gives it?**
- **Answer:** The business owner's formal acceptance that the product supports the business well enough to go live. The BA recommends; the business owner decides.
- **Example:** Conditional sign-off: D-14, D-16 and OI-02 decided, and UAT-36/43 re-run before deployment.
- **FoodFlow:** FF-USO-001 (simulated approval).
- **Avoid:** The BA signing on the business's behalf. (In this case study the learner did, and it's labelled: LL-16.)

**G16. How do you decide whether to defer a defect?**
- **Answer:** Defer only if it doesn't affect money, legal output, safety or core flow, a workaround exists, and the business owner accepts it explicitly.
- **Example:** The typo "Recieved" and the one-decimal earnings format were deferred to hypercare.
- **FoodFlow:** UDEF-06, 07, 08; residual risk in FF-UCR-001 §8.
- **Avoid:** Deferring Critical defects to hit a date.

**G17. How do you handle an NFR that misses its target?**
- **Answer:** Quantify the gap, describe its user impact, and give options (accept and monitor, or delay). The business owner decides.
- **Example:** Home screen p90 was 2.2 s against a 2.0 s target. Option A: accept for the pilot, monitor real users, fix in hypercare.
- **FoodFlow:** OI-02.
- **Avoid:** Calling it "basically passed".

**G18. What happens when you don't have enough testers?**
- **Answer:** Prioritise by risk, drop the lowest-risk cases explicitly, and cover any dropped Must criteria elsewhere. Then record the decision.
- **Example:** A 3-day contract tester was never approved, so 7 P3 cases weren't run. The 3 Must ACs they covered moved into UAT week.
- **FoodFlow:** LL-04; OI-07.
- **Avoid:** Silently skipping tests.

**G19. What metrics do you report from testing?**
- **Answer:** Executed %, pass %, first-run pass rate, defects by severity and status, requirement coverage, and open risks against the exit criteria. Always add an interpretation.
- **Example:** 184 of 192 executed (96 %), first-run pass rate 87 %, final 97 %; 22 real issues; 1 High still open.
- **FoodFlow:** FF-TER-001 §1 (simulated results).
- **Avoid:** Reporting only the pass rate.

**G20. Did anything go wrong after go-live despite testing?**
- **Answer:** Be honest and specific. Explain how you detected it, how you fixed it, and what you'd change.
- **Example:** The tablet-sleep risk was accepted with a mitigation, but battery saver overrode it on day 1. Business alerts caught it.
- **FoodFlow:** LL-10, LL-11 (simulated hypercare).
- **Avoid:** "Nothing went wrong."
