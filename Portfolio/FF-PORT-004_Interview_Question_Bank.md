# Master BA Interview Preparation Package – Index and Core 30 Questions

| Document Control | |
|---|---|
| Document ID | FF-PORT-004 |
| Version | 2.1 – deep-audit corrections, 24-Dec-2026: honesty line, RTM answer (QI-01, 26). Before that: v2.0 |
| Author | Ayush Dubey |
| Written | 15-Dec-2026 (v1.0); 15-Dec-2026 (v2.0) |
| Status | Final – self-prepared; not reviewed by a practising BA yet (see FF-MENTOR-REVIEW-001) |

| Version | Change |
|---|---|
| 1.0 | 30 questions answered with FoodFlow evidence |
| 2.1 | Honesty line and RTM answer corrected after FF-DEEP-AUDIT-001 |
| 2.0 | Became the master index for the full package: 270 questions in Parts A–J, 8 practical exercises with model answers, and a study plan. The original 30 are kept below as the "core 30" quick-fire set. Objectives count corrected (7 → 8, BO-07 is split into 07a and 07b). |

> **Standing line for any "was this real?" question:** "The company and stakeholders were fictional and the outcomes were simulated. The documents are real, I produced them with AI assistance, and the repository labels which is which."

## 1. Package Contents

Every question in Parts A–J has four parts:
- **Answer:** the reasoning, not just a definition.
- **Example:** a real-world example.
- **FoodFlow:** where to show it in the case study.
- **Avoid:** mistakes to avoid.

| Part | Topic | Questions | File |
|---|---|---|---|
| A | BA fundamentals | 50 | [FF-PORT-004A](Interview_Preparation/FF-PORT-004A_BA_Fundamentals.md) |
| B | BRD and SRS | 30 | [FF-PORT-004B](Interview_Preparation/FF-PORT-004B_BRD_SRS_and_Requirement_Gathering.md) |
| C | Agile and Scrum | 30 | [FF-PORT-004C](Interview_Preparation/FF-PORT-004C_Agile_Scrum_and_UAT_QA.md) |
| D | SQL and data analysis (queries run on a practice database) | 30 | [FF-PORT-004D](Interview_Preparation/FF-PORT-004D_SQL_and_Data_Analysis.md) |
| E | Scenario-based | 30 | [FF-PORT-004E](Interview_Preparation/FF-PORT-004E_Scenarios_and_Stakeholder_Management.md) |
| F | Stakeholder management | 20 | [FF-PORT-004E](Interview_Preparation/FF-PORT-004E_Scenarios_and_Stakeholder_Management.md) |
| G | UAT and QA | 20 | [FF-PORT-004C](Interview_Preparation/FF-PORT-004C_Agile_Scrum_and_UAT_QA.md) |
| H | Requirement gathering | 20 | [FF-PORT-004B](Interview_Preparation/FF-PORT-004B_BRD_SRS_and_Requirement_Gathering.md) |
| I | FoodFlow practical | 20 | [FF-PORT-004I](Interview_Preparation/FF-PORT-004I_FoodFlow_Practical_and_Challenge_Questions.md) |
| J | Difficult and challenge questions | 20 | [FF-PORT-004I](Interview_Preparation/FF-PORT-004I_FoodFlow_Practical_and_Challenge_Questions.md) |
| – | Practical exercises (8, with model answers) | – | [FF-PORT-004X](Interview_Preparation/FF-PORT-004X_Practical_Exercises.md) |
| – | SQL practice database (synthetic) | – | [foodflow_practice.sql](Interview_Preparation/sql/foodflow_practice.sql) |
| – | Core 30 quick-fire answers | 30 | Section 3 below |

## 2. Study Plan (suggested: 2 weeks, about 1 hour a day)

