# Part D – SQL and Data Analysis for Business Analysts (30 Questions)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004D |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final – every query **executed** against the practice database by `00_Project_Management/tools/check_sql_examples.py` |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **What is real here.** FoodFlow has no database. The practice data in [sql/foodflow_practice.sql](sql/foodflow_practice.sql) is **synthetic**: 12 orders shaped like the SRS data model (FF-SRS-001 §7.1). The queries are real and were run on SQLite. Each "Result" line was written by the checker script from the actual output, not typed by hand. Dialect notes are given where SQLite differs from SQL Server, PostgreSQL or MySQL.
>
> **Honest framing for interviews:** "I practised SQL on a synthetic dataset modelled on my case study's data model." Don't say you queried FoodFlow's production data: there wasn't any.

**Tables:** `customer`, `restaurant`, `rider`, `orders` (status, cancel_cause, payment_mode, amounts), `order_event` (one row per lifecycle event), `dispatch_offer`, `payment` (one row per attempt), `refund`, `rating`.

---

**D1. Why does a Business Analyst need SQL?**
- **Answer:** To answer business questions without waiting in a queue for an analyst, to check that a KPI means what the requirement says, and to test data rules during UAT. A BA who can query can verify claims, not just repeat them.
- **Example:** Before accepting "completion rate is 93 %", I check which orders are in the denominator.
- **FoodFlow:** KPI definitions in FF-OBJ-001 §3; the data requirements behind them in FF-SRS-001 §7.
- **Avoid:** Claiming to be a data engineer. Say you use SQL for analysis and validation.

**D2. How many orders are in each status?**
- **Answer:** `GROUP BY` the status and count. It is the first query on any new table: it shows the shape of the data.
```sql
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY orders DESC;
```
- *Result on the practice data (generated):* 2 rows: (status=DELIVERED, orders=9) · (status=CANCELLED, orders=3)
- **Example:** A status you didn't expect (for example "REFUNDED") reveals an undocumented state.
- **FoodFlow:** Order state model, FF-SRS-001 §6.
- **Avoid:** Assuming the status values; look at the data first.

**D3. Calculate the order completion rate (KPI-07).**
- **Answer:** Delivered ÷ placed. Use conditional aggregation, and multiply by 100.0 so integer division can't truncate the result.
```sql
SELECT ROUND(100.0 * SUM(CASE WHEN status = 'DELIVERED' THEN 1 ELSE 0 END) / COUNT(*), 1) AS completion_pct
FROM orders;
```
- *Result on the practice data (generated):* 1 row: (completion_pct=75)
- **Example:** In SQL Server, `SUM(...) / COUNT(*)` on integers returns 0. That is why the query uses `100.0`.
- **FoodFlow:** KPI-07 (≥ 94 %), FF-OBJ-001.
- **Avoid:** Defining the denominator differently from the requirement. Payment-failed orders count as "placed" only if the KPI definition says so.

**D4. Show the cancellation rate by cause (KPI-08).**
- **Answer:** Group cancelled orders by cause and divide by **all** placed orders, using a scalar subquery for the total.
```sql
SELECT cancel_cause, COUNT(*) AS cancelled,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 1) AS pct_of_placed
FROM orders WHERE status = 'CANCELLED'
GROUP BY cancel_cause ORDER BY cancelled DESC;
```
- *Result on the practice data (generated):* 3 rows: (cancel_cause=restaurant, cancelled=1, pct_of_placed=8.3) · (cancel_cause=payment, cancelled=1, pct_of_placed=8.3) · (cancel_cause=customer, cancelled=1, pct_of_placed=8.3)
- **Example:** A business owner will ask "whose fault?", so the split by cause matters more than the total.
- **FoodFlow:** BO-05 tracks cancellations by cause.
- **Avoid:** Dividing by cancelled orders, which gives each cause's share of cancellations, not the rate.

