# Phase 9 Learning Notes – QA Validation and Defect Management

| Document ID | FF-LEARN-P9 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

> Everything in Phase 9 is **[SIMULATED]**. In a portfolio or interview, say so: *"I designed a simulated execution to practise triage and reporting."* Presenting simulated results as real is fabrication.

## 1. The BA's Job During Test Execution
| Activity | What it looks like | FoodFlow example |
|---|---|---|
| Answer "what should happen?" | Same day, from the source document | DEF-014: fee at "2.9 km" is correct, because BRU-04 uses road distance |
| Classify issues | Defect, requirement gap, change request, not a defect, environment, duplicate | FF-BTR-001 §4 |
| Set exposure and propose priority | Business impact, not technical drama | DEF-004 P2 → P1 (cash risk) |
| Close requirement gaps fast | Raise a question, get a decision the same day, update the baseline | DQ-24 → AC-039-02 v1.4 within a day |
| Keep the coverage picture | Which requirements are proven, failing or unproven | FF-RCR-001: 114/123 Must criteria verified |
| Tell the truth in the report | Unmet exit criteria are listed, not rounded up | FF-TER-001 §5: X1–X4 not met |

## 2. Defect vs Requirement Gap vs Change Request
Ask three questions in order:
1. **Is there an approved statement of the expected behaviour?** If so, and the system contradicts it → **Defect.** The developer fixes it with no scope debate.
2. **Is the statement missing, ambiguous or contradictory?** → **Requirement gap.** This is the BA's problem first: clarify, get a decision, update the baseline, then build. It is not the developer's fault, so don't log it as their bug in metrics.
3. **Does the system do what was agreed, but someone now wants something else?** → **Change request.** It goes to change control with impact and cost, not into this cycle by default.

Also close the noise: *not a defect* (works as specified), *environment/data* (QA setup), *duplicate*.

**Why it matters:** defect counts are used to judge developer quality. If requirement gaps are counted as defects, developers are blamed for BA work. And change requests disguised as "bugs" are the most common route of scope creep.

## 3. Prioritising by Business Impact
The same technical mistake can have different priorities:
- `≥` vs `>` on the rider **cash limit** → **P1**: money and safety.
- `<` vs `≤` on the **support refund limit** → **P3**: one extra approval.
- `≥` vs `>` on the **delay push** → **P3**: one extra message.

Priority = severity × exposure, plus override rules for money, personal data, legal outputs and UAT blockers (FF-DPM-001).

## 4. Retesting vs Regression
- **Retesting:** does *this fix* work? Re-run the failed case with the same data.
- **Regression:** did the fix *break something else*? Re-run the smoke set plus every path that shares the rule.
- DEF-004 shows why both are needed. The retest passed (automatic offers fixed), but the next cycle found the *same rule* broken in manual assignment. The answer is a shared rule check, plus a regression item listing **every path** that uses the rule (RG-14).

## 5. Reading Metrics Honestly
| Metric | FoodFlow (simulated) | How to read it |
|---|---|---|
| First-run pass rate | 87 % | Normal for a first system test; < 70 % suggests the build was not ready |
| Final pass rate | 97 % of executed | Looks great, but says nothing about *which* 3 % failed: one is a money issue |
| Requirement coverage | 114/123 Must criteria verified | More important than pass rate: what is still *unproven*? |
| Unexpected finding | Dropping 7 "low-risk" P3 cases left 3 Must criteria with no test at all | Cutting tests by priority alone can leave requirements uncovered. Check coverage before cutting. |

## 6. What Phase 9 Taught
1. **Exit criteria are a contract, not a formality.** Four of six were not met. The right answer is a *conditional* recommendation with named conditions, owners and dates, not "pass" or "fail".
2. **Open questions have a cost.** DQ-20 sat open for 17 days and then blocked a P1 money defect. Escalate questions by the date they block work, not by the date they were asked.
3. **Requirement gaps cluster at rule edges** (GPS accuracy, per-refund vs per-customer, refund GST). Phase 7 predicted this.
4. **The undecided D-17 had a real effect.** The plan's fallback dropped P3 cases, and three Must criteria became unproven. A decision that isn't made is still a decision.

## 7. Junior Mistakes
| Mistake | Better |
|---|---|
| Logging every disagreement as a defect | Classify first: gap, CR, not a defect |
| Letting the loudest person set priority | Use the agreed matrix, and record any override with a reason |
| Reporting only the pass rate | Report coverage, open high-impact items and unmet exit criteria |
| Fixing a requirement gap in code without updating the baseline | Update the AC/rule (v1.4) and get it approved, or UAT will test against the old text |
| Closing a defect because "dev says fixed" | Close only after retest evidence |
| Treating a simulated run as evidence | Label it; never present it as real |

## 8. Interview Questions and Model Answers
1. **How do you tell a defect from a requirement issue or a change request?** Is there an approved expected behaviour that's contradicted? That's a defect. Is the requirement silent or ambiguous? A requirement gap: the BA clarifies and updates the baseline. Does it work as agreed, but someone wants different? A change request through change control. Example: GPS accuracy indoors was a gap (DQ-24); a new GST column was a CR (CHG-09).
2. **How do you prioritise defects?** Severity from QA, exposure from the BA, a default from the matrix, then overrides for money, data, legal and UAT blockers. The PO confirms. Example: a cash-limit off-by-one is P1; the same mistake on a delay push is P3.
3. **What do you do when exit criteria aren't met?** Report it plainly, quantify each gap, and propose a conditional decision with owners and dates. The Sponsor decides on the residual risk, not QA or the BA.
4. **Retesting vs regression?** Retesting confirms a fix. Regression checks that nothing else broke. Our reopened defect showed why you need both.
5. **What did testing teach you about the requirements?** Three gaps, all rules silent at their edges. Next time, write boundary examples for each rule during analysis.
6. **A developer says a defect is "as designed". What do you do?** Open the approved source. If the design says so, reclassify (not a defect, or a CR if the business wants a change). If it doesn't, it's a defect or a gap. Settle it on evidence, in triage, the same day.
7. **What would you show a sponsor at the QA gate?** One page: recommendation; conditions; open high-impact items; requirement coverage; exit criteria met and not met; decisions needed from them.

## 9. Exercises
1. Re-triage DEF-018 if the pilot city's users were mostly on high-end phones. Does the priority change?
2. Write the regression items you would add if DEF-012 is fixed by changing the statement formula.
3. Pick DEF-007 and argue that it should be P3. Then argue P2. Which argument uses business impact?
4. Rewrite FF-TER-001 §1 for a CFO in five sentences.
