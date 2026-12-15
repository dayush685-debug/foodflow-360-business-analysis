# Functional Requirements Collection

| Document Control | |
|---|---|
| Document ID | FF-FRC-001 |
| Version | 1.0 – Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

> This is a **collection**: candidate functional requirements traced to BRs. In Phase 4 they become the SRS with user stories, Given-When-Then acceptance criteria and use cases. Wording follows "The system shall…". Priority inherits from the parent BR unless stated.
> Configurable values (e.g., 3 min, ₹800) are **[ASSUMPTION]** defaults set via admin configuration (BR-24).

## 1. Customer App (FR-CUS)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-CUS-01 | The system shall let a customer register and log in with mobile number and a 6-digit OTP. | BR-01 | Must |
| FR-CUS-02 | The system shall allow OTP resend after 30 s and lock OTP entry for 15 min after 5 failed attempts. | BR-27 | Must |
| FR-CUS-03 | The system shall detect location (with permission) and let the customer set the delivery address with a map pin and address details. | BR-01 | Must |
| FR-CUS-04 | The system shall let a customer save and label multiple addresses (Home, Work, Other). | BR-01 | Should |
| FR-CUS-05 | The system shall tell the customer when an address is outside the serviceable zone and prevent ordering. | BR-01 | Must |
| FR-CUS-06 | The system shall list restaurants that are open and deliver to the selected address, showing ETA, rating, cuisine and veg-only flag. | BR-01 | Must |
| FR-CUS-07 | The system shall search restaurants and dishes by name, tolerant of minor spelling errors. | BR-02 | Must |
| FR-CUS-08 | The system shall filter results by veg-only, cuisine, rating (≥ 4.0) and delivery time. | BR-02 | Must |
| FR-CUS-09 | The system shall show the menu by category with price, veg/non-veg marker, description, photo (optional) and customisation options. | BR-01 | Must |
| FR-CUS-10 | The system shall show out-of-stock items as unavailable and prevent adding them to the cart. | BR-11 | Must |
| FR-CUS-11 | The system shall restrict a cart to one restaurant and ask for confirmation before replacing the cart with items from another restaurant. | BR-01 | Must |
| FR-CUS-12 | The system shall show a bill breakdown: item total, packaging charges, delivery fee, platform fee, taxes, discount, and amount payable. | BR-03 | Must |
| FR-CUS-13 | The system shall let the customer apply one valid promo code and show the discount before payment. | BR-10 | Should |
| FR-CUS-14 | The system shall take online payment (UPI, cards, net banking) through the payment gateway. | BR-04 | Must |
| FR-CUS-15 | The system shall offer COD only when the order value is within the COD cap and the customer's COD is not disabled. | BR-04, BR-22 | Must (if D-03) |
| FR-CUS-16 | The system shall show order confirmation with an order ID only after payment success (online) or order placement (COD). | BR-04 | Must |
| FR-CUS-17 | The system shall show an order status timeline: Placed → Accepted → Being prepared → Picked up → Delivered (and Cancelled). | BR-05 | Must |
| FR-CUS-18 | The system shall show the rider's live location on a map from pickup until delivery. | BR-05 | Must |
| FR-CUS-19 | The system shall recalculate ETA on status changes and notify the customer when ETA worsens by more than 10 min. | BR-05 | Must |
| FR-CUS-20 | The system shall let the customer cancel per policy (BRU-01–04), showing the refund amount before confirming. | BR-06 | Must |
| FR-CUS-21 | The system shall let the customer report an issue on a delivered order within 24 h, selecting affected items and optionally attaching a photo. | BR-07 | Must |
| FR-CUS-22 | The system shall show refund status (Initiated / Processed by bank / Failed) with amount and date. | BR-07 | Must |
| FR-CUS-23 | The system shall let the customer rate the restaurant and the delivery (1–5, optional comment) within 48 h of delivery. | BR-08 | Must |
| FR-CUS-24 | The system shall show order history and allow one-tap reorder of available items. | BR-09 | Should |
| FR-CUS-25 | The system shall send push notifications (and SMS for critical events: confirmation, cancellation, refund) on status changes. | BR-05 | Must |
| FR-CUS-26 | The system shall display the delivery OTP to the customer once the order is picked up. | BR-19 | Must |
| FR-CUS-27 | The system shall capture consent to terms and privacy notice, and allow the customer to request account deletion. | BR-27 | Must |

