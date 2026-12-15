# Integration Verification Checklist – Production

| Document Control | |
|---|---|
| Document ID | FF-IVC-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Neha Kapoor, CTO (fictional), with Ayush Dubey, BA |
| Reviewers | Rahul Verma (QA), Priya Nair (Finance) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: verified 25-Feb-2027, 14:00–15:30, production smoke) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Source | FF-SRS-001 §3.3 (IF-01..06), FF-SCOPE-001 SC-I-01..04 |

> ⚠ **[SIMULATED] – NOT REAL VERIFICATION EVIDENCE.** No production environment or integration exists. Results are illustrative.

## 1. Why the BA Cares About Integrations
Every external service is a place where a **business promise** can break without any FoodFlow code being wrong. If the SMS template is rejected, nobody can log in. If the maps key has no quota, fees are calculated wrongly. If the webhook URL still points to staging, customers pay and no order is created. System testing used sandboxes. This checklist proves each **production** connection once, with a business outcome, before customers arrive.

## 2. Checklist
Each integration is checked on six points: production credentials, a positive call, a failure path, monitoring, limits and costs, and an owner on the vendor side.

| ID | Integration | Check | Business outcome proven | Result | Status |
|---|---|---|---|---|---|
| IV-01 | Payment gateway (IF-01) | Live keys, webhooks, refunds, settlement | Detail in **FF-PGV-001** | ₹10 live payment and refund OK | Done |
| IV-02a | Maps (IF-02) | Production key restricted to FoodFlow app IDs and server IPs | Key cannot be misused by others | Unrestricted call from a test laptop refused | Done |
| IV-02b | Maps | Geocode 5 known Indore addresses; road distance for fee slabs | Delivery fee correct (BRU-04) | 5/5 within 50 m; 3.2 km → ₹30 | Done |
| IV-02c | Maps | Failure: block the maps API for one call | Straight-line fallback (BRU-16); order still possible | Fallback used, logged | Done |
| IV-02d | Maps | Daily quota and billing alert | No surprise bill; no silent outage | Alert at 80 % of budget | Done |
| IV-03a | SMS – DLT (IF-03) | Approved sender ID and templates in production account | Login works legally (CR-06) | OTP received on 3 networks (Jio, Airtel, Vi) in < 10 s | Done |
| IV-03b | SMS | Template includes the Android app hash (DQ-10) | OTP auto-fills on Android | Auto-filled on the customer and rider apps | Done |
| IV-03c | SMS | Critical templates: confirmation, cancellation, refund | Customers informed even without push | 3/3 delivered | Done |
| IV-03d | SMS | Credits and low-balance alert | Login not blocked by an empty balance | Alert at 5,000 credits | Done |
| IV-04a | Push – FCM (IF-04) | Production project and server key; apps registered | Status updates reach phones | Customer, rider and dashboard notifications received | Done |
| IV-04b | Push | Rider offers sent at high priority (DEF-017) | Offer within 3 s | 10 test offers: max 2.1 s | Done |
| IV-04c | Push | No receipt in 5 s → offer re-sent | Offers not lost | Re-send observed with phone in flight mode | Done |
| IV-05 | Masked calling (IF-05) | Should – R1.1 | Fallback: "Call support" relay (D-10) | Support relay number answers | n/a (R1.1) |
| IV-06 | Google Maps app deep link (IF-06) | Navigate button | Rider reaches the restaurant and customer | Opens with destination; browser fallback if the app is missing | Done |
| IV-07 | Email for payout and statement notifications | Sender domain authenticated (SPF/DKIM) | Finance emails not in spam | Delivered to 3 mail providers | Done |
| IV-08 | Bank payout file | Format accepted by FoodFlow's bank (manual upload, D-15) | Riders and restaurants paid on time | Test file validated by the bank portal, no payment made | Done |

## 3. End-to-End Production Smoke (25-Feb, platform not yet public)
Run by QA and the BA with **internal test accounts** flagged as internal, at a restaurant that agreed to take part (RA).

| Step | Result [SIMULATED] |
|---|---|
| Internal customer orders from RA, pays ₹10 by live UPI for a ₹10 internal test item | Order confirmed in 3 s |
| RA's tablet rings; accept with 10 min | OK |
| Dispatch at the computed time; internal rider (D1) accepts the offer | OK |
| Pickup, delivery with OTP | OK |
| Invoice generated with approved tax lines, IST date | OK |
| Finance refunds the ₹10 in full; refund visible to the customer | OK |
| Test order excluded from KPIs and payouts (internal flag) | OK |

## 4. Vendor Contacts and Support Levels
| Vendor | Support channel | Escalation level held | Owner at FoodFlow |
|---|---|---|---|
| Payment gateway | Merchant dashboard ticket + account manager | Named account manager | Priya |
| Maps provider | Console support | Standard | Neha |
| SMS (DLT) provider | Phone + email | Priority | Neha |
| Firebase (FCM) | Documentation / community | No paid support **[ASSUMPTION – acceptable for the pilot]** | Neha |

**Gap noted:** push has no paid support. If push fails, the SMS fallback covers critical customer events, but **rider offers have no fallback**. Recorded as a hypercare watch item (FF-TECH-001 §7, alert A-05).
