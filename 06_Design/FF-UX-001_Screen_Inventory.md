# Screen Inventory

| Document Control | |
|---|---|
| Document ID | FF-UX-001 |
| Version | 1.0 – Submitted for Gate 6 |
| Owner | Ayush Dubey, Business Analyst (with Sana Sheikh, UX Designer – fictional) |
| Reviewers | Neha Kapoor (CTO), Vikram Singh (Ops), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 6, 18–22 Jan 2027) |
| Status | **Approved – Gate 6 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

This is the complete list of screens across the four interfaces. Every screen traces to at least one user story, and every user-facing Must story has at least one screen (§6). **WF** marks screens drawn in the low-fidelity wireframes (FF-UX-003). Unmarked screens follow the same layout templates (FF-UX-004) and will be drawn during sprint refinement.

**Release:** R1.0 = pilot launch · R1.1 = post-launch Should items (FF-MVP-001).

## 1. Customer App (Android, 360 dp baseline) – 22 screens
| Screen ID | Name | Purpose | Stories | Release | WF |
|---|---|---|---|---|---|
| CUS-S01 | Splash | Load the app, check session and version | US-001 | R1.0 | – |
| CUS-S02 | Login (phone + OTP) | Authenticate; consent | US-001, US-004 | R1.0 | ✔ |
| CUS-S02b | Profile setup | Name, location permission | US-002 | R1.0 | – |
| CUS-S03 | Home | Open restaurants for the current address | US-002, US-005 | R1.0 | ✔ |
| CUS-S03a | Search and filter | Find a restaurant or dish | US-006, US-007, US-066 | R1.0 (typo tolerance R1.1) | ✔ |
| CUS-S04 | Restaurant list (category) | Browse by cuisine | US-005, US-007 | R1.0 | – |
| CUS-S05/06 | Restaurant and menu | Trust information + menu, add items | US-008 | R1.0 | ✔ |
| CUS-S06a | Item customisation sheet | Choose add-ons | US-008 | R1.0 | – |
| CUS-S07 | Cart | Review items, single-restaurant rule | US-009 | R1.0 | ✔ |
| CUS-S08 | Checkout | Address, itemised bill, payment method | US-010, US-011, US-013 | R1.0 (promo R1.1) | ✔ |
| CUS-S09 | Payment | Gateway SDK sheet (not designed by FoodFlow) | US-012 | R1.0 | – |
| CUS-S09x | Payment failed / pending | Recover the order | US-014 | R1.0 | ✔ |
| CUS-S10 | Order confirmation | Reassure while restaurant confirms | US-015 | R1.0 | ✔ |
| CUS-S11 | Preparing / waiting for rider | Status, ETA, cancel | US-015, US-017, US-019 | R1.0 | ✔ |
| CUS-S12 | Live tracking | Map, rider, ETA, OTP | US-016, US-017, US-018 | R1.0 | ✔ |
| CUS-S13 | Delivered | Receipt, issue link | US-015, US-058 | R1.0 | ✔ |
| CUS-S14 | Rating | Rate food and delivery | US-022 | R1.0 | ✔ |
| CUS-SX1 | Cancel order sheet | Refund shown before confirming | US-019 | R1.0 | ✔ |
| CUS-SX2 | Report issue | Item-level complaint with photo | US-020, US-021 | R1.0 | ✔ |
| CUS-SX3 | Order cancelled (by system/restaurant) | Reason, refund, alternatives | US-015, US-021 | R1.0 | – |
| CUS-S15 | Orders and refund status | History with full bill (FB-04), refund tracking, reorder (R1.1) | US-021, US-023 | R1.0 / R1.1 | – |
| CUS-S16 | Account | Addresses, privacy, delete account, grievance contact | US-003, US-004 | R1.0 | – |

## 2. Restaurant Dashboard (web, tablet landscape 1024 px + desktop) – 11 screens
| Screen ID | Name | Purpose | Stories | Release | WF |
|---|---|---|---|---|---|
| RES-R01 | Login | Owner/staff login | US-024 | R1.0 | – |
| RES-R02 | Orders board | New / Preparing / Ready / Picked up queues, new-order alert | US-029 | R1.0 | ✔ |
| RES-R03 | Accept / reject dialog | Prep time or reason | US-030 | R1.0 | ✔ |
| RES-R04 | Order detail | Items, extend prep, mark ready, item unavailable | US-031, US-032 | R1.0 (item unavailable: US-032 Should, R1.1) | ✔ |
| RES-R05 | Menu management | Categories, items, stock toggle | US-025, US-026 | R1.0 | ✔ |
| RES-R06 | Item editor | Price, photo, add-ons, packaging | US-025, US-027 | R1.0 (packaging Should) | – |
| RES-R07 | Store status | Open, close, pause with auto-resume | US-028 | R1.0 | ✔ (in R05 header) |
| RES-R08 | Earnings and payouts | Order-level earnings, weekly statements | US-033 | R1.1 | – |
| RES-R09 | Ratings | Ratings and comments | US-034 | R1.1 | – |
| RES-R10 | Staff access | Owner adds staff with limited rights | US-024 | R1.0 | – |
| RES-R11 | Self-registration | Restaurant signs up and uploads documents | US-035 | R1.1 | – |

