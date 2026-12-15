# Release Notes – FoodFlow R1.0 (Indore Pilot)

| Document Control | |
|---|---|
| Document ID | FF-RN-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA), Vikram Singh (Ops), Priya Nair (Finance) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Written | 15-Dec-2026 (project calendar: 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Audience | FoodFlow Ops, Support, Finance, management; restaurant and rider partners (§8 has partner-facing text) |

> ⚠ **[SIMULATED]** This describes a release of fictional software. No build, store listing or deployment exists.

## 1. Release Identification
| Component | Version | Built from | Channel |
|---|---|---|---|
| Backend services | 1.0.0 | RC2.3 | Production cloud (India region) |
| Restaurant dashboard (web) | 1.0.0 | RC2.3 | Browser – Chrome on tablet, phone or desktop |
| Admin panel (web) | 1.0.0 | RC2.3 | Browser – Chrome on desktop |
| Customer app (Android) | 1.0.0 | RC2.1 client (no client changes after RC2.1) | Google Play – public listing |
| Rider app (Android) | 1.0.0 | RC2.2 client (landmark fix UDEF-02) | Google Play – public listing; login only for verified riders |
| iOS apps | – | Not in R1.0 (D-02) | – |

**Planned go-live:** Fri 26-Feb-2027, 11:00 IST, pilot zone Indore (≈ 5 km), subject to Gate 11.

## 2. What R1.0 Does (by user)
| User | Main capabilities | Stories |
|---|---|---|
| Customers | OTP login; address with map pin and landmark; open restaurants that deliver to you; search and filters; menus with veg markers; one-restaurant cart; **fully itemised bill before paying**; UPI, card, net banking or cash on delivery (up to ₹800); live status and rider location after pickup; early delay alert; delivery OTP; cancel with refund shown first; report item problems with photo; refund status; ratings | US-001–002, 004–010, 012–022 |
| Restaurants | Repeating new-order alert until acknowledged; accept with prep time or reject; extend prep once; mark ready; one-tap stock on/off; open, close or pause with auto-resume; menu editing; staff logins with limited access | US-024–026, 028–031 |
| Riders | Online/offline; offers showing pickup distance, drop distance and earnings (30 s to respond, no penalty for declining); navigation; full drop address with landmark; OTP delivery; COD amount and cash-in-hand; earnings by order, day and week | US-036–042 |
| Ops | Live board with Not-accepted / No-rider / Late flags and filters; manual assign or reassign; cancel with cause; delivery-OTP override with reason; restaurant and rider verification; **configuration without a release** (zone, fees, commission model, limits, timers) | US-045–053, 055 |
| Support | Refunds up to ₹300 (above → Ops approval); re-enable COD; issues per order | US-054 |
| Finance | Restaurant and rider payout statements; daily COD reconciliation with variance per rider; manual refund queue; GST invoices; audit log of all admin actions | US-056–059 |

**Dispatch:** riders are sought when the food is expected to be ready, minus travel time (prep-time-aware dispatch, US-045). This is FoodFlow's main operational differentiator.

## 3. Business Rules in Force at Launch (key values)
| Rule | Value at launch | Change by |
|---|---|---|
| Restaurant acceptance timeout (BRU-08) | 180 s; Ops alerted at 120 s | Ops |
| Free cancellation (grace) after acceptance (BRU-22) | 60 s, 100 % refund. **If the restaurant had accepted, it is still paid and FoodFlow bears the cost** (D-16, pilot) | Finance |
| COD cap (BRU-30) | Amount payable ≤ ₹800 | Finance |
| Rider cash-in-hand limit (BRU-32) | ₹2,000 | Finance |
| COD shortfall (BRU-49) | Flagged; rider acknowledges; **only the shortfall** deducted from the next payout; payout never withheld in full (D-14) | Finance procedure |
| Support refund limit (BRU-28) | ₹300 | Finance |
| Restaurant-caused cancellations (BRU-10) | More than 3 in a week → Ops review; **no money penalty in the pilot** (TBD-02) | Ops + Finance |
| Rider offer window (BRU-13) | 30 s; no decline penalty (BRU-14) | Ops |
| Payout cycles (BRU-39) | Restaurants weekly (Mon–Sun, paid Wed); riders Mon and Thu | Finance |
| Tax rates (TBD-01) | 5 % on food and packaging; 18 % on delivery and platform fees **[SIMULATED approval; to be confirmed by a real tax advisor]** | Finance |

Full parameter list: FF-TECH-001 §6.

## 4. Changes Since UAT Started (22-Feb)
| Change | Reference | In build |
|---|---|---|
| Restaurant statement deducts refunded items **without GST** (DQ-20 decision) | DEF-012 | RC2.2 |
| Dashboard keeps the screen awake so the order alert never stops; warns if the browser can't | UDEF-01 | RC2.2 |
| Rider sees the customer's landmark on the drop card | UDEF-02, AC-039-05 | RC2.2 |
| Finance CSV amounts are numeric (currency in the header) | UDEF-03 | RC2.3 |
| Ops board keeps the selected filter across refreshes | UDEF-04 | RC2.3 |
| GST invoice date in IST | UDEF-05 | RC2.3 |
| Approved tax table loaded; grace-period cost bearer set to FoodFlow | TBD-01, D-16 | Configuration, 23 and 25 Feb |

## 5. Known Issues (accepted for go-live)
| ID | Issue | Who is affected | Workaround | Planned fix |
|---|---|---|---|---|
| DEF-018 | Home screen loads in 2.2 s (p90) on low-end phones; target 2.0 s. **Accepted for the pilot (OI-02)** | Customers on 2–3 GB phones | None needed; usable | Hypercare (API page size) |
| DEF-009 | Delay alert also sent when the ETA slips by exactly 10 min (rule: more than 10) | Customers | None needed | Hypercare |
| DEF-020 | Uploading an invalid zone file shows an error page | Ops admins | Validate the file before upload | Hypercare |
| DEF-024 | "Last updated 1 min ago" on tracking does not count up | Customers | None needed | R1.1 |
| UDEF-06 | Typo "Recieved" in the dashboard queue header | Restaurants | – | Hypercare |
| UDEF-07 | Rider earnings show "₹45.0" instead of "₹45.00" | Riders | Amount is correct | Hypercare |
| UDEF-08 | Pressing rating Submit twice shows an error, but the rating is saved | Customers | Ignore the message | Hypercare |

## 6. Not in This Release
| Item | Status |
|---|---|
| Promo codes (US-011), Hindi rider app (US-043), saved addresses (US-003), reorder (US-023), SOS button (US-044), masked calling (US-063), KPI dashboard (US-060), restaurant earnings and self-registration (US-033–035), packaging charge per item (US-027), item unavailable within an order (US-032), typo-tolerant search (US-066) | R1.1 (Should) |
| Delivery instructions (CHG-06), Ops address edit (CHG-02), GST report (CHG-08) | Approved for R1.1 |
| KOT printing (CHG-03), statement GST column (CHG-09), cancellation countdown (CHG-10), stock quantity (CHG-11), Support reason list (CHG-12) | Under assessment for R1.1 |
| iOS apps, scheduled orders, referrals, tipping, multi-brand login | Later phases or Won't (BRD §5.2, CHG-01/04) |

## 7. Operational Notes for Launch Day
- Restaurant tablets: keep the dashboard tab open and the device on charge. If the dashboard shows "Screen may sleep", tell Ops immediately.
- Riders: deposit COD cash daily by UPI; a shortfall is shown to you before anything is deducted.
- Support: refunds above ₹300 go to the Ops approval queue.
- Hypercare: 26-Feb to 05-Mar, 10:00–01:00. Contacts in FF-TECH-001 §8.

## 8. Partner-Facing Text
**Google Play "What's new" – customer app 1.0.0:**
> Welcome to FoodFlow, food delivery in Indore with no surprises. See every charge before you pay, know early if your order is running late, and get refunds you can track. Pay by UPI, card, net banking or cash.

**WhatsApp message to restaurant partners (Ops to send after Gate 11):**
> FoodFlow goes live on Friday 26 Feb at 11:00. Please keep the dashboard open on a charged tablet. Every new order will ring until you tap it. If a customer cancels within 60 seconds after you accept, you will still be paid for that order. Ops helpline: [number in escalation sheet].

**WhatsApp message to riders:**
> FoodFlow goes live on Friday 26 Feb at 11:00. Each offer shows pickup distance, drop distance and your earnings, and there is no penalty for declining. Deposit COD cash daily by UPI. If your deposit is short, only the shortfall is deducted, never your whole payout. Payouts are every Monday and Thursday.
