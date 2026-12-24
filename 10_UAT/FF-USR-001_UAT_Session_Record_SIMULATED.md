# UAT Session Record – 22 to 24 Feb 2027

| Document Control | |
|---|---|
| Document ID | FF-USR-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: UAT-18 wording (QI-40). Before that: v1.0 – Approved at Gate 10 |
| Facilitator / minute-taker | Ayush Dubey (BA); observer notes by Sana Sheikh (UX) |
| Written | 15-Dec-2026 (project calendar: 22–24 Feb 2027) |
| Status | **Approved – Gate 10** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED] – THIS SESSION DID NOT TAKE PLACE.** Every attendee, quote, observation and number below is fictional and was written for BA training. It shows **how** a BA runs and records a UAT session; it is not evidence that one happened.

## 1. Attendance
| Group | Day 1 (22-Feb) | Day 2 (23-Feb) | Day 3 (24-Feb) |
|---|---|---|---|
| Customers | C1, C2, C3, C4, C5 | – | C1 (sign-off meeting) |
| Restaurants | RA (BA visited in person, 10:00–13:00), RB, RC (Ops on phone) | RA (retest) | RA (sign-off meeting) |
| Riders | D1–D5 | D1, D3, D5 | D1 (sign-off meeting) |
| Ops / Support / Finance | Pooja, Vikram (afternoon), Meera | Pooja, Vikram, Meera, Priya | Priya, Vikram, Meera |
| Delivery team | BA, UX, QA, Sameer and Divya (on call) | BA, QA, CTO (triage) | BA, QA, CTO, PM, **Sponsor** (17:00) |

**Orders in UAT:** 48 (34 prepaid, 14 COD); 9 cancelled (3 within the 60 s grace period, 2 of them after the restaurant had accepted).

## 2. Day 1 Briefing (as delivered)
> "Thank you for coming. Today you'll use FoodFlow the way you would on a normal evening. We are testing the app, not you. If something is confusing, that is the app's fault, and it's exactly what we need to hear. Please think aloud. We won't help unless you're completely stuck, and if we do help, we'll write that down too. Some of you will ask for new features. We'll note every one, and we'll tell you what happens to it, but nothing new can be added before the launch on 26 February. Orders are real but payments are test payments; restaurants will hand over dummy parcels."

## 3. Day 1 – What We Observed
### Customers
- **Price transparency worked.** C1 compared the bill with the UPI screen: "₹387 on the bill and ₹387 on UPI" (UFB-01). All 34 prepaid orders were charged exactly the amount shown.
- **Search** succeeded within 3 taps for all five (BR-02).
- **C1 noticed the Home screen** on her budget phone: "a second longer the first time" (UFB-02). Nobody else mentioned speed. This is evidence for the open OI-02 decision.
- **Cancellation after grace surprised C1:** she cancelled at about 70 s and saw ₹0. The app showed ₹0 *before* she confirmed, as specified, but she did not know that free cancellation had ended (UFB-03 → CHG-10, a countdown).
- **C3 (retired, COD, large font)** completed a COD order without help. He tapped Submit twice on the rating screen and saw an error, although the rating was saved (UFB-07 → UDEF-08).
- **C2's delay notification** arrived when RA used the full 10 min extension and still finished 3 min late: "This is exactly what I wanted." She also asked for scheduled orders (UFB-04). That request was already decided (CHG-04, Phase 2) and was recorded as one more data point for its trigger.

