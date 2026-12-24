# Phase 7 Learning Notes – Development Support and Requirement Management

| Document ID | FF-LEARN-P7 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

## 1. How a BA Works with Developers
During development the BA is the team's **requirements bridge**. Not a messenger: a decision facilitator.

| Moment | What the BA does | FoodFlow example |
|---|---|---|
| Before the sprint | Brings stories to Ready: ACs, screens, rules, open questions logged | DoR in FF-SPP-001 §1.1 |
| Sprint planning | Explains the *why* behind each story, so developers make good small decisions alone | Sprint goals tied to the order flow |
| During the sprint | Answers questions within a day; finds the right decision-maker when it isn't the BA's call | DQ-02 needed Finance; DQ-03 needed Ops |
| When answers need depth | Writes worked examples rather than paragraphs | RCD-01 timelines, RCD-02 money examples |
| Sprint review | Builds the demo script from the ACs; records acceptance and feedback | FF-SRN-001 §2 |
| Always | Keeps the RTM, backlog and registers current, so the documents match reality | RTM v2.0 |

**What developers value most from a BA:** fast, written, unambiguous answers with examples, and protection from people asking them for things directly.

## 2. Handling Conflicting Requirements
1. **Detect:** conflicts show up as developer questions (DQ-17: AC wording vs the design spec), as rule overlaps (FB-07: login OTP vs delivery OTP) or as stakeholder disagreement (Finance blocking rider payouts vs fairness, D-14).
2. **Classify:** is it a *wording* conflict (one source is simply newer), a *rule* conflict (two valid rules overlap) or a *goal* conflict (stakeholders want different outcomes)?
3. **Resolve at the right level:**
   - Wording: the later approved source wins. Fix the older one and record it (DQ-17).
   - Rule: the rule owner decides, and the catalogue gets a new version (BRU-19 v1.2).
   - Goal: lay out options with impact and a recommendation; the Sponsor decides (D-14, D-16).
4. **Record** the decision where the next person will look: AC, BRC or the decision log.

## 3. Managing Changing Stakeholder Expectations
- **Make the trade-off visible.** "Yes, and here's what moves out" works better than "no". CHG-04 (scheduled orders) was rejected with a reason and a trigger for reconsidering it.
- **Show progress against the goal, not activity.** Sprint reviews demo against ACs, so stakeholders see real progress and real gaps.
- **Escalate early with numbers.** The D-15 paper was raised the day the forecast showed a 33-point gap, three weeks before launch, not on launch week.
- **Give every request a home.** Change register, scope creep register, R1.1 backlog and Phase 2 list. A stakeholder who sees their idea recorded with a decision rarely pushes it through the side door.

## 4. Evaluating Change Requests
Use the same criteria every time (FF-CHG-001 §1): **value** (which objective?), **urgency**, **effort**, **risk** and **capacity** (what gets swapped out?). Then apply a stated decision rule. Ours: R1.0 accepts only launch-blocking changes with a swap, or configuration-only changes.

Good examples from this phase:
- **CHG-05** (twice-weekly payouts): approved because it is configuration only. That was possible because the rule had been made configurable in Phase 4.
- **CHG-01** (referral): no pilot objective covers acquisition. A change that serves no stated objective is hard to justify, however attractive it sounds.

## 5. Maintaining Traceability
- Keep **one source of truth** and generate views from it. RTM v2.0, the backlog and the rules checklist are generated from the approved stories, screens and rules, so they can't drift apart.
- **Version, don't overwrite.** RTM v1.1 (the Gate 4 baseline) is kept; v2.0 adds design and sprint columns.
- **Check both directions mechanically.** The rules check found 22 rules not cited by ID. Manual review showed 6 had no acceptance criterion at all, and those are now added (AC v1.3). Without the check they would have reached production untested.

## 6. What Phase 7 Taught (findings from this phase)
| Finding | Lesson |
|---|---|
| Velocity trigger passed, but the forecast gap was 33 points | A trigger should test the forecast gap, not velocity alone |
| The trigger's basis (core plan vs total commitment) was ambiguous | Every threshold needs its basis stated |
| 6 business rules had no acceptance criterion | Cite rule IDs in ACs, and check coverage automatically |
| A D-15 simplification would have broken AC-016-01 | Any change proposal must list the ACs it affects |
| ID clash: CR (compliance) vs change requests | Agree ID schemes at project start |
| Mental arithmetic errors (count of 16 vs 13) | Let scripts produce the numbers you publish |

## 7. Junior Mistakes
| Mistake | Better practice |
|---|---|
| Answering developer questions only in chat | Log every answer (FF-DCL-001) |
| Saying yes to "small" requests | Every request goes into the register; scope creep is tracked |
| Hiding bad news until the deadline | Forecast after every sprint and escalate with options |
| Updating the code's behaviour but not the documents | AC, BRC and RTM are updated in the same week, with versions |
| Treating the RTM as a Phase 4 artefact | Keep it live through design, build and test |

## 8. Interview Questions and Model Answers
1. **How do you support developers during a sprint?** By making stories ready before planning, answering questions within a day in a written log, writing worked examples for complex logic, and running the review against the acceptance criteria. I also protect the team from requests that bypass the backlog.
2. **A developer and a stakeholder interpret a requirement differently. What do you do?** Check the approved sources. If one is clearly newer or more specific, it wins and I correct the other. If it's a genuine business choice, the owner decides and I record it with a new version.
3. **What's the difference between a change request and scope creep?** A change request is raised formally, assessed and decided. Scope creep is unrecorded work that enters through the side door. I log both, and I convert creep into a formal request when it has value.
4. **How do you evaluate a change request?** Value against objectives, urgency, effort, risk and what it displaces from capacity, then a consistent decision rule. Configuration-only changes are cheap, which is why we design rules to be configurable.
5. **Your sprint passed its velocity target, but you think the release is at risk. What do you do?** Do the forecast arithmetic, then escalate with options, costs and a recommendation before the deadline, as in the D-15 paper. A passed metric isn't the same as a safe release.
6. **How do you keep the RTM useful during development?** Generate it from the approved stories and design data, add sprint and status columns, keep the gated baseline version, and check coverage in both directions every sprint.
7. **What is a business rules validation checklist?** For each rule: is it implemented in one place, configurable where intended, covered by an acceptance criterion, and testable at its boundaries? Ours found 6 rules with no acceptance criterion.
8. **When do you write a clarification document instead of answering in the log?** When the answer needs many worked cases, typically time, money or concurrency, where a misunderstanding becomes a financial error.

## 9. Exercises
1. Recalculate the D-15 forecast if Sprint 1 had delivered 48 points instead of 54. Which options still close the gap?
2. Write two more rows for RCD-03: the customer reports an issue while the refund for a cancellation is still processing.
3. Evaluate this change request with the CHG-001 criteria: "Show calorie information on menu items."
4. Find one story in FF-PB-001 that you would split if it were estimated at 13 points, and show the split.
