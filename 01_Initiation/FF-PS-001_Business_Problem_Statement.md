# Business Problem Statement

| Document Control | |
|---|---|
| Document ID | FF-PS-001 |
| Version | 1.1 – Revised after Gate 2 (Phase 3) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

> **Validation status:** every problem below is a **hypothesis** derived from the simulated kickoff (FF-MOM-001) and publicly known industry context. None has been validated with real restaurants, riders or customers. Phase 2 discovery must confirm, refine or discard each one.

---

## 1. Problem Statement (standard format)

| | |
|---|---|
| **The problem of** | unreliable order fulfilment and unfavourable economics in app-based food delivery for independent restaurants in Tier-2 cities |
| **affects** | customers, independent restaurant owners and delivery partners in the pilot city |
| **the impact of which is** | cancelled orders, late deliveries, refunds and lost trust for customers; thin or negative margins on delivery orders for restaurants; unpaid waiting time and unpredictable earnings for delivery partners |
| **a successful solution would** | let customers order in a few steps with honest prices and ETAs, give restaurants a lower-cost channel with simple order control, and assign riders at the right moment so food moves from kitchen to door with fewer cancellations |

## 2. Stakeholder-level Problem Hypotheses

| ID | Stakeholder | Problem hypothesis | Observable symptom | How we will validate (Phase 2) |
|---|---|---|---|---|
| PH-01 | Restaurant | Aggregator commissions (publicly reported in roughly the 18–30% range [PUBLIC-UNVERIFIED]) leave little margin on delivery orders | Owners raise menu prices on apps or push customers to call directly | Interview 8–10 owners; review their own payout statements (with consent) |
| PH-02 | Restaurant | Peak-hour order spikes cause missed or late acceptances | Auto-rejected orders; "restaurant cancelled" events | Observe 2 restaurants at dinner peak (contextual inquiry) |
| PH-03 | Delivery partner | Riders are assigned too early and wait unpaid at restaurants | Long wait at pickup; riders declining orders from slow kitchens | Interview 10 riders; time 20 pickups |
| PH-04 | Delivery partner | Assignment and payout logic feel opaque | Rider churn; complaints in rider groups | Rider interviews; short survey |
| PH-05 | Customer | ETAs are inaccurate and orders get cancelled after payment | Customer complaints, refund delays | Survey 50+ local app users; review public app-store reviews |
| PH-06 | Customer | Final price is higher than expected due to multiple fees | Cart abandonment at checkout | Survey; usability test of competitor checkout |

## 3. Root-Cause View (5 Whys – example for cancellations)
1. *Why are orders cancelled?* Restaurant can't fulfil, or rider not available, or customer gives up.
2. *Why can't the restaurant fulfil?* Item out of stock but still shown as available.
3. *Why still shown?* Updating availability is slow / done on a separate tablet per aggregator.
4. *Why slow?* No one is responsible for it during peak hours.
5. *Why?* The process depends on manual updates with no prompt from the system.

**Implication for requirements:** a one-tap item availability toggle and a "mark out-of-stock and notify customer for substitution/refund" flow are likely higher-value than many visible features. *(This is a hypothesis to test, not a decided requirement.)*

## 4. What is NOT the problem (anti-scope thinking)
- "We need an app like Swiggy" is a **solution**, not a problem. The problems above are what we must solve; features are justified only by tracing back to them.
- National scale is not the near-term problem. Proving unit economics in one zone is.

## 5. Opportunity & Differentiation Hypotheses
| ID | Differentiator hypothesis | Why it might work | Why it might fail (challenge) |
|---|---|---|---|
| DH-01 | ~~Lower restaurant commission (e.g., 12–15%)~~ **Revised v1.1:** competitive, configurable restaurant pricing (% or flat fee) as a *supporting* factor, not the headline differentiator | Directly addresses PH-01; easy to communicate | Price is not a moat – incumbents can match locally; lower revenue per order | **v1.1 note:** Phase 2 found a zero/flat-fee entrant (Rapido Ownly) and ONDC low-commission apps [SOURCED – FF-COMP-001], and restaurants said volume matters more than rate (FF-MOM-002 F-R3). Headline positioning moves to reliability + transparency (D-12). |
| DH-02 | Prep-time-aware dispatch (rider assigned so they arrive when food is ready) | Addresses PH-03 and late deliveries | Depends on restaurants entering honest prep times; needs order density |
| DH-03 | Transparent price breakdown before checkout | Addresses PH-06; builds trust | Customers may still choose on discounts, not transparency |
| DH-04 | Local, curated restaurant set with fast support | Quality and service in a small market | Small catalogue may lose customers who want variety |

**BA view:** no single differentiator is defensible on its own. The pitch is the *combination* (better restaurant economics + better fulfilment reliability) in a dense local market. This must be stress-tested in Phase 2 competitor and gap analysis.