| Days | Focus | How to practise |
|---|---|---|
| 1–2 | Part I + Part J | Say the answers aloud with the documents open. Record yourself once. |
| 3–4 | Parts A and B | Cover the answer, explain in your own words, then compare. |
| 5 | Part H + exercises 1–2 | Write the user stories and ACs before reading the model answers. |
| 6–7 | Parts C and G + exercises 3, 7 | Rebuild one RTM row and five test cases from scratch. |
| 8 | Part D | Load the SQL practice file into SQLite and run every query yourself. |
| 9–10 | Parts E and F + exercises 4–6, 8 | Answer each scenario with clarify → options → recommend → who decides. |
| 11–12 | Mock interview | Ask a friend to pick 15 random questions, including 5 from Part J. |
| 13–14 | Gaps | Revisit whatever you hesitated on. Check FF-PORT-006 for skill gaps. |

**Before each interview:** the 60-second pitch (FF-PORT-005 §A), the answer checklist at the end of this document, and the standing honesty line above.

---

## 3. Core 30 – Quick-Fire Answers (v1.0, unchanged except the objectives count)

**How to use this:** each answer follows the same pattern. First the principle in one sentence, then a FoodFlow example with its document ID, then what you would do differently in a real setting. Interviewers trust specifics. They also trust you more when you say what was simulated, not less.

### Core 1–15 – Technical BA Questions

**1. What's the difference between a BRD and an SRS?**
A BRD says what the *business* needs and why: objectives, scope, business requirements and rules, stakeholders. An SRS says what the *system* must do to meet those needs: functional and non-functional requirements, use cases and interfaces.
*In FoodFlow:* the BRD has 31 business requirements traced to 8 objectives. The SRS breaks them into 88 functional and 38 non-functional requirements. For example, BR-18 (prep-time-aware assignment) became FR-DSP-01.

**2. How do you write a good user story and acceptance criteria?**
The story format is: role, need, benefit. It should be small enough for one sprint and valuable on its own (INVEST). Acceptance criteria use Given/When/Then with concrete values, so a tester can check them without asking.
*Example:* AC-045-01 says "Given accepted at 19:00, prep 20 min, travel 6 min, then the search starts at 19:12 ± 1 min". It does not say "dispatch should be timely".

**3. Functional vs non-functional requirements: give examples.**
A functional requirement describes a behaviour, such as "a customer can cancel within the grace window". A non-functional requirement describes a quality, and it must be measurable, such as "key customer screens load in ≤ 2.0 s (p90) on 4G" (NFR-PERF-01). FoodFlow's 38 NFRs cover 17 categories, including performance, availability, privacy (DPDP), security and observability.

**4. What is a business rule, and why keep it separate from requirements?**
A rule is a policy the business can change, such as "COD only up to ₹800". I kept 49 rules in a catalogue. Each has a type, a named parameter (for example `dispatch.buffer_min`), an owner and linked stories. Ops can then change a value without a new release, and a scalability objective ("new zone = configuration only") becomes testable.

**5. How do you prioritise requirements?**
I use MoSCoW, backed by evidence of value and a capacity check. "Must" means the pilot fails without it.
*In FoodFlow:* the Must stories totalled 204 points against about 144 points of capacity. I didn't relabel Musts as Shoulds to make the numbers fit. I took the gap to the Sponsor as decision D-13, with costed options.

**6. What is an RTM and how do you keep it current?**
It links each objective → business requirement → functional requirement → story → design → sprint → test → UAT, so you can answer "why does this exist?" and "is it tested?".
*In FoodFlow:* a script builds the RTM from the source documents, so a change to a story reaches every count. System tests cover 52/52 Must stories and 123 of 124 Must criteria. *Honest addition:* an audit later found links that existed but pointed to the wrong requirement. A matrix proves a link is there, not that it is right.

**7. Which elicitation techniques would you use, and when?**
- **Interviews:** to understand depth and motivations.
- **Surveys:** for breadth, such as customer fee sensitivity.
- **Observation or contextual inquiry:** for a restaurant at dinner peak.
- **Timed measurement:** rider waits.
- **Workshops:** to agree business rules across Ops, Finance and Support.
- **Document analysis and competitor research.**

*Honesty note:* in FoodFlow these were simulated. There were 3 restaurant interviews, against 8–10 planned, so I labelled those findings low-confidence.

