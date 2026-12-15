# Initial Budget Estimate (Rough Order of Magnitude)

| Document Control | |
|---|---|
| Document ID | FF-BUDGET-001 |
| Version | 1.0 – Baselined at Gate 1 |
| Owner | Karan Malhotra, PM (fictional) – drafted by Ayush Dubey, BA |
| Reviewer | Priya Nair, Finance (fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

> **Every figure in this document is an [ASSUMPTION].** Rates are illustrative Indian-market contract rates for a seed-stage startup and have not been validated against real quotes. Estimate class: **Rough Order of Magnitude (ROM), accuracy −25% to +75%.** It will be refined to a budget estimate after the SRS (Gate 4) when the Tech Lead can estimate from user stories.

## 1. People Cost (12 weeks ≈ 3 months)

| Role | Count | Allocation | Monthly rate (₹) | Monthly cost (₹) | 3-month cost (₹) |
|---|---|---|---|---|---|
| Project Manager | 1 | 50% | 1,50,000 | 75,000 | 2,25,000 |
| Business Analyst | 1 | 100% | 90,000 | 90,000 | 2,70,000 |
| UI/UX Designer | 1 | 60% avg (peak in W4–W7) | 1,00,000 | 60,000 | 1,80,000 |
| Mobile Developers (cross-platform) | 2 | 100% | 1,20,000 | 2,40,000 | 7,20,000 |
| Backend Developers | 2 | 100% | 1,30,000 | 2,60,000 | 7,80,000 |
| Web Frontend Developer (restaurant + admin) | 1 | 100% | 1,00,000 | 1,00,000 | 3,00,000 |
| QA Engineer | 1 | 100% | 80,000 | 80,000 | 2,40,000 |
| DevOps (part-time) | 1 | 30% | 1,50,000 | 45,000 | 1,35,000 |
| **Subtotal – People** | **10** | | | **9,50,000** | **28,50,000** |

*CTO time is treated as founder equity time and not charged to the project [ASSUMPTION].*
*Optimisation option: developers are not needed at 100% in Weeks 1–4; if hired from Week 4, people cost falls by roughly ₹5–6 L – but it risks losing early technical input on feasibility. Decision for PM/Sponsor.*

## 2. Non-People Cost

| Item | Basis | Estimate (₹) |
|---|---|---|
| Cloud hosting – dev, staging, production | ~₹40,000/month × 3 | 1,20,000 |
| Maps API usage (build, test, 1st pilot weeks) | Usage-based, with quota alerts | 30,000 |
| SMS OTP (DLT registration + credits) | Usage-based | 10,000 |
| Push notifications (FCM) | Free tier | 0 |
| Google Play developer account (one-time) + Apple account (only if D-02 changes) | ~USD 25 + USD 99/yr | 11,000 |
| Tools – project tracking, design, repo, documentation | Team plans × 3 months | 25,000 |
| Legal & tax advisory (T&Cs, privacy policy, partner agreements, GST review) | Fixed-fee estimate | 75,000 |
| **Subtotal – Non-People** | | **2,71,000** |

## 3. Summary

| Line | ₹ |
|---|---|
| People | 28,50,000 |
| Non-people | 2,71,000 |
| **Base estimate** | **31,21,000** |
| Contingency (15% – for known risks R-01, R-05, R-07) | 4,68,150 |
| **Total ROM project budget** | **35,89,150 (≈ ₹36 L)** |
| ROM range (−25% / +75%) | ≈ ₹27 L – ₹63 L |

## 4. Explicitly Excluded (separate Go-To-Market budget)
- Customer acquisition: discounts, ads, referral credits
- Restaurant onboarding field team, photography of menus
- Rider joining bonuses / minimum guarantees (R-04)
- Customer support staffing after launch
- Payment gateway transaction fees (≈2% of online GMV – an operating cost per order, not a project cost)
- Post-hypercare maintenance (proposed in Phase 12)

## 5. Why the excluded items matter
For a delivery marketplace, **the go-to-market spend can easily exceed the build cost.** A Sponsor who approves ₹36 L for the build without a GTM budget is approving an app no one will use. The BA's job here is to make that visible, not to estimate marketing.
