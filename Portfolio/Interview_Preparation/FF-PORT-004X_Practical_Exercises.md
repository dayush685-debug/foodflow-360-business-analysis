# Practical BA Exercises – 8 Exercises with Model Answers

| Document Control | |
|---|---|
| Document ID | FF-PORT-004X |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final – practice material |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **Practice material, not baseline.** These exercises use features that FoodFlow deliberately *deferred* or left *out of scope* (rider tipping BR-30, scheduled orders CHG-04, KOT printing CHG-03 and others). The model answers are practice answers, **not** approved requirements, and they don't change any FoodFlow baseline document. IDs carry the prefix `X-` so they can't be confused with real ones.
>
> **How to use:** set a timer, write your own answer first, then compare. The "what a strong answer shows" list matters more than matching the model word for word.

| # | Exercise | Skill | Time |
|---|---|---|---|
| 1 | User stories for rider tipping | Story writing, INVEST, splitting | 15 min |
| 2 | Acceptance criteria for tipping | Given/When/Then, boundaries, negatives | 15 min |
| 3 | RTM rows for tipping | Traceability | 10 min |
| 4 | Analyse a vague requirement | Requirement analysis, questioning | 15 min |
| 5 | MoSCoW for an R1.1 shortlist | Prioritisation under capacity | 15 min |
| 6 | Process flow for scheduled orders | Process modelling, exceptions | 20 min |
| 7 | Test cases for the COD cap | Test design, boundary values | 15 min |
| 8 | Change request: KOT printing | Impact analysis, recommendation | 20 min |

---

## Exercise 1 – Write User Stories (Rider Tipping)

**Brief:** After the pilot, the sponsor wants customers to be able to tip riders (BR-30 was "Won't – this release"). Rules: the tip is optional; preset amounts are ₹10, ₹20 and ₹30, or a custom amount up to ₹200; it can be added at checkout or within 2 hours after delivery; 100 % goes to the rider; tips are shown separately in rider earnings.

**Task:** Write the user stories. Split them sensibly.

**Model answer:**

| ID | Story | Why it's a separate story |
|---|---|---|
| X-US-01 | As a **customer**, I want to add an optional tip for my rider at checkout, so that I can reward good service when I pay. | Core path, smallest valuable slice |
| X-US-02 | As a **customer**, I want to tip after delivery (within 2 h), so that I can tip based on the actual service. | Different trigger, payment flow and timing rule |
| X-US-03 | As a **rider**, I want to see tips separately from delivery pay in my earnings, so that I know exactly what customers gave me. | Different user and app |
| X-US-04 | As a **Finance user**, I want tips shown as a separate line in rider payouts and reports, so that tips are paid in full and reported correctly. | Money and compliance; different user |

**What a strong answer shows:**
- Each story has a real role, need and benefit; "the system shall" isn't a story.
- The split follows the trigger and the user, not the technical layer.
- Finance is included. Money always has a back-office story.
- Rules (₹200 cap, 2 hours) are referenced, not buried in the story sentence.

**Common mistakes:** one huge story; "As a user…"; forgetting the rider and Finance views; mixing in UI detail ("a button below the bill").

---

## Exercise 2 – Write Acceptance Criteria (X-US-01, tip at checkout)

**Task:** Write ACs, including boundaries and negative cases.

**Model answer:**

| ID | Acceptance criterion |
|---|---|
| X-AC-01-01 | **Given** a customer at checkout, **When** the bill is shown, **Then** tip options ₹0 (default), ₹10, ₹20, ₹30 and "Custom" are shown, with ₹0 selected. |
| X-AC-01-02 | **Given** the customer selects ₹20, **When** the bill updates, **Then** "Rider tip ₹20" appears as a separate line, and the payable total increases by exactly ₹20. |
| X-AC-01-03 | **Given** "Custom", **When** the customer enters ₹200, **Then** it is accepted; **When** they enter ₹201, **Then** it is rejected with "Maximum tip is ₹200". |
| X-AC-01-04 | **Given** "Custom", **When** the customer enters 0, a negative number, decimals beyond paise or text, **Then** it is rejected, and the tip stays at its previous value. |
| X-AC-01-05 | **Given** a COD order with a tip, **When** the total is checked against the COD cap (₹800), **Then** the tip is included in the payable amount used for the cap check. *[ASSUMPTION – Finance to confirm]* |
| X-AC-01-06 | **Given** the order is cancelled before pickup, **When** the refund is computed, **Then** the full tip is refunded regardless of the cancellation stage. |

