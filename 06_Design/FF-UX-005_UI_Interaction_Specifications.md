# UI Interaction Specifications

| Document Control | |
|---|---|
| Document ID | FF-UX-005 |
| Version | 1.0 – Submitted for Gate 6 |
| Owner | Ayush Dubey, Business Analyst (with Sana Sheikh, UX – fictional) |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 6) |
| Status | **Approved – Gate 6 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

Wireframes show *what is on the screen*. This document specifies *what happens* when the user acts, when time passes, or when data changes. Developers build from it and QA tests from it. Acceptance criteria (FF-AC-001) remain the contract. Where a behaviour below goes beyond an AC, it is marked **(UX)** and is a design decision, not a new requirement.

## 1. Global Interaction Rules
| ID | Rule |
|---|---|
| IX-01 | **Feedback within 100 ms** for every tap (pressed state). If an action takes > 1 s, show a progress indicator on the button itself (UX) |
| IX-02 | **No double submit:** money-moving buttons (Pay, Cancel, Refund, Approve, Complete delivery) disable on first tap until the server responds. The server also enforces idempotency (SRS §3.3 IF-01) |
| IX-03 | **Confirm with consequence:** destructive or money-moving actions use the M3 sheet or W4 modal showing ₹ amount, who is affected and whether it can be undone (UI-04) |
| IX-04 | **Server time for timers:** all countdowns (180 s accept, 30 s offer, 60 s grace, 10 min unreachable) are computed from server timestamps, so the UI never shows an option the server will refuse |
| IX-05 | **Optimistic updates only where safe:** stock toggle and online toggle update instantly and roll back with a message on failure. Payment, cancel, refund and OTP are never optimistic |
| IX-06 | **Real-time updates:** order state changes reach open screens via push or live connection (NFR-PERF-03: restaurant ≤ 5 s p95). Polling fallback every 15 s (UX) |
| IX-07 | **Errors** follow the pattern *what happened + what to do next* (UI-05). See §5 |
| IX-08 | **Accessibility:** every icon button has a text label for screen readers; no information by colour alone (UI-06, NFR-ACC-01) |

## 2. Key Screen Interactions

### 2.1 CUS-S08 Checkout
| Element | Trigger | System response | Validation / states | Ref |
|---|---|---|---|---|
| Address "Change" | Tap | Opens saved addresses; selecting one recalculates zone, delivery fee, ETA, bill | Out of zone → "This restaurant doesn't deliver here" + keep previous address | BRU-03, 04 |
| Payment method | Select COD | COD option visible only if eligible | Not eligible → disabled row with reason ("COD available on orders up to ₹800") | BRU-30, 31 |
| Bill | Screen open / any change | Recalculated server-side; shows every line and rounding | Item total < ₹99 → Pay disabled, "Add ₹X more to order" | AC-010-01/03, BRU-02, 45 |
| Pay ₹X | Tap | Creates order PAYMENT_PENDING, opens gateway sheet (S09) | Price or stock changed since load → bill refreshes with "Prices updated – please review" and Pay re-enabled only after review | AC-010-04, BRU-45 |
| Pay (COD) | Tap | Order PLACED directly → S10 | – | US-013 |

### 2.2 CUS-SX1 Cancel Order
| Element | Trigger | System response | Validation / states | Ref |
|---|---|---|---|---|
| Cancel order | Tap on S11 | Fetches refund quote from server; sheet opens with amount + grace countdown | Not shown after PICKED_UP | AC-019-04 |
| Countdown | Each second | Shows remaining free-cancellation time | At 0 the sheet re-quotes: refund ₹0 + "Contact support" | AC-019-03, BRU-22/23 |
| Confirm | Tap | Cancels with the **quoted** rule; push to restaurant (repeating alert) and rider | Quote older than 5 s or grace expired → re-quote before confirming (UX) | AC-019-05/06 |

