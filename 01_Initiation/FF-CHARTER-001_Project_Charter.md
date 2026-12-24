# Project Charter – FoodFlow MVP

| Document Control | |
|---|---|
| Document ID | FF-CHARTER-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: reviewer and signatory labels (QI-02, 15). Before that: v1.0 Baselined at Gate 1 |
| Document Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
| Approver | Arjun Rao, Founder & CEO (Project Sponsor) – *fictional* |
| Created | 15-Dec-2026 |
| Last Revised | 15-Dec-2026 |
| Approval Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |
| Related Docs | FF-PS-001, FF-OBJ-001, FF-SCOPE-001, FF-STK-001, FF-RACI-001, FF-RISK-001, FF-PLAN-001, FF-BUDGET-001, FF-SUCCESS-001, FF-MOM-001 |

### Revision History
| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 15-Dec-2026 | A. Dubey (BA) | Initial draft after simulated kickoff (FF-MOM-001) |
| 1.0 | 15-Dec-2026 | A. Dubey (BA) | Baselined after Gate 1 approval. Decisions D-01–D-06 carried as working assumptions (not explicitly decided) |

---

## 1. Purpose of this Charter
This charter formally authorises the FoodFlow MVP project, names the Sponsor and Project Manager, and sets the boundaries (objectives, scope, budget, timeline) within which the team may commit resources. Anything outside these boundaries requires a Change Request (process defined in Phase 7).

## 2. Business Background [SIMULATED / ASSUMPTION]
FoodFlow Technologies Pvt. Ltd. is a seed-stage startup (fictional) founded to launch a multi-vendor food delivery platform in a **single Tier-2 Indian city** (working assumption: Indore – see Decision D-01). The national market is dominated by two large aggregators (Zomato and Swiggy). The founders believe that in Tier-2 cities, independent restaurants and delivery partners are under-served by the incumbents' commission structures and dispatch practices, creating room for a focused local player.

**The founders' belief is a hypothesis, not a validated fact.** Phase 2 must validate it through restaurant, rider and customer discovery before the BRD is baselined.

## 3. Problem Statement (summary)
Independent restaurants in the pilot city report that aggregator commissions erode their margins, delivery partners lose unpaid time waiting at restaurants, and customers experience cancellations and inaccurate ETAs. Full statement: **FF-PS-001**.

## 4. Project Objective
Deliver, within 12 weeks and an estimated budget of **₹36 lakh (ROM, −25%/+75%)**, a pilot-ready MVP consisting of:
1. Customer mobile app (Android – see D-02)
2. Restaurant partner web dashboard
3. Delivery partner mobile app (Android)
4. Admin web panel

…supported by rules-based dispatch, an online payment gateway, maps, OTP and push-notification integrations, and launched as a **closed pilot in one delivery zone** with 25–40 restaurants and 40–60 delivery partners [ASSUMPTION].

Business objectives BO-01 to BO-07 and their KPIs are defined in **FF-OBJ-001**.

## 5. Scope Summary
| In scope (headline) | Out of scope (headline) |
|---|---|
| Single city, single delivery zone pilot | Multi-city launch |
| 4 interfaces listed above | iOS app (pending D-02), customer web ordering |
| Single-restaurant cart, online payment, COD with cap (D-03) | Wallet, subscriptions, loyalty, multi-restaurant cart |
| Rules-based auto dispatch + manual override | ML-based dispatch, surge pricing |
| Status tracking + rider live location | In-app chat, in-app turn-by-turn navigation |
| Ratings, basic admin KPI dashboard | Advanced analytics, POS integrations |

Full detail: **FF-SCOPE-001**.

## 6. Key Milestones & Gates
| Gate | Milestone | Target Week | Target Date |
|---|---|---|---|
| G1 | Charter & Scope approved | W1 | 18-Dec-2026 |
| G2 | Requirements & BRD scope approved | W2 | 25-Dec-2026 ⚠ holiday week |
| G3 | BRD signed off | W3 | 01-Jan-2027 ⚠ holiday week |
| G4 | SRS approved | W4 | 08-Jan-2027 |
| G5 | Process models approved | W5 | 15-Jan-2027 |
| G6 | Design approved | W6 | 22-Jan-2027 |
| G7 | Development requirements validated | W8 | 05-Feb-2027 |
| G8 | QA readiness | W9 | 12-Feb-2027 |
| G9 | QA validation | W10 | 19-Feb-2027 |
| G10 | UAT sign-off | W11 | 24-Feb-2027 |
| G11 | Go-live & handover | W11 | 26-Feb-2027 |
| G12 | Closure | W12 | 05-Mar-2027 |

Detail and the critical timeline challenge (R-01): **FF-PLAN-001**.

## 7. Budget Summary [ASSUMPTION]
| Item | Estimate (₹) |
|---|---|
| People (12 weeks) | 28,50,000 |
| Infrastructure, tools, third-party, legal | 2,71,000 |
| Contingency (15%) | 4,68,150 |
| **Total project budget (ROM)** | **≈ 35,89,150 (~₹36 L)** |

