# Interview Minutes – Restaurant Partners (3 interviews + 1 peak-hour observation)

> ## ⚠ SIMULATED
> These interviews did **not** happen. Restaurants, people and quotes are **fictional**, role-played by the mentor to show how findings are captured and turned into requirements. The plan called for 8–10 interviews; **only 3 are simulated here**, so every finding is **low-confidence (n = 3)**. Do not present these as market evidence.

| Document Control | |
|---|---|
| Document ID | FF-MOM-002 |
| Version | 1.0 |
| Interviewer / Minute-taker | Ayush Dubey (BA) |
| Questionnaire | FF-IQ-001 §2 |
| Simulated dates | 21-Dec-2026 and 22-Dec-2026 |

## 1. Participants (fictional)
| Code | Business type | Delivery profile [SIMULATED] | Current channels |
|---|---|---|---|
| RA | Family-run North Indian restaurant, dine-in + delivery | ~40 delivery orders/day | Both incumbents + phone orders |
| RB | Cloud kitchen, delivery-only, 3 virtual brands | ~90 orders/day | Both incumbents |
| RC | Sweets & snacks shop, mostly walk-in | ~10 delivery orders/day | One incumbent |

## 2. Key Findings

| # | Finding [SIMULATED] | Evidence (quote / observation) | Seen in | Hypothesis impact | Requirement implication |
|---|---|---|---|---|---|
| F-R1 | **None would leave the incumbents.** FoodFlow would be an *additional* channel. | RA: "I'll join, but I'm not leaving the big apps – that's 80% of my delivery business." | RA, RB, RC | Changes positioning: FoodFlow competes for the restaurant's **attention at the counter**, not exclusivity | Dashboard must be fast to operate alongside other tablets; alert must stand out (BR-12) |
| F-R2 | Effective cost on aggregators (commission + ads + discounts) described as "around 25–30%" | RA showed a payout screen *(simulated)* – figure not verified | RA, RB | PH-01 supported (weakly) | Transparent order-level statements (BR-14) |
| F-R3 | **Order volume matters more than commission rate** | RB: "Zero commission on zero orders is zero." | RB, RC | **Weakens DH-01** (lower commission as main hook) | Commission model must be configurable (BR-24); differentiator must include reliability |
| F-R4 | Out-of-stock updates are skipped during rush → orders rejected later | RB: "At 9 pm nobody has time to open three apps and switch off paneer." | RB, RA | PH-02, root cause in FF-PS-001 §3 confirmed (weakly) | One-tap toggle (BR-11); mark item unavailable *within* an order (FR-RES-12) |
| F-R5 | In the observed kitchen, alerts were missed in the noise | Observation at RA, 20:00–21:30: 2 tablets + 1 phone; one alert unnoticed for ~4 min *(simulated)* | RA | PH-02 | Repeating alert until acknowledged (FR-RES-06) |
| F-R6 | Prep time varies a lot at peak; they want to say "need 5 more minutes" | RA: "On Sunday nights 15 minutes becomes 30." | RA, RB | DH-02 feasible only if prep time can be updated | Extend prep time (FR-RES-10) |
| F-R7 | Want to add packaging charges per item | RB: "Biryani handi costs me ₹18 – I need to charge for it." | RB | New | Packaging charge field (FR-RES-04) shown in customer bill |
| F-R8 | Need to call the customer occasionally (address, substitutions), but understand privacy concerns | RA | RA, RC | New | Contact without exposing numbers (BR-15, D-10 masked calling) |
| F-R9 | Cloud kitchen wants all brands under one login | RB | RB | New – scope question | Multi-brand login (BR-28) – **Won't have this release** (workaround: separate logins) |
| F-R10 | Weekly payout acceptable if statement is clear and on time | RA, RC | RA, RC | – | Payout statement (BR-14, BR-26) |
| F-R11 | Would share aggregator metrics if anonymised | RA, RB agreed; RC declined | 2 of 3 | Partially reduces R-10 | Proxy baseline collection (action AI-11) |
| F-R12 | Onboarding: "Just send someone. I won't fill forms." | RC | RC | Self-onboarding less valuable than assumed | Ops-assisted onboarding via admin is Must; self-serve becomes Should (BR-16) |

## 3. AS-IS Order Handling at RA (observed, simulated)
1. Alert sounds on tablet → staff walks over (often delayed in rush).
2. Staff accepts on the tablet and writes a paper KOT for the kitchen.
3. Kitchen prepares; nobody updates the app when the food is ready.
4. Rider arrives (often before the food is ready) and waits at the counter.
5. Staff hands over the food; the rider marks pickup in their own app.

Pain points: steps 1, 3, 4. This AS-IS flow will be modelled formally in Phase 5.

## 4. Action Items
| # | Action | Owner | Due |
|---|---|---|---|
| AI-08 | Interview 5–7 more restaurants after holidays to raise confidence | BA + Ops | 06-Jan-2027 |
| AI-09 | Ask Ops to test "food ready" button adoption with design partners in UAT | Ops | Phase 10 |
| AI-10 | Raise D-10 (masked calling) with CTO for effort and cost | BA | 24-Dec-2026 |
| AI-11 | Collect anonymised aggregator metrics from RA and RB | BA | 31-Dec-2026 |
