# Client Feedback Report – Project Closure

| Document Control | |
|---|---|
| Document ID | FF-CFR-001 |
| Version | 1.0 – Approved at Gate 12 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Karan Malhotra (PM) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: feedback collected 03–05 Mar 2027) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-STK-001 (stakeholders), FF-USR-001 (UAT session), FF-ISR-001, FF-LL-001 |

> ⚠ **[SIMULATED] – NO REAL FEEDBACK WAS COLLECTED.** FoodFlow and its people are fictional. Scores, comments and response counts below are an **illustrative scenario** showing how a BA collects, analyses and responds to closure feedback. The questionnaire design and the analysis method are actual BA work. §7 is the only place for real feedback.

## 1. Why Collect Feedback at Closure
Two separate questions, asked separately so one does not colour the other:
1. **About the product:** is FoodFlow working for the people who use it? (Input to R1.1 and the week-4 review.)
2. **About the project and the BA's work:** how well was the engagement run? (Input to lessons learned and to the next project.)

## 2. Method
| Group | Method | Invited | Responded | Response rate |
|---|---|---|---|---|
| Client leadership (Sponsor, CTO, Ops Head, Finance, Support Lead, PM) | 10-question survey (1–5) + 20-min interview | 6 | 6 | 100 % |
| UAT panel business users (Pooja, D1–D5 riders, RA–RC restaurants) | Short survey via WhatsApp | 9 | 7 | 78 % |
| Live restaurants | Ops phone call, 3 questions | 27 | 12 | 44 % |
| Live riders | WhatsApp poll, 3 questions | 42 | 18 | 43 % |
| Customers | In-app rating + optional comment (FF-KPI-001) | 885 delivered orders | 431 ratings, 96 comments | 49 % |

**Bias warning:** responses from leadership and the UAT panel come from people who were involved and want the project to succeed. Restaurant and rider calls were made by Ops, whom partners may not want to criticise. Customers who rate in week 1 tend to be enthusiasts. The BA reads scores as **direction, not proof**.

## 3. Project and BA Feedback – Client Leadership (n = 6) [SIMULATED]
| # | Statement (1 = strongly disagree, 5 = strongly agree) | Avg | Lowest | Comment theme |
|---|---|---|---|---|
| Q1 | The project delivered what was agreed at the gates | 4.5 | 4 | "Delivered the Musts; Should items all slipped" |
| Q2 | Requirements were clear enough to build and test from | 4.3 | 4 | Acceptance criteria and rules catalogue praised by CTO and QA |
| Q3 | I understood the trade-offs before each decision | 4.2 | 3 | Decision papers clear; Finance wanted cost figures earlier |
| Q4 | Decisions were asked for early enough | **3.2** | 2 | Sponsor: "I was asked; I was slow." Finance: "D-14/D-16 should have been settled in Week 6" |
| Q5 | Changes were controlled without blocking the team | 4.3 | 4 | CHG process seen as fair; Ops felt R1.1 was a "parking lot" |
| Q6 | Testing and UAT gave me confidence to launch | 4.5 | 4 | UAT with real restaurants and riders valued most |
| Q7 | The handover lets us run FoodFlow without the project team | 4.0 | 3 | CTO: payments knowledge still thin (one in-house developer) |
| Q8 | Documentation is useful, not just complete | 3.8 | 3 | User manual and runbooks used daily; Ops: "too many documents to find things in" |
| Q9 | The BA challenged us when it mattered | 4.7 | 4 | Capacity gap (D-13), COD shortfall rule, promo-code priority |
| Q10 | I would work with this BA again | 4.7 | 4 | – |
| | **Overall average** | **4.2** | | |