### 2.3 CUS-S12 Live Tracking
| Element | Trigger | System response | Ref |
|---|---|---|---|
| Rider marker | Location update | Moves smoothly. If no update for 60 s, show "Last updated 1 min ago" | US-016 |
| ETA | Recalc every 2 min or on status change | Updates silently. If slip > 10 min, push + banner with reason category | BRU-44 |
| Delivery OTP | PICKED_UP | 4-digit per-order OTP displayed; hidden after DELIVERED | BRU-19 (v1.2), FB-07 |
| Call | Tap | R1.0: request call-back via support relay; R1.1: masked call | BRU-40, US-063 |

### 2.4 RES-R02 / R03 New Order Handling
| Element | Trigger | System response | Validation / states | Ref |
|---|---|---|---|---|
| Alert band | Order PLACED | Full-width band on every page + sound every 10 s + browser notification if tab hidden | Continues until acknowledged; multiple orders stack with count | AC-029-01/02 |
| View & respond | Tap | Opens R03 and records acknowledgement (stops sound, not countdown) | – | AC-029-01 |
| Prep chip | Tap | Selects prep time; Accept label shows "ready by HH:MM" | "Other" accepts 5–60 min (FB-02) | US-030 |
| Accept | Tap | ACCEPTED; card moves to Preparing; dispatch timer computed | Countdown at 0 before tap → "This order was auto-cancelled" | BRU-08, 15 |
| Reject | Tap → reason → confirm | CANCELLED (restaurant); refund; counts toward weekly limit | Reason mandatory | BRU-10, 24 |
| Need more time | Tap (once) | +5 / +10 min; ETA and dispatch recalculated; customer notified if slip > 10 min | Disabled after one use | BRU-07 |
| Customer cancelled | Event | Repeating alert "Order cancelled – stop preparing" until acknowledged | – | AC-019-06 |

### 2.5 RID-D04 Offer and RID-D05–D08 Trip
| Element | Trigger | System response | Validation / states | Ref |
|---|---|---|---|---|
| Offer | Dispatch selects rider | Full-screen offer, sound + vibration, 30 s countdown | Expiry → closes with "Offer expired" toast; no penalty | BRU-13, 14 |
| Accept | Tap | Assigns rider; opens D05 | Already taken (race) → "Order assigned to another rider" | US-038 |
| Arrived at restaurant | Tap | Records arrival; if not READY shows "Food not ready – expected in X min" | – | AC-039-04 |
| Picked up | Tap | PICKED_UP; customer OTP becomes visible | Disabled if > 200 m away, with text "Move closer to the restaurant to confirm pickup" (FB-08) | AC-039-02 |
| OTP entry | 4 digits typed | Auto-submits on the 4th digit | Wrong → shake + "OTP doesn't match. Ask the customer to check the app." 3 wrong → "Call Ops for help" | AC-040-01/02 |
| COD confirm | Checkbox | Required before Complete for COD orders | – | US-041 |
| Customer not reachable | Tap | Opens D11; starts 10 min timer; notifies Ops | "Report undeliverable" enabled after 2 call attempts and 10 min | BRU-41 |

### 2.6 ADM-A03 Cancel / Refund and ADM-A07 Configuration
| Element | Trigger | System response | Validation / states | Ref |
|---|---|---|---|---|
| Cause code | Select | Shows rule, refund amount, cost bearer, restaurant payout impact | Codes not valid for the current state are hidden (e.g. BRU-26 before pickup) | AC-053-01/02 |
| Confirm cancel | Tap | Executes; logs cause, rule, amount, user, reason | Reason note required | US-059 |
| Refund amount | Edit | Live check against role limit | > ₹300 for Support → "Send for approval" replaces "Approve" | BRU-28 |
| Config Save | Tap | Validates range; applies to new carts; writes audit log | Out of range → inline error with allowed range | AC-055-01/02 |
| Payout approve | Tap | Enabled only for a user different from the preparer | Same user → disabled with tooltip "Needs a second approver" | BRC §3 |

