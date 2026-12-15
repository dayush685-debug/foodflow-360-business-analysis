# Minutes of Meeting – Project Kickoff & Stakeholder Discovery Workshop

> ## ⚠ SIMULATED MEETING
> This meeting did **not** take place. All attendees are fictional and all responses are **role-played by the Senior BA Mentor** to demonstrate how a discovery session is run and documented. Responses are marked **[SIMULATED]**. Nothing here is real stakeholder evidence. Real validation happens in Phase 2 interviews.

| Document Control | |
|---|---|
| Document ID | FF-MOM-001 |
| Version | 1.0 |
| Minute-taker | Ayush Dubey, Business Analyst |
| Facilitator | Senior BA / Project Mentor |
| Meeting date (simulated) | 15-Dec-2026, 10:30–12:30 IST |
| Location | FoodFlow office / video call (simulated) |
| Status | Circulated for correction (24 h) – simulated |

**Attendees (fictional):** Arjun Rao (CEO, Sponsor) · Karan Malhotra (PM) · Neha Kapoor (CTO) · Vikram Singh (Ops Head) · Priya Nair (Finance & Compliance) · Ayush Dubey (BA) · Senior BA (facilitator)
**Absent:** Meera Joshi (CS Lead) – input to be collected separately.

## 1. Agenda
1. Vision and why now
2. Target market and stakeholders
3. Business model and money flows
4. Operations: restaurants and riders
5. Technology and constraints
6. Success, risks and decisions

## 2. Discovery Questions, Rationale and Responses

| # | Question asked | Why the BA asks this | Response [SIMULATED] | BA observation / follow-up |
|---|---|---|---|---|
| Q1 | "What specific problem made you start FoodFlow? Can you describe the last time you saw it happen?" | Separates the real problem from the solution ("an app like Swiggy"). Asking for a concrete instance avoids generic answers. | Arjun: "A restaurant owner friend in Indore said he makes almost nothing on aggregator orders and riders wait 15 minutes at his counter every dinner." | One anecdote ≠ evidence. Logged as PH-01, PH-03 hypotheses → validate with 8–10 restaurants in Phase 2. |
| Q2 | "Why one city, and why now?" | Tests strategy; scope depends on geography. | "Tier-2 is where we have contacts and where we think incumbents are weaker." | "Incumbents are weaker" is unverified. Competitor analysis in Phase 2 must check their presence in the pilot zone. → D-01 |
| Q3 | "Who is your first customer – restaurants, riders or diners? If you could only delight one, who?" | Marketplaces have a cold-start problem; prioritising one side shapes MVP choices. | "Restaurants. If they come, customers follow." | Useful: when trade-offs arise, restaurant experience wins ties. Recorded as working principle; confirm in BRD. |
| Q4 | "How will FoodFlow make money per order, and what does a rider cost per order?" | Without unit economics, objectives like "scalable business model" are untestable. | Priya: "Commission around 15%, a delivery fee, maybe a small platform fee. Rider cost maybe ₹40–50/order." | Built illustrative model (FF-OBJ-001 §5) – margin ≈ ₹10/order. Shown to Sponsor; flags discounts/refunds as major threats. |
| Q5 | "What happens today when an order goes wrong – who pays for cooked food that's cancelled?" | Exception rules drive many requirements and disputes. Teams usually forget to ask. | Vikram: "Honestly, we haven't decided." | **Gap.** Stage-based cancellation & refund policy needed → business-rule workshop in Phase 2/3. Owner: Ops + Finance. |
| Q6 | "Will riders be employees, gig partners, or third-party?" | Changes app scope, payouts, compliance and cost. | Vikram: "Gig partners, our own small fleet in the pilot zone." | Matches D-06. Rider payout model to be defined in Phase 2. |
| Q7 | "Do you need iOS on day one?" | iOS adds App Store review risk and QA effort. | Arjun: "Ideally both." Neha: "Android-first is safer for timeline." | Conflict → raised as D-02 with recommendation Android-first. Sponsor to decide at Gate 1. |
| Q8 | "Do customers in the pilot city still use Cash on Delivery?" | Payment mix affects fraud, cancellations and cash reconciliation. | Priya: "Probably a fair share. I'm worried about fake COD orders." | Raised D-03 (COD with cap). Validate COD preference in customer survey. |
| Q9 | "What does a successful pilot look like in numbers, 3 months after launch?" | Forces measurable objectives; reveals expectations. | Arjun: "500 orders a day and restaurants telling their friends to join." | 500/day may be unrealistic for one zone with 25–40 restaurants (≈ 12–20 orders/restaurant/day). Logged as expectation to test; not adopted as a target until Phase 2 data. |
| Q10 | "What is fixed – budget, date or scope? Which one can move?" | Iron triangle; tells the BA where to negotiate. | Arjun: "Date and budget are fixed – investors expect a pilot by end of Feb." | **Scope is the only variable.** This justifies the strict MVP principle in FF-SCOPE-001. |
| Q11 | "Are there regulatory or legal requirements you already know about?" | Compliance is non-negotiable scope; late discovery causes rework. | Priya: "FSSAI for restaurants, GST – I think platforms now pay GST on food orders. Data privacy." | Logged C-04; tax and legal advisor review needed (R-09). |
| Q12 | "Which features do you consider must-have that competitors have?" | Surfaces scope-creep risk early. | Arjun: "Coupons, live tracking, chat support, loyalty…" | Coupons → D-05 (simple version). Tracking → IN. Chat → OUT (form + callback). Loyalty → Phase 2. Explained "scope principle"; Sponsor agreed to evaluate in Phase 2 with MoSCoW. |
| Q13 | "Who has authority to approve requirements and changes when you're unavailable?" | Prevents decision bottlenecks. | Arjun: "Me… but Vikram can decide ops stuff." | Logged R-12; Vikram named delegated PO proxy for operational stories. |
| Q14 | "What data do you have today – restaurant lists, rider contacts, demand data?" | Determines baselines (R-10). | Vikram: "A list of ~60 interested restaurants, no real data." | Ask 8–10 of them to share their aggregator dashboard metrics (with consent) as proxy baseline. |
| Q15 | "What worries you most about this project?" | Open question; uncovers hidden risks. | Neha: "The timeline." Priya: "Payment gateway onboarding." Vikram: "Getting enough riders." | Logged R-01, R-05, R-04. |

