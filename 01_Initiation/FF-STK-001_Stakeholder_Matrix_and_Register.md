# Stakeholder Identification Matrix & Stakeholder Register

| Document Control | |
|---|---|
| Document ID | FF-STK-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: STK-06 influence, STK-14 interim owner (QI-28). Before that: v1.1 Revised after Gate 2 (Phase 3) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated); Karan Malhotra, PM (fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

> All named individuals are **fictional**. External groups (restaurants, riders, customers) will be represented by real-world-style **panels** recruited in Phase 2; panel members are TBD.

---

## Part A – Stakeholder Identification Matrix

### A.1 Primary vs Secondary
- **Primary stakeholders** are directly affected by, or directly decide on, the product.
- **Secondary stakeholders** support, constrain or are indirectly affected.

| ID | Stakeholder | Type | Internal / External | Primary / Secondary |
|---|---|---|---|---|
| STK-01 | Arjun Rao – Founder & CEO | Sponsor | Internal | Primary |
| STK-02 | Karan Malhotra – Project Manager | Delivery | Internal | Primary |
| STK-03 | Neha Kapoor – CTO / Tech Lead | Delivery / Decision | Internal | Primary |
| STK-04 | Vikram Singh – Head of Operations | Business owner (restaurant & rider ops) | Internal | Primary |
| STK-05 | Customers (pilot zone) | End user | External | Primary |
| STK-06 | Restaurant partners – owners & managers | End user / supplier | External | Primary |
| STK-07 | Restaurant staff (counter / kitchen) | End user | External | Primary |
| STK-08 | Delivery partners (riders) | End user / gig worker | External | Primary |
| STK-09 | Priya Nair – Finance & Compliance | Business owner (payments, payouts, GST) | Internal | Secondary |
| STK-10 | Meera Joshi – Customer Support Lead | Business user (refunds, complaints) | Internal | Secondary |
| STK-11 | Sana Sheikh – UI/UX Designer | Delivery | Internal | Secondary |
| STK-12 | Rahul Verma – QA Lead | Delivery | Internal | Secondary |
| STK-13 | Development team (mobile, backend, web) | Delivery | Internal | Secondary |
| STK-14 | Marketing Lead (to be hired, TBD) | Business user (promos, acquisition) | Internal | Secondary |
| STK-15 | Seed investors | Funding / oversight | External | Secondary |
| STK-16 | Payment gateway provider | Vendor | External | Secondary |
| STK-17 | Maps, SMS and push providers | Vendor | External | Secondary |
| STK-18 | Google Play (and Apple App Store if D-02 changes) | Platform gatekeeper | External | Secondary |
| STK-19 | Regulators – FSSAI, GST authority, data protection (DPDP) | Regulatory | External | Secondary |
| STK-20 | Legal advisor (external counsel) | Advisory | External | Secondary |
| STK-21 | Rider insurance partner (group accident/health cover) – *added v1.1 from FF-MOM-003 F-D7* | Vendor / business partner | External | Secondary |

### A.2 Power / Interest Grid

| | **Low interest** | **High interest** |
|---|---|---|
| **High power** | **KEEP SATISFIED** – STK-15 Investors, STK-18 Google Play, STK-19 Regulators | **MANAGE CLOSELY** – STK-01 Sponsor, STK-02 PM, STK-03 CTO, STK-04 Ops Head, STK-09 Finance, STK-06 Restaurants\* |
| **Low power** | **MONITOR** – STK-16 Gateway, STK-17 Maps/SMS/Push vendors, STK-20 Legal advisor, STK-21 Insurance partner | **KEEP INFORMED** – STK-05 Customers\*, STK-08 Riders\*, STK-07 Restaurant staff, STK-10 CS Lead, STK-11 UX, STK-12 QA, STK-13 Devs, STK-14 Marketing |

*\*Customers, restaurants and riders have low individual power but very high **collective** power: if they don't adopt, the business fails. Treat their panels as "manage closely" during discovery and UAT even though individually they sit lower on the grid.*

---

## Part B – Stakeholder Register

| ID | Name / Group | Role in Project | Key Interests & Expectations | Influence | Interest | Current → Desired Engagement | Communication | Engagement Strategy |
|---|---|---|---|---|---|---|---|---|
| STK-01 | Arjun Rao | Sponsor; approves gates, budget, scope | Fast launch, investor-ready traction, differentiation | High | High | Supportive → Leading | Weekly 30-min steering; gate reviews | Present decisions with options + recommendation; escalate scope trade-offs early |
| STK-02 | Karan Malhotra | PM; schedule, resources, risks | Predictable delivery, stable scope | High | High | Supportive → Supportive | Daily stand-up; weekly status | Joint ownership of RAID log; BA flags requirement-driven schedule risks |
| STK-03 | Neha Kapoor | CTO; architecture, estimates, tech feasibility | Feasible scope, clean architecture, reuse of 3rd-party services | High | High | Neutral → Supportive | Requirement walkthroughs; Slack | Involve in scope trade-offs before commitments; never commit dates without her estimate |
| STK-04 | Vikram Singh | Ops Head; owns restaurant & rider operations; key UAT approver | Tools that reduce manual coordination; low cancellations | High | High | Supportive → Leading | Weekly ops workshop | Co-design dispatch & exception flows; UAT business owner |
| STK-05 | Customers | End users | Fast, reliable, fair prices, easy refunds | Low (individual) / High (collective) | Medium | Unaware → Aware | Surveys, usability tests | Phase 2 survey (n ≥ 50), Phase 6 usability test, Phase 10 UAT panel |
| STK-06 | Restaurant owners/managers | Suppliers & dashboard users | Lower commission, fewer cancellations, simple dashboard, timely payouts | Medium (individual) / High (collective) | High | Unaware → Supportive | In-person visits, WhatsApp | Recruit 8–10 for interviews; 3–5 as design partners for UAT |
| STK-07 | Restaurant staff | Daily dashboard operators | Clear alerts, few taps during peak | Low | Medium | Unaware → Aware | On-site observation | Contextual inquiry at peak hours; involve in UAT |
| STK-08 | Delivery partners | Rider app users | Fair assignment, less waiting, transparent pay | Low (individual) / High (collective) | High | Unaware → Supportive | Rider hub meetings, WhatsApp | Interview 10; time pickups; UAT panel of 5 |
| STK-09 | Priya Nair | Finance & compliance; payouts, GST, gateway | Correct money flows, auditability, compliance | Medium | High | Neutral → Supportive | Fortnightly review | Own payment/refund/payout business rules; sign off financial requirements |
| STK-10 | Meera Joshi | CS Lead; refunds & complaints | Clear refund rules, order visibility | Medium | Medium | Neutral → Supportive | Fortnightly | Input to exception flows; UAT for admin refund features |
| STK-11 | Sana Sheikh | UI/UX designer | Clear requirements, time for user testing | Medium | High | Supportive | Daily during Ph. 6 | BA provides user stories & flows before design starts |
| STK-12 | Rahul Verma | QA Lead | Testable acceptance criteria, stable builds | Medium | High | Supportive | Daily during Ph. 8–10 | Involve in acceptance criteria review from Phase 4 |
| STK-13 | Dev team | Build the product | Unambiguous stories, stable sprint scope | Medium | High | Neutral → Supportive | Sprint ceremonies | BA attends refinement, answers clarifications within 24h |
| STK-14 | Marketing Lead (vacant; **interim owner: Sponsor**) | Acquisition & promos; owns the go-to-market budget, which FF-BUDGET-001 §4 excludes from the project | Promo tools, referral features | Medium | Medium | Not hired | – | Pre-empt with D-05; route new asks through CR process |
| STK-15 | Seed investors | Funding | Traction metrics, burn discipline | High | Medium | Supportive | Monthly update (via Sponsor) | Provide KPI framework (FF-OBJ-001) for investor updates |
| STK-16 | Payment gateway | Vendor | KYC completeness | Medium | Low | – | Email / account manager | Start merchant onboarding in Week 2 (R-05) |
| STK-17 | Maps / SMS / push vendors | Vendors | Usage within plan | Low | Low | – | Email | Set API quotas & billing alerts |
| STK-18 | Google Play | Gatekeeper | Policy compliance (privacy, permissions) | High (for release) | Low | – | Console | Privacy policy & data-safety form ready by Week 10 |
| STK-19 | Regulators | Compliance | FSSAI, GST, DPDP compliance | High | Low | – | Via legal/finance | Compliance checklist in BRD (Phase 3) |
| STK-20 | Legal advisor | Advisory | Clear T&Cs, contracts | Medium | Low | – | As needed | Review restaurant & rider agreements, privacy policy by Week 9 |
| STK-21 | Insurance partner (TBD) | Provides rider accident/health cover | Clear rider data, claims process | Low | Medium | – | Email / account manager | Ops obtains quotes (AI-13); cover active before go-live – supports rider adoption (R-04) |

## Part C – Known Tensions Between Stakeholders (to manage)
| Tension | Between | Why it matters | BA approach |
|---|---|---|---|
| Speed vs. completeness | Sponsor ↔ CTO | Sponsor wants more features by Week 11; CTO wants feasible scope | Present MoSCoW trade-offs with effort estimates; Sponsor decides |
| Low commission vs. revenue | Restaurants ↔ Finance | Commission is both differentiator and main revenue line | Unit economics model (FF-OBJ-001 §5) as shared fact base |
| Rider pay vs. delivery fee | Riders ↔ Customers ↔ Finance | Every rupee to riders comes from fees or margin | Keep all three in pricing workshop (Phase 2) |
| Promos vs. margin | Marketing ↔ Finance | Discounts destroy thin margin | Discount budget cap as business rule |
| Strict cancellation rules vs. customer experience | Ops/Finance ↔ CS | Who absorbs cost of food already cooked? | Stage-based cancellation & refund policy (Phase 3 business rules) |