## 3. Timers Visible in the UI
| Timer | Value (config) | Shown on | At expiry |
|---|---|---|---|
| OTP resend | 30 s | CUS-S02, RID-D01 | Resend link enabled |
| Restaurant accept | 180 s | RES-R02, R03 | Auto-cancel, full refund |
| Customer free cancellation | 60 s after acceptance | CUS-SX1 | Refund becomes ₹0 (support override possible) |
| Rider offer | 30 s | RID-D04 | Offer to next rider |
| Customer unreachable | 10 min | RID-D11 | Report undeliverable enabled |
| Payment pending | 15 min | CUS-S09x | Auto-resolve: confirm or reverse |
| Rating window | 48 h | CUS-S13/S14 | Rating entry hidden |
| Issue window | 24 h | CUS-S13, S15 | "Report issue" replaced by support contact |

## 4. Standard Screen States
| State | Pattern |
|---|---|
| Loading | Skeleton of the final layout, never a blank screen. Money and ETA are never shown as "₹0" while loading |
| Empty | Explains why and offers a next step (e.g. "No restaurants open right now. Most open by 11 am." + "Notify me" is Phase 2, so show opening times) |
| Error | IX-07 pattern + retry |
| Offline | Top banner "You're offline – showing last update at 8:14 pm". Payment, cancel and OTP actions disabled with reason |
| No permission | Admin/restaurant: page hidden from menu. A direct link shows "You don't have access – ask your admin" |

## 5. Error Message Catalogue (examples)
| Code (internal) | User message | Next step offered |
|---|---|---|
| PAY_DECLINED | "Your bank declined this payment. No money was taken." | Try again · Use COD (if eligible) |
| PAY_PENDING | "We're confirming your payment with the bank. This can take a few minutes." | Wait (auto-updates) · Help |
| OUT_OF_ZONE | "We don't deliver to this address yet." | Change address |
| ITEM_UNAVAILABLE | "Dal Makhani just went out of stock. We've removed it from your cart." | Review cart |
| OTP_LOCKED | "Too many wrong attempts. Try again in 15 minutes." | Help |
| GEOFENCE | "Move closer to the restaurant to confirm pickup." | Navigate |
| LIMIT_EXCEEDED | "Refunds above ₹300 need approval from Ops or Finance." | Send for approval |

Internal codes are logged, never shown alone (UI-05).

## 6. Notification Content (push / SMS)
| Event | Channel | Message (draft – UX writing to refine; SMS via DLT-registered templates, US-061) |
|---|---|---|
| Order placed | Push + SMS | "Order FF-10482 placed with Rasoi Junction. We'll update you when it's confirmed." |
| Accepted | Push | "Rasoi Junction is preparing your order. Arriving 8:26–8:31 pm." |
| Rejected / auto-cancelled | Push + SMS | "Rasoi Junction couldn't take your order. Full refund of ₹387 started – it reaches your account in 5–7 working days." *(refund timeline per gateway – to confirm)* |
| Picked up | Push | "Imran has picked up your order. Share OTP 7309 at the door." |
| Delay > 10 min | Push | "Your order is running late. New arrival time 8:40 pm. The restaurant needed more time." |
| Delivered | Push | "Delivered! How was your meal? Rate in 10 seconds." |
| Refund initiated | Push + SMS | "Refund of ₹47.25 for order FF-10466 started. Track it in Orders." |
| Rider offer | Push (high priority) | "New order · ₹45 · pickup 1.2 km" |
| Restaurant: customer cancelled | Dashboard alert | "Order FF-10482 cancelled by customer – stop preparing." |

*Note for Legal (CR-01): the delivery OTP appears in a push message. Push is not SMS, so DLT doesn't apply, but the OTP must not appear on the lock screen if the user disables previews (Android default behaviour – confirm in QA).*
