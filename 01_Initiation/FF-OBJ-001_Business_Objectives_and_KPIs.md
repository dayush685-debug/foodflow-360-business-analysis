# Business Objectives & KPI Framework

| Document Control | |
|---|---|
| Document ID | FF-OBJ-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: KPI-05, KPI-07 and unit economics corrected; KPI-06 guardrail (QI-06, 07, 08, 16). Before that: v1.1 Unit economics updated for CR-08 (Gate 3 condition) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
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
| Improve delivery partner assignment | Doesn't state what good looks like | **BO-03:** Within 4 weeks of launch, median time from dispatch search start to rider acceptance ≤ 3 minutes, and median rider wait at pickup ≤ 8 minutes. |
| Increase successful order completion | No baseline or target | **BO-04:** ≥ 94% of placed orders are delivered within the first 8 weeks of the pilot. |
| Reduce order cancellations | "Reduce" from what? | **BO-05:** Total cancellation rate ≤ 6% (all causes) by week 8 of the pilot, with cause-wise tracking (customer / restaurant / rider / platform). Failed payments never become placed orders, so KPI-12 measures them. |
| Improve customer satisfaction | Vague | **BO-06:** Average post-delivery rating ≥ 4.2 / 5 and ≥ 25% of customers place a second order within 30 days, measured at pilot week 8. |
| Establish a scalable business model | Mixes economics and technology | **BO-07a (economics):** Positive contribution margin per order by month 6 of the pilot. **BO-07b (scalability):** Adding a new delivery zone requires configuration only (zone boundary, fees, commission), not code changes. |

## 3. KPI Register

| KPI ID | KPI | Formula | Objective | Proposed Target [ASSUMPTION] | Data Source | Frequency | Owner |
|---|---|---|---|---|---|---|---|
| KPI-01 | Checkout conversion | Orders placed ÷ checkout sessions started | BO-01 | ≥ 60% | App analytics | Daily | Product (PM) |
| KPI-02 | Time to order | Median (order placed – menu opened) | BO-01 | ≤ 3 min | App analytics | Weekly | Product |
| KPI-03 | Restaurant acceptance time | Median (accepted – order received) | BO-02 | ≤ 2 min | Order DB | Daily | Ops Head |
| KPI-04 | Restaurant cancellation rate | Restaurant-cancelled ÷ placed orders | BO-02, BO-05 | ≤ 2% | Order DB | Daily | Ops Head |
| KPI-05 | Assignment time | Median (rider accepted – dispatch search started) | BO-03 | ≤ 3 min | Dispatch logs | Daily | Ops Head |
| KPI-06 | Rider wait at pickup | Median (picked up – rider arrived at restaurant); report the 75th percentile and the food-wait guardrail beside it (§7.2) | BO-03 | ≤ 8 min | Rider app events | Weekly | Ops Head |
| KPI-07 | Order completion rate | Delivered ÷ placed orders | BO-04 | ≥ 94% | Order DB | Daily | Ops Head |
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
| + Customer delivery fee (average; half the orders ≤ 3 km at ₹20, half 3–5 km at ₹30, BRU-04) | 25.00 |
| + Platform fee | 5.00 |
| **Revenue to FoodFlow** | **82.50** |
| – Rider payout | 45.00 |
| – Payment gateway (~2% of AOV) | 7.00 |
| – Refunds / support allowance | 5.00 |
| – Customer discounts | 20.00 |
| **Contribution margin** | **≈ 5.50** |

Takeaway for the Sponsor: margin is thin. A ₹10 rise in the average discount, or a 1-in-20 full refund rate on ₹350 orders (₹17.50 per order), makes the average order loss-making. A short order at the ₹20 fee earns only ₹0.50 before CR-08. This is why **cancellations and refunds (BO-04/05) are financial objectives, not just experience objectives.**

## 6. Unit Economics Update – v1.1 (Gate 3 sign-off condition)
FF-BRD-001 §11 (CR-08) identified a possible **gig-worker social security contribution** by aggregators under India's Code on Social Security. Reported as a % of turnover, capped relative to payments made to gig workers. **[PUBLIC-UNVERIFIED – legal/tax advisor to confirm rate, base and start date.]** Modelled here as a worst-case **5% of rider payout**.

| Scenario (all [ASSUMPTION]) | Contribution margin / order |
|---|---|
| Base case (average fee ₹25) | ₹5.50 |
| + CR-08 at 5% of ₹45 rider payout (−₹2.25) | **₹3.25** |
| + discounts ₹5 higher than plan | −₹1.75 |
| + refund/support cost doubles to ₹10 | −₹1.75 (independently) |
| Both of the above | **−₹6.75** (loss-making) |
| Lever: platform fee ₹5 → ₹9 (still about half the incumbents' ₹17.58 incl. GST [SOURCED, FF-COMP-001]) | +₹4.00 on any scenario |

**Implications for the Sponsor:**
1. KPI-13 (positive margin by month 6) is not safe on the current plan: one adverse move in discounts or refunds makes the average order loss-making. Cancellation and refund objectives (BO-04/05) are financial objectives.
2. Platform fee is the cleanest lever that keeps the "transparent and cheaper than incumbents" position. Because BR-24 makes it configurable, it can be tested in the pilot without a release.
3. Finance to replace the worst-case CR-08 figure with the advisor's confirmed number by Week 6 (DEP-06).

## 7. Measurement Notes – v1.2 (deep audit, 24-Dec-2026)

### 7.1 Why KPI-05 starts at the search, not at restaurant acceptance
BRU-15 holds the search until the food is nearly ready. For an order accepted at 19:00 with 20 min prep and 6 min travel, the search starts at 19:12. A clock that started at acceptance would report at least 12 minutes for dispatch that worked exactly as designed.

### 7.2 How KPI-06 is read
| Point | Rule |
|---|---|
| Why 8 minutes [ASSUMPTION] | Dispatch aims for arrival about 2 min before food-ready time. A median of 8 min therefore tolerates about 6 min of kitchen delay, and is 3 min better than the 11 min synthetic baseline. Recalibrate at pilot week 4 |
| Spread | Report the 75th percentile with the median. The synthetic sample had a median of 11 min but a 75th percentile of 17 min, and riders remember the long waits |
| Guardrail | **Food wait** = median (picked up – food ready), target ≤ 5 min [ASSUMPTION]. Without it, sending riders late would improve KPI-06 while food goes cold. No simulated value exists, because the guardrail was added after closure |
| Data quality | "Arrived" is a manual tap; only "Picked up" is checked against the 200 m geofence. Early or late taps distort the KPI. Compare arrival taps with location data in the week-4 review |

### 7.3 Why KPI-07 and KPI-08 targets add up to 100 %
In the order state model, every placed order ends delivered or cancelled. A completion target of ≥ 92 % and a cancellation limit of ≤ 6 % could therefore pass and fail on the same orders, which happened in the simulated week-1 review. The completion target is now ≥ 94 %, the complement of ≤ 6 %.
