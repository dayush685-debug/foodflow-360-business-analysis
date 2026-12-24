# Requirement Clarification Documents (RCD-01 to RCD-03)

| Document Control | |
|---|---|
| Document ID | FF-RCD-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: packaging inside item price (QI-14). Before that: v1.0 Approved at Gate 7 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Priya Nair (Finance), Vikram Singh (Ops), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: 29-Jan – 02-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

The clarification log (FF-DCL-001) answers single questions. A **requirement clarification document** is written when developers need **worked examples across many cases**: for time, money or concurrency, where an ambiguity becomes a defect or a financial error. Each example below is meant to become a unit test (DoD D2) and a QA test case (Phase 8). These documents **clarify** the approved SRS; they introduce no new requirements.

---

## RCD-01 Dispatch Timing – Worked Timelines
**Source:** DQ-12 · **Rules:** BRU-12 – 17, BRU-25 · **Spec:** SRS §5.2 · **Stories:** US-045 – 047

Formula: `FRT = accepted_at + prep_time` · `dispatch_at = FRT − rider_travel_time − buffer (2 min)` · search starts at `max(now, dispatch_at)`.

Base case for every row: order accepted at **19:59** with prep **15 min** → FRT **20:14**; nearest rider travel time **6 min**.

| # | Situation | Calculation | Expected behaviour |
|---|---|---|---|
| 1 | Normal | 20:14 − 6 − 2 = **20:06** | Search starts 20:06 |
| 2 | Short prep (5 min) and rider far (travel 9) | FRT 20:04 − 9 − 2 = 19:53 ≤ now | Search starts **immediately** (AC-045-02) |
| 3 | Restaurant extends +5 at 20:03 (before search) | FRT 20:19 → dispatch_at 20:11 | Search moves to 20:11; customer ETA +5 (no alert: slip ≤ 10 min) |
| 4 | Extends +5 at 20:08, rider already accepted at 20:06 | FRT 20:19 | **Same rider** keeps the order and sees the new ready time; no reassignment |
| 5 | Food marked READY at 20:09 while dispatch_at is 20:11 (case 3) | – | Search starts **immediately** (AC-045-03) |
| 6 | Nobody accepts after search starts at 20:06 | +5 min | Ops alert at **20:11**; search continues (BRU-17) |
| 7 | READY at 20:14, still no rider | +15 min | Ops prompted to cancel at **20:29**; if cancelled: 100 % refund, restaurant paid (BRU-25) |
| 8 | Rider A declines at 20:06:20 | – | Offer goes to the next eligible rider; A is not re-offered this order before 20:16 |
| 9 | Assigned rider goes offline at 20:10 before pickup | – | Order returns to search immediately; Ops flagged (EX-03) |
| 10 | Maps travel-time call fails | straight-line × 1.4 | Ranking uses the fallback; warning logged (BRU-16, AC-046-04) |
| 11 | Rider on a COD order has cash-in-hand ₹2,000 | – | Rider skipped for COD offers (BRU-32, AC-046-02) |

**Edge decision recorded:** the travel time used in `dispatch_at` is the **current nearest eligible rider's** time, recomputed when the search is scheduled (cached 60 s). If riders move in the meantime, search may start a little early or late. This is accepted as within the 2-minute buffer (CTO).

---

## RCD-02 Money Calculations – Worked Examples
**Source:** DQ-01, DQ-02, DQ-18 · **Rules:** BRU-02 – 05, 28, 29, 30, 45 · **Spec:** SRS §5.1, §5.4 · **Stories:** US-010, 013, 054, 057

All amounts are computed in **paise**. Rounding is applied **once**, half-up to the nearest rupee, on the amount payable only. Tax rates below are **illustrative (TBD-01)**: 5 % on food and packaging, 18 % on delivery and platform fees.

### Example A – bill with rounding up (wireframe order FF-10482)
| Line | Calculation | Amount |
|---|---|---|
| Item total | 250 + 2 × 45 (packaging is inside the item price in R1.0) | ₹340.00 |
| Delivery fee | 1.8 km → slab ≤ 3 km | ₹20.00 |
| Platform fee | fixed | ₹5.00 |
| GST on food | 5 % × 340 | ₹17.00 |
| GST on fees | 18 % × 25 | ₹4.50 |
| Subtotal | | ₹386.50 |
| Rounding | half-up | +₹0.50 |
| **Amount payable** | | **₹387** |

*v1.1:* R1.0 has no separate packaging line, because US-027 is planned for R1.1 and restaurants include packaging in item prices until then (FF-MVP-001 §3). v1.0 of this example showed ₹20 packaging on top of lower item prices. The totals and refunds are unchanged.

