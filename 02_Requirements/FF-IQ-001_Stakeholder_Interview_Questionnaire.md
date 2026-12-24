# Stakeholder Interview Questionnaire & Interview Protocol

| Document Control | |
|---|---|
| Document ID | FF-IQ-001 |
| Version | 1.0 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 (project calendar: Week 2) |
| Status | Final – used in Phase 2 interviews |
| Traces to | Hypotheses PH-01 – PH-06, DH-01 – DH-04 (FF-PS-001) |

---

## 1. Interview Protocol (applies to every session)

| Step | Practice | Why |
|---|---|---|
| 1 | State purpose, duration (30–45 min), and that there are no right answers | Reduces "pleasing the interviewer" bias |
| 2 | Ask consent to take notes / record; explain how data is stored (DPDP Act) | Legal and ethical; builds trust |
| 3 | Start with **past behaviour** ("Tell me about the last time…") before opinions | People predict their future behaviour badly; past behaviour is evidence |
| 4 | Never pitch FoodFlow until the end | Pitching turns discovery into sales and contaminates answers |
| 5 | Follow up with "Why?", "Can you show me?", "What happened next?" | Gets to root causes |
| 6 | Capture verbatim quotes separately from interpretation | Keeps evidence and opinion apart |
| 7 | Close with "What should I have asked you?" | Surfaces unknown unknowns |
| 8 | Send a summary within 24 h for correction (internal stakeholders) | Confirms understanding; creates an audit trail |

**Question types used:** **O** = open · **C** = closed / scale · **P** = probe · **B** = behavioural ("last time")

## 2. Restaurant Owners / Managers (target: 8–10 interviews + 2 peak-hour observations)

| # | Question | Type | Purpose / Hypothesis |
|---|---|---|---|
| RQ1 | Walk me through what happened with your last delivery order, from the alert to handing it to the rider. | B | Map AS-IS process; spot friction |
| RQ2 | Which apps or channels do you take delivery orders from today? Roughly what share from each? | C | Multi-homing; channel dependence |
| RQ3 | When did you last miss or reject an order? What caused it? | B | PH-02 peak-hour failures |
| RQ4 | How do you mark an item out of stock today? Who does it during a rush? | B / P | Root cause in FF-PS-001 §3 |
| RQ5 | Out of every ₹100 a customer pays for your food on an app, how much reaches you? Can you show me a payout statement? | C / P | PH-01 commission burden (ask for evidence, not opinion) |
| RQ6 | What would make you list on a new platform? What would make you leave it? | O | Adoption drivers; DH-01 test |
| RQ7 | How long do riders usually wait at your counter? What happens when they arrive too early? | B | PH-03 from the restaurant side |
| RQ8 | How do you decide how long an order will take to prepare? Does it change at peak? | O / P | Feasibility of prep-time-aware dispatch (DH-02) |
| RQ9 | What do you need to see about payments and payouts each week? | O | Statement requirements |
| RQ10 | Have you needed to contact a customer about an order? What happened? | B | Contact / privacy requirement |
| RQ11 | What device and internet connection do you use at the counter? | C | NFR: compatibility |
| RQ12 | Would you share your aggregator dashboard metrics (acceptance time, cancellations) with us, anonymously? | C | Proxy baseline (R-10) |
| RQ13 | What should I have asked you? | O | Unknown unknowns |

## 3. Delivery Partners (target: 10 interviews or one group session + 20 timed pickups)

| # | Question | Type | Purpose / Hypothesis |
|---|---|---|---|
| DQ1 | Tell me about your last shift: how many orders, how much waiting, how much earned? | B | Baseline earnings / waiting |
| DQ2 | Which apps do you work on? Why do you prefer one? | C / O | Multi-homing; switching drivers |
| DQ3 | When did you last decline an order? Why? | B | What information riders need before accepting |
| DQ4 | How long did you wait at the restaurant on your last 3 orders? Were you paid for it? | B | PH-03 |
| DQ5 | How do you know what you'll earn for an order before you accept it? | O | PH-04 transparency |
| DQ6 | How often would you like to be paid? What's the minimum you'd accept? | C | Payout frequency (Finance conflict) |
| DQ7 | How do you handle cash-on-delivery money? Any problems? | B | COD cash risk |
| DQ8 | What phone do you use? Which language do you prefer for the app? | C | NFR / localisation |
| DQ9 | What worries you most on the road? | O | Safety, insurance |
| DQ10 | What should I have asked you? | O | Unknown unknowns |

## 4. Customer Survey (target: n ≥ 50 in pilot zone) – selected items

| # | Question | Answer format | Purpose |
|---|---|---|---|
| CQ1 | How often did you order food online in the last month? | 0 / 1–2 / 3–5 / 6+ | Segment |
| CQ2 | Which app(s) did you use? | Multi-select | Competitor usage |
| CQ3 | Think of your last bad delivery experience. What went wrong? | Multi-select + other | PH-05, PH-06 |
| CQ4 | How do you usually pay? | UPI / Card / COD / Wallet | D-03 COD |
| CQ5 | Which phone do you use? | Android / iPhone | D-02 |
| CQ6 | Preferred app language? | English / Hindi / Other | Localisation |
| CQ7 | What would make you try a new food app? (top 2) | Ranked | Adoption drivers |
| CQ8 | How important is seeing the full price before checkout? | 1–5 scale | DH-03 |
| CQ9 | Were you ever surprised by the final bill? | Yes / No / Not sure | PH-06 |
| CQ10 | Would you join a 20-min follow-up interview? | Yes / No | Recruitment for usability tests |

## 5. Internal Stakeholders

| Stakeholder | Key questions | Purpose |
|---|---|---|
| CS Lead (STK-10) | Top 5 complaint types in your previous role? What info do you need on screen to resolve one? What refunds can you approve without escalation? | Support and refund requirements |
| Finance (STK-09) | How should money flow from customer to restaurant and rider? Who bears refund cost by cause? GST treatment? Payout cycle? | Payment and payout business rules |
| Ops Head (STK-04) | How will you onboard restaurants and riders? What do you need to see live? When do you step in manually? | Admin and dispatch requirements |
| CTO (STK-03) | Which requirements carry the most technical risk? What do we buy vs build? | Feasibility, effort sizing for MoSCoW |