**D5. Which restaurants have no orders?**
- **Answer:** `LEFT JOIN` from restaurants to orders, then keep the rows where the order side is `NULL` (an anti-join).
```sql
SELECT r.name FROM restaurant r LEFT JOIN orders o ON o.restaurant_id = r.restaurant_id
WHERE o.order_id IS NULL;
```
- *Result on the practice data (generated):* 1 row: (name=Green Leaf)
- **Example:** Onboarded but inactive restaurants are an Ops follow-up list.
- **FoodFlow:** Restaurant supply (launch criterion LRC-01).
- **Avoid:** Using `INNER JOIN`, which silently drops exactly the rows you're looking for.

**D6. Explain INNER JOIN vs LEFT JOIN.**
- **Answer:** `INNER JOIN` keeps only rows that match on both sides. `LEFT JOIN` keeps every row from the left table and fills `NULL` where nothing matches. Choose based on the question: "all restaurants, even with no orders" needs `LEFT`.
- **Example:** The count of riders with offers vs all riders, including those never offered work.
- **FoodFlow:** D5 above; rider supply analysis (TKT-003).
- **Avoid:** Putting a right-table filter in `WHERE` after a `LEFT JOIN`. It turns the query back into an inner join; put the condition in the `ON` clause instead.

**D7. Which restaurants have more than two delivered orders? (WHERE vs HAVING)**
- **Answer:** `WHERE` filters rows before grouping; `HAVING` filters groups after aggregation.
```sql
SELECT r.name, COUNT(*) AS delivered
FROM orders o JOIN restaurant r ON r.restaurant_id = o.restaurant_id
WHERE o.status = 'DELIVERED'
GROUP BY r.name HAVING COUNT(*) > 2;
```
- *Result on the practice data (generated):* 1 row: (name=Spice Route, delivered=4)
- **Example:** "Restaurants with an acceptance rate below 80 %" is a `HAVING` condition (BRU-11).
- **FoodFlow:** BRU-11 acceptance-rate review.
- **Avoid:** Writing `WHERE COUNT(*) > 2`. It's an error, and it shows you don't know the order in which SQL evaluates clauses.

**D8. Turn the event log into one row per order with each timestamp.**
- **Answer:** Pivot with conditional aggregation: `MAX(CASE WHEN event_type = … THEN event_at END)`.
```sql
SELECT order_id,
       MAX(CASE WHEN event_type = 'ACCEPTED'      THEN event_at END) AS accepted_at,
       MAX(CASE WHEN event_type = 'RIDER_ARRIVED' THEN event_at END) AS arrived_at,
       MAX(CASE WHEN event_type = 'PICKED_UP'     THEN event_at END) AS picked_at
FROM order_event GROUP BY order_id ORDER BY order_id LIMIT 3;
```
- *Result on the practice data (generated):* 3 rows: (order_id=101, accepted_at=2027-02-26 19:06, arrived_at=2027-02-26 19:26, picked_at=2027-02-26 19:29) · (order_id=102, accepted_at=2027-02-26 19:23, arrived_at=2027-02-26 19:41, picked_at=2027-02-26 19:52) · (order_id=103, accepted_at=NULL, arrived_at=NULL, picked_at=NULL)
- **Example:** Every time-based KPI starts from this shape.
- **FoodFlow:** The "KPI clocks" on the lifecycle (FF-PM-002); the event list in AC-056-01.
- **Avoid:** Joining the event table to itself once per event, which is slow and hard to read.

**D9. Calculate the average rider wait at pickup (KPI-06).**
- **Answer:** Wait = picked up − rider arrived, in minutes. SQLite uses `julianday`. SQL Server uses `DATEDIFF(minute, a, b)`; PostgreSQL uses `EXTRACT(EPOCH FROM b - a)/60`.
```sql
WITH t AS (
  SELECT order_id,
         MAX(CASE WHEN event_type = 'RIDER_ARRIVED' THEN event_at END) AS arrived,
         MAX(CASE WHEN event_type = 'PICKED_UP'     THEN event_at END) AS picked
  FROM order_event GROUP BY order_id)
SELECT ROUND(AVG((julianday(picked) - julianday(arrived)) * 24 * 60), 1) AS avg_wait_min,
       COUNT(*) AS orders_measured
FROM t WHERE arrived IS NOT NULL AND picked IS NOT NULL;
```
- *Result on the practice data (generated):* 1 row: (avg_wait_min=6.6, orders_measured=9)
- **Example:** KPI-06 is defined as a **median**, because one 40-minute wait distorts an average. SQLite has no `MEDIAN`; PostgreSQL has `PERCENTILE_CONT(0.5)`. Report whichever the KPI definition says.
- **FoodFlow:** KPI-06 (≤ 8 min). In the simulation it was off track at 9.5 min.
- **Avoid:** Calling an average "the KPI" when the definition says median.