### Restaurants
- **RA – the most important finding of the day.** RA's counter tablet went to sleep after 2 minutes, as it does during normal service. The browser stopped the alert, no sound played, and the order auto-cancelled at 3 minutes. Rajesh: "My tablet went to sleep and I never heard the order" (UFB-09 → **UDEF-01, Critical**). In system test the dashboard was always in the foreground on a laptop.
- **RB** handled two orders at once without problems. It noted the typo "Recieved" (UDEF-06), the three-logins pain (BR-28, Won't) and KOT printing (CHG-03, planned).
- **RC** marked the laddoo box out of stock; C3 saw it disappear in 4 s. "One tap and the laddoo is off. That's what I wanted" (UFB-14).

### Riders
- **Offer screen** praised by D1: "Now I see drop distance and money before I accept" (UFB-16).
- **D3 could not find C4's house.** The customer had saved the landmark "Opposite Shiv temple", but the rider's drop card showed only the street. D3 called Ops and lost 6 minutes (UFB-18 → **UDEF-02**, requirement gap). CHG-06 (delivery instructions) was deferred to R1.1 in Phase 7 precisely because the landmark field was the agreed workaround, but no acceptance criterion said the rider sees it.
- **D2** found the 30-second offer window short while riding (UFB-17). It works as specified and the value is configurable, so it was kept; Ops will watch offer time-outs in the first pilot weeks.
- **Hindi:** D4 said Hindi would be easier (UFB-20). All five riders completed every rider task without help after the orientation.

### Ops and Support
- Pooja took 2 minutes to find the OTP override (UFB-30 → training).
- Meera re-enabled COD for C5 with a reason; it was logged correctly.

## 4. Disagreement in the Room – DIS-01 (Grace-Period Food Cost)
**What happened.** At 14:50, C1 cancelled an order 50 s after RA had accepted it, inside the 60 s grace period. RA had already put naan in the tandoor. The dashboard showed the "Order cancelled – stop preparing" alert, as designed (AC-019-06). Rajesh, by phone: *"Who pays me for that naan?"* C3 and C4, hearing this, said the 60-second free cancellation was a reason they would trust the app. Meera added that Support would get angry calls if customers were charged within the promised minute.

**How the BA handled it in the room:**
1. Did not answer the question or take a side: *"That's an important point, and it isn't decided yet. I'm writing down exactly what you said."*
2. Read back both positions, in each side's own words, and both agreed the record was fair.
3. Named the interests: restaurants don't want to lose money on food they started in good faith; customers want a safe "undo"; FoodFlow needs one owner for the cost.
4. Linked it to the open decision **D-16 / DQ-21** (raised in Phase 7 and still undecided), and said who decides (Sponsor, with Finance) and when (before go-live).
5. Moved the session on. Arguing policy in a UAT session wastes the users' time.

**After the session:** the BA counted the evidence (2 of 48 UAT orders were cancelled within grace after acceptance), estimated the cost of each option, and prepared the options paper (FF-UCR-001 §8). UAT-43 was marked **Blocked – decision**, not Passed, because no one can say what the statement *should* show.

## 5. Day 1 Triage (18:30)
| Item | Decision |
|---|---|
| UDEF-01 (Critical) | Fix now: keep the screen awake while the dashboard is open; show a warning if the browser can't. RC2.2 |
| UDEF-02 (requirement gap, Major) | PO + CTO: display-only change, low risk under freeze. Fix in RC2.2; BA adds AC-039-05 |
| UDEF-06, UDEF-08 | Hypercare |
| CHG-10, CHG-11 | Logged in FF-CHG-001; not R1.0 |
| D-16 | Options paper to the Sponsor by 24-Feb |
| DQ-20 | **Decided by Finance + tax advisor [SIMULATED]:** the restaurant bears the item value without GST; FoodFlow reverses the GST. DEF-012 fix in RC2.2 |

## 6. Day 2 – Ops, Support, Riders' Earnings, Finance Preview (23-Feb)
- RC2.2 deployed 08:00; QA smoke passed. **Retests:** RA's tablet left idle for 10 minutes, alert heard within 4 s (UDEF-01 closed). D3 saw the landmark (UDEF-02 closed).
- Pooja lost her "Late" filter at every refresh (UFB-23 → **UDEF-04, Major**).
- Vikram changed the 3–5 km fee and the COD cap without a release and found both in the audit log: "This is what we needed" (UFB-24). Values were reverted afterwards.
- D1's earnings matched Priya's payout statement to the paisa, but were shown as "₹45.0" (UDEF-07, cosmetic).
- Priya's first look at the restaurant statement: the DEF-012 fix was correct (naan refund deducted at ₹45.00), but amounts were exported as text with "₹", so she couldn't total them (UFB-26 → **UDEF-03, Major**).
- QA: TC-FIN-001 retest passed (DEF-012 closed); approved tax rates loaded and TC-FIN-006 and TC-CART-004 passed.

### DIS-02 – COD Variance and Rider Payout
D5 asked: *"If I deposit ₹50 less by mistake, will my whole payout stop?"* Priya's answer was that unexplained cash must be settled before payment. The BA recorded both positions and showed the facts: the system already flags the variance per rider (AC-057-02, UAT-44). The open question is only what Finance does with the payout, which is decision **D-14**, logged with a recommendation (design feedback FB-09) but never decided. UAT-36 was marked **Blocked – decision**.

### DIS-03 – Hindi Now? (Resolved Without Escalation)
D4 and D5 asked for Hindi now. Instead of escalating a decision already made at Gate 4, the BA checked the evidence: all five riders, including D4, completed every task without help. The deferral stands. Ops adds a **Hindi quick-reference card** to orientation and the riders were told why.

## 7. Day 3 – Finance and KPIs (24-Feb)
- Priya found that the invoice for an order delivered at 00:20 IST was dated the previous day. The system used UTC (UFB-27 → **UDEF-05, Critical**: wrong date on a legal document).
- RC2.3 deployed 13:00 with UDEF-03, 04 and 05; QA smoke passed; retests by Priya and Pooja passed.
- Daily COD reconciliation correct (UAT-44). All 12 KPIs calculated from exports by Vikram and the BA (UAT-46).

## 8. Sign-Off Meeting – Wed 24-Feb, 17:00–18:00
**Present:** Arjun Rao (Sponsor), Karan Malhotra (PM), Neha Kapoor (CTO), Vikram Singh, Priya Nair, Meera Joshi, Rahul Verma, Ayush Dubey; panel representatives RA, D1, C1.

| # | Item | Outcome [SIMULATED] |
|---|---|---|
| 1 | Results (FF-UCR-001) | 44 of 46 cases passed, 2 blocked by decisions; all Critical and Major defects fixed and retested; 3 Minor/Cosmetic deferred |
| 2 | Panel statements | RA, D1 and C1 each said what worked and what worried them (FF-USO-001 §3). RA: acceptance depends on D-16. D1: asks for D-14 option A |
| 3 | Business owners | Vikram and Meera accept. Priya accepts with conditions: cannot pay riders or restaurants until D-14 and D-16 are decided |
| 4 | CTO confirmation | D-14 and D-16 need configuration or Finance-procedure changes only, no code [ASSUMPTION – stated by the CTO, simulated] |
| 5 | Decisions D-14, D-16, OI-02 | **Not decided in the meeting.** The Sponsor took the BA's options papers. Decisions are requested at Gate 10, by 25-Feb 10:00 |
| 6 | Recommendation | BA + QA recommend **conditional sign-off** (FF-USO-001 §2) |

**Actions**
| # | Action | Owner | Due |
|---|---|---|---|
| A1 | Decide D-14, D-16, OI-02 | Sponsor | 25-Feb 10:00 |
| A2 | Configure per decisions; re-run UAT-36 and UAT-43 with Priya | CTO, QA | 25-Feb 12:00 |
| A3 | Reply to all 30 feedback items' owners and participants | BA | 26-Feb |
| A4 | Ops guide: OTP override, Hindi card, tablet note | BA + Ops | Phase 11 training |
| A5 | Deferred UDEF-06, 07, 08 into the hypercare plan | PO | Phase 11 |

## 9. Facilitator's Reflection (what to do better)
- **Test on the real device setup earlier.** A 30-minute visit to one restaurant in Week 9 would have found UDEF-01 before UAT.
- **Turn decision "workarounds" into acceptance criteria.** The CHG-06 deferral depended on the landmark field, and nobody wrote it down as a requirement.
- **Chase policy decisions before the test window.** D-14 and D-16 were open for weeks. UAT turned them from paperwork into blocked test cases and a conditional sign-off.