**8. How do you write a SMART objective from a vague goal?**
Ask what "better" means, how it's measured, by when, and from what baseline.
*Example:* "Improve satisfaction" became BO-06: rating ≥ 4.2 and ≥ 25 % repeat customers within 30 days, measured at week 8. With no baseline, the targets were labelled as assumptions and set to be recalibrated at week 4.

**9. AS-IS vs TO-BE process modelling: why do both?**
The AS-IS shows where the pain and waste are. The TO-BE shows how the new process removes them. Comparing them shows which requirements matter.
*In FoodFlow:* the AS-IS rider journey showed unpaid waiting at the restaurant. The TO-BE moved the dispatch start to "food-ready time − travel − buffer".

**10. What is a use case, and how is it different from a user story?**
A use case describes the full interaction between an actor and the system, including alternative and exception flows. A user story is a small slice of value for planning.
*In FoodFlow:* 12 use cases (for example UC-05 Assign a rider) each group several stories, and they made exception paths visible.

**11. How do you design test cases from requirements?**
- One or more tests per acceptance criterion.
- Negative tests for each rule violation.
- Boundary tests at each rule parameter.
- Dedicated tests for money and concurrency.

*In FoodFlow:* 192 cases (87 positive, 62 negative, 43 boundary), including 55 money tests and a race condition where two riders accept within 100 ms.

**12. What's the difference between system testing and UAT?**
System testing asks: does the system meet the specification? It is run by QA. UAT asks: can the business do its job with it? It is run by real users on real tasks.
*In the simulated UAT:* a rider couldn't find the landmark, a gap that 192 system test cases missed. That became AC-039-05.

**13. Severity vs priority?**
Severity is the impact on the system or business. Priority is how soon to fix it. A cosmetic typo on the payment screen can be low severity but high priority. A crash in a rarely used admin report can be high severity but lower priority. FoodFlow's defect prioritisation matrix (FF-DPM-001) makes this an agreed rule, not a debate.

**14. What does a BA do during deployment and hypercare?**
Before launch:
- define go/no-go criteria;
- write the release notes and user manual;
- check business readiness (payout procedures, support scripts).

After launch:
- **read every ticket as evidence about a requirement.**

*Example:* ticket TKT-019 revealed there was no late-delivery compensation rule. That became decision D-19.

**15. How do you measure whether a project succeeded?**
Separate *project* success from *product* success. Project success means scope, time, cost and quality against the baseline, judged at closure. Product success means the business KPIs, judged over their own windows.
*In FoodFlow:* the project was on time and on budget, but the Should-story target was missed. I did not claim the business objectives were met after 7 days.

---

### Core 16–30 – Scenario Questions

**16. The Sponsor wants a new feature two weeks before launch. What do you do?**
- Don't say no; log it as a change request.
- Assess it: objective impact, effort, risk to the timeline, workaround, and the cost of adding it now versus later.
- Give a recommendation and let the Sponsor decide.

*In FoodFlow:* CHG-04 (scheduled orders) would have changed dispatch logic still being built. It was parked for Phase 2 with a trigger to reopen it: if ≥ 5 % of support contacts ask for it.

**17. Two stakeholders disagree on a requirement. How do you resolve it?**
Bring it back to the objective and the evidence, and make the trade-off visible: who bears which cost. Escalate with options if it can't be agreed.
*Example:* who pays for food when a customer cancels within the grace period (Ops/Finance against Support). It became decision D-16, with costed options; the Sponsor chose to have FoodFlow bear it during the pilot and track the cost.

**18. Developers say a requirement is ambiguous mid-sprint.**
- Answer it within 24 hours in a clarification log, with the decision and its source.
- If the answer changes a rule or acceptance criterion, update the baseline through change control.

*In FoodFlow:* 25 clarifications, all answered; three of them became clarified rules (BRU-08, 30, 48).

**19. The team's velocity looks fine, but you suspect the scope won't fit.**
Velocity is an input; what matters is whether the remaining work fits the remaining capacity.
*In FoodFlow:* velocity was 87 % of plan and passed the trigger, but there was a 33-point gap. My decision paper (D-15) offered simplifications plus a contractor extension, and introduced an outcome-based trigger.

