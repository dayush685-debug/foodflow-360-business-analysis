# UAT Strategy – FoodFlow R1.0 Pilot

| Document Control | |
|---|---|
| Document ID | FF-UATS-001 |
| Version | 1.0 – Approved at Gate 10 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops – UAT business owner), Priya Nair (Finance), Meera Joshi (Support), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Written | 15-Dec-2026 (project calendar: prepared 17–19 Feb 2027, during system test) |
| Status | **Approved – Gate 10** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-TST-001 (test strategy, UAT level), FF-BRD-001 §9 (business acceptance criteria), FF-SUCCESS-001 (PSC-05, PSC-09), FF-UCR-001 (Gate 9 conditions) |

> This strategy is **[ACTUAL]** BA work: it is a plan. The UAT it describes is **[SIMULATED]**. No session took place and no real user took part.

## 1. Purpose of UAT
System testing (Phase 9) answered *"does the system do what the specification says?"*. UAT answers a different question, owned by the business:

> **"Can our real customers, restaurants, riders and staff do their real work with this release, well enough that we are willing to launch the pilot?"**

That is why UAT is run by the **users**, written in the **users' language**, and judged against the **BRD business acceptance criteria** (FF-BRD-001 §9), not against test-case steps.

| | System test (Phase 9) | UAT (Phase 10) |
|---|---|---|
| Question | Built right? (verification) | Right thing, fit for use? (validation) |
| Run by | QA, developers in pair-testing | Business users and panels; BA facilitates; QA supports |
| Source of expected results | Acceptance criteria, rules, interaction spec | BRD business acceptance criteria and the user's own goal |
| Data and devices | Seeded data TD-1, test devices, fast timers | Users' own phones and tablets, realistic Indore data, **real** timers |
| Coverage aim | Every Must AC and rule, boundaries | Every Must business requirement, end-to-end, through the user's eyes |
| Outcome | Exit report and conditional go (Gate 9) | Business sign-off (Gate 10) |

## 2. Scope
**In scope:** the 21 Must business requirements delivered in R1.0 (BR-01..08, BR-11..13, BR-17..20, BR-22..27) and project success criteria PSC-05 (end-to-end prepaid and COD orders by the business panel) and PSC-09 (KPIs measurable from day 1).

**Also in UAT week (by QA, not users):** the four Gate 9 conditions (FF-UCR-001 §5) – DEF-012 retest, invoice tests with approved tax rates, the 3 Must criteria left untested by dropped P3 cases, and the Home-load decision.

**Out of scope:**
| Item | Why | Where it is covered |
|---|---|---|
| Boundary and negative cases already proven | UAT does not repeat system test | FF-TER-001 |
| Performance and security | Needs tools and load, not users | FF-TER-001 §6 (NFR runs) |
| Should/Could items deferred to R1.1 (BR-09, 10, 14, 15, 16, 21, 31) and Won't items | Not in this release | Participants' requests logged as *Planned – R1.1* or *Out of scope* |
| Legal wording of terms and privacy notice | A legal judgement, not a usability one | BR-27 compliance checklist, signed by the legal advisor (Phase 11 readiness) |

## 3. Approach
1. **Scenario-based, outcome-first.** 17 scenarios (FF-UATSC-001), each a business outcome, broken into 46 cases (FF-UATC-001).
2. **Real people, real setting, real timers.** Restaurants use their own counter tablet as they leave it during service. Riders use their own phones on real roads. The production timer profile is used (3-minute acceptance, 60-second grace, 30-second offer).
3. **Live end-to-end orders across the three panels at once** (Day 1): a customer orders, a restaurant accepts, a rider delivers. Each side sees the effect of the other's action. This is the only way to test hand-offs as the users experience them.
4. **Think-aloud and observe.** The BA and UX designer observe without helping. Help given is recorded, because "needed help" is itself a finding.
5. **Every comment is logged** (FF-UFR-001) and classified afterwards, never argued in the room.
6. **Business owners judge the result.** Ops (Vikram) is the UAT business owner; Finance (Priya) owns money outputs; Support (Meera) owns refunds. QA confirms evidence and retests; the BA classifies and traces.

