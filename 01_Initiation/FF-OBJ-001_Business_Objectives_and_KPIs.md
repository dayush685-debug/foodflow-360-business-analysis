# Business Objectives & KPI Framework

| Document Control | |
|---|---|
| Document ID | FF-OBJ-001 |
| Version | 1.1 – Unit economics updated for CR-08 (Gate 3 condition) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA / Project Mentor |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

---

## 1. The baseline problem (read this first)
FoodFlow is a **new** platform. It has **no historical data of its own**, so there is no true "AS-IS baseline" for metrics like cancellation rate or assignment time. Targets set today are therefore **hypothesis targets**. We will:

1. Build **proxy baselines** in Phase 2 from (a) pilot restaurants' own aggregator dashboards (shared with consent), (b) rider interviews and timed pickups, (c) customer surveys.
2. Use the **first 4 weeks of pilot data** as the real baseline and recalibrate targets (owner: Sponsor + BA, scheduled after project closure).

Every target below is labelled **[ASSUMPTION]** until step 1 or 2 replaces it.

## 2. From vague goals to SMART objectives

| Original goal (as given) | Why it is not yet usable | SMART business objective |
|---|---|---|
| Simplify food ordering | "Simple" is not measurable | **BO-01:** Within the first 4 weeks after pilot launch, ≥ 60% of carts that reach checkout result in a placed order, and median time from opening a restaurant menu to order placement is ≤ 3 minutes. |
| Improve restaurant order management | No definition of "improve" | **BO-02:** Within 4 weeks of launch, median restaurant acceptance time ≤ 2 minutes and restaurant-initiated cancellations ≤ 2% of orders. |
| Improve delivery partner assignment | Doesn't state what good looks like | **BO-03:** Within 4 weeks of launch, median time from restaurant acceptance to rider assignment ≤ 3 minutes, and median rider wait at pickup ≤ 8 minutes. |
| Increase successful order completion | No baseline or target | **BO-04:** ≥ 92% of placed orders are delivered within the first 8 weeks of the pilot. |
| Reduce order cancellations | "Reduce" from what? | **BO-05:** Total cancellation rate ≤ 6% (all causes) by week 8 of the pilot, with cause-wise tracking (customer / restaurant / rider / payment / platform). |
| Improve customer satisfaction | Vague | **BO-06:** Average post-delivery rating ≥ 4.2 / 5 and ≥ 25% of customers place a second order within 30 days, measured at pilot week 8. |
| Establish a scalable business model | Mixes economics and technology | **BO-07a (economics):** Positive contribution margin per order by month 6 of the pilot. **BO-07b (scalability):** Adding a new delivery zone requires configuration only (zone boundary, fees, commission), not code changes. |

## 3. KPI Register

| KPI ID | KPI | Formula | Objective | Proposed Target [ASSUMPTION] | Data Source | Frequency | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | Checkout conversion | Orders placed ÷ checkout sessions started | BO-01 | ≥ 60% | App analytics | Daily | Product (PM) |
| KPI-02 | Time to order | Median (order placed – menu opened) | BO-01 | ≤ 3 min | App analytics | Weekly | Product |
| KPI-03 | Restaurant acceptance time | Median (accepted – order received) | BO-02 | ≤ 2 min | Order DB | Daily | Ops Head |
| KPI-04 | Restaurant cancellation rate | Restaurant-cancelled ÷ placed orders | BO-02, BO-05 | ≤ 2% | Order DB | Daily | Ops Head |
| KPI-05 | Assignment time | Median (rider accepted – restaurant accepted) | BO-03 | ≤ 3 min | Dispatch logs | Daily | Ops Head |
| KPI-06 | Rider wait at pickup | Median (picked up – rider arrived at restaurant) | BO-03 | ≤ 8 min | Rider app events | Weekly | Ops Head |
| KPI-07 | Order completion rate | Delivered ÷ placed orders | BO-04 | ≥ 92% | Order DB | Daily | Ops Head |
| KPI-08 | Total cancellation rate (by cause) | Cancelled ÷ placed, split by cause | BO-05 | ≤ 6% | Order DB | Daily | Ops Head |
| KPI-09 | Average delivery time | Mean (delivered – placed), ≤ 5 km orders | BO-04, BO-06 | ≤ 40 min | Order DB | Daily | Ops Head |
| KPI-10 | Average rating | Mean customer rating (1–5) | BO-06 | ≥ 4.2 | Ratings | Weekly | CS Lead |
| KPI-11 | 30-day repeat rate | Customers with ≥ 2 orders in 30 days ÷ customers with ≥ 1 | BO-06 | ≥ 25% | Order DB | Monthly | Product |
| KPI-12 | Payment success rate | Successful online payments ÷ attempts | BO-04 | ≥ 95% | Gateway dashboard | Daily | Tech Lead |
| KPI-13 | Contribution margin per order | (Commission + customer fees) – (rider cost + gateway fee + refunds/support + discounts) | BO-07a | > ₹0 by month 6 | Finance model | Monthly | Finance |
| KPI-14 | Zone launch effort | Engineering days needed to open a new zone | BO-07b | 0 dev days (config only) | Tech Lead attestation | Per zone | Tech Lead |

