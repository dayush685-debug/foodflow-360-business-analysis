# Phase 8 Learning Notes – QA Strategy and Test Case Development

| Document ID | FF-LEARN-P8 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

## 1. Why a BA Works on Testing at All
Testing answers one question: *does the product do what the business agreed?* The BA wrote down what was agreed. So the BA is the person best placed to say what "correct" looks like.

| BA contribution | Why QA can't do it alone | FoodFlow example |
|---|---|---|
| Testability review of requirements | A tester can't test "fast" or "fair" | AC-016-03 says "> 60 s → 'Last updated'", not "shows stale data" |
| Expected results from rules | QA would have to guess ₹387 vs ₹386 | RCD-02 worked examples became expected results in TC-CART-004/005 |
| Boundary decisions | Does "within 60 s" include 60.0? | Recorded once in FF-TC-004, not argued per defect |
| Traceability | Proves nothing was forgotten | FF-RTT-001: 123/123 Must criteria have a test |
| Triage: defect vs gap vs change | Needs knowledge of what was approved | FF-DRT-001 §4 decision table |

## 2. The Test Document Family – What Each Is For
| Document | Question it answers | Changes how often |
|---|---|---|
| **Test strategy** | *How* do we test this product and why (levels, risk, environments, criteria)? | Rarely – per product or major release |
| **Test plan** | *What, when, who* for this cycle (schedule, effort, items) | Every release or cycle |
| **Test scenario** | *What situation* do we test? ("Customer cancels an order") | When scope changes |
| **Test case** | *Exactly how*: preconditions, steps, expected result | When requirements change |
| **Traceability matrix** | Is every requirement tested, and does every test have a reason? | Continuously |
| **Defect template / matrix** | How do we report and rank problems consistently? | Rarely |

A useful analogy: the strategy is the *constitution*, the plan is this year's *budget*, the scenarios are the *chapters* and the test cases are the *line items*.

## 3. Writing a Good Test Case
- **One purpose per case.** If the title needs "and", consider splitting it.
- **Preconditions name real data:** "Riya, Rasoi Junction, cart = RCD-02 example A", not "a user with a cart".
- **Expected results are measurable and quote the rule:** "₹387", "COD hidden with 'COD available up to ₹800'", "403". Never "works correctly".
- **Status must be honest:** a case that hasn't run is *Not Run*. A blank Actual Result is not a failure, and it is certainly not a pass.

## 4. Positive, Negative and Boundary – With FoodFlow Examples
| Type | Purpose | Example | Typical share |
|---|---|---|---|
| Positive | Valid input, normal conditions → it works | TC-PAY-001 UPI success | 40–50 % |
| Negative | Invalid, hostile or out-of-order → refused safely | TC-PAY-007 forged webhook; TC-PLT-006 another customer's invoice | 30–35 % |
| Boundary | Just below / at / just above every threshold | COD ₹800 / ₹801; grace 59 / 61 s; geofence 199 / 201 m | 15–25 % |

FoodFlow's mix is 87 / 62 / 43 (45 % / 32 % / 22 %). The negative share is high on purpose: payments and marketplace rules are where attackers, flaky networks and race conditions hurt most.

**Boundary trick:** write the rule as an inequality first. "COD up to ₹800" → `payable ≤ 800` → test 800 (allowed) and 801 (blocked). If you can't write the inequality, the requirement is ambiguous. **Raise a question before you write the test.**

## 5. Severity vs Priority (the classic interview question)
- **Severity** = how badly the bug breaks the system. Set by QA. Fairly objective.
- **Priority** = how soon we fix it. Set by the PO/BA. A business decision.
- *Severity describes the bug; priority describes our decision about the bug.*
- Memorise one example for each corner (FF-TST-001 §13). For instance, a misspelt company name on the GST invoice is **low severity, high priority**, because it's a legal document.

## 6. Risk-Based Testing
You never have time to test everything equally. Rank areas by **likelihood × impact** and spend effort accordingly. On FoodFlow, money (bill, payment, refunds, payouts) and the order state machine got the deepest testing and run first. Discovery and ratings got lighter coverage. In an interview, say: *"We tested by risk, not by screen count."*