**D10. Calculate the restaurant acceptance time per order (KPI-03).**
- **Answer:** Accepted − placed, per order, using the same pivot pattern.
```sql
WITH t AS (SELECT order_id,
             MAX(CASE WHEN event_type='PLACED'   THEN event_at END) AS placed,
             MAX(CASE WHEN event_type='ACCEPTED' THEN event_at END) AS accepted
           FROM order_event GROUP BY order_id)
SELECT order_id, ROUND((julianday(accepted) - julianday(placed)) * 1440, 0) AS accept_min
FROM t WHERE accepted IS NOT NULL ORDER BY accept_min DESC LIMIT 3;
```
- *Result on the practice data (generated):* 3 rows: (order_id=102, accept_min=3) · (order_id=112, accept_min=3) · (order_id=105, accept_min=2)
- **Example:** The slowest acceptances point to a specific restaurant or a peak hour.
- **FoodFlow:** KPI-03; TKT-001 (tablet sleep caused slow acceptance on day 1, simulated).
- **Avoid:** Ignoring orders never accepted. They belong in the cancellation analysis, not in the acceptance-time KPI.

**D11. Calculate the payment success rate (KPI-12).**
- **Answer:** The unit is the **attempt**, not the order: successful attempts ÷ all attempts.
```sql
SELECT COUNT(*) AS attempts,
       SUM(status = 'SUCCESS') AS successes,
       ROUND(100.0 * SUM(status = 'SUCCESS') / COUNT(*), 1) AS success_pct
FROM payment;
```
- *Result on the practice data (generated):* 1 row: (attempts=10, successes=7, success_pct=70)
- **Example:** `SUM(status = 'SUCCESS')` works in SQLite and MySQL; elsewhere use `SUM(CASE WHEN … THEN 1 ELSE 0 END)`.
- **FoodFlow:** KPI-12 (≥ 95 %). The gateway incident TKT-005 (simulated) shows why to report it with and without incidents.
- **Avoid:** Counting by order, which hides retries.

**D12. Find orders with more than one payment attempt.**
- **Answer:** `GROUP BY` the order with `HAVING COUNT(*) > 1`. This is the standard duplicate check.
```sql
SELECT order_id, COUNT(*) AS attempts,
       SUM(status = 'SUCCESS') AS successful
FROM payment GROUP BY order_id HAVING COUNT(*) > 1;
```
- *Result on the practice data (generated):* 2 rows: (order_id=109, attempts=2, successful=0) · (order_id=110, attempts=2, successful=1)
- **Example:** Two *successful* attempts on one order would mean a double charge, which is a Sev 1 money defect.
- **FoodFlow:** Idempotency requirement (FF-SRS-001 §1.4); payment gateway checks (FF-PGV-001).
- **Avoid:** Treating every retry as an error. One failure followed by one success is normal.

**D13. Rank restaurants by delivered revenue.**
- **Answer:** Use a window function. `RANK()` leaves gaps after ties; `DENSE_RANK()` doesn't; `ROW_NUMBER()` never ties.
```sql
SELECT r.name, SUM(o.item_total) AS revenue,
       RANK() OVER (ORDER BY SUM(o.item_total) DESC) AS rnk
FROM orders o JOIN restaurant r ON r.restaurant_id = o.restaurant_id
WHERE o.status = 'DELIVERED' GROUP BY r.name;
```
- *Result on the practice data (generated):* 4 rows: (name=Spice Route, revenue=1890, rnk=1) · (name=Cloud Bowl, revenue=640, rnk=2) · (name=Dosa Corner, revenue=560, rnk=3) · (name=Sweet Lane, revenue=220, rnk=4)
- **Example:** For a "top 3 restaurants" view, decide how ties should be shown before choosing the function.
- **FoodFlow:** Restaurant reporting in the admin panel (EP-12).
- **Avoid:** Using `LIMIT 3` alone when ties matter.

