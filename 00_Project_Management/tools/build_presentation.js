/*
 * Build Portfolio/FoodFlow_360_Interview_Presentation.pptx (12 slides, 5–7 minute talk).
 * Content source: Portfolio/FF-PORT-003_Interview_Presentation.md (speaker notes = the "Say" column).
 *
 * Usage:  npm install pptxgenjs@4      (in any folder; point NODE_PATH at its node_modules)
 *         node build_presentation.js "<repository root>" [path to apply_theme.js]
 * Every figure on the slides is a count of real BA work or is labelled as simulated.
 */
const path = require("path");
const pptxgen = require("pptxgenjs");
const ROOT = process.argv[2];
const APPLY_THEME = process.argv[3];
if (!ROOT) { console.error("usage: node build_presentation.js <repo root> [apply_theme.js]"); process.exit(1); }
const OUT = path.join(ROOT, "Portfolio", "FoodFlow_360_Interview_Presentation.pptx");

const THEME = {
  name: "FoodFlow 360",
  headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "1F2A2E", lt1: "FFFFFF", dk2: "3B4A50", lt2: "F1F3F4",
            accent1: "D9532B", accent2: "2E7D6B", accent3: "E9A23B", accent4: "5B6C74",
            accent5: "9FB8AD", accent6: "B23A48", hlink: "2E7D6B", folHlink: "5B6C74" },
};
const HEX = THEME.colors;
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";               // 10" x 5.625"
pres.author = "Ayush Dubey";
pres.title = "FoodFlow 360 – End-to-End Business Analysis";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

const FOOT = "FoodFlow 360 · Simulated engagement – fictional company; AI-assisted documents";
pres.defineSlideMaster({
  title: "CONTENT", background: { color: "FFFFFF" },
  margin: [0.5, 0.5, 0.6, 0.5],
  objects: [
    { text: { text: FOOT, options: { x: 0.5, y: 5.2, w: 7.5, h: 0.3, fontSize: 10, color: C.text2, margin: 0 } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 26, bold: true, color: C.text1, fontFace: THEME.headFontFace, align: "left", valign: "middle", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.text2, align: "right" },
});
pres.defineSlideMaster({
  title: "DARK", background: { color: HEX.dk1 },
  objects: [{ text: { text: FOOT, options: { x: 0.5, y: 5.2, w: 7.5, h: 0.3, fontSize: 10, color: "C9D2D5", margin: 0 } } }],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: "C9D2D5", align: "right" },
});

let n = 0;
function slide(master, section, title, notes) {
  const s = pres.addSlide({ masterName: master, sectionTitle: section });
  if (title && master === "CONTENT") s.addText(title, { placeholder: "title" });
  s.addNotes(notes);
  n += 1; return s;
}
const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: C.text1, valign: "top" }, o));
const card = (s, x, y, w, h, fill, name) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: fill }, objectName: name });
const dot = (s, x, y, label, fill) => {
  s.addShape(pres.shapes.OVAL, { x, y, w: 0.42, h: 0.42, fill: { color: fill }, line: { color: fill } });
  T(s, label, { x, y, w: 0.42, h: 0.42, fontSize: 13, bold: true, color: C.background1, align: "center", valign: "middle" });
};
const bullets = (items, o = {}) => items.map((t, i) => ({ text: t, options: Object.assign({ bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 6 }, o) }));

