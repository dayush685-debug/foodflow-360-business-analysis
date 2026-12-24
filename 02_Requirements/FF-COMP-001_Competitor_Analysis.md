# Competitor Analysis – Zomato vs Swiggy vs FoodFlow (plus emerging alternatives)

| Document Control | |
|---|---|
| Document ID | FF-COMP-001 |
| Version | 1.0 – Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

## 0. Evidence Rules for this Document
| Label | Meaning |
|---|---|
| **[SOURCED]** | From a published news report found during desk research on 15-Dec-2026 (sources listed in §7). Reported, not independently verified. |
| **[PUBLIC-UNVERIFIED]** | Widely known public information (e.g., from using the apps); not checked against a dated source for this case |
| **[HYPOTHESIS]** | FoodFlow's belief, not evidence |

Competitor features change often. **Re-check every row before using this in a real pitch.**

## 1. Market Context
- The Indian food delivery market is effectively a **duopoly** of Zomato and Swiggy, both publicly listed and present across a large number of Indian cities, including Tier-2 cities **[PUBLIC-UNVERIFIED]**.
- **Customer platform fees are rising.** In March 2026, Zomato raised its platform fee to ₹14.90 per order before GST and Swiggy matched it (≈ ₹17.58 incl. GST). Both introduced the fee at ₹2 in 2023 **[SOURCED]**.
- **Restaurant commissions:** reports cite roughly 16–35% per order, and higher effective rates when ads and promotions are included. No authoritative 2026 figure was found **[SOURCED – indicative only]**.
- **New zero/low-commission entrants:**
  - **Rapido's Ownly** launched in Bengaluru in 2026, later Hyderabad, positioned as zero commission. One report says it charges a flat ₹25 per order plus GST, so the exact model is disputed **[SOURCED]**.
  - **ONDC network** (e.g., via magicpin) offers restaurants lower commissions; its scale is mostly self-reported **[SOURCED]**.
- Restaurants also run **direct ordering** (own websites/apps via POS vendors) to avoid commissions **[PUBLIC-UNVERIFIED]**.

> **Key implication for FoodFlow:** at the time of the Phase 1 charter, "lower commission" (DH-01) looked like the main differentiator. A well-funded mobility company is now offering zero/flat-fee pricing, and ONDC offers low commission. **A commission-only pitch is no longer distinctive.** See §5.

## 2. Feature & Model Comparison