**D14. Show a running total of orders by day.**
- **Answer:** `SUM(COUNT(*)) OVER (ORDER BY day)`, a window over an aggregate.
```sql
SELECT DATE(placed_at) AS day, COUNT(*) AS orders,
       SUM(COUNT(*)) OVER (ORDER BY DATE(placed_at)) AS running_total
FROM orders GROUP BY DATE(placed_at) ORDER BY day;
```
- *Result on the practice data (generated):* 5 rows: (day=2027-02-26, orders=3, running_total=3) · (day=2027-02-27, orders=3, running_total=6) · (day=2027-02-28, orders=3, running_total=9) · (day=2027-03-01, orders=2, running_total=11) · (day=2027-03-02, orders=1, running_total=12)
- **Example:** Cumulative orders against a launch target.
- **FoodFlow:** Daily data in FF-KPI-001 §3 (simulated).
- **Avoid:** Calculating cumulative values in Excel by hand when the query can do it reproducibly.

**D15. Which customers ordered more than once (a repeat-rate proxy)?**
- **Answer:** Group by customer with `HAVING COUNT(*) >= 2`. The rate is repeat customers ÷ customers with at least 1 order.
```sql
SELECT customer_id, COUNT(*) AS orders FROM orders
GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
```
- *Result on the practice data (generated):* 3 rows: (customer_id=1, orders=3) · (customer_id=2, orders=2) · (customer_id=3, orders=2)
- **Example:** KPI-11 needs a **30-day** window. After 7 days it can only be a proxy, which is why the KPI review called it "not measurable yet".
- **FoodFlow:** KPI-11 (≥ 25 %); FF-KPI-001 used a 7-day proxy.
- **Avoid:** Reporting a 7-day figure as the 30-day KPI.

**D16. Rewrite the repeat rate with a CTE. Why use CTEs?**
- **Answer:** A CTE (`WITH`) names an intermediate step, which makes the logic readable and reviewable: a BA can walk a stakeholder through each step.
```sql
WITH per_customer AS (SELECT customer_id, COUNT(*) AS n FROM orders GROUP BY customer_id)
SELECT COUNT(*) AS customers,
       SUM(n >= 2) AS repeat_customers,
       ROUND(100.0 * SUM(n >= 2) / COUNT(*), 1) AS repeat_pct
FROM per_customer;
```
- *Result on the practice data (generated):* 1 row: (customers=8, repeat_customers=3, repeat_pct=37.5)
- **Example:** Each CTE maps to one line of the KPI definition.
- **FoodFlow:** KPI-11.
- **Avoid:** Nesting subqueries three levels deep in a query someone else has to review.

**D17. List refunds and how long each took; show pending ones.**
- **Answer:** `completed_at` is `NULL` while a refund is pending. Handle it explicitly with `CASE` or `COALESCE`, and don't let `NULL` silently drop rows.
```sql
SELECT order_id, amount,
       CASE WHEN completed_at IS NULL THEN 'PENDING'
            ELSE CAST(ROUND(julianday(completed_at) - julianday(initiated_at), 1) AS TEXT) || ' days' END AS turnaround
FROM refund ORDER BY order_id;
```
- *Result on the practice data (generated):* 3 rows: (order_id=103, amount=555, turnaround=2.6 days) · (order_id=106, amount=205, turnaround=PENDING) · (order_id=107, amount=120, turnaround=1.5 days)
- **Example:** Support needs the pending list; Finance needs the turnaround.
- **FoodFlow:** BR-07 and the BRD §10.4 refund-timing rule (refund initiated within 2 h of the decision; bank stage shown to the customer).
- **Avoid:** Averaging the turnaround and silently excluding pending refunds; say how many are pending.

