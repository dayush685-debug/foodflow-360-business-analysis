# FoodFlow Business User Manual – R1.0

| Document Control | |
|---|---|
| Document ID | FF-BUM-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: support channel, menu edits, refunds (QI-10, 14, 36). Before that: v1.1 – §3.1 step 4 and §6.7 note added from hypercare (Phase 12, pending Gate 12). v1.0 approved at Gate 11 |
| Owner | Ayush Dubey, Business Analyst |
| Co-authors / reviewers | Vikram Singh (Ops), Pooja (Ops desk), Meera Joshi (Support), Priya Nair (Finance), Sana Sheikh (UX) – fictional |
| Approver | Vikram Singh, Head of Operations (business owner of this manual) |
| Written | 15-Dec-2026 (project calendar: issued 25-Feb-2027 for training) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Readers | Restaurant owners and staff, riders, Ops, Support, Finance. Customers use in-app help; §8 gives Support the answers to their questions |

> **[SIMULATED SYSTEM]** FoodFlow is fictional; screens named here follow the approved wireframes (FF-UX-003). The rules and amounts are the approved business rules (FF-BRC-001 v1.5).

## 1. How to Use This Manual
Every section is a list of **tasks**: what you want to do, then the steps. Rules that affect money are in **bold**. If the screen and this manual disagree, call Ops; do not guess.

## 2. Getting Help
| You are | Call / message | Hours |
|---|---|---|
| Restaurant or rider | Ops helpline (number on your welcome card) | 10:00–01:00 |
| Customer | In-app Help → report an issue or request a call-back | 10:00–01:00 |
| FoodFlow staff with a system problem | On-call developer (escalation sheet) | 10:00–01:00 during hypercare |

---

## 3. Restaurants (Owner and Staff)
### 3.1 Set up the tablet before service
1. Plug the tablet in. Open Chrome and log in to the FoodFlow dashboard.
2. Tap **Allow sound** when asked.
3. Check the top bar shows **"Screen will stay on"**. If it shows **"Screen may sleep"**, change the tablet's screen timeout to "Never" and tell Ops.
4. **Battery saver off** *(v1.1, after TKT-001)*: in the tablet settings, turn off battery optimisation for Chrome. Battery saver can let the screen sleep even when the dashboard says "Screen will stay on". Ops checks this at onboarding.
5. Keep the dashboard tab open. Do not open other apps on top of it during service.

### 3.2 New orders
- A new order **rings every 10 seconds** and shows a full-width banner until someone taps **Acknowledge**.
- If two orders arrive, it keeps ringing until **both** are acknowledged.
- **You have 3 minutes to accept.** After 2 minutes Ops is alerted; at 3 minutes the order is cancelled automatically, the customer gets a full refund, and the cancellation counts against your restaurant.

### 3.3 Accept or reject
1. Tap the order → **Accept** → choose the prep time (the time until the food is packed and ready).
2. To reject, tap **Reject** and pick a reason. **The customer is refunded in full and you are not paid for that order.**

### 3.4 While cooking
- **Need more time?** Tap **Extend** once (up to 10 minutes). The customer and the rider see the new time. You can extend only **once** per order.
- **Food packed?** Tap **Ready**. If a rider is not yet assigned, the search starts immediately.
- FoodFlow sends the rider to arrive when the food will be ready, so an accurate prep time means less waiting for both of you.

### 3.5 Cancellations – what happens and what you are paid
| Situation | Customer refund | Are you paid for the order? |
|---|---|---|
| Customer cancels **before you accept** | 100 % | No (nothing to cook) |
| Customer cancels **within 60 seconds after you accept** | 100 % | **Yes – FoodFlow pays you** (pilot rule, D-16). You also get a "Stop preparing" alert |
| Customer cancels later than 60 s, before pickup | 0 % (unless Support makes an exception) | Yes |
| You do not accept within 3 minutes | 100 % | No; counts against you |
| You reject or cancel | 100 % | No |
| No rider found 15 min after food is ready | 100 % | **Yes**, FoodFlow bears the cost |
| Order not delivered after pickup, or COD customer refuses | 100 % / – | **Yes**, FoodFlow bears the cost |

**Restaurant-caused cancellations:** more than 3 in a week flags your restaurant for an Ops review. In the pilot there is **no money penalty** (TBD-02).