### Selected comments (fictional people, simulated)
- **Arjun Rao, Sponsor:** "The capacity conversation at Gate 4 was uncomfortable and right. My regret is how long D-14 and D-16 sat with me. Next time, give me a deadline and tell me what happens if I miss it, like you did for D-18."
- **Neha Kapoor, CTO:** "The rules catalogue with parameters saved us at least a sprint. The production config miss (TKT-009) was ours, not the requirements'."
- **Priya Nair, Finance:** "I want money questions on the table in the first month. The settlement GST line (TKT-008) is the kind of thing Finance should have specified."
- **Vikram Singh, Ops:** "The manual is good. But I need a one-page 'what do I do when' card, not 40 pages. And R1.1 must have the KPI dashboard."
- **Meera Joshi, Support:** "We had no rule for late deliveries, so I had to wait for Vikram (TKT-019). Support should be in the rules workshop next time."

## 4. Product Feedback – Users [SIMULATED]
| Group | Question | Result | Top comments |
|---|---|---|---|
| Restaurants (n = 12) | Would you recommend FoodFlow to another restaurant? (0–10) | Avg 7.6; 5 promoters, 6 passives, 1 detractor | + "Cancellations paid fairly" (D-16) · + "Alert never misses now" · − "Want printed KOT" (CHG-03) · − "Riders come too early and wait" |
| Riders (n = 18) | Is the pay on each offer clear before you accept? | Yes 17, No 1 | + "Distance and pay shown, no penalty for declining" · − "Need Hindi" (US-043) · − "Waiting at restaurants is unpaid" (D-09) |
| Riders (n = 18) | Was your first payout correct? | Yes 16, No 2 | Both "No" were COD shortfall cases, one resolved in the rider's favour (TKT-010); 1 bank rejection (TKT-011) |
| Customers (n = 431 ratings) | Average rating | 4.31 / 5 | + "Saw all charges before paying" · + "Refund came back fast" · − "Late at dinner time" · − "Couldn't save my address" (US-003) |

**Product themes ranked by frequency × impact:**
1. **Rider waiting and dinner-peak delays**: restaurants, riders and customers describe the same problem from three sides. → D-09, prep-time accuracy, A-09 (FF-PCR-001 §10).
2. **Language**: Hindi rider app. → R1.1 rank 2.
3. **Transparency works**: fees, rider pay and cancellation rules are praised by every group. This is the positioning the BRD chose (D-12). Protect it.
4. **Restaurant kitchen workflow**: KOT printing, item unavailable in an order. → CHG-03 assessment, US-032 in R1.1.

## 5. Response to Feedback
| Feedback | Response | Where recorded |
|---|---|---|
| Decisions asked for too late (Q4) | Decision deadlines tied to the build date, with a stated default if missed | FF-LL-001 LL-02, LL-04 |
| Ops wants a one-page "what do I do when" card | Quick-reference card added to the R1.1 documentation tasks | FF-MNT-001 §8 (PO) |
| Finance wants money questions early | Finance-owned rule review in Week 2 of any future project | FF-LL-001 LL-14 |
| Support not in the rules workshop | Support in rules workshops; walk through "what do we tell the customer when…" | FF-LL-001 LL-14 |
| R1.1 seen as a parking lot | R1.1 re-ranked with evidence and sized against capacity | FF-MNT-001 §4 |
| Payments knowledge thin | Second in-house developer to pair on the next payments change | FF-MNT-001 §2 |
| Too many documents | The tracker and FF-FDC-001 are the index; the PO gets a "start here" list at handover | FF-FSO-001 §4 |

## 6. What the Feedback Says About the BA
Strengths seen consistently: **challenging assumptions with numbers** (capacity, unit economics, promo priority), **testable acceptance criteria**, **traceability that answered "why does it do this?"**. Development areas: **getting decisions made earlier** (not just asking for them) and **writing less, but more findable**, documentation for operational users.

## 7. Real Feedback
No real client exists, so no real client feedback can be reported. The only real reviewer of this engagement is the learner, whose gate decisions are recorded in the tracker. Space for the learner's own review of the engagement:

| Question | Learner's answer |
|---|---|
| Which deliverable would you show an interviewer first, and why? | *(to be completed by the learner)* |
| Where was the mentor's guidance least useful? | *(to be completed by the learner)* |
| What would you do differently on a real project? | *(to be completed by the learner)* |