## 2. Restaurant Dashboard (FR-RES)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-RES-01 | The system shall provide login with Owner and Staff roles; Staff cannot change prices or view payouts. | BR-11 | Must |
| FR-RES-02 | The system shall let the Owner create, edit and delete categories, items, prices, veg flag, descriptions, photos and add-ons. | BR-11 | Must |
| FR-RES-03 | The system shall let any role mark an item in-stock / out-of-stock with one tap. | BR-11 | Must |
| FR-RES-04 | The system shall let the Owner set a packaging charge per item. | BR-03 | Should |
| FR-RES-05 | The system shall let the restaurant go Open / Closed / Paused (busy) with an auto-resume time. | BR-11 | Must |
| FR-RES-06 | The system shall play a repeating audible and visual alert for a new order until a user acknowledges it. | BR-12 | Must |
| FR-RES-07 | The system shall let the restaurant accept an order with a prep time (preset options) or reject with a reason code. | BR-12 | Must |
| FR-RES-08 | The system shall auto-cancel an order not accepted within 3 min and refund the customer (BRU-02). | BR-12, BR-06 | Must |
| FR-RES-09 | The system shall let the restaurant mark an order "Food ready". | BR-13 | Must |
| FR-RES-10 | The system shall let the restaurant extend prep time once per order by 5 or 10 min, updating customer ETA and dispatch timing. | BR-13 | Must |
| FR-RES-11 | The system shall show order queues: New, Preparing, Ready, Picked up. | BR-12 | Must |
| FR-RES-12 | The system shall let the restaurant flag an item as unavailable in an accepted order, triggering a customer choice (remove item with partial refund, or cancel with full refund). | BR-11, BR-06 | Should |
| FR-RES-13 | The system shall show order-level earnings (order value, commission/fee, taxes, deductions, net) and weekly payout statements. | BR-14 | Should |
| FR-RES-14 | The system shall show ratings and comments received. | BR-08 | Should |
| FR-RES-15 | The system shall let the restaurant contact the customer or rider for an active order without revealing phone numbers. | BR-15 | Should (D-10) |
| FR-RES-16 | The system shall let a restaurant self-register and upload FSSAI, GST, PAN and bank documents for admin verification. | BR-16 | Should |

## 3. Delivery Partner App (FR-RID)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-RID-01 | The system shall provide OTP login; new riders upload ID, driving licence, vehicle and bank details for admin verification. | BR-19 | Must |
| FR-RID-02 | The system shall support English and Hindi, switchable in settings. | BR-21 | Should |
| FR-RID-03 | The system shall let a verified rider go Online / Offline. | BR-18 | Must |
| FR-RID-04 | The system shall show an assignment offer with restaurant name, pickup distance, drop distance, estimated earnings and a 30 s countdown. | BR-17 | Must |
| FR-RID-05 | The system shall let the rider accept or decline; declines carry no penalty in the pilot (BRU-11). | BR-17 | Must |
| FR-RID-06 | The system shall open Google Maps with the restaurant or customer location for navigation. | BR-19 | Must |
| FR-RID-07 | The system shall let the rider mark Arrived at restaurant → Picked up → Arrived at customer → Delivered. | BR-19 | Must |
| FR-RID-08 | The system shall require the customer's delivery OTP to mark Delivered (ops override with reason). | BR-19 | Must |
| FR-RID-09 | The system shall show amount to collect for COD orders, record collection, and show current cash-in-hand. | BR-22 | Must (if D-03) |
| FR-RID-10 | The system shall stop sending COD offers to riders whose cash-in-hand ≥ limit (BRU-14) until a deposit is recorded. | BR-22 | Must (if D-03) |
| FR-RID-11 | The system shall show earnings per order, per day and per week, and payout history. | BR-20 | Must |
| FR-RID-12 | The system shall provide an SOS button that alerts Ops and shares live location. | BR-27 (safety) | Should |
| FR-RID-13 | The system shall share rider location while online and on a trip, at an interval that balances accuracy and battery (see NFR-REL-02). | BR-05, BR-18 | Must |