Excludes go-to-market spend (marketing, customer discounts, restaurant onboarding field ops, rider joining incentives). Detail: **FF-BUDGET-001**.

## 8. Key Stakeholders
| Role | Name (fictional) |
|---|---|
| Project Sponsor | Arjun Rao – Founder & CEO |
| Project Manager | Karan Malhotra |
| Business Analyst | Ayush Dubey |
| Tech Lead / CTO | Neha Kapoor |
| Operations Head | Vikram Singh |
| Finance & Compliance | Priya Nair |

Full register: **FF-STK-001**. Responsibilities: **FF-RACI-001**.

## 9. High-Level Assumptions
| ID | Assumption | Validate by |
|---|---|---|
| A-01 | Pilot is one city, one delivery zone (~5 km radius) | Sponsor decision D-01, Gate 1 |
| A-02 | 25–40 restaurants sign up before go-live | Ops pipeline report, Week 8 |
| A-03 | 40–60 delivery partners onboarded before go-live | Ops pipeline report, Week 8 |
| A-04 | Third-party services (payment gateway, maps, SMS, push) are used – nothing built in-house | Tech Lead, Phase 4 |
| A-05 | Payment gateway merchant account activated by Week 8 | Finance, Week 4 check |
| A-06 | Team of ~9 people (some part-time) is available for the full 12 weeks | PM, Week 1 |
| A-07 | Development runs iteratively from Week 5 (not only Weeks 7–8) – see R-01 | Gate 1 decision D-04 |

## 10. High-Level Constraints
| ID | Constraint |
|---|---|
| C-01 | Fixed duration: 12 weeks to pilot launch |
| C-02 | Budget ceiling ≈ ₹36 L for the project (seed-funded) |
| C-03 | Small team; no dedicated data science / ML capability |
| C-04 | Regulatory: restaurants must hold valid FSSAI registration/licence; platform must handle GST as an e-commerce operator for restaurant services (Sec. 9(5) CGST – *confirm with tax advisor*); personal data handled per DPDP Act 2023 |
| C-05 | No storage of card data on FoodFlow servers (use gateway-hosted checkout to stay out of PCI-DSS heavy scope) |
| C-06 | No closed/semi-closed wallet (would require an RBI PPI licence) |

## 11. Top Risks (summary)
R-01 Compressed development window · R-02 Scope creep toward feature parity with incumbents · R-03 Insufficient restaurant supply at launch · R-05 Payment gateway activation delay · R-08 Holiday-season approvals. Full register: **FF-RISK-001**.

## 12. Decisions Required at Gate 1
| ID | Decision | BA Recommendation | Rationale |
|---|---|---|---|
| D-01 | Pilot city & zone | One Tier-2 city, one ~5 km zone (working: Indore) | Density beats coverage: rider utilisation and ETA accuracy depend on order density |
| D-02 | Platforms at launch | Android-only customer & rider apps (cross-platform codebase, e.g., Flutter, so iOS can follow) | Android dominates Indian smartphone usage [PUBLIC-UNVERIFIED]; avoids App Store review risk in Week 11; halves device QA |
| D-03 | Cash on Delivery | Allow COD, capped at ₹800/order, auto-disabled for users with a refused COD order | Tier-2 COD demand is likely material [ASSUMPTION]; cap limits fraud and food-wastage exposure |
| D-04 | Development model | Iterative sprints from Week 5 to Week 10; Phases 7–9 overlap with build | Building 4 interfaces in 2 weeks (Weeks 7–8) is not achievable – see R-01 |
| D-05 | Promo codes | One simple admin-configured flat-discount code type in MVP; full coupon engine in Phase 2 | Marketing will need an acquisition lever; a full engine is a scope trap |
| D-06 | Delivery fleet model | Own gig-based fleet in pilot zone; 3PL fallback evaluated post-pilot | Dispatch quality is a claimed differentiator – outsourcing it removes control |

## 13. Project Authority
- **Sponsor** approves the charter, budget, scope changes above ₹1 L or 1 week of schedule impact, and all stage gates.
- **Project Manager** manages schedule, resources and changes within tolerance (≤ ₹1 L, ≤ 3 days).
- **Business Analyst** owns requirements, traceability and the requirement change impact analysis.

## 14. Approval
| Role | Name | Decision | Date | Signature |
|---|---|---|---|---|
| Project Sponsor | Arjun Rao (fictional) – Gate 1 approval given by the learner on the Sponsor's behalf | Approved | 15-Dec-2026 | *[SIMULATED – no real signature]* |
| Project Manager | Karan Malhotra (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| Business Analyst | Ayush Dubey | Submitted | 15-Dec-2026 | – |
| Senior BA review role | *(simulated role – no external person reviewed this)* | Reviewed | 15-Dec-2026 | *[SIMULATED]* |