## 7. What Phase 8 Taught (findings from this phase)
1. **Coverage checks find real gaps.** The first draft covered all criteria and stories, but the NFR check showed 5 security/reliability NFRs with no test (TLS, encryption at rest, OWASP scan, location interval, offline sync). Five cases were added. *Lesson: trace NFRs too, not just functional criteria.*
2. **Excluding a rule needs a reason that survives review.** BRU-11 (acceptance-rate review) was first excluded as "process", but it drives a flag on the Ops board, so it got TC-ADM-018. Only 3 rules remain excluded, each for a stated reason.
3. **Writing tests surfaces missing requirements.** TC-DSP-015 needed an "offline" threshold that no document defines → DQ-23. Testing 24 h and 90-day rules needs a test clock → DQ-22. This is exactly the Phase 7 lesson ("probe boundaries before the build").
4. **Plan the test effort with arithmetic.** 192 cases ≈ 86 h against ≈ 88 h of capacity leaves no slack. That fact became risk R-22 and a decision for the Sponsor (D-17), rather than a surprise in Week 10.
5. **Cross-check every reference.** Four wrong references were caught while drafting (BO-01, CR-03, UI-03 and an RCD-03 row number). A test document with wrong traceability is worse than none: it gives false confidence.

## 8. Junior Mistakes
| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Expected result "system works as expected" | Nobody can fail it | State the exact value, message or state |
| Only happy-path tests | Most production incidents are negative or edge cases | Negative + boundary for every rule |
| Marking cases "Pass" before running them | Fabricated evidence; career-ending in audits | *Not Run* until executed, with evidence attached |
| Testing on fast timers only | Hides off-by-one at the real threshold | Boundaries on real values (FF-TST-001 §7) |
| Calling every bug "Critical" | Triage loses meaning; developers stop trusting QA | Use the S1–S4 definitions and the matrix |
| Treating a missing requirement as a defect | Developer blamed for a BA gap | Classify as requirement gap (FF-DRT-001 §4) |
| Ignoring NFRs | Performance and security fail at launch | Trace NFRs to tests (FF-RTT-001 §2) |

## 9. Interview Questions and Model Answers
1. **What's the difference between a test scenario and a test case?** A scenario is *what* to test, a business situation. A case is *how*: preconditions, steps, data and expected result. FoodFlow had 39 scenarios and 192 cases.
2. **Severity vs priority, with an example?** See §5. High severity / low priority: an admin zone upload crashes with a 50 MB file (rare, workaround exists). Low severity / high priority: wrong company name on the GST invoice.
3. **How did you decide what to test first?** By risk: likelihood × business impact. Money and the order state machine came first, discovery last. The plan's execution order follows this.
4. **What is boundary value analysis? Give one from your project.** Test at and on either side of each threshold. COD is allowed when payable ≤ ₹800, so ₹800 is offered, ₹801 is hidden, and a subtotal of ₹800.50 rounds to ₹801 and is hidden.
5. **How do you know your tests cover the requirements?** A generated requirement-to-test matrix: 123/123 Must criteria, 52/52 Must stories, 45 testable rules and 15 NFRs each map to at least one test. Any gap fails the build of the document.
6. **What does a BA do during testing?** Clarifies expected behaviour, reviews cases against rules, joins triage, and decides whether an issue is a defect, a requirement gap or a change request. Then prepares UAT.
7. **What are entry and exit criteria?** Agreed conditions to start and finish testing. On FoodFlow, exit includes all P1 cases executed, all money tests passed, zero open Critical/High defects, and every Must criterion with a passed test.
8. **How do you test time-based rules like a 15-minute timeout without waiting all day?** Use a configurable fast-timer profile for flow tests. Run boundary tests on real values, and use a test clock or back-dated data for long windows.
9. **What would you not test, and why?** R1.1 stories, the gateway's internals (we test our integration), and a full external pen test, which was deferred for budget and logged as an accepted risk.
10. **A developer says your expected result is wrong. What do you do?** Check the source: the criterion, the rule or the worked example. If the requirement is clear, it's a defect. If it's ambiguous, it's a requirement gap: clarify, update the baseline, then fix. It's never decided by who argues loudest.

## 10. Exercises
1. Write boundary cases for BRU-09 (pause ≤ 120 min) and BRU-44 (delay alert > 10 min), then compare with TC-ORD-015 and TC-TRK-006.
2. Pick 5 defects from apps you use and classify severity, exposure and priority with FF-DPM-001.
3. Take TC-CAN-002 and turn it into a decision table covering every order state × cancel time.
4. Find one requirement in FF-AC-001 whose expected result you couldn't write precisely. Draft the clarification question.