## 4. Dispatch (FR-DSP)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-DSP-01 | The system shall start searching for a rider at (expected food-ready time − rider travel time to restaurant), or immediately if that time has passed. | BR-18 | Must |
| FR-DSP-02 | The system shall offer the order to the nearest eligible rider (online, not on a trip, COD-eligible if needed). | BR-18 | Must |
| FR-DSP-03 | The system shall offer to the next eligible rider when an offer is declined or times out. | BR-18 | Must |
| FR-DSP-04 | The system shall alert Ops when no rider accepts within 5 min of search start. | BR-23 | Must |
| FR-DSP-05 | The system shall recalculate dispatch timing when the restaurant extends prep time or marks food ready early. | BR-13, BR-18 | Must |

## 5. Admin Panel (FR-ADM)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-ADM-01 | The system shall provide role-based access: Super Admin, Ops, Finance, Support. | BR-23, BR-27 | Must |
| FR-ADM-02 | The system shall let Ops create restaurant accounts, enter documents, and mark verification status. | BR-16 | Must |
| FR-ADM-03 | The system shall let Ops verify and activate or deactivate riders. | BR-19 | Must |
| FR-ADM-04 | The system shall show a live order board with flags: not accepted in 2 min, no rider in 5 min, running late vs ETA. | BR-23 | Must |
| FR-ADM-05 | The system shall let Ops manually assign or reassign a rider. | BR-23 | Must |
| FR-ADM-06 | The system shall let Ops/Support cancel an order with a mandatory cause code mapped to BRU rules. | BR-06, BR-23 | Must |
| FR-ADM-07 | The system shall let Support issue full or item-level partial refunds; amounts above ₹300 need Ops/Finance approval. | BR-07, BR-23 | Must |
| FR-ADM-08 | The system shall let authorised users configure zone boundary, delivery fee, platform fee, commission model (% or flat), COD cap, cash-in-hand limit, timeouts and promo codes. | BR-24, BR-10 | Must |
| FR-ADM-09 | The system shall log events with timestamps for every order status change, offer, acceptance and refund. | BR-25 | Must |
| FR-ADM-10 | The system shall export weekly payout statements for restaurants and riders, and daily COD reconciliation. | BR-26 | Must |
| FR-ADM-11 | The system shall generate GST-compliant customer invoices for each order. | BR-27 | Must |
| FR-ADM-12 | The system shall keep an audit log of admin actions (who, what, when, before/after values). | BR-27 | Must |
| FR-ADM-13 | The system shall show a KPI dashboard for KPI-01 to KPI-12 by day and week. | BR-31 | Should |
| FR-ADM-14 | The system shall show customer issues linked to orders, with status and resolution. | BR-07 | Must |

## 6. Integrations (FR-INT)
| FR ID | Requirement | BR | Priority |
|---|---|---|---|
| FR-INT-01 | Payment gateway: create payment, receive status by webhook, initiate full/partial refunds, query status. | BR-04, BR-06 | Must |
| FR-INT-02 | Maps: geocoding, zone check, distance/ETA calculation, map display. | BR-01, BR-05, BR-18 | Must |
| FR-INT-03 | SMS: OTP and critical notifications via a DLT-registered provider. | BR-01 | Must |
| FR-INT-04 | Push notifications to all three apps/dashboards. | BR-05, BR-12 | Must |
| FR-INT-05 | Masked calling provider for restaurant/rider ↔ customer contact. | BR-15 | Should (D-10) – **new integration vs FF-SCOPE-001** |

**Count:** 80 candidate FRs (Customer 27 · Restaurant 16 · Rider 13 · Dispatch 5 · Admin 14 · Integrations 5).