**D18. Calculate the acceptance rate of dispatch offers per rider.**
- **Answer:** Accepted offers ÷ offers received, per rider.
```sql
SELECT rd.name, COUNT(*) AS offers,
       SUM(d.response = 'ACCEPTED') AS accepted,
       ROUND(100.0 * SUM(d.response = 'ACCEPTED') / COUNT(*), 0) AS accept_pct
FROM dispatch_offer d JOIN rider rd ON rd.rider_id = d.rider_id
GROUP BY rd.name ORDER BY accept_pct;
```
- *Result on the practice data (generated):* 3 rows: (name=R-Bala, offers=5, accepted=3, accept_pct=60) · (name=R-Chris, offers=5, accepted=3, accept_pct=60) · (name=R-Amit, offers=4, accepted=3, accept_pct=75)
- **Example:** A low rate may mean bad offers (long pickups), not lazy riders. Check the distance before blaming anyone.
- **FoodFlow:** BRU-13 offer timeout (30 s); PH-04 (rider trust).
- **Avoid:** Using a metric to judge people before validating what drives it.

**D19. When are the peak hours?**
- **Answer:** Extract the hour and count. SQLite uses `strftime('%H', …)`, SQL Server `DATEPART(hour, …)`, PostgreSQL `EXTRACT(HOUR FROM …)`.
```sql
SELECT strftime('%H', placed_at) AS hour, COUNT(*) AS orders
FROM orders GROUP BY hour ORDER BY orders DESC, hour LIMIT 3;
```
- *Result on the practice data (generated):* 3 rows: (hour=19, orders=6) · (hour=20, orders=4) · (hour=13, orders=1)
- **Example:** Peak demand at 19:00–20:00 compared with riders online then.
- **FoodFlow:** TKT-003: 19 of 42 riders online at peak (simulated); alert A-09.
- **Avoid:** Planning capacity on daily averages.

**D20. Average rating by restaurant, with sample size.**
- **Answer:** Always show `n` next to an average. Three ratings is not a trend.
```sql
SELECT r.name, ROUND(AVG(rt.stars), 2) AS avg_stars, COUNT(rt.stars) AS n
FROM restaurant r JOIN orders o ON o.restaurant_id = r.restaurant_id
LEFT JOIN rating rt ON rt.order_id = o.order_id
GROUP BY r.name HAVING COUNT(rt.stars) > 0 ORDER BY avg_stars DESC;
```
- *Result on the practice data (generated):* 3 rows: (name=Spice Route, avg_stars=4.5, n=4) · (name=Cloud Bowl, avg_stars=4, n=1) · (name=Dosa Corner, avg_stars=2.5, n=2)
- **Example:** Early raters are often enthusiasts (FF-KPI-001 note on KPI-10).
- **FoodFlow:** KPI-10 (≥ 4.2).
- **Avoid:** Ranking restaurants on 2 ratings.

**D21. What's the difference between COUNT(*), COUNT(column) and COUNT(DISTINCT column)?**
- **Answer:** `COUNT(*)` counts rows. `COUNT(col)` counts non-`NULL` values. `COUNT(DISTINCT col)` counts unique non-`NULL` values.
```sql
SELECT COUNT(*) AS orders, COUNT(rider_id) AS with_rider, COUNT(DISTINCT rider_id) AS riders_used
FROM orders;
```
- *Result on the practice data (generated):* 1 row: (orders=12, with_rider=9, riders_used=3)
- **Example:** The rating response rate is `COUNT(rating) ÷ COUNT(delivered orders)`.
- **FoodFlow:** KPI-10 response rate (49 % in the simulation).
- **Avoid:** Using `COUNT(col)` when you meant all rows.