| Dimension | Zomato | Swiggy | Rapido Ownly / ONDC apps | FoodFlow MVP (proposed) |
|---|---|---|---|---|
| Restaurant pricing | % commission (reported ~16–35%) + optional ads **[SOURCED]** | Similar range **[SOURCED]** | Zero or flat per-order fee (Ownly); lower % (ONDC) **[SOURCED]** | Configurable % or flat fee (BR-24); launch model = D-07 |
| Customer platform fee | ₹14.90 + GST (Mar 2026) **[SOURCED]** | Matched (≈ ₹17.58 incl. GST) **[SOURCED]** | Ownly: claims no platform fee **[SOURCED]** | Low fixed fee shown upfront (₹5 working assumption) |
| Catalogue size | Very large **[PUBLIC-UNVERIFIED]** | Very large **[PUBLIC-UNVERIFIED]** | Growing; city-limited **[SOURCED]** | 25–40 restaurants in one zone ⚠ weakest point |
| Membership / subscription | Yes (paid membership) **[PUBLIC-UNVERIFIED]** | Yes (paid membership) **[PUBLIC-UNVERIFIED]** | Not established | No (Won't) |
| Discounts / offers | Extensive, often restaurant-funded **[PUBLIC-UNVERIFIED]** | Extensive **[PUBLIC-UNVERIFIED]** | Limited | One simple promo code (BR-10) |
| Live tracking | Yes | Yes | Yes (varies by app) | Yes (BR-05) |
| Proactive delay alerts | Partial **[PUBLIC-UNVERIFIED]** | Partial **[PUBLIC-UNVERIFIED]** | Unknown | Yes – notify when ETA worsens > 10 min (FR-CUS-19) |
| Price transparency | Multiple fees itemised at checkout; customer complaints about fee creep **[SOURCED]** | Same **[SOURCED]** | Positioned as transparent **[SOURCED]** | Full breakdown before payment (BR-03); no hidden fees |
| Restaurant tools | Mature dashboards, ads, analytics, POS integrations **[PUBLIC-UNVERIFIED]** | Same **[PUBLIC-UNVERIFIED]** | Basic **[HYPOTHESIS]** | Simple: repeating alert, one-tap stock, food-ready, prep-time extension |
| Dispatch | Large fleets, algorithmic batching **[PUBLIC-UNVERIFIED]** | Same **[PUBLIC-UNVERIFIED]** | Ownly can use Rapido's existing rider network **[HYPOTHESIS]** | Small fleet; prep-time-aware timing (BR-18) |
| Rider transparency | Earnings info varies; rider complaints are common in the media **[PUBLIC-UNVERIFIED]** | Same | Unknown | Earnings + both distances before accepting; twice-weekly payouts (D-08) |
| Quick commerce / grocery | Yes (Blinkit) | Yes (Instamart) | No | No (out of scope) |
| Support | Chat-first **[PUBLIC-UNVERIFIED]** | Chat-first **[PUBLIC-UNVERIFIED]** | Unknown | Issue form + callback; local team |
| Platforms | Android, iOS, web | Android, iOS, web | Android, iOS | Android only (D-02) |

## 3. Competitor Strengths & Weaknesses (as they affect FoodFlow)

| Competitor | Strengths FoodFlow can't match in the pilot | Weaknesses FoodFlow can exploit |
|---|---|---|
| Zomato & Swiggy | Catalogue, brand, discounts, membership lock-in, rider density, capital | Rising customer fees and restaurant commission frustration **[SOURCED]**; impersonal support; restaurants feel they lack control |
| Rapido Ownly | Existing rider network, zero/flat restaurant pricing, funding | City-limited at present **[SOURCED]**; reliability and tools still maturing **[HYPOTHESIS]** |
| ONDC apps | Low commission, policy support | Fragmented experience; order volumes uncertain **[SOURCED]** |

## 4. Benchmark Learnings – What to Copy vs Not Copy
| Competitor practice | Copy? | Reason |
|---|---|---|
| OTP login, live tracking, itemised bill | **Copy** | Now a customer expectation (table stakes) |
| Membership programmes | Don't copy (yet) | Needs volume and catalogue; locks margin into discounts |
| Restaurant ad marketplace | Don't copy | Undercuts "fair economics" positioning; restaurants resent it |
| Rising platform fees | Avoid | Customer backlash is the opening for FoodFlow's transparency |
| Zero commission (Ownly) | **Don't copy blindly** | FoodFlow has no other revenue line to subsidise it (see unit economics, FF-OBJ-001 §5) |

## 5. Positioning Recommendation [RECOMMENDATION]
**From:** "Lower commission than Zomato and Swiggy" (DH-01).
**To:** *"The most reliable local delivery in our zone. Restaurants keep more and know exactly why; riders wait less and get paid sooner; customers see the full price up front."*

The pitch moves from **cheapest** (which a funded entrant can always beat) to **most reliable and transparent** (harder to copy, and measurable through KPI-04 to KPI-09).

**Actions:**
1. Keep commission competitive but configurable (BR-24). D-07: test a flat per-order fee option with design-partner restaurants.
2. Make reliability metrics visible to restaurants (acceptance, cancellations, rider wait) as a later feature, turning operations into marketing.
3. **Strategic watch item:** check before launch whether Ownly or ONDC apps are active in the pilot city. If one launches there, revisit pricing (new risk R-17).
4. **Option for later (not MVP):** joining ONDC as a seller-side or logistics participant could add order volume without customer-acquisition spend. Evaluate after the pilot.

## 6. New Risk Identified
| ID | Risk | P | I | Score | Owner | Response |
|---|---|---|---|---|---|---|
| R-17 | A zero/low-commission competitor (e.g., Ownly or an ONDC buyer app) enters the pilot city → FoodFlow's restaurant pricing pitch loses appeal → slower restaurant onboarding | 3 | 4 | 12 (Medium) | Sponsor | Position on reliability and transparency; configurable pricing; monitor monthly |

## 7. Sources (desk research, 15-Dec-2026)
- YourStory – [Platform fee creeps up again as Zomato and Swiggy test the market's price sensitivity](https://yourstory.com/2026/03/platform-fee-creeps-up-again-zomato-swiggy-test-market-price-sensitivity)
- Business Today – [Swiggy hikes platform fee to Rs 17.58 per order](https://www.businesstoday.in/technology/story/swiggy-hikes-platform-fee-to-rs-1758-per-order-follows-zomatos-recent-increase-522031-2026-03-24)
- ETV Bharat – [Zomato–Swiggy under fire over high fees and commissions](https://www.etvbharat.com/en/bharat/cost-of-convenience-zomato-swiggy-under-fire-over-high-fees-and-commissions-enn26012005143)
- StartupTalky – [How much commission do food delivery apps charge?](https://startuptalky.com/food-delivery-apps-charges) (undated, indicative)
- Entrepreneur India – [Rapido launches Ownly with zero-commission model](https://india.entrepreneur.com/news-and-trends/rapido-launches-ownly-food-delivery-platform-in-bengaluru/503224)
- Business Today – [Rapido's Ownly goes live within the main app](https://www.businesstoday.in/latest/trends/story/no-platform-fees-20000-restaurants-rapidos-ownly-food-delivery-goes-live-within-the-main-app-545689-2026-07-28)
- Inc42 – [How Rapido's Ownly stacks up against Zomato & Swiggy](https://inc42.com/buzz/how-rapidos-ownly-stacks-up-against-zomato-swiggy) (reports ₹25/order flat fee)
- Telangana Today – [Ownly enters Hyderabad](https://telanganatoday.com/rapidos-ownly-enters-hyderabad-with-zero-commission-food-delivery-model)
- Outlook Business – [ONDC bets big on food delivery subsidies](https://www.outlookbusiness.com/corporate/ondc-bets-big-on-food-delivery-subsidies-to-break-zomato-swiggy-duopoly)
- ONDC – [Food & Beverages](https://ondc.org/pages/food-and-beverages.html) (self-reported)
