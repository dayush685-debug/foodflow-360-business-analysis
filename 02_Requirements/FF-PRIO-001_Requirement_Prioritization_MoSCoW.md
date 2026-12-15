# Business Requirement Prioritization (MoSCoW)

| Document Control | |
|---|---|
| Document ID | FF-PRIO-001 |
| Version | 1.1 – Correction in Phase 4 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Karan Malhotra (PM), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

## 1. Definitions used on this project

| Category | Test question | FoodFlow definition |
|---|---|---|
| **Must** | "If this is missing, do we delay the launch?" → Yes | An order cannot be placed, paid, fulfilled or refunded safely or legally without it, or the KPIs cannot be measured |
| **Should** | "Is it painful but survivable without it, with a workaround?" | High value; a manual or temporary workaround exists |
| **Could** | "Is it nice to have, with little impact if left out?" | Included only if time remains; first to be dropped |
| **Won't (this time)** | "Agreed not in this release" | Recorded for later; prevents repeated debate |

Prioritisation inputs: business value (link to BO/KPI), stakeholder evidence (MoM), regulatory need, effort (CTO), dependency, risk.

## 2. Effort Distribution Check

DSDM guidance suggests Must-haves should be **no more than ~60%** of effort, so Should and Could items act as contingency.

| Pass | Must share | Action |
|---|---|---|
| First pass (everyone's wishes) | **85%** (45 of 53 points) | Too high: no contingency in a fixed-date project |
| Second pass (after BA challenge) | **74%** (40 of 54 points) | Moved 3 items to Should with workarounds; split KPI capture from KPI dashboard |

**Items downgraded in the second pass:**
| BR | Change | Workaround that made it possible |
|---|---|---|
| BR-14 Restaurant earnings in dashboard | Must → Should | Finance sends weekly statement file (BR-26) |
| BR-16 Restaurant self-onboarding | Must → Should | Ops onboards 25–40 restaurants through the admin panel (manageable at pilot scale) |
| BR-25 → BR-25 + BR-31 | Split | Event capture stays Must (S); dashboard UI becomes Should (weekly KPI extract instead) |

**Why 74% is still accepted (with eyes open):** a two-sided transactional MVP has a large irreducible core (browse → pay → dispatch → deliver → refund). We cannot get to 60% without removing something that completes an order. We protect the date in other ways:
1. Should items are the first cut if Sprint 2 velocity is below plan.
2. Sprint 3 (Week 10) is a hardening buffer.
3. New risk **R-16** is logged (below).

| ID | Risk | P | I | Score | Owner | Response |
|---|---|---|---|---|---|---|
| R-16 | Must-have share of 74% leaves little contingency → any estimate miss hits the launch date | 3 | 4 | 12 (Medium) | PM | Track Must burn-down weekly from Sprint 1; pre-agree Should cut list with Sponsor now |

## 3. Pre-agreed Cut Order (if we fall behind)
1. BR-29 Rider wait compensation (Could)
2. BR-31 KPI dashboard → keep weekly extract
3. BR-09 Reorder
4. BR-21 Rider Hindi → English-only launch, Hindi in first update
5. BR-15 Masked contact → support-relayed calls during pilot
6. BR-10 Promo code → ~~manual credit by CS~~ **v1.1 correction:** launch offer through configuration (e.g., ₹0 delivery fee). A manual credit would need a stored-value wallet, which constraint C-06 rules out (found in Phase 4, FF-MVP-001 §3)

Agreeing this order **before** pressure arrives is one of the most valuable things a BA can do. It turns a heated argument in Week 9 into a five-minute decision.

## 4. Stakeholder Conflicts Resolved by Prioritisation
| Conflict | Resolution |
|---|---|
| Sponsor wanted loyalty, chat, coupons engine | Chat and loyalty → Won't (Phase 1 scope); coupons → BR-10 simple promo (Should) |
| Cloud kitchen (RB) wanted multi-brand login | BR-28 Won't; workaround separate logins; revisit if > 20% of restaurants are multi-brand |
| Riders want daily pay vs Finance weekly | Not a priority question – escalated as decision D-08 |