pres.addSection({ title: "Context" });
// 1 Title
{
  const s = slide("DARK", "Context", null,
    "FoodFlow 360 is a case study simulating a 12-week engagement, in which I acted as Business Analyst for a fictional food delivery start-up, from charter to closure. To be clear up front: the company, stakeholders, approvals and launch are simulated. The documents are real, and I produced them with AI assistance.");
  T(s, "FOODFLOW 360", { x: 0.7, y: 1.0, w: 8.6, h: 0.9, fontSize: 44, bold: true, color: C.background1, fontFace: THEME.headFontFace });
  T(s, "End-to-End Business Analysis of a Multi-Vendor Food Delivery Platform", { x: 0.7, y: 1.95, w: 8.0, h: 0.9, fontSize: 22, color: "E7ECEE" });
  T(s, "Ayush Dubey · Business Analyst · 12-week simulated engagement", { x: 0.7, y: 3.15, w: 8.0, h: 0.4, fontSize: 16, color: "C9D2D5" });
  card(s, 0.7, 3.8, 6.5, 0.62, HEX.accent1, "simulated-tag");
  T(s, "Fictional company and outcomes · 142 tracked deliverables, AI-assisted", { x: 0.9, y: 3.8, w: 6.2, h: 0.62, fontSize: 14, color: C.background1, valign: "middle" });
}
// 2 Problem
{
  const s = slide("CONTENT", "Context", "Three sides of the market, one core problem",
    "In a Tier-2 city, independent restaurants depend on the big apps. I wrote six problem hypotheses, one per pain point, each with a way to test it. A 5 Whys on cancellations traced them to a manual stock process, so a one-tap out-of-stock button became a priority. I also pushed back on 'build an app like Swiggy': that's a solution, not a problem.");
  const cols = [["Customers", "Cancellations after paying, late food, fees that appear at checkout"],
                ["Restaurants", "High commission, missed orders at dinner peak, stock shown when sold out"],
                ["Riders", "Unpaid waiting at the restaurant, pay they can't predict"]];
  cols.forEach(([h, b], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.3, 2.85, 2.0, HEX.lt2, "pain-" + h);
    dot(s, x + 0.25, 1.5, String(i + 1), HEX.accent1);
    T(s, h, { x: x + 0.8, y: 1.52, w: 1.9, h: 0.4, fontSize: 18, bold: true });
    T(s, b, { x: x + 0.25, y: 2.1, w: 2.4, h: 1.5, fontSize: 14, color: C.text2 });
  });
  T(s, [{ text: "Problem: ", options: { bold: true } }, { text: "unreliable fulfilment and unfair economics for independent restaurants in a Tier-2 city. 6 hypotheses, each with a way to test it." }],
    { x: 0.5, y: 3.65, w: 9.0, h: 0.8, fontSize: 15 });
}
// 3 Objectives
{
  const s = slide("CONTENT", "Context", "Vague goals became measurable objectives",
    "Seven vague goals became eight SMART objectives and 14 KPIs, each with a formula, data source and owner. 'Simplify ordering' became 60 % checkout conversion and a 3-minute median time to order. It was a new platform with no baseline, so I labelled the targets as assumptions and planned a recalibration at week 4 instead of inventing numbers.");
  const rows = [["“Simplify ordering”", "≥ 60 % checkout conversion; median time to order ≤ 3 min in 4 weeks"],
                ["“Better rider assignment”", "Rider accepts ≤ 3 min after search starts; median wait at pickup ≤ 8 min"],
                ["“Scalable business”", "Positive margin per order by month 6 + new zone by configuration only"]];
  rows.forEach(([a, b], i) => {
    const y = 1.3 + i * 0.95;
    card(s, 0.5, y, 2.6, 0.75, HEX.lt2, "goal-" + i);
    T(s, a, { x: 0.65, y, w: 2.4, h: 0.75, fontSize: 14, italic: true, valign: "middle" });
    T(s, "→", { x: 3.15, y, w: 0.4, h: 0.75, fontSize: 20, color: C.accent1, align: "center", valign: "middle" });
    T(s, b, { x: 3.6, y, w: 3.4, h: 0.75, fontSize: 14, valign: "middle" });
  });
  [["8", "SMART objectives"], ["14", "KPIs with formula, source and owner"]].forEach(([big, lbl], i) => {
    T(s, big, { x: 7.35, y: 1.2 + i * 1.45, w: 2.2, h: 0.8, fontSize: 48, bold: true, color: C.accent1, fontFace: THEME.headFontFace });
    T(s, lbl, { x: 7.35, y: 1.95 + i * 1.45, w: 2.2, h: 0.5, fontSize: 12, color: C.text2 });
  });
  T(s, "No baseline existed: every target is an [ASSUMPTION], recalibrated after 4 weeks of pilot data.", { x: 0.5, y: 4.3, w: 9.0, h: 0.5, fontSize: 13, italic: true, color: C.text2 });
}
// 4 Stakeholders
{
  const s = slide("CONTENT", "Context", "21 stakeholders mapped by power and interest",
    "I mapped 21 stakeholders and a RACI. The key insight: customers, riders and restaurants have little power individually but decide everything collectively, so I treated them as 'manage closely' during discovery and UAT. I also named five tensions up front, such as commission against revenue.");
  const q = [["Keep satisfied", "Investors · Google Play · Regulators (FSSAI, GST, DPDP)", 0.5, 1.25, HEX.lt2, C.text1],
             ["Manage closely", "Sponsor · PM · CTO · Ops · Finance · Restaurants*", 3.55, 1.25, HEX.accent2, C.background1],
             ["Monitor", "Payment gateway · Maps/SMS vendors · Legal · Insurer", 0.5, 2.85, HEX.lt2, C.text1],
             ["Keep informed", "Customers* · Riders* · Restaurant staff · Support · UX · QA · Devs", 3.55, 2.85, HEX.lt2, C.text1]];
  q.forEach(([h, b, x, y, fill, col]) => {
    card(s, x, y, 2.95, 1.45, fill, "quad-" + h);
    T(s, h, { x: x + 0.2, y: y + 0.15, w: 2.6, h: 0.35, fontSize: 16, bold: true, color: col });
    T(s, b, { x: x + 0.2, y: y + 0.55, w: 2.6, h: 0.85, fontSize: 12, color: col });
  });
  T(s, "Power ↑   Interest →", { x: 0.5, y: 4.4, w: 6.0, h: 0.3, fontSize: 11, color: C.text2 });
  T(s, [{ text: "*Low power alone, decisive together", options: { bold: true, breakLine: true } },
        { text: "Customers, riders and restaurants were engaged as “manage closely” in discovery and UAT.", options: { breakLine: true } },
        { text: " ", options: { breakLine: true } },
        { text: "5 tensions named up front", options: { bold: true, breakLine: true } },
        { text: "e.g. commission vs revenue; who pays for food on cancellation" }],
    { x: 6.8, y: 1.25, w: 2.7, h: 3.1, fontSize: 13 });
}
pres.addSection({ title: "Requirements" });
// 5 Scope
{
  const s = slide("CONTENT", "Requirements", "Must-have scope was 142 % of capacity",
    "The scope was a pilot: one zone, four apps, Android first. Must scope came to 204 points against about 144 points of capacity. Instead of hiding the gap, I wrote a decision paper with costed options. In the simulation the Sponsor added two contractors and simplified six stories, which protected the date but left no room for the Should stories. Looking back, I would also have asked which Must stories could wait: filters, ratings and the refund screen could have made room for the rider SOS button and Hindi.");
  T(s, [{ text: "In scope", options: { bold: true, fontSize: 16, breakLine: true } },
        ...bullets(["Customer app · restaurant dashboard · rider app · admin", "One zone (≈ 5 km), 25–40 restaurants, Android first"])],
    { x: 0.5, y: 1.25, w: 4.3, h: 1.6 });
  T(s, [{ text: "Out of scope", options: { bold: true, fontSize: 16, breakLine: true } },
        ...bullets(["iOS, grocery, subscriptions, multi-brand logins"])],
    { x: 0.5, y: 3.0, w: 4.3, h: 1.1 });
  s.addChart(pres.charts.BAR, [{ name: "Stories", labels: ["Must", "Should", "Could"], values: [52, 13, 1] }], {
    x: 5.1, y: 1.15, w: 4.4, h: 2.6, barDir: "bar", chartColors: [HEX.accent1, HEX.accent4, HEX.accent5],
    showTitle: true, title: "MVP user stories by priority", titleFontSize: 13, titleColor: HEX.dk1, titleFontFace: "+mn-lt",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: HEX.dk2, catAxisLabelFontSize: 12, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, varyColors: true,
  });
  card(s, 5.1, 3.95, 4.4, 0.85, HEX.lt2, "capacity-gap");
  T(s, [{ text: "204 pts Must vs ≈ 144 pts capacity → ", options: { bold: true } }, { text: "decision paper D‑13: 2 contractors + 6 simplified stories" }],
    { x: 5.25, y: 3.95, w: 4.1, h: 0.85, fontSize: 13, valign: "middle" });
}
// 6 Requirement gathering & BRD
{
  const s = slide("CONTENT", "Requirements", "From hypotheses to a traced BRD",
    "I planned interviews, a survey, timed observation and a rules workshop. The answers were simulated, so I marked the findings as low-confidence. The BRD holds 31 business requirements, each traced to an objective and a source. One example: 'riders shouldn't waste time' became timed assignment, measured wait time and a compensation option.");
  const steps = [["6", "problem hypotheses"], ["Discovery", "3 restaurants · 6 riders · 60 survey answers (simulated)"], ["31", "business requirements"], ["MoSCoW", "with capacity check"], ["BRD", "18 sections, approved at Gate 3"]];
  steps.forEach(([h, b], i) => {
    const x = 0.5 + i * 1.84;
    card(s, x, 1.3, 1.64, 1.5, i === 4 ? HEX.accent2 : HEX.lt2, "step-" + i);
    const col = i === 4 ? C.background1 : C.text1;
    T(s, h, { x: x + 0.12, y: 1.42, w: 1.4, h: 0.5, fontSize: 18, bold: true, color: i === 4 ? C.background1 : C.accent1 });
    T(s, b, { x: x + 0.12, y: 1.95, w: 1.4, h: 1.0, fontSize: 12, color: col });
    if (i < 4) T(s, "›", { x: x + 1.64, y: 1.9, w: 0.2, h: 0.4, fontSize: 20, color: C.text2, align: "center" });
  });
  T(s, [{ text: "Vague need → usable requirements", options: { bold: true, breakLine: true } },
        { text: "“Riders shouldn't waste time.” (Ops)  →  BR-18 timed assignment · BR-25 capture wait time · BR-29 wait compensation (Could)" }],
    { x: 0.5, y: 3.15, w: 9.0, h: 0.9, fontSize: 14 });
  T(s, "Interviews and survey answers were role-played; findings are labelled low-confidence.", { x: 0.5, y: 4.45, w: 9.0, h: 0.4, fontSize: 12, italic: true, color: C.text2 });
}
// 7 SRS & stories
{
  const s = slide("CONTENT", "Requirements", "SRS and user stories: testable by design",
    "The SRS turns business needs into system behaviour. One design choice I'd highlight: business rules such as the COD cap and the dispatch buffer are parameters, not text inside requirements, so Ops can tune them without a release. Acceptance criteria use real numbers: accepted at 19:00 with 20 minutes' prep, the rider search starts at 19:12.");
  [["88", "functional"], ["38", "non-functional"], ["49", "business rules"], ["66", "user stories"], ["133", "acceptance criteria"]].forEach(([big, lbl], i) => {
    const x = 0.5 + i * 1.84;
    T(s, big, { x, y: 1.2, w: 1.7, h: 0.75, fontSize: 40, bold: true, color: C.accent1, fontFace: THEME.headFontFace });
    T(s, lbl, { x, y: 1.95, w: 1.7, h: 0.35, fontSize: 12, color: C.text2 });
  });
  card(s, 0.5, 2.6, 9.0, 1.4, HEX.lt2, "us-045");
  T(s, [{ text: "US-045 (Must) ", options: { bold: true } },
        { text: "As an Ops head, I want dispatch to start from the expected food-ready time, so riders don't wait and food doesn't wait.", options: { breakLine: true } },
        { text: "AC-045-01 ", options: { bold: true } },
        { text: "Accepted 19:00, prep 20 min, travel 6 min → rider search starts 19:12 ± 1 min", options: { breakLine: true } },
        { text: "BRU-15 ", options: { bold: true } },
        { text: "food-ready time − travel − buffer; buffer = parameter dispatch.buffer_min (2)" }],
    { x: 0.7, y: 2.72, w: 8.6, h: 1.2, fontSize: 14, paraSpaceAfter: 4 });
  T(s, "Rules live as configurable parameters, so a new zone needs configuration, not code.", { x: 0.5, y: 4.2, w: 9.0, h: 0.4, fontSize: 13, italic: true, color: C.text2 });
}
pres.addSection({ title: "Delivery" });
// 8 Process
{
  const s = slide("CONTENT", "Delivery", "KPI clocks marked on the order lifecycle",
    "I modelled AS-IS and TO-BE flows, swimlanes and eight exception flows. On the lifecycle I marked where each KPI's clock starts and stops, which turned every KPI into a data requirement. Drawing the flows also exposed gaps in the SRS, such as what happens when a refund keeps failing.");
  const st = ["Placed", "Accepted", "Dispatch starts", "Rider arrives", "Picked up", "Delivered"];
  st.forEach((t, i) => {
    const x = 0.5 + i * 1.52;
    card(s, x, 1.35, 1.32, 0.75, i === 5 ? HEX.accent2 : HEX.dk1, "state-" + i);
    T(s, t, { x, y: 1.35, w: 1.32, h: 0.75, fontSize: 13, bold: true, color: C.background1, align: "center", valign: "middle" });
    if (i < 5) T(s, "›", { x: x + 1.32, y: 1.5, w: 0.2, h: 0.4, fontSize: 20, color: C.text2, align: "center" });
  });
  // [label, x, width, y]: each clock spans the states it measures
  const clocks = [["KPI-03 acceptance ≤ 2 min", 0.5, 2.84, 2.3], ["KPI-06 rider wait ≤ 8 min", 5.06, 2.84, 2.3],
                  ["KPI-05 rider accepts ≤ 3 min", 3.54, 2.6, 2.9], ["KPI-09 delivery time ≤ 40 min (placed → delivered)", 0.5, 8.92, 3.5]];
  clocks.forEach(([t, x, w, y]) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.5, rectRadius: 0.08, fill: { color: "FFFFFF" }, line: { color: HEX.accent1, width: 1.25 } });
    T(s, t, { x: x + 0.1, y, w: w - 0.2, h: 0.5, fontSize: 12, color: C.text1, align: "center", valign: "middle" });
  });
  T(s, [{ text: "Also modelled: ", options: { bold: true } }, { text: "journey maps · AS-IS/TO-BE flows · swimlanes · 8 exception flows · BPMN-style processes. Drawing the flows exposed a missing rule: what if a refund keeps failing? (BRU-47)" }],
    { x: 0.5, y: 4.2, w: 9.0, h: 0.75, fontSize: 14 });
}
// 9 QA & UAT
{
  const s = slide("CONTENT", "Delivery", "Testing designed from requirements",
    "I designed 192 test cases, including boundaries taken directly from rule parameters, such as COD at ₹800 against ₹801. In the simulated UAT, I scripted a case where a rider couldn't find the customer's landmark, which no system test had caught: system tests check the specification, users check what they need. The UAT sign-off was conditional, and the conditions were written down.");
  s.addChart(pres.charts.BAR, [{ name: "Test cases", labels: ["Positive", "Negative", "Boundary"], values: [87, 62, 43] }], {
    x: 0.5, y: 1.15, w: 4.6, h: 3.0, barDir: "col", chartColors: [HEX.accent2],
    showTitle: true, title: "192 system test cases by type", titleFontSize: 13, titleColor: HEX.dk1, titleFontFace: "+mn-lt",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: HEX.dk2, catAxisLabelFontSize: 12, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false,
  });
  T(s, [{ text: "UAT", options: { bold: true, fontSize: 16, breakLine: true } },
        ...bullets(["17 business scenarios · 46 cases", "Business panel: customers, restaurants, riders, Ops, Finance", "Sign-off conditional, with written conditions"])],
    { x: 5.4, y: 1.2, w: 4.1, h: 1.7 });
  card(s, 5.4, 3.05, 4.1, 1.1, HEX.lt2, "landmark");
  T(s, [{ text: "Simulated lesson: ", options: { bold: true } }, { text: "a rider couldn't find the landmark; 192 system tests missed it → AC-039-05" }],
    { x: 5.55, y: 3.05, w: 3.8, h: 1.1, fontSize: 13, valign: "middle" });
  T(s, "Test design is real; execution and UAT results are simulated.", { x: 0.5, y: 4.45, w: 9.0, h: 0.4, fontSize: 12, italic: true, color: C.text2 });
}
// 10 Traceability
{
  const s = slide("CONTENT", "Delivery", "One requirement, from objective to KPI",
    "Every Must story traces from objective to test. Here is the core differentiator end to end, through to the KPI measured after launch. The matrices are generated by script. A later audit taught me to check what a link means, not only that it exists.");
  const chain = [["BO-03", "objective"], ["BR-18", "business req."], ["FR-DSP-01", "functional req."], ["US-045", "user story"], ["AC-045-01", "acceptance"], ["TC-DSP-001", "system test"], ["UAT-10", "business test"], ["KPI-06", "measured"]];
  chain.forEach(([id, lbl], i) => {
    const x = 0.5 + (i % 4) * 2.3, y = i < 4 ? 1.25 : 2.35;
    card(s, x, y, 2.0, 0.85, i === 0 || i === 7 ? HEX.accent1 : HEX.lt2, "trace-" + id);
    const col = i === 0 || i === 7 ? C.background1 : C.text1;
    T(s, id, { x, y: y + 0.08, w: 2.0, h: 0.42, fontSize: 15, bold: true, color: col, align: "center" });
    T(s, lbl, { x, y: y + 0.48, w: 2.0, h: 0.3, fontSize: 11, color: col, align: "center" });
    if (i % 4 < 3) T(s, "›", { x: x + 2.0, y: y + 0.2, w: 0.3, h: 0.45, fontSize: 20, color: C.text2, align: "center" });
  });
  [["52 / 52", "Must stories traced to tests"], ["123 / 124", "Must criteria with a system test"], ["47 / 52", "Must stories cited by a UAT case"]].forEach(([big, lbl], i) => {
    const x = 0.5 + i * 3.1;
    T(s, big, { x, y: 3.45, w: 2.9, h: 0.65, fontSize: 30, bold: true, color: C.accent2, fontFace: THEME.headFontFace });
    T(s, lbl, { x, y: 4.1, w: 2.9, h: 0.4, fontSize: 12, color: C.text2 });
  });
}
pres.addSection({ title: "Close" });
// 11 Risks & learnings
{
  const s = slide("CONTENT", "Close", "Risks that shaped the project, lessons I keep",
    "Three risks shaped the project: the capacity gap, decisions arriving the day before launch, and too few riders at peak in the simulated launch week. The lessons: give every decision a deadline and a default; check what a trace link means, not only that it exists, which I learned when an audit found wrong links here; and measure capacity when it's needed, not registrations.");
  card(s, 0.5, 1.25, 4.35, 2.75, HEX.lt2, "risks");
  T(s, [{ text: "Risks (simulated events)", options: { bold: true, fontSize: 16, breakLine: true } },
        ...bullets(["Capacity gap: 204 vs ≈ 144 pts → decision papers D-13, D-15", "Policy decisions arrived the day before launch", "19 of 42 riders online at dinner peak"])],
    { x: 0.7, y: 1.4, w: 3.95, h: 2.5, fontSize: 14 });
  const L = [["1", "Every decision request has a deadline and a default"], ["2", "Check what a link means, not only that it exists (real lesson)"], ["3", "Measure capacity when it's needed, not registrations"]];
  L.forEach(([k, t], i) => {
    const y = 1.35 + i * 1.08;
    dot(s, 5.15, y, k, HEX.accent2);
    T(s, t, { x: 5.75, y: y - 0.05, w: 3.75, h: 0.75, fontSize: 14, valign: "middle" });
  });
}
// 12 Conclusion
{
  const s = slide("DARK", "Close", null,
    "My responsibilities ran the full lifecycle, from elicitation to handover. I reported the result honestly: the project met its time and budget targets in the simulation, but missed the Should-story target, and the business objectives couldn't be judged after one week. I'd be happy to open any document.");
  T(s, "What I did as the Business Analyst", { x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 26, valign: "middle", bold: true, color: C.background1, fontFace: THEME.headFontFace });
  const r = ["Elicit", "Analyse", "Document", "Model", "Trace", "Validate", "Manage change", "Hand over"];
  r.forEach((t, i) => {
    const x = 0.5 + (i % 4) * 2.27, y = 1.4 + Math.floor(i / 4) * 0.8;
    card(s, x, y, 2.0, 0.6, i % 2 ? HEX.accent2 : HEX.accent1, "resp-" + t);
    T(s, t, { x, y, w: 2.0, h: 0.6, fontSize: 15, bold: true, color: C.background1, align: "center", valign: "middle" });
  });
  T(s, [{ text: "Honest result: ", options: { bold: true } },
        { text: "on time and on budget in the simulation; Should stories 0/13; business objectives not judged after one week." }],
    { x: 0.5, y: 3.25, w: 9.0, h: 0.75, fontSize: 15, color: "E7ECEE" });
  T(s, "Repository: 142 deliverables · simulated events labelled · AI assistance disclosed", { x: 0.5, y: 4.2, w: 9.0, h: 0.45, fontSize: 14, color: "C9D2D5" });
}

pres.writeFile({ fileName: OUT }).then(async () => {
  if (APPLY_THEME) { const { applyTheme } = require(APPLY_THEME); await applyTheme(OUT, THEME); }
  console.log(`wrote ${OUT} (${n} slides)`);
});