**D22. Find delivered orders that have no DELIVERED event (data validation).**
- **Answer:** Use `NOT EXISTS`, an anti-join that checks two sources agree. Expected result: zero rows.
```sql
SELECT o.order_id FROM orders o
WHERE o.status = 'DELIVERED'
  AND NOT EXISTS (SELECT 1 FROM order_event e WHERE e.order_id = o.order_id AND e.event_type = 'DELIVERED');
```
- *Result on the practice data (generated):* 0 rows
- **Example:** Reconciliation queries like this are good UAT and production checks.
- **FoodFlow:** AC-056-01 (event log completeness); BR-25.
- **Avoid:** `NOT IN` with a subquery that can return `NULL`: it then returns nothing at all.

**D23. Estimate commission earned per restaurant, with two pricing models.**
- **Answer:** Use `CASE` for the business rule. Percentage restaurants pay `item_total × pct`; flat-fee restaurants pay a fixed amount per order. The ₹20 flat fee here is an **assumption** for practice.
```sql
SELECT r.name, r.pricing_model,
       ROUND(SUM(CASE WHEN r.pricing_model = 'PERCENT' THEN o.item_total * r.commission_pct / 100.0
                      ELSE 20 END), 2) AS commission
FROM orders o JOIN restaurant r ON r.restaurant_id = o.restaurant_id
WHERE o.status = 'DELIVERED' GROUP BY r.name, r.pricing_model ORDER BY commission DESC;
```
- *Result on the practice data (generated):* 4 rows: (name=Spice Route, pricing_model=PERCENT, commission=283.5) · (name=Dosa Corner, pricing_model=PERCENT, commission=78.4) · (name=Cloud Bowl, pricing_model=FLAT, commission=40) · (name=Sweet Lane, pricing_model=PERCENT, commission=26.4)
- **Example:** Rule parameters belong in a table, not hard-coded. The query mirrors the business rule, so a reviewer can trace it.
- **FoodFlow:** D-07 (percentage and flat-fee models); BR-24.
- **Avoid:** Hard-coding a business value without saying where it comes from.

**D24. Find events that happened in an impossible order (pickup before food ready).**
- **Answer:** Pivot the events, then compare the timestamps. Data-quality checks come before you trust a KPI.
```sql
WITH t AS (SELECT order_id,
             MAX(CASE WHEN event_type='FOOD_READY' THEN event_at END) AS ready,
             MAX(CASE WHEN event_type='PICKED_UP'  THEN event_at END) AS picked
           FROM order_event GROUP BY order_id)
SELECT order_id FROM t WHERE picked < ready;
```
- *Result on the practice data (generated):* 0 rows
- **Example:** If restaurants tap "food ready" late, wait times are wrong. That was the simulated cause behind KPI-06.
- **FoodFlow:** KPI-06 reading in FF-KPI-001; R-15.
- **Avoid:** Reporting a KPI without saying what checks the data passed.

**D25. UNION vs UNION ALL?**
- **Answer:** `UNION` removes duplicates, which costs a sort. `UNION ALL` keeps every row. Use `UNION ALL` unless you deliberately want de-duplication.
```sql
SELECT 'refund' AS type, order_id FROM refund
UNION ALL
SELECT 'low_rating', order_id FROM rating WHERE stars <= 2
ORDER BY order_id;
```
- *Result on the practice data (generated):* 4 rows: (type=refund, order_id=103) · (type=low_rating, order_id=105) · (type=refund, order_id=106) · (type=refund, order_id=107)
- **Example:** A combined "orders needing follow-up" list for Support.
- **FoodFlow:** The Support queue idea (FF-BUM-001).
- **Avoid:** Using `UNION` and losing legitimate repeated rows.

**D26. Does a BA need to know about indexes and performance?**
- **Answer:** You need to know enough to write NFRs and to spot risk, not to tune databases. Large tables need indexes on filter and join columns; reports run on production tables can slow the live system.
- **Example:** "Reports run on a replica, not production" is a reasonable NFR to raise.
- **FoodFlow:** NFR-PERF-01..05; the KPI exports in UAT-46.
- **Avoid:** Specifying an index design in a requirement; describe the outcome (response time) instead.