### 3.6 Menu and stock
- **Item sold out?** Tap the switch next to it. Customers see it unavailable within seconds. Switch it back when you have stock.
- **Change a price, name, description or photo:** owner login → Menu → Edit. Changes apply to new orders only.
- **New item, category or add-on:** send it to Ops, who load it for you (D-15).
- **Close for a while:** Store → **Pause** → choose when to reopen. The store reopens by itself at that time.

### 3.7 Staff logins
Owners create staff logins under **Team**. Staff can handle orders and stock; they **cannot** see payouts or change prices.

### 3.8 Statements and payouts
- Week = Monday to Sunday; **paid on Wednesday**.
- Statement: gross order value − commission or flat fee − refunds you are responsible for − statutory deductions = net payout.
- **Refunds for missing or wrong items** that were your fault are deducted at the **item value without GST** (e.g., a ₹45 naan, not ₹47.25). FoodFlow handles the GST part (DQ-20).

---

## 4. Riders
### 4.1 Start and stop work
- Tap **Go online** to receive offers and **Go offline** when you stop. Your location is used only while you are online.
- You must be verified and have completed orientation before you can go online.

### 4.2 Offers
- Each offer shows the **restaurant, pickup distance, drop distance and your earnings**, with **30 seconds** to decide.
- **Declining has no penalty.** The offer simply goes to the next rider.
- You will not get cash-on-delivery offers while you hold **₹2,000 or more** in cash.

### 4.3 Pickup and delivery
1. **Navigate** opens Google Maps.
2. At the restaurant, tap **Arrived**. If the food isn't ready, the app shows the expected time.
3. Tap **Picked up**. You must be within about 200 m of the restaurant; the app allows for weak GPS indoors.
4. The drop card shows the full address **including the landmark** the customer wrote.
5. At the door, ask the customer for the **4-digit OTP** and enter it to complete the delivery.
6. **Customer can't give the OTP?** After 3 wrong tries, tap **Call Ops**. Ops can complete the delivery and must record a reason.

