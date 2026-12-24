# Initial Risk Register

| Document Control | |
|---|---|
| Document ID | FF-RISK-001 |
| Version | 1.3 – deep-audit corrections, 24-Dec-2026: margin in R-19 (QI-08). Before that: v1.2 Revised at Phase 4 (SRS) |
| Owner | Karan Malhotra, PM (fictional) – maintained by Ayush Dubey, BA |
| Reviewer | Senior BA review role (simulated) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

**Scoring:** Probability (P) 1–5 × Impact (I) 1–5 = Score. **High ≥ 15**, **Medium 8–14**, **Low ≤ 7**.
**Response types:** Avoid · Mitigate · Transfer · Accept.

| ID | Risk (cause → event → effect) | Category | P | I | Score | Rating | Owner | Response | Mitigation / Action | Trigger / Early Warning | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | The plan allocates only Weeks 7–8 to development → four interfaces + integrations cannot be built and tested in 2 weeks → launch slips or ships with critical defects | Schedule | 5 | 5 | **25** | High | PM | Avoid | Start Sprint 0 in Week 5 and run iterative sprints Weeks 5–10 (D-04); thin MVP scope; use third-party services | Sprint 1 velocity < 70% of plan | Open |
| R-02 | Sponsor/marketing push for incumbent feature parity → scope creep → schedule & budget overrun | Scope | 4 | 4 | **16** | High | BA | Mitigate | Scope principle in FF-SCOPE-001; CR process with impact analysis; visible "Phase 2 parking lot" | > 2 new feature asks per week after Gate 2 | Open |
| R-03 | Restaurants hesitate to join an unproven platform → < 25 restaurants at launch → poor customer choice, low orders | Market | 3 | 5 | **15** | High | OPS | Mitigate | Start onboarding pipeline in Week 2; introductory commission; design partners from discovery interviews | < 15 signed LOIs by Week 6 | Open |
| R-04 | Riders prefer established platforms with more orders → insufficient fleet → long assignment times, cancellations | Market / Ops | 3 | 4 | **12** | Medium | OPS | Mitigate | Minimum hourly guarantee during pilot [ASSUMPTION – cost in GTM budget]; hub-based recruitment | < 30 riders onboarded by Week 9 | Open |
| R-05 | Gateway merchant KYC/activation takes longer than expected → no live payments at go-live | Vendor | 3 | 5 | **15** | High | FIN | Mitigate | Apply in Week 2; keep 2nd gateway as backup; COD as fallback (D-03) | Account not activated by Week 6 | Open |
| R-06 | Play Store review rejects the app (permissions, privacy policy, location use) → launch delay | Vendor / Compliance | 2 | 4 | 8 | Medium | TL | Mitigate | Internal testing track by Week 9; data-safety form & privacy policy by Week 9; justify background location for rider app | Review > 3 days or rejection | Open |
| R-07 | Maps/SMS usage costs exceed estimate → budget pressure | Financial | 3 | 2 | 6 | Low | TL | Mitigate | Billing alerts & quotas; cache geocodes; throttle rider location pings | Spend > 50% of monthly budget by mid-month | Open |
| R-08 | Holiday season (Weeks 2–3: 21-Dec to 01-Jan) → stakeholders unavailable → Gate 2/3 approvals slip | Schedule | 4 | 3 | 12 | Medium | PM | Mitigate | Book interview & review slots now; async document review with deadline; named delegates | Interview slots < 70% filled by 20-Dec | Open |
| R-09 | GST (e-commerce operator liability), FSSAI verification or DPDP consent requirements misunderstood → legal exposure or rework | Compliance | 3 | 4 | 12 | Medium | FIN | Transfer / Mitigate | External legal & tax advisor review of BRD business rules (Phase 3) | Advisor not engaged by Week 3 | Open |
| R-10 | No baseline data → KPI targets are guesses → success cannot be credibly measured | Business | 4 | 3 | 12 | Medium | BA | Mitigate | Proxy baselines in Phase 2; recalibrate after 4 pilot weeks (FF-OBJ-001 §1) | Restaurants decline to share aggregator data | Open |
| R-11 | Incumbents respond with local discounts → low customer acquisition in pilot zone | Market | 3 | 3 | 9 | Medium | SP | Accept / Mitigate | Compete on reliability & restaurant economics, not discounts; monitor | Competitor offers in zone > usual | Open |
| R-12 | CEO is Sponsor and Product Owner with limited time → slow decisions block sprints | Organisational | 3 | 4 | 12 | Medium | PM | Mitigate | Weekly decision slot; Ops Head as delegated PO proxy; 48-h decision SLA | > 3 open decisions older than 48 h | Open |
| R-13 | Key-person dependency (single BA, single Tech Lead) → knowledge loss if unavailable | Resource | 2 | 4 | 8 | Medium | PM | Mitigate | Documentation in shared repo; peer reviews; handover notes every gate | Unplanned absence > 3 days | Open |
| R-14 | Rider phone battery/network issues → location tracking gaps → inaccurate ETAs, customer complaints | Technical | 3 | 3 | 9 | Medium | TL | Mitigate | Adaptive location ping interval; status-based tracking as fallback; NFR in SRS | Tracking gaps > 5% of trips in UAT | Open |
| R-15 | Restaurant prep times entered inaccurately → prep-time dispatch (DH-02) fails → rider wait not reduced | Business / Process | 3 | 3 | 9 | Medium | OPS | Mitigate | Default prep times per restaurant learned from history (Phase 2 feature); "food ready" button | Median rider wait > 10 min in UAT/pilot | Open |
| R-16 | Must-have share of 74% leaves little contingency → any estimate miss hits the launch date | Schedule | 3 | 4 | 12 | Medium | PM | Mitigate | Weekly Must burn-down from Sprint 1; pre-agreed cut list (FF-PRIO-001 §3) | Sprint 1 Must burn-down < 80% of plan | Open (added v1.1) |
| R-17 | Zero/low-commission competitor (e.g., Ownly, ONDC buyer app) enters pilot city → pricing pitch loses appeal → slower restaurant onboarding | Market | 3 | 4 | 12 | Medium | SP | Mitigate | Reliability & transparency positioning; configurable pricing; monthly market check | Competitor announces launch in pilot city | Open (added v1.1) |
| R-18 | Business decisions D-01–D-10 remain open as working assumptions at BRD sign-off → if any is reversed later, SRS/design rework | Governance | 3 | 3 | 9 | Medium | BA | Mitigate | Decisions listed as explicit sign-off conditions in FF-BRD-001 §17; decision deadline before Gate 4 | Any decision still open on 06-Jan-2027 | **Mostly closed (v1.2):** D-01–D-08 and D-10 accepted via BRD §17 at Gate 3; D-09 deferred by design |
| R-19 | Gig-worker social security contribution (CR-08) reduces the thin per-order margin (≈ ₹5.50 → ₹3.25 worst case) | Financial / Compliance | 3 | 4 | 12 | Medium | FIN | Mitigate | Advisor confirmation by Week 6; platform-fee lever (FF-OBJ-001 §6); discount and refund controls | Advisor confirms rate ≥ assumed | Open (added v1.2) |
| R-20 | Must-have backlog (204 pts) exceeds estimated capacity (≈ 144 pts) → Must scope not delivered by 26-Feb-2027, and contingency halves if extra developers are hired | Schedule / Resource | 4 | 5 | **20** | High | PM | Mitigate | D-13: add 2 contract devs + simplify 6 stories; Should items to R1.1; velocity trigger after Sprint 1 (FF-RPM-001 §3.5) | Sprint 1 velocity < 46 pts | Open (added v1.2) |

## Assumptions ≠ Risks ≠ Issues ≠ Constraints (quick reference)
| Term | FoodFlow example |
|---|---|
| **Assumption** – believed true, not yet proven | A-05: Gateway activated by Week 8 |
| **Risk** – uncertain future event that could hurt objectives | R-05: Activation takes longer |
| **Issue** – a risk that has happened; needs action now | (none yet) |
| **Constraint** – fixed limit we must work within | C-01: 12-week deadline |

Every assumption should have a matching risk ("what if it's false?"). Example: A-02 ↔ R-03, A-05 ↔ R-05, A-07 ↔ R-01.