**20. A key decision-maker isn't making a decision you need.**
Write the request with what is needed, by when, why (which build or test step it blocks), the options, your recommendation and **the default if no decision is made**.
*In FoodFlow:* D-17 lapsed because it had no default. D-18, written with a default, was decided.

**21. You find an error in a document that's already been approved.**
- Don't silently fix it.
- Raise it, assess the impact, correct it through a new version with a change note, and tell the approvers.

*In FoodFlow (real):* re-running a generator changed approved documents. I restored the approved versions and pinned the generators to the approved baseline (LL-07).

**22. UAT users raise 30 pieces of feedback. How do you handle it?**
Sort every item into a category:
- positive;
- defect or gap against an agreed criterion;
- change request (new scope);
- already-decided scope (explain the decision);
- decision needed (escalate).

Only defects block sign-off, and severity follows the agreed rubric.

**23. UAT can't finish because the business hasn't decided the expected result.**
- Mark those cases **blocked**, not failed, and state the decision that blocks each one.
- Make that decision a condition of sign-off, with a date.

*In FoodFlow:* 2 UAT cases were blocked by D-14 and D-16, so the sign-off was conditional on the decisions plus a 1-hour re-run.

**24. The go-live checklist is 95 % green. Do you recommend go?**
It depends on what the 5 % is. Use pre-agreed go/no-go criteria: "blocking" items are defined in advance, and each amber item needs a mitigation and an owner. Also define rollback triggers before launch.
*In FoodFlow:* 54 checks, 0 blocking open; 4 amber readiness dimensions, each mitigated.

**25. The week-1 numbers look great and the CEO wants to announce success.**
Separate what we know from what we don't yet know.

What we can say:
- we launched on time and on budget;
- the early signals are positive.

What we can't say yet:
- whether the objectives are met, which is judged at week 8 and month 6;
- the effect of early adopters, who tend to rate higher.

Offer the statement you *can* make with confidence.

**26. After launch, one KPI is badly off target. What do you do?**
First check whether the data and definition are right. Then find the cause; don't just push harder on the KPI.
*In FoodFlow (simulated):* rider wait was 9.5 min against ≤ 8 because restaurants marked food ready late. The response was prep-time accuracy and decision D-09, not more riders.

**27. Marketing wants promo codes in the next release. The data says otherwise.**
Show the constraint.
*In FoodFlow (simulated):* only 19 of 42 riders were online at dinner peak, so more demand would worsen the 19:00–21:00 bottleneck. I re-ranked R1.1 to fix supply first and moved promo codes to R1.2, explaining why.

**28. How would you handle a stakeholder who keeps adding "small" requests informally?**
Log each one in a scope creep register, even if it is small, and redirect it to change control. Small items add up, and an unlogged change can't be tested or traced.
*In FoodFlow:* scope creep items SC-01..06 were each redirected; change control added 0 points to the launch scope.

**29. You join a project and the requirements are poorly documented. Where do you start?**
- Find the objective and the decision-maker.
- Inventory what exists.
- Build a minimal traceability skeleton from the objectives to the current backlog.
- Find the gaps that matter most: money flows, compliance, exception paths.
- Start an open-items log and review it at every checkpoint.

**30. What's the biggest mistake you made in this project, and what did you learn?**
*Real answer:* I let the SRS open-items log go unreviewed after Gate 4. One rule value (the restaurant penalty) was still undecided the day before launch. I only caught it because a script generated the parameter table from the rules catalogue. Now I make the open-items log a fixed agenda item at every gate, and I don't trust any hand-typed count.

---

## 4. Answer Checklist
Before an interview, make sure you can answer each of these without notes:
- [ ] The problem in one sentence, and the positioning change (D-12)
- [ ] One full trace: BO-03 → … → KPI-06
- [ ] One decision paper: D-13, D-15 or D-18
- [ ] One change request you didn't let in: CHG-04
- [ ] One UAT lesson: the landmark, AC-039-05
- [ ] One real mistake: LL-01 or LL-06
- [ ] The honesty line about what was simulated