**What a strong answer shows:**
- A default of ₹0, so tipping is never pre-selected (a dark-pattern check).
- Exact boundaries (₹200 / ₹201).
- Negative inputs.
- Interaction with existing rules (COD cap, refunds), with an assumption flagged rather than invented.

**Common mistakes:** "tip works correctly"; no boundary; forgetting cancellation and COD interactions.

---

## Exercise 3 – Build RTM Rows

**Task:** Create traceability rows for X-US-01 and X-US-03.

**Model answer:**

| BO | BR | FR | Story | AC | Test | UAT | Rule |
|---|---|---|---|---|---|---|---|
| BO-03 (rider earnings) | BR-30 | X-FR-01 Tip at checkout | X-US-01 | X-AC-01-01..06 | X-TC-01..08 | X-UAT-01 | X-BRU-01 tip cap ₹200; X-BRU-02 100 % to rider |
| BO-03 | BR-30 | X-FR-03 Tips shown separately in rider earnings | X-US-03 | X-AC-03-01..03 | X-TC-09..11 | X-UAT-02 | X-BRU-02 |

**What a strong answer shows:**
- It traces back to the *objective*: why tipping exists (rider earnings, BO-03).
- Rules are linked, so a cap change finds all affected tests.
- It has both a test and a UAT column.

**Common mistakes:** a list of stories without upward links; forgetting the rules column.

---

## Exercise 4 – Analyse a Vague Requirement

**Brief:** The Ops head says: *"The restaurant dashboard should be smarter during rush hour."*

**Task:** What do you do? List your questions and the possible requirements.

**Model answer:**

1. **Clarify the problem, not the feature:**
   - "What goes wrong during rush hour today? Show me the last bad evening."
   - "Which numbers get worse?" Acceptance time (KPI-03), restaurant cancellations (KPI-04).
   - "Who suffers: staff, customers, riders?"
2. **Get data:** acceptance times and auto-cancellations by hour, plus observation at peak.
3. **Candidate needs:** missed alerts; too many open orders to track; prep time set wrongly under load.
4. **Candidate measurable requirements:**
   - "At peak, unaccepted orders older than 90 s are highlighted and re-alerted" (KPI-03 ≤ 2 min).
   - "The restaurant can raise its prep time by +10 min for the next hour in one tap."
   - "The queue is sorted by time to rider arrival."
5. **Validate** with 2–3 restaurants, using a wireframe, before writing stories.

**What a strong answer shows:** question → data → needs → measurable options → validation; linked to KPIs.

**Common mistakes:** jumping to "add AI"; writing "the dashboard shall be smart"; skipping the data.

---

## Exercise 5 – MoSCoW Under Capacity

**Brief:** R1.1 has 30 points of capacity. Candidates:

| Item | Points | Evidence |
|---|---|---|
| Ops address edit before pickup (CHG-02) | 3 | Requested in hypercare (TKT-014) |
| Hindi rider app (BR-21) | 8 | 5 riders asked; all completed UAT tasks in English |
| Self-service order and refund status | 8 | 90 of 112 routine support contacts were status questions |
| KPI dashboard (US-060) | 8 | Manual KPI sheet takes 1 h/day |
| KOT printing (CHG-03) | 5 | Repeated restaurant request |
| Rider tipping (Exercise 1) | 13 | Sponsor idea; no user evidence yet |
| IFSC format check (CHG-13) | 1 | 1 of 42 payout lines rejected |

**Task:** Prioritise for R1.1 and justify.

**Model answer:**

| Priority | Items | Points | Reason |
|---|---|---|---|
| **Must** | IFSC check (1), address edit (3), self-service status (8), KPI dashboard (8) | 20 | Prevent recurring money errors; cut support load; every pilot decision needs KPIs |
| **Should** | Hindi rider app (8) | 8 → total 28 | Rider retention matters given peak supply shortage, but the evidence shows it isn't blocking |
| **Could** | KOT printing (5) | – | Workaround exists; revisit when more restaurants ask |
| **Won't (R1.1)** | Rider tipping (13) | – | No evidence yet; costly; run a quick survey first |

28 of 30 points is committed, leaving a 2-point buffer.

**What a strong answer shows:**
- Evidence is weighed, not just opinions.
- The capacity arithmetic is shown.
- A buffer is kept.
- The sponsor's idea isn't automatically a Must; the next step that would change it is named.

**Common mistakes:** everything Must; ignoring capacity; ranking by who asked.

---

## Exercise 6 – Process Flow (Scheduled Orders)

**Brief:** Customers want to schedule an order up to 24 h ahead (CHG-04, rejected for R1.0/R1.1, re-proposed for Phase 2).

**Task:** Draw the TO-BE flow, including exceptions.

**Model answer (Mermaid; renders on GitHub):**