## 4. Participants
| Group | Who (fictional) | Why these people |
|---|---|---|
| Customers | C1–C5 – the five follow-up interviewees from discovery (FF-MOM-004): student, working parent, retired COD user, young professional, shop owner | Same people who shaped the requirements can tell whether they were met; covers budget phones, COD, large fonts and first-time users |
| Restaurants | RA, RB, RC – the three design-partner restaurants (FF-MOM-002): family restaurant, cloud kitchen, sweets shop | BRD: 3–5 design partners; three very different kitchens and volumes |
| Riders | D1–D5 – the rider panel of 5 (BRD §6, FF-MOM-003) | Includes a Hindi-first rider, a new-to-zone rider and a heavy COD carrier |
| Ops | Vikram Singh (business owner), Pooja (Ops desk) | Run live orders and exceptions |
| Support | Meera Joshi | Refunds and complaints |
| Finance | Priya Nair | Statements, invoices, COD reconciliation |
| Facilitation | Ayush Dubey (BA, lead), Sana Sheikh (UX, observer), Rahul Verma (QA, evidence and retests), Sameer and Divya (developers on call) | – |

**Recruiting and consent [ASSUMPTION]:** participants are recruited by Ops (DEP-11), agree to take part in writing, and register their UAT phone numbers. Only first names or codes appear in UAT records (BRU-40, DPDP).

## 5. Environment and Data
| Item | Value |
|---|---|
| Environment | UAT (separate from QA), production configuration, **real timers**, sandbox payment gateway, real SMS to registered UAT phones only |
| Builds | RC2.1 at start; fixes only for Critical/Major UAT defects (code freeze from 22-Feb), each approved by PO + CTO; QA smoke (RG-01..10) on every new build |
| Data set UD-1 | The three panel restaurants' **real menus and prices**; participants' real (in-zone) addresses with landmarks; Test Rider P/O and Unverified Bites from TD-1 for onboarding checks; sandbox instruments for success, failure and pending; approved tax table once TBD-01 closes |
| Food | Restaurants pack **dummy parcels** for UAT orders so pickup and hand-over happen for real without food cost |

## 6. Severity of UAT Findings: Critical vs Cosmetic
Users describe problems by how they feel ("this is terrible"), not by impact. The BA translates every finding into business impact with one scale, mapped to the system-test scale so one triage rule covers both phases (FF-DPM-001).

| UAT criticality | Test | Examples | Rule for sign-off | Maps to |
|---|---|---|---|---|
| **Critical** | Stops a core business process, or affects money, a legal output, safety or personal data, **and** has no acceptable workaround | Orders missed because the alert stops; wrong invoice date | Must be fixed and retested **before** sign-off | S1–S2 / P1 |
| **Major** | Process works, but only with a significant workaround, or many users are affected | Ops filter lost at every refresh; landmark not shown to riders | Fixed before go-live **or** formally accepted by the Sponsor with a dated plan | S2–S3 / P1–P2 |
| **Minor** | Easy workaround; few users; no money or legal effect | Second tap on Submit shows an error | Hypercare backlog | S3 / P3 |
| **Cosmetic** | No effect on completing the task | Typo; "₹45.0" | Backlog | S4 / P4 |

**Two rules the BA applies:**
1. **Loudness is not severity.** A participant's frustration is recorded word for word, but the criticality comes from the test above. A typo can annoy everyone and still be cosmetic.
2. **Some things are Critical however small they look.** Money, legal outputs (GST invoices), safety and personal data are never Minor or Cosmetic. This is the same override as in system test.

## 7. How Feedback Is Classified
Every item gets one classification (full definitions in FF-UFR-001): **Defect · Requirement gap · Change request · Planned – R1.1 · Out of scope · Decision needed · Works as designed · Training · Positive.**