## 4. Leading vs lagging indicators
- **Leading** (tell us early if we're on track): KPI-03, KPI-05, KPI-06, KPI-12.
- **Lagging** (outcomes): KPI-07, KPI-08, KPI-10, KPI-11, KPI-13.

**Important timing note:** the project closes in Week 12, only ~1 week after launch. At closure we can report leading indicators and early signals only. BO-04 to BO-07 cannot be judged within the project window – they will be handed to the business with a measurement plan (Phase 12).

## 5. Illustrative unit economics (all figures [ASSUMPTION])
| Per-order item | ₹ |
|---|---|
| Average order value (AOV) | 350 |
| + Commission @ 15% | 52.50 |
| + Customer delivery fee | 30.00 |
| + Platform fee | 5.00 |
| **Revenue to FoodFlow** | **87.50** |
| – Rider payout | 45.00 |
| – Payment gateway (~2% of AOV) | 7.00 |
| – Refunds / support allowance | 5.00 |
| – Customer discounts | 20.00 |
| **Contribution margin** | **≈ 10.50** |

Takeaway for the Sponsor: margin is thin. A ₹10 increase in average discount, or a 1-in-20 refund rate on ₹350 orders, wipes it out. This is why **cancellations and refunds (BO-04/05) are financial objectives, not just experience objectives.**

## 6. Unit Economics Update – v1.1 (Gate 3 sign-off condition)
FF-BRD-001 §11 (CR-08) identified a possible **gig-worker social security contribution** by aggregators under India's Code on Social Security. Reported as a % of turnover, capped relative to payments made to gig workers. **[PUBLIC-UNVERIFIED – legal/tax advisor to confirm rate, base and start date.]** Modelled here as a worst-case **5% of rider payout**.

| Scenario (all [ASSUMPTION]) | Contribution margin / order |
|---|---|
| v1.0 base case | ₹10.50 |
| + CR-08 at 5% of ₹45 rider payout (−₹2.25) | **₹8.25** |
| + discounts ₹5 higher than plan | ₹3.25 |
| + refund/support cost doubles to ₹10 | ₹3.25 (independently) |
| Both of the above | **−₹1.75** (loss-making) |
| Lever: platform fee ₹5 → ₹9 (still about half the incumbents' ₹17.58 incl. GST [SOURCED, FF-COMP-001]) | +₹4.00 on any scenario |

**Implications for the Sponsor:**
1. KPI-13 (positive margin by month 6) is achievable only if **discounts and refunds are tightly controlled**. Cancellation and refund objectives (BO-04/05) are financial objectives.
2. Platform fee is the cleanest lever that keeps the "transparent and cheaper than incumbents" position. Because BR-24 makes it configurable, it can be tested in the pilot without a release.
3. Finance to replace the worst-case CR-08 figure with the advisor's confirmed number by Week 6 (DEP-06).
