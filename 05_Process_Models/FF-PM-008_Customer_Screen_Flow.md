# Customer Screen Flow

| Document Control | |
|---|---|
| Document ID | FF-PM-008 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: OTP lockout (QI-39). Before that: v1.0 – Approved at Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Sana Sheikh (UX), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

This document maps the customer journey screen by screen, from Splash to Rating. It is the **input to the Phase 6 screen inventory and wireframes**. It defines which screens exist, how customers move between them, and which stories and exceptions each screen must support. It does **not** define the visual design.

## 1. Screen Flow Diagram
```mermaid
flowchart TB
    S01["S01 Splash"] --> D1{"Session valid?"}
    D1 -->|Yes| S03
    D1 -->|No| S02["S02 Login - phone and OTP"]
    S02 --> D2{"New user?"}
    D2 -->|Yes| S02b["S02b Name and location permission"] --> S03
    D2 -->|No| S03["S03 Home - address, restaurant list"]
    S03 --> S03a["S03a Search and filter"]
    S03a --> S04
    S03 --> S04["S04 Restaurant selection list"]
    S04 --> S05["S05 Restaurant details"]
    S05 --> S06["S06 Menu - categories, items, add"]
    S06 --> S07["S07 Cart"]
    S07 --> S08["S08 Checkout - address, bill, payment method"]
    S08 --> S09["S09 Payment - gateway sheet"]
    S09 --> D3{"Payment result"}
    D3 -->|Failed| S09x["S09x Payment failed - retry or COD"] --> S08
    D3 -->|Success or COD| S10["S10 Order confirmation"]
    S10 --> S11["S11 Waiting for rider - restaurant preparing"]
    S11 --> S12["S12 Live tracking"]
    S12 --> S13["S13 Delivered - OTP shown until delivered"]
    S13 --> S14["S14 Rating"]
    S14 --> S03
    S11 -.->|cancel| SX1["SX1 Cancel order - shows refund amount"]
    S12 -.->|issue| SX2["SX2 Help and report issue"]
    S13 -.->|issue within 24 h| SX2
    S10 -.->|restaurant rejects| SX3["SX3 Order cancelled - refund info, suggestions"]
    SX3 --> S03
```

## 2. Screen Specifications

| ID | Screen | Purpose | Entry | Key elements | Exits | Stories | Exceptions |
|---|---|---|---|---|---|---|---|
| S01 | Splash | Load the app, check the session | App open | Logo, version check | S02 / S03 / force-update prompt | US-001 | No network → retry banner |
| S02 | Login | Authenticate | No session | Phone field, OTP field, resend timer, consent text | S02b / S03 | US-001, 004 | Wrong OTP 5× → 15 min lockout, BRU-42 |
| S02b | Profile setup | Capture name, request location | New user | Name, location permission | S03 | US-002 | Location denied → manual address |
| S03 | Home | Show what's available nearby | Login, back nav | Address chip, open restaurants, ETA, delivery fee, closed section | S03a, S04, S05 | US-002, 003, 005 | Out of zone → "Not yet in your area" |
| S03a | Search / filter | Find quickly | Search bar | Query, veg filter, typo tolerance | S05 | US-006, 007, 066 | No results → suggestions |
| S04 | Restaurant selection | Browse list by category | Home | Cards: rating, ETA, cost for two | S05 | US-005, 007 | – |
| S05 | Restaurant details | Build trust before ordering | Card tap | Hours, FSSAI licence no., rating, ETA, fee | S06 | US-008 | Restaurant closed → "Opens at" and browsing only |
| S06 | Menu | Select items | Details | Categories, veg/non-veg marker, price, add/qty, out-of-stock greyed | S07 | US-008 | Item goes out of stock while open |
| S07 | Cart | Review items | Cart bar | Items, qty edit, single-restaurant rule, subtotal | S08 / S06 | US-009 | Different restaurant → replace-cart dialog |
| S08 | Checkout | Confirm details and cost | Cart | Address, itemised bill (item, packaging, delivery, platform fee, GST), payment method, ETA | S09 / S10 (COD) | US-010, 011 (R1.1), 013 | Below minimum order; COD disabled for user |
| S09 | Payment | Pay securely | Checkout | Gateway SDK sheet (UPI, cards, netbanking) | S10 / S09x | US-012 | Timeout → pending state (EX-01) |
| S09x | Payment failed | Recover the order | Failure | Reason, retry, switch to COD, cart kept | S08 | US-014 | 15-min pending auto-resolution |
| S10 | Confirmation | Reassure | Paid / COD | Order ID, ETA, items, "restaurant is confirming" | S11 | US-015 | Rejection → SX3 |
| S11 | Waiting / preparing | Show progress before pickup | Accepted | Status steps, ETA, cancel button (with consequence), rider assigned card | S12 / SX1 | US-015, 017, 019 | No rider → delay message (EX-03/06) |
| S12 | Live tracking | Answer "where is my food?" | Picked up | Map, rider name, vehicle, ETA, help | S13 / SX2 | US-016, 017 | ETA slip > 10 min → alert |
| S13 | Delivered | Close the order | OTP verified | OTP display (before), delivered summary (after), receipt | S14 / SX2 | US-018, 040 | Unreachable → EX-07 |
| S14 | Rating | Feedback | Delivered | 1–5 stars for food and delivery, optional comment, skip | S03 | US-022 | – |
| SX1 | Cancel order | Controlled cancellation | S11 | Refund amount shown **before** confirming, reason | S03 | US-019 | Past grace → 0 % refund warning |
| SX2 | Help / report issue | Raise a complaint | S12, S13, order history | Issue type, item picker, photo, description | Ticket status | US-020, 021 | After 24 h → not allowed |
| SX3 | Order cancelled | Explain a system/restaurant cancellation | Push / S10 | Reason, refund amount and timeline, similar restaurants | S03 | US-015, 021 | – |

*Story numbers refer to FF-US-001. The full trace is in FF-RTM-001. Verified against FF-US-001 v1.1 on 15-Dec-2026.*

## 3. Design Principles Derived from the Flow (input to Phase 6)
1. **Show cost and consequence before commitment.** Full bill at S08; refund amount at SX1 before cancelling.
2. **Never leave the customer in an unknown state.** Every waiting screen (S09, S10, S11) shows what is happening and what happens next.
3. **Recovery paths keep the work done.** The cart survives a payment failure, and a rejected order suggests alternatives.
4. **Minimum taps for repeat orders.** Address and payment method are remembered. *(One-tap reorder, US-023, is a Should item for R1.1.)*