The most important distinction in UAT is between **"it's broken"** and **"it's not what I want"**:
- If the system contradicts an approved requirement → **defect**.
- If the requirement is silent and the need is clear → **requirement gap**, fixed only if small and safe under the code freeze; the baseline is updated.
- If it works as agreed but the user wants more → **change request**, sent to change control. It does **not** enter R1.0 because a user asked for it in UAT.
- If the business has never decided what should happen → **decision needed**. Neither QA nor the BA decides it; it goes to the decision owner.

## 8. Handling Stakeholder Disagreement
UAT brings groups with opposite interests into one room (restaurants vs customers, riders vs Finance). The BA's job is not to win the argument or to pick a side. It is to get a **good decision from the right person, on time**.

| Step | What the BA does |
|---|---|
| 1. Record both positions in their own words | No paraphrasing that favours one side; both sides read the record |
| 2. Separate position from interest | "Pay us for cancelled food" (position) → "don't lose money on food we started" (interest) |
| 3. Go back to the agreed objective | Which business objective (BO) and rule does this touch? Was it already decided? |
| 4. Bring facts | UAT data, discovery findings, cost estimates – not opinions |
| 5. Build options with impact | At least two options plus a recommendation, each with impact on every group |
| 6. Escalate to the decision owner with a deadline | RACI: commercial policy → Sponsor; money process → Finance; the BA never decides policy |
| 7. Close the loop | Record the decision, update the baseline, tell both groups the outcome and the reason |

If the disagreement can be settled by evidence (for example, "riders can't use the app in English" vs observed task success), the BA settles it with that evidence and does not escalate.

## 9. Entry Criteria
| ID | Criterion | Status at start, 22-Feb [SIMULATED] |
|---|---|---|
| UE1 | Gate 9 approved (conditional go) | Met (Gate 9 approved) |
| UE2 | No open S1; any open S2 has an agreed plan | Met – DEF-012 plan: DQ-20 decision due 22-Feb |
| UE3 | UAT environment on RC2.1, smoke passed, UD-1 loaded | Met |
| UE4 | Participants recruited, briefed and consented (DEP-11) | Met |
| UE5 | UAT cases reviewed by the business owners | Met – Vikram, Priya, Meera, 19-Feb |

## 10. Exit Criteria
| ID | Criterion |
|---|---|
| UX1 | All Critical UAT cases executed |
| UX2 | All executed Critical cases passed |
| UX3 | No open Critical or Major UAT defect without a Sponsor-accepted plan |
| UX4 | Gate 9 conditions closed |
| UX5 | Business owners and panel representatives accept |
| UX6 | Every expected result is defined by an approved rule or decision |

**Sign-off types:** *Full* – all criteria met. *Conditional* – unmet criteria have named conditions, owners and deadlines before go-live, and the Sponsor accepts them. *Rejected* – a Critical issue cannot be resolved in time; go-live moves.

## 11. Roles (RACI summary)
| Activity | BA | Ops (Vikram) | Finance | Support | QA | CTO | Sponsor |
|---|---|---|---|---|---|---|---|
| UAT strategy, plan, cases | **R/A** | C | C | C | C | I | I |
| Run sessions | **R** | A | R | R | S | I | I |
| Classify feedback | **R/A** | C | C | C | C | C | I |
| Fix and retest | I | I | I | I | **R** (retest) | **R/A** (fix) | I |
| Decide undecided policy | C (options) | C | C | C | – | C | **A** |
| Sign-off | R (prepares) | R | R | R | C | C | **A** |

## 12. Risks to UAT
| Risk | Mitigation |
|---|---|
| Only 3 days; fixes compete with go-live preparation | Code freeze; only Critical/Major fixed; QA smoke on each build |
| Panel too small to see peak behaviour | Rely on system-test performance runs; hypercare monitoring in week 1 |
| Participants are polite and under-report problems | Think-aloud, observation, and the question "what would you do on a busy Sunday?" |
| Open decisions (D-14, D-16) make some results impossible to judge | Mark such cases *Blocked – decision*, not Passed; escalate with options |
| Participants ask for new features and expect them now | Explain change control in the briefing; log every request; reply with the outcome |
