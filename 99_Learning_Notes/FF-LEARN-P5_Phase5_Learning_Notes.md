# Phase 5 Learning Notes – Business Process Modelling and User Flows

| Document ID | FF-LEARN-P5 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

## 1. Why Phase 5 Exists
By Phase 4 we know **what** the system must do: 88 FRs, 66 stories and 47 rules. Phase 5 shows **how the work flows**: who does what, in what order, and what happens when it goes wrong. Text requirements hide gaps; diagrams expose them. Drawing the flows found 7 gaps (FF-PM-009) that four phases of text had missed. **That is the main value of modelling.**

## 2. Which Diagram Answers Which Question
| Question | Model | FoodFlow doc |
|---|---|---|
| What does the user feel at each step? Where is the pain? | Journey map | PM-001 |
| How does one order move across all parties? | Swimlane + sequence diagram | PM-002 |
| What changes from today's process? | AS-IS / TO-BE flowchart | PM-003 |
| What is the step-by-step logic of one use case, including branches? | Activity diagram | PM-004 |
| Who uses the system for what? What is in scope? | Use case diagram | PM-005 |
| What happens when things fail, and who pays? | Exception flows | PM-006 |
| How do the business processes fit together, and who owns them? | BPMN / process architecture | PM-007 |
| Which screens exist and how do users move between them? | Screen flow | PM-008 |

**Rule of thumb:** choose the diagram for the audience. Executives get journeys and L0/L1 architecture. Ops and Finance get BPMN with lanes. Developers get activity, sequence and state diagrams. UX gets screen flows.

## 3. Key Concepts in Plain Words
- **Swimlane:** one row per actor. Every arrow that crosses a lane is a **hand-off**, and hand-offs are where delays and blame happen. Count them and minimise them.
- **AS-IS vs TO-BE:** draw today's process first, even when today is WhatsApp and phone calls. Without AS-IS, you cannot prove the TO-BE is better.
- **include vs extend:** *include* is always part of the use case (placing an order always includes reviewing the bill). *Extend* is optional (a promo code extends checkout).
- **BPMN gateways:** XOR means exactly one path is taken. AND means all paths are taken in parallel. Every XOR needs **all** outcomes drawn, and missing branches are the classic gap.
- **Timer events:** every wait needs a timeout. "The restaurant accepts the order", but what if it doesn't? That is how the 180-second rule exists.
- **Exception = cost question.** For each failure, ask: who detects it, who owns it, what is the customer told, **who pays**, and how is it measured?
- **Process architecture (L0/L1/L2):** a map of processes. Without it, a team draws 40 unrelated flowcharts.

## 4. Junior BA Mistakes (and what we did instead)
| Mistake | Better practice used here |
|---|---|
| Drawing only the happy path | 8 exception flows, each with cost bearer and test hooks |
| One giant diagram with everything | Layered: L0 → L1 → L2, one question per diagram |
| Diagrams that disagree with the requirements | Rule and story IDs cross-checked against BRC and US (we corrected wrong IDs in PM-007 and PM-008 before submitting) |
| Finding gaps and quietly fixing the code later | Gaps logged (FF-PM-009), baseline documents versioned, new scope routed to a CR (CRC-02) |
| Diagrams as pictures only | Diagrams as text (Mermaid) under version control, syntax-checked by a parser |
| Pretending a workshop happened | The walkthrough is labelled SIMULATED, and the gaps are labelled as actual modelling findings |

## 5. Interview Questions and Model Answers
1. **What is the difference between a flowchart, an activity diagram and BPMN?**
   A flowchart is informal logic. An activity diagram is UML and focuses on one use case's system behaviour, including parallel flows. BPMN is a business process standard with pools, lanes, events and gateways for end-to-end processes across organisations. I pick based on the audience.
2. **How do you validate a process model?**
   I walk it with the people who do the work and ask, at each step, what happens next, who does it and what if it fails. I check that every decision has all its outcomes, every wait has a timeout, every hand-off has a notification and every cost has an owner.
3. **Tell me about a gap you found through modelling.**
   Drawing customer cancellation showed that a restaurant that has already started cooking was told only by a silent status change. We added a repeating alert to the notification spec and an acceptance criterion. It was a small fix, but in production it would have meant wasted food and angry kitchens.
4. **Process modelling found new requirements after the SRS was signed. What do you do?**
   I classify each one. Clarifications of approved behaviour update the baseline with a new version and are approved at the next gate. Genuinely new scope becomes a change request with impact analysis, like CRC-02 for address edits.
5. **Why do journey maps include emotions?**
   Requirements tell you what the system does, but emotions show where users abandon or complain. The lowest emotional points (waiting with no information, surprise charges) became our design principles.
6. **What is a hand-off and why does it matter?**
   A hand-off is a transfer of work between actors. Each one adds waiting time and the risk of things being dropped. In AS-IS restaurant intake, orders came by phone and WhatsApp with several hand-offs; TO-BE removes them through the dashboard.
7. **How do exception flows help QA?**
   Each exception defines triggers, timers and boundaries, such as 179 vs 181 seconds or ₹300 vs ₹301. These turn directly into negative and boundary test cases in Phase 8.
8. **When would you use a sequence diagram instead of a swimlane?**
   For system-to-system interactions where timing and messages matter, such as app → backend → payment gateway → webhook. Developers use it to design APIs.

## 6. Exercises
1. Draw the AS-IS process for ordering food by phone from your local restaurant. Count the hand-offs.
2. For EX-03 (no rider), calculate the cost to FoodFlow of a ₹400 order cancelled under BRU-25. Who else is affected?
3. Add one exception we have not modelled: "the restaurant marks food ready, but the rider picks up the wrong order." Define detection, owner, customer message, cost bearer and test hooks.
4. Convert FF-PM-007 §4 into true BPMN in draw.io using the BPMN 2.0 shape library.