## 3. Delivery Partner App (Android, 360 dp, English + Hindi) – 13 screens
| Screen ID | Name | Purpose | Stories | Release | WF |
|---|---|---|---|---|---|
| RID-D01 | Login (OTP) | Authenticate | US-036 | R1.0 | – |
| RID-D02 | Profile and verification status | Show readiness to earn | US-036 | R1.0 | – |
| RID-D03 | Home (online/offline) | Toggle availability, cash-in-hand, today's earnings | US-037, US-041 | R1.0 | ✔ |
| RID-D04 | Order offer | Accept/decline in 30 s | US-038 | R1.0 | ✔ |
| RID-D05 | Trip – to restaurant | Navigate, arrived, food-not-ready info | US-039 | R1.0 | ✔ |
| RID-D06 | Pickup confirmation | Verify items/order ID, picked up | US-039 | R1.0 | – |
| RID-D07 | Trip – to customer | Navigate, arrived, contact | US-039, US-063 | R1.0 (masked call R1.1) | ✔ |
| RID-D08 | Deliver (OTP + COD) | OTP entry, cash to collect | US-040, US-041 | R1.0 | ✔ |
| RID-D09 | Earnings | Per order, day, week, payouts | US-042 | R1.0 | ✔ |
| RID-D10 | COD deposit | Deposit cash-in-hand by UPI | US-041, US-057 | R1.0 | – |
| RID-D11 | Customer unreachable | Timer, call attempts, report to Ops | BRU-41 (US-039, US-053) | R1.0 | ✔ |
| RID-D12 | SOS | Emergency alert to Ops | US-044 | R1.1 (helpline number in R1.0) | – |
| RID-D13 | Language setting | English / Hindi | US-043 | R1.1 | – |

## 4. Admin Panel (web, desktop 1280 px) – 14 screens
| Screen ID | Name | Purpose | Stories | Release | WF |
|---|---|---|---|---|---|
| ADM-A01 | Login | Role-based login, 30-min idle timeout | US-048 | R1.0 | – |
| ADM-A02 | Live orders | All active orders, delay flags, no-rider alerts, filters | US-047, US-051 | R1.0 | ✔ |
| ADM-A03 | Order detail | Timeline, assign rider, cancel, refund | US-052, US-053, US-054 | R1.0 | ✔ |
| ADM-A04 | Issues and refund approvals | Queue by limit, approve/reject | US-054 | R1.0 | ✔ |
| ADM-A05 | Restaurant onboarding | Create, documents, verify, activate | US-049 | R1.0 | – |
| ADM-A06 | Rider verification | Documents, orientation, activate | US-050 | R1.0 | – |
| ADM-A07 | Configuration | Zone, fees, limits, timers | US-055 | R1.0 | ✔ |
| ADM-A08 | Promo codes | Create code, budget cap | US-011, US-055 | R1.1 | – |
| ADM-A09 | Payouts and COD reconciliation | Statements, maker-checker, export, COD variance | US-057 | R1.0 | ✔ |
| ADM-A10 | Manual refund queue | BRU-47 refunds by bank transfer | US-054, US-057 | R1.0 | – (same pattern as A04) |
| ADM-A11 | Users and roles | Admin users, permissions | US-048 | R1.0 | – |
| ADM-A12 | Audit log | Read-only change history | US-059 | R1.0 | – |
| ADM-A13 | KPI dashboard | KPIs by day and week | US-060 | R1.1 (CSV export in R1.0) | – |
| ADM-A14 | Customer lookup | Order history, COD status, re-enable COD | US-054 | R1.0 | – |

## 5. Summary
| Interface | Screens | R1.0 | R1.1 | Wireframed |
|---|---|---|---|---|
| Customer app | 22 | 22 (some features R1.1) | – | 14 |
| Restaurant dashboard | 11 | 8 | 3 | 5 |
| Rider app | 13 | 11 | 2 | 7 |
| Admin panel | 14 | 12 | 2 | 5 |
| **Total** | **60** | **53** | **7** | **31** (30 frames; RES-R07 shown inside RES-R05) |

Not designed by FoodFlow: the payment gateway sheet (CUS-S09, provided by the gateway SDK), Google Maps navigation (opened externally from the rider app), and SMS/push templates (content in FF-UX-005 §6).

## 6. Story Coverage Check
| Check | Result |
|---|---|
| User-facing stories (customer, restaurant, rider, admin UIs) | 59 of 66 stories have a screen |
| Stories with no screen (by design) | US-045, US-046 (dispatch logic), US-056 (event logging), US-061, US-062, US-064 (integrations) – backend only; US-065 (rider wait compensation, pending D-09) |
| Must stories with a screen, wireframed or templated | 100 % |
| Screens with no story | None (CUS-S01 and RES-R01 trace to login stories) |
