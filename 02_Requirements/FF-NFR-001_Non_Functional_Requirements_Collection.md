# Non-Functional Requirements Collection

| Document Control | |
|---|---|
| Document ID | FF-NFR-001 |
| Version | 1.0 – Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

> Every NFR must be **measurable and testable**. Target values are **[ASSUMPTION]**, to be confirmed by the CTO in Phase 4 against architecture and cost.
> **Pilot load assumption:** peak 100 orders/hour, 60 riders online, 40 restaurants. Design target = 3× pilot peak.

| NFR ID | Category | Requirement | Measure / Target | Source | Priority |
|---|---|---|---|---|---|
| NFR-PERF-01 | Performance | Customer app key screens (home, restaurant list, menu) load quickly on 4G | p90 ≤ 2.0 s after first launch | BO-01 | Must |
| NFR-PERF-02 | Performance | Search returns results quickly | p90 ≤ 1.5 s | BR-02 | Must |
| NFR-PERF-03 | Performance | New-order alert reaches restaurant after payment confirmation | p95 ≤ 5 s | BR-12, KPI-03 | Must |
| NFR-PERF-04 | Performance | Rider offer delivered to device after dispatch decision | p95 ≤ 3 s | BR-18 | Must |
| NFR-CAP-01 | Capacity / Scalability | Handle 3× pilot peak without degradation | 300 orders/hour, 200 concurrent riders | BO-07b | Must |
| NFR-SCAL-01 | Scalability | New zone or city added through configuration | 0 code changes (KPI-14) | BO-07b | Must |
| NFR-AVL-01 | Availability | Ordering, dispatch and restaurant dashboard available during operating hours (10:00–01:00 IST) | ≥ 99.5% monthly | BO-04 | Must |
| NFR-AVL-02 | Availability | Planned maintenance only outside operating hours, with 24 h notice to restaurants | 100% compliance | Ops | Should |
| NFR-REL-01 | Reliability | No duplicate charge or duplicate order from retries or webhook replays (idempotency) | 0 duplicates in test & pilot | BR-04 | Must |
| NFR-REL-02 | Reliability | Rider location update interval on trip balances accuracy and battery | Every 10–15 s on trip; ≤ 60 s while idle online | BR-05, MoM-003 F-D8 | Must |
| NFR-REL-03 | Reliability | Apps tolerate brief network loss: queue status updates and retry | Status updates sync within 30 s of reconnect | MoM-003 | Must |
| NFR-REC-01 | Recovery | Backup and restore of transactional data | RPO ≤ 1 h; RTO ≤ 4 h | Finance | Must |
| NFR-SEC-01 | Security | All traffic encrypted in transit | TLS 1.2+ | BR-27 | Must |
| NFR-SEC-02 | Security | Personal data (phone, address, KYC docs, bank details) encrypted at rest; KYC docs accessible only to authorised admin roles | Verified in security review | BR-27 | Must |
| NFR-SEC-03 | Security | No card data stored or processed on FoodFlow servers | Gateway-hosted checkout only (C-05) | C-05 | Must |
| NFR-SEC-04 | Security | Session management: tokens expire; admin sessions time out | Admin idle timeout 30 min; app tokens refreshable | BR-27 | Must |
| NFR-SEC-05 | Security | Protection against common web/mobile vulnerabilities | No open High/Critical findings against OWASP Top 10 / MASVS checks at go-live | BR-27 | Must |
| NFR-PRIV-01 | Privacy | Consent captured with a clear notice; data used only for stated purposes; user can request deletion | DPDP Act 2023 checklist signed by legal advisor | BR-27 | Must |
| NFR-PRIV-02 | Privacy | Customer phone number never shown to restaurants or riders | Masked or support-relayed contact only | BR-15 | Must |
| NFR-PRIV-03 | Privacy | Data retention rules defined (orders, location history, KYC) | Location history ≤ 90 days unless needed for disputes [ASSUMPTION – legal to confirm] | BR-27 | Must |
| NFR-USA-01 | Usability | Checkout is short | ≤ 4 taps from cart to payment screen for a returning customer | BO-01 | Must |
| NFR-USA-02 | Usability | Rider app usable one-handed, outdoors | Touch targets ≥ 48 dp; high-contrast mode; key actions on one screen | MoM-003 | Must |
| NFR-USA-03 | Usability | Restaurant dashboard usable by staff with minimal training | New staff complete accept → ready flow unaided after ≤ 10 min demo (UAT measure) | MoM-002 | Should |
| NFR-ACC-01 | Accessibility | Readable text and contrast | WCAG 2.1 AA contrast; supports system font scaling | Good practice | Should |
| NFR-COMP-01 | Compatibility | Android apps run on low-end devices | Android 9+; 2 GB RAM; APK ≤ 30 MB | MoM-003 F-D8, MoM-004 | Must |
| NFR-COMP-02 | Compatibility | Restaurant dashboard and admin run in modern browsers | Latest 2 versions of Chrome (desktop + Android); responsive ≥ 360 px width | MoM-002 | Must |
| NFR-EFF-01 | Efficiency | Rider app battery and data use acceptable for a full shift | ≤ 8% battery/hour on trip on reference device [ASSUMPTION] | MoM-003 F-D8 | Should |
| NFR-LOC-01 | Localisation | Currency INR, IST time zone, Indian address format | 100% of screens | – | Must |
| NFR-LOC-02 | Localisation | Rider app in English and Hindi | All rider-facing strings translated | BR-21 | Should |
| NFR-AUD-01 | Auditability | Admin actions, refunds and config changes logged immutably | Retained ≥ 1 year [ASSUMPTION] | BR-27 | Must |
| NFR-OBS-01 | Observability | Monitoring and alerts for errors, latency, payment failures, dispatch failures | On-call alert within 5 min of threshold breach | NFR-AVL-01 | Must |
| NFR-MNT-01 | Maintainability | Code in version control; documented APIs; automated build | Repository + CI pipeline + API docs at handover | Phase 11 | Must |
| NFR-COST-01 | Cost | Third-party API usage within budget | Billing alerts at 50% / 80% of monthly budget (R-07) | FF-BUDGET-001 | Should |

**Count:** 33 NFRs (27 Must, 6 Should).

### Why NFRs matter in this business
- NFR-PERF-03 is not "technical": an alert that arrives 30 s late at peak becomes a missed order, then a cancellation (KPI-04, KPI-08).
- NFR-REL-01 protects trust and money: one double charge on social media costs more than the feature budget.
- NFR-COMP-01 decides whether riders can use the app at all.