## 3. Decisions Taken in Meeting [SIMULATED]
| ID | Decision | Made by |
|---|---|---|
| DM-01 | Restaurants are the priority side of the marketplace for MVP trade-offs | Sponsor |
| DM-02 | Date and budget are fixed; scope is the flexible dimension | Sponsor |
| DM-03 | Vikram Singh acts as delegated decision-maker for operational requirements | Sponsor |

## 4. Open Decisions (carried to Gate 1)
D-01 Pilot city/zone · D-02 Android-first · D-03 COD with cap · D-04 Development from Week 5 · D-05 Simple promo code · D-06 Own gig fleet (see FF-CHARTER-001 §12).

## 5. Action Items
| # | Action | Owner | Due |
|---|---|---|---|
| AI-01 | Draft Phase 1 deliverables for Gate 1 | BA | 17-Dec-2026 |
| AI-02 | Book Phase 2 interviews: 8–10 restaurants, 10 riders, CS Lead (before holidays) | BA + Ops | 18-Dec-2026 |
| AI-03 | Start payment gateway merchant application | Finance | 22-Dec-2026 |
| AI-04 | Engage tax & legal advisor (GST, FSSAI, DPDP, T&Cs) | Finance | 31-Dec-2026 |
| AI-05 | Prepare customer survey (n ≥ 50) for pilot zone | BA | 21-Dec-2026 |
| AI-06 | Draft cancellation & refund cost-ownership options | Ops + Finance + BA | 28-Dec-2026 |
| AI-07 | Collect CS Lead input on current complaint types | BA | 18-Dec-2026 |

## 6. Parking Lot (raised, not in MVP discussion scope)
Loyalty programme · In-app chat · iOS · Multi-city · Restaurant POS integration · Hindi UI