### 4.4 Cash on delivery (COD)
- The app shows **"Collect ₹X"** before the Deliver step. Collect exactly that amount and confirm.
- **Deposit your cash every day by UPI** to FoodFlow's account. Finance records the deposit.
- **If your deposit is less than the cash you collected** (BRU-49, D-14):
  1. The shortfall appears in your account and Ops tells you.
  2. You confirm it (or say why it's wrong, and Ops reviews it).
  3. **Only the shortfall** is deducted from your next payout. **Your payout is never stopped in full.**

### 4.5 Earnings and payouts
- See earnings by **order, day and week** in **Earnings**.
- Payouts every **Monday and Thursday** to your bank account. The app amount matches the payout statement exactly.

### 4.6 Safety
If you feel unsafe, stop and call Ops. The in-app SOS button comes in the next release (R1.1).

---

## 5. Ops
### 5.1 The live board
| Flag | Means | Do this |
|---|---|---|
| 🔴 **Not accepted** | Placed > 2 min, not accepted | Call the restaurant; check their tablet |
| 🟠 **No rider** | No rider 5 min after the search started | Call nearby riders; assign manually |
| 🟡 **Late** | ETA now > 10 min later than first promised | Check restaurant and rider; Support may contact the customer |

Use the **filters** (flag, status). They stay applied while the board refreshes every 10 s.

### 5.2 Assign or reassign a rider
Order → **Assign** → pick a rider. The system blocks riders who are offline, already on a trip, or (for COD) at the ₹2,000 cash limit. **These checks cannot be overridden.**

### 5.3 Cancel an order
Order → **Cancel** → choose a **cause code** (e.g., restaurant closed early, rider accident, customer unreachable). The cause decides the refund and who bears the cost. Choose carefully: it feeds payouts and KPIs.

### 5.4 Delivery OTP override
Order → **More** → **Override OTP**. A reason is mandatory, and the override appears in the audit log.

### 5.5 Change configuration
Admin → **Settings** → choose the parameter → new value → reason → **submit for approval**.
- Ops parameters (timers, zone, dispatch) are changed by Ops.
- Money parameters (fees, COD cap, cash limit, refund limits, cost bearer) are changed by Finance.
- Every change is logged with before and after values. New values apply to **new orders only**.

### 5.6 Verify restaurants and riders
A restaurant goes live only with FSSAI, PAN, GST (if applicable), bank details, a signed agreement and at least one menu category. A rider becomes eligible only after documents **and** orientation are recorded.

### 5.7 Business alerts
Alert responses are listed in FF-TECH-001 §7 (A-01..A-08) and FF-PLM-001 (A-09, A-10). When an alert fires, the first action is always yours; call the on-call developer if the system itself looks wrong.

---

## 6. Finance
### 6.1 Daily COD reconciliation
Admin → Finance → **COD reconciliation** → date → export. Each rider shows collected, deposited and variance. Record deposits by UPI reference.

### 6.2 Payouts
1. Restaurants: generate the weekly statement (Mon–Sun) on Tuesday; pay on Wednesday.
2. Riders: generate on Monday and Thursday.
3. **Maker-checker:** one Finance user prepares the bank file; a **different** Finance user approves it before upload.
4. The CSV amounts are numeric, so totals can be checked in a spreadsheet before upload.

### 6.3 COD shortfall procedure (BRU-49, D-14)
1. Variance flagged in reconciliation → tell Ops the same day.
2. Ops confirms with the rider. Once the rider acknowledges it, Finance enters the deduction against the **next** payout.
3. Disputed → Ops review first; no deduction until it is resolved.
4. **Never withhold a whole payout.** Record each deduction with its reconciliation date.

### 6.4 Grace-period cancellations (BRU-22, D-16)
Orders cancelled by the customer within 60 s after acceptance appear on the restaurant statement as **paid**, with cost bearer **FoodFlow**. Finance reports the weekly total to the Sponsor. The rule is reviewed after 4 pilot weeks.

### 6.5 Manual refund queue
A refund that fails 3 times arrives in **Finance → Manual refunds**. Pay it by bank or UPI within 3 working days, enter the UTR, and the customer sees "Refunded". Items older than 3 days are highlighted.

### 6.6 Invoices
Every delivered order has a GST invoice: sequential number, FoodFlow GSTIN, 5 % / 18 % tax lines, and the date in IST. Customers download it from the order page.

### 6.7 Gateway settlement
Each morning, compare the gateway settlement report with FoodFlow payments and the bank credit (FF-PGV-001 PG-18). *(v1.1, after TKT-008)* For refunded payments the gateway shows **GST on its fee as a separate line**; match it separately, it is not a shortfall.

---

## 7. Support
### 7.1 Item problems and refunds
Order → **Issues** → see what the customer reported (photo, items) → choose items → **Refund**.
- Up to **₹300**: you can issue it.
- Above ₹300: it goes to **Ops approval** automatically.
- Item refunds cover the item and its tax; **not** delivery or platform fees, unless the whole order failed.

### 7.2 Re-enable cash on delivery
COD is switched off after a customer refuses one COD order. If the refusal was not the customer's fault, choose Customer → **Re-enable COD** and record the reason.

### 7.3 Refund status – what to tell the customer
| Status in admin | Tell the customer |
|---|---|
| Initiated | "Your refund has been sent. UPI usually shows it quickly; cards and banks can take a few working days." |
| Failed – in Finance queue | "Your bank didn't accept it. We'll pay you by bank transfer within 3 working days." |
| Refunded (UTR shown) | Give the reference number |

---

## 8. Customer Questions (for Support)
| Question | Answer |
|---|---|
| "Why was I charged ₹0 refund when I cancelled?" | Free cancellation is for 60 seconds after the restaurant accepts. After that the food is being prepared. The refund amount is shown before you confirm. Support can review exceptions |
| "Why can't I pay cash?" | Cash is available for orders up to ₹800, and is paused after a refused cash order |
| "Where's my rider?" | You can see the rider on the map once the order is picked up |
| "Can I use a promo code / tip / schedule an order?" | Not yet. Promo codes are coming soon; we've noted your request |
| "I need a GST invoice" | Order page → Download invoice |

## 9. Troubleshooting
| Problem | Who | Fix |
|---|---|---|
| Dashboard not ringing | Restaurant | Check "Allow sound" and "Screen will stay on"; reload; call Ops |
| OTP SMS not received | Anyone | Wait 30 s, then Resend; check network; call Support |
| Rider can't confirm pickup | Rider | Move closer to the entrance and try again; call Ops if it still fails |
| Rider not getting offers | Rider | Online? Cash ≥ ₹2,000? Battery saver off? |
| Statement total looks wrong | Restaurant | Ask Ops; Finance compares with the order lines |