**D27. Someone reports a KPI value. How do you validate it?**
- **Answer:**
  1. Check the definition: numerator, denominator, filters and time window.
  2. Re-run it independently.
  3. Reconcile with another source (gateway report vs payment table).
  4. Check data quality (D22, D24).
  5. Check the sample size.

  Disagreements are usually about the definition, not the arithmetic.
- **Example:** KPI-12 differs between "per order" and "per attempt".
- **FoodFlow:** FF-OBJ-001 KPI register (formula and source per KPI).
- **Avoid:** Accepting a dashboard number because it's on a dashboard.

**D28. Explain primary keys, foreign keys and normalisation simply.**
- **Answer:** A primary key uniquely identifies a row. A foreign key points to a row in another table. Normalisation stores each fact once, to avoid contradictions. The BA's use: reading a data model and asking about relationships ("can an order have two riders?").
- **Example:** `rating.order_id` is both a primary key and a foreign key, which enforces one rating per order.
- **FoodFlow:** The ER diagram in FF-SRS-001 §7.1 (`ORDER ||--o| RATING`).
- **Avoid:** Leaving cardinality questions to the developers. They are business rules.

**D29. "Which restaurants make riders wait longest?" Write it.**
- **Answer:** Translate first: wait = picked up − rider arrived, per order, averaged per restaurant, with `n`. Then write the query.
```sql
WITH t AS (SELECT order_id,
             MAX(CASE WHEN event_type='RIDER_ARRIVED' THEN event_at END) AS arrived,
             MAX(CASE WHEN event_type='PICKED_UP'     THEN event_at END) AS picked
           FROM order_event GROUP BY order_id)
SELECT r.name, COUNT(*) AS n,
       ROUND(AVG((julianday(t.picked) - julianday(t.arrived)) * 1440), 1) AS avg_wait_min
FROM t JOIN orders o ON o.order_id = t.order_id JOIN restaurant r ON r.restaurant_id = o.restaurant_id
WHERE t.arrived IS NOT NULL AND t.picked IS NOT NULL
GROUP BY r.name ORDER BY avg_wait_min DESC;
```
- *Result on the practice data (generated):* 4 rows: (name=Dosa Corner, n=2, avg_wait_min=11.5) · (name=Spice Route, n=4, avg_wait_min=7.2) · (name=Cloud Bowl, n=2, avg_wait_min=2.5) · (name=Sweet Lane, n=1, avg_wait_min=2)
- **Example:** The result supports a conversation with specific restaurants about prep times, using evidence instead of anecdotes.
- **FoodFlow:** Recommendation 1 in FF-PORT-001 §16 (prep-time accuracy).
- **Avoid:** Writing SQL before agreeing the definition with whoever asked.

**D30. Use SQL to test a business rule in UAT: refunds start within 2 hours of the refund decision (BRD §10.4). Test it for cancellations.**
- **Answer:** Join each refund to its cancellation event and flag any refund that started more than 2 hours later.
```sql
SELECT f.order_id,
       ROUND((julianday(f.initiated_at) - julianday(e.event_at)) * 24, 2) AS hours_to_refund,
       CASE WHEN (julianday(f.initiated_at) - julianday(e.event_at)) * 24 <= 2 THEN 'PASS' ELSE 'FAIL' END AS within_2h
FROM refund f JOIN order_event e ON e.order_id = f.order_id AND e.event_type = 'CANCELLED'
ORDER BY f.order_id;
```
- *Result on the practice data (generated):* 2 rows: (order_id=103, hours_to_refund=0.1, within_2h=PASS) · (order_id=106, hours_to_refund=0.13, within_2h=PASS)
- **Example:** Order 107's refund (missing item) doesn't appear. Its "decision" is the Support approval, which this practice data doesn't record, so this query can only test cancellations. Say so when presenting the result.
- **FoodFlow:** BRD §10.4 refund-timing rule (the workshop's provisional BRU-16, renumbered in BRD Appendix B); UAT money scenarios (FF-UATSC-001).
- **Avoid:** Testing a rule only through the screen when the data can prove it for every case.