```mermaid
flowchart TD
  A[Customer picks a delivery slot<br/>≥ 60 min and ≤ 24 h ahead] --> B{Restaurant open<br/>at that time?}
  B -- No --> B1[Show next available slots] --> A
  B -- Yes --> C[Payment authorised now]
  C --> D[Order held as SCHEDULED]
  D --> E{Customer cancels<br/>before release?}
  E -- Yes --> E1[Full refund – no food started]
  E -- No --> F[Release to restaurant at<br/>slot − prep time − travel − buffer]
  F --> G{Restaurant accepts<br/>within 3 min?}
  G -- No --> G1[Ops alert; call restaurant;<br/>if still no, cancel and refund + notify customer]
  G -- Yes --> H[Normal dispatch timing<br/>FR-DSP-01 logic]
  H --> I[Delivered in slot ± 10 min]
```

**What a strong answer shows:**
- Exceptions: restaurant closed, customer cancels, restaurant doesn't accept.
- The release-time rule reuses existing dispatch logic.
- Money timing is stated (authorise now, capture when?). This becomes a question for Finance.
- Open questions: holidays, menu changes and price changes between booking and release.

**Common mistakes:** a happy path only; no decision diamonds; inventing payment rules.

---

## Exercise 7 – Test Cases (COD Cap ₹800)

**Rule:** COD is available only when the rounded payable amount is ≤ ₹800 (BRU-30). Bills round to the nearest rupee, with half-rupees rounding up (BRU-45).

**Task:** Write test cases.

**Model answer:**

| ID | Type | Input (payable / subtotal) | Expected |
|---|---|---|---|
| X-TC-01 | Positive | Payable ₹500 | COD shown and selectable |
| X-TC-02 | Boundary | Payable ₹800 | COD shown |
| X-TC-03 | Boundary | Payable ₹801 | COD hidden, with the message "Cash on delivery is available up to ₹800" |
| X-TC-04 | Rounding | Amount ₹800.40 → rounds to ₹800 | COD shown |
| X-TC-05 | Rounding | Amount ₹800.50 → rounds to ₹801 | COD hidden |
| X-TC-06 | State change | Cart ₹790 with COD selected; customer adds a ₹20 item | COD deselected; customer asked to choose another method |
| X-TC-07 | Discount | ₹850 before a promo, ₹780 after | COD shown (the cap uses the final payable) |
| X-TC-08 | Negative | COD selected; payable changed to ₹801 through the API (tampering) | Server rejects; order not placed |

**What a strong answer shows:**
- Both sides of the boundary.
- The rounding interaction.
- A state change mid-flow.
- Discounts.
- A server-side check, not just the UI.

**Compare with:** the real FoodFlow cases TC-PAY-014 and TC-PAY-015 (FF-TC-004).

**Common mistakes:** only ₹500 and ₹1,000; forgetting rounding; trusting the UI.

---

## Exercise 8 – Change Request Impact Analysis (KOT Printing)

**Brief:** A restaurant wants a printed kitchen order ticket (KOT) when it accepts an order (CHG-03, open).

**Task:** Write the impact analysis and recommendation.

**Model answer:**

| Area | Impact |
|---|---|
| Objective | BO-02 (restaurant efficiency): fewer missed items at peak. Evidence: 1 restaurant request plus UAT feedback (UFB-12); frequency unknown |
| Requirements | New FR: print on accept; reprint; printer offline handling |
| Rules | What's printed: items, notes, allergens; no customer phone (privacy, BRU-40) |
| Stories and points | ≈ 5 points; dependency on printer hardware and drivers (tablet → Bluetooth/USB thermal printer) |
| Tests | Printer models, offline, paper out, double print, long notes |
| Operations | Who supplies printers? Setup at onboarding; support for hardware faults |
| Cost | Printer ≈ ₹2,000–4,000 per restaurant [ASSUMPTION – needs quotes]; who pays? |
| Risk | Hardware variety → support load; a printing failure must never block order acceptance |
| Alternatives | Large-font "kitchen view" on the tablet (no hardware); printing via the restaurant's existing POS integration (later) |

**Recommendation:**
- Not R1.1.
- Run a 2-week trial of the kitchen view with 3 restaurants, and count how many restaurants ask for KOT (trigger: more than 30 % of active restaurants).
- If the trigger is met, build printing with "never block acceptance" as a Must AC.

**What a strong answer shows:**
- Impact beyond development points: hardware, operations, cost, privacy.
- A cheaper alternative.
- An evidence trigger.
- A safety rule (printing failure never blocks acceptance).

**Common mistakes:** "5 points, approve"; forgetting who pays and who supports.