### Example B – rounding down
Item total ₹199, delivery 3.2 km → ₹30 (AC-010-02 boundary), platform ₹5. GST food 5 % × 199 = ₹9.95; GST fees 18 % × 35 = ₹6.30. Subtotal ₹250.25 → rounding −₹0.25 → **₹250**.

### Example C – minimum order and COD cap (BRU-02, BRU-30 v1.3)
| Case | Result |
|---|---|
| Item total ₹98 | Pay disabled: "Add ₹1 more to order" (AC-010-03). The minimum applies to the **item total** |
| Amount payable ₹800 | COD offered |
| Amount payable ₹801 | COD hidden – the cap applies to the **amount payable** (DQ-02) |

### Example D – refunds (SRS §5.4)
| Case | Calculation | Refund |
|---|---|---|
| Whole-order refund on FF-10482 (e.g. BRU-20) | Everything paid, including rounding | **₹387.00** |
| One Butter Naan missing | 45 + GST 5 % × 45 = 2.25 | **₹47.25** (fees and rounding not refunded) |
| Paneer Butter Masala quality issue | 250 + 5 % × 250 = 12.50 | **₹262.50** – within Support's ₹300 limit |
| Whole biryani order quality, ₹520 | > ₹300 | Needs Ops/Finance approval (AC-054-02) |
| Any refund on a COD order | Same amounts | Paid by UPI or bank transfer after details are captured (BRU-29) |

### Example E – restaurant share of an order *(illustrative)*
**[ASSUMPTION – to confirm with Finance and the tax advisor (CR-02):** commission base = item total, excluding GST; GST on food is paid by FoodFlow as the e-commerce operator.**]**

| Line | % model (12 %) | Flat-fee model (₹30 per order, illustrative) |
|---|---|---|
| Restaurant gross (item total, packaging included in the price) | ₹340.00 | ₹340.00 |
| Commission or fee | −₹40.80 | −₹30.00 |
| Restaurant-fault refund on this order (naan, ex-GST) | −₹45.00 | −₹45.00 |
| Statutory deductions | per tax advisor | per tax advisor |
| **Net before statutory deductions** | **₹254.20** | **₹265.00** |

**Open question for Finance (logged as DQ-20, due S3):** is the GST portion of a restaurant-fault refund (₹2.25 here) recovered from the restaurant or absorbed by FoodFlow?

---

## RCD-03 Concurrent Actions (Race Conditions)
**Source:** DQ-13 · **Spec:** SRS §6 state model · **Principle:** the server decides, in the order changes are saved (each order has a version number). A client action based on an old version is rejected with "Order status changed", and the screen refreshes. **Nothing is decided by device clocks** (IX-04).

| # | Action 1 | Action 2 (same moment) | Rule | Outcome |
|---|---|---|---|---|
| 1 | Customer cancels (PLACED) | Restaurant accepts | First save wins | Cancel first → 100 % refund, restaurant sees "Cancelled". Accept first → customer's sheet re-quotes: within grace → 100 % (BRU-22) |
| 2 | Restaurant rejects | 180 s timer expires | First save wins | Both are restaurant-cost cancellations; the cause code records which (KPI-04) |
| 3 | Rider accepts offer at 29.9 s | Offer expires at 30 s (server) | Server time | Accepted only if saved before the server expiry; otherwise "Offer expired" |
| 4 | Two riders accept | – | Shouldn't happen (offers are sequential) | Guarded anyway: second gets "Order assigned to another rider" |
| 5 | Ops cancels | Rider completes OTP delivery | First save wins | If DELIVERED first, cancel is refused – Ops uses the refund flow instead |
| 6 | Success webhook arrives at 16 min | Order already auto-failed at 15 min | Order stays PAYMENT_FAILED | Money auto-refunded (BRU-27); order **not** revived; customer notified |
| 7 | Restaurant changes a price | Customer is on checkout | Revalidation at Pay | Bill refreshes and must be confirmed again (AC-010-04) |
| 8 | Store paused | Customer taps Pay | Check at order creation | "Restaurant just stopped taking orders" – cart kept, no charge |
| 9 | Customer cancels within grace | Restaurant taps "Mark ready" | First save wins | If cancel first → restaurant gets a repeating alert (AC-019-06) and the customer gets 100 % (BRU-22). **Gap: no rule says who bears the cost of food already prepared** → DQ-21 |
| 10 | Config change (fee ₹20 → ₹15) | Customer already on checkout | Same as row 7: revalidation at Pay | The bill refreshes with the new fee and must be confirmed again (AC-010-04); orders already placed keep the old fee (AC-055-01). The amount charged always equals the amount last shown (BRU-45) |
