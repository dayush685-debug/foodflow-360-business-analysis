# MVP vs Phase 2 Feature Matrix (Release Plan)

| Document Control | |
|---|---|
| Document ID | FF-MVP-001 |
| Version | 1.0 – Approved at Gate 4 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Karan Malhotra (PM), Neha Kapoor (CTO), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 4) |
| Status | **Approved – Gate 4 (15-Dec-2026)** – simulated approval – D-13 Options A + B accepted |

## 1. Release Definitions
| Release | Target date | Content | Delivered by |
|---|---|---|---|
| **R1.0 – Pilot launch (MVP)** | 26-Feb-2027 | All Must stories (with simplifications if D-13 Option B accepted) | Project team (this engagement) |
| **R1.1 – Pilot enhancement** | ≈ 26-Mar-2027 (launch + 4 weeks) | Should stories, unless pulled into R1.0 by spare velocity | Maintenance team (Phase 12 plan) – **outside the 12-week project** |
| **Phase 2 – Post-pilot** | After pilot review (≈ month 4–6) | Won't-have items and out-of-scope capabilities, **if pilot data justifies them** | New project / roadmap |

## 2. Feature Matrix by Area

| Area | R1.0 – MVP launch | R1.1 – Pilot enhancement | Phase 2 – Post-pilot (with trigger) |
|---|---|---|---|
| **Customer access** | OTP login, single address with pin, consent, grievance info, deletion request (US-001, 002, 004) | Multiple saved addresses (US-003) | iOS app (if iPhone share > 20% of waitlist); Hindi customer UI (if > 25% request it) |
| **Discovery** | Deliverable list, search (prefix/contains), filters, menu with FSSAI (US-005 – 008) | Typo-tolerant search (US-066, from D-13) | Personalised recommendations (when ≥ 3 months of order data) |
| **Checkout** | Single-restaurant cart, itemised bill (US-009, 010) | Promo code (US-011), reorder (US-023), packaging charge (US-027) | Coupon engine, referrals (CRC-01), scheduled orders, multi-restaurant cart |
| **Payments** | UPI / card / net banking, capped COD, auto-reversal (US-012 – 014) | – | Saved payment methods via gateway tokenisation; wallet only if licensed partner |
| **Tracking** | Timeline, live rider location, delay alerts, delivery OTP (US-015 – 018) | – | In-app chat support |
| **Cancellations & refunds** | Policy cancellation, issue reporting, refund status (US-019 – 021) | – | Automated refund decisioning for low-value issues |
| **Ratings** | Restaurant & delivery ratings (US-022) | Restaurant ratings view (US-034) | Review moderation tools; tipping (BR-30) |
| **Restaurant** | Roles, menu, stock toggle, store status, repeating alert, accept/reject, food ready, prep extension (US-024 – 026, 028 – 031) | Item unavailable in accepted order (US-032), earnings & statements in dashboard (US-033), self-onboarding (US-035) | Multi-brand login (BR-28, if > 20% multi-brand), POS integration, restaurant-run promos, analytics |
| **Rider** | Login/profile (KYC by Ops), online/offline, informative offers, navigation hand-off, OTP delivery, COD cash, earnings (US-036 – 042) | Hindi (US-043), SOS (US-044) | Wait compensation (US-065 – D-09), batched deliveries, instant payouts, incentives |
| **Dispatch** | Prep-time-aware, nearest eligible rider, escalations (US-045 – 047) | – | ML-based ETA / demand forecasting |
| **Admin & ops** | Roles, onboarding, rider verification, live board (list), manual dispatch, cancel, refunds, configuration, events, payout CSV, GST invoice, audit (US-048 – 059) | KPI dashboard (US-060) | Multi-city management UI, CRM / marketing automation, surge pricing (not planned) |
| **Integrations** | Gateway, maps, SMS-DLT, push (US-061, 062, 064) | Masked calling (US-063) | ONDC participation (strategic evaluation) |

## 3. Launch-Day Workarounds for R1.1 Items
Every Should item deferred to R1.1 has a manual or configuration workaround, so the pilot isn't blocked:

| Deferred story | Workaround at launch | Owner |
|---|---|---|
| US-003 Multiple addresses | Customer edits the single address | – |
| US-011 Promo code | Launch offer via **configuration**: delivery fee set to ₹0 for launch weeks (BR-24). *Correction to FF-PRIO-001 §3, which proposed "manual credit by CS". That isn't possible without a wallet (C-06).* | Finance |
| US-023 Reorder | Customer adds items again | – |
| US-027 Packaging charge | Restaurants include packaging in item price for the pilot | Ops (restaurant briefing) |
| US-032 Item unavailable in order | Restaurant calls Ops; Ops removes item via support refund (US-054) | Ops |
| US-033 Restaurant statements in dashboard | Finance emails weekly CSV statement (US-057) | Finance |
| US-034 Ratings view | Ops shares weekly ratings summary | Ops |
| US-035 Self-onboarding | Ops-assisted onboarding (US-049) | Ops |
| US-043 Hindi rider app | English UI with icons; Hindi orientation and printed quick-reference card | Ops |
| US-044 SOS | Ops emergency helpline number pinned on the rider home screen (static text, no extra story) | Ops |
| US-060 KPI dashboard | Weekly KPI extract from event data (US-056) | BA / Ops |
| US-063 Masked calling | "Call support" – support relays the call (D-10 fallback) | CS |

## 4. Phase 2 Entry Criteria
A Phase 2 item moves onto the roadmap only when **its trigger is met in pilot data** and the Sponsor approves a business case. This stops the backlog filling up with "competitor has it" requests (R-02).
