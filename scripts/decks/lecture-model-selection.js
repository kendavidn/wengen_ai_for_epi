// Model selection deck, in the style of the trust-and-privacy deck.
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const THEME = {
  name: "GRAPH teal",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "1F2A2C", lt1: "FFFFFF", dk2: "0F5A60", lt2: "E6F0F0",
    accent1: "0F5A60", accent2: "C28A1E", accent3: "2E7F85", accent4: "A3352B",
    accent5: "657E82", accent6: "E8A04B", hlink: "0F5A60", folHlink: "365458",
  },
};
const TEAL = "0F5A60", GOLD = "C28A1E", INK = "1F2A2C", MUTED = "657E82", SOFT = "E6F0F0", GOLDSOFT = "FBF3E2", ROSE = "A3352B", ROSESOFT = "FBEFED", MID = "2E7F85";

async function icon(Comp, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  pres.title = "Model selection";
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: "FFFFFF" },
    objects: [
      { rect: { x: 0.36, y: 0.56, w: 0.45, h: 0.05, fill: { color: GOLD } } },
      { text: { text: "thegraphcourses.org", options: { x: 0.36, y: 5.27, w: 4, h: 0.25, fontSize: 9, color: MUTED } } },
    ],
    placeholders: [],
    slideNumber: { x: 9.2, y: 5.27, w: 0.5, h: 0.25, fontSize: 9, color: MUTED },
  });
  pres.defineSlideMaster({ title: "DARK", background: { color: TEAL }, objects: [] });

  const title = (s, t) => s.addText(t, { x: 0.26, y: 0.08, w: 9.3, h: 0.46, fontSize: 21, bold: true, color: TEAL, margin: [0, 0.1, 0, 0.1], valign: "middle", isTextBox: true });
  const card = (s, x, y, w, h, fill, name) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: fill === "FFFFFF" ? "D5DEDF" : fill, width: 1 }, objectName: name });
  const txt = (s, t, o) => s.addText(t, Object.assign({ isTextBox: true, color: INK, fontSize: 14, margin: 0 }, o));
  const circleIcon = async (s, Comp, x, y, d, bg, fg) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: bg }, line: { color: bg } });
    s.addImage({ data: await icon(Comp, fg), x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5 });
  };
  const section = (t, sub) => {
    pres.addSection({ title: t });
    const s = pres.addSlide({ masterName: "DARK", sectionTitle: t });
    txt(s, t, { x: 0.7, y: 2.0, w: 8.6, h: 0.85, fontSize: 34, bold: true, color: "FFFFFF" });
    s.addShape(pres.shapes.RECTANGLE, { x: 0.7, y: 3.0, w: 0.78, h: 0.06, fill: { color: GOLD }, line: { color: GOLD } });
    if (sub) txt(s, sub, { x: 0.7, y: 3.25, w: 8.6, h: 0.5, fontSize: 16, color: "CFE3E3" });
    return s;
  };

  // 1. Title
  pres.addSection({ title: "Opening" });
  let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Opening" });
  txt(s, [{ text: "Choosing a model", options: { color: "F0C26A", breakLine: true } }, { text: "for research tasks", options: { color: "FFFFFF" } }],
    { x: 0.6, y: 1.1, w: 4.6, h: 1.6, fontSize: 32, bold: true });
  txt(s, "Generative AI for Epidemiology Researchers", { x: 0.6, y: 2.95, w: 4.6, h: 0.4, fontSize: 14, color: "CFE3E3" });
  txt(s, "Swiss Epidemiology Winter School · Wengen · January 2027", { x: 0.6, y: 4.1, w: 4.6, h: 0.3, fontSize: 12, color: "CFE3E3" });
  card(s, 5.3, 0.9, 4.2, 3.8, "FFFFFF", "Title card");
  const tiers = [["Fast and cheap", fa.FaBolt, MID], ["Balanced", fa.FaBalanceScale, TEAL], ["Most capable", fa.FaBrain, GOLD]];
  for (let i = 0; i < 3; i++) {
    const y = 1.2 + i * 1.1;
    await circleIcon(s, tiers[i][1], 5.6, y, 0.75, tiers[i][2], "FFFFFF");
    txt(s, tiers[i][0], { x: 6.55, y: y + 0.05, w: 2.8, h: 0.35, fontSize: 16, bold: true, color: TEAL });
    s.addShape(pres.shapes.RECTANGLE, { x: 6.55, y: y + 0.48, w: 0.9 + i * 0.8, h: 0.12, fill: { color: tiers[i][2] }, line: { color: tiers[i][2] } });
  }

  // 2. Why it matters
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Opening" });
  title(s, "Different tasks need different models");
  const tasks = [
    [fa.FaLayerGroup, "Bulk operations", "Extracting fields from 4,000 reports", "Price per call matters most"],
    [fa.FaComments, "Chatbots", "A helpline for study participants", "Fast responses matter most"],
    [fa.FaCode, "Code and data analysis", "Reproducing a regression", "Accuracy is not negotiable"],
    [fa.FaFileAlt, "Long documents", "Reading a 300-page protocol", "A large context matters most"],
  ];
  for (let i = 0; i < 4; i++) {
    const x = 0.45 + i * 2.33;
    card(s, x, 1.0, 2.13, 3.9, i % 2 ? "FFFFFF" : SOFT, "Task card " + (i + 1));
    await circleIcon(s, tasks[i][0], x + 0.7, 1.25, 0.72, TEAL, "FFFFFF");
    txt(s, tasks[i][1], { x: x + 0.15, y: 2.1, w: 1.83, h: 0.55, fontSize: 15, bold: true, color: TEAL, align: "center" });
    txt(s, tasks[i][2], { x: x + 0.15, y: 2.7, w: 1.83, h: 0.8, fontSize: 12, color: MUTED, align: "center", italic: true });
    card(s, x + 0.15, 3.75, 1.83, 0.9, GOLDSOFT, "Priority " + (i + 1));
    txt(s, tasks[i][3], { x: x + 0.22, y: 3.8, w: 1.69, h: 0.8, fontSize: 12, bold: true, color: "8A5A0C", align: "center", valign: "middle" });
  }
  s.addNotes("Start with the task. The same model is rarely the best choice for all four kinds of work.");

  // 3. Section
  section("Five factors", "Performance · price · speed · context · openness");

  // 4. Performance
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "1. Performance: shortlist with leaderboards, then test");
  card(s, 0.45, 0.95, 5.0, 4.1, "FFFFFF", "Leaderboard card");
  s.addChart(pres.charts.BAR, [{ name: "Score", labels: ["Model A", "Model B", "Model C", "Model D", "Model E"], values: [1480, 1462, 1441, 1410, 1365] }], {
    x: 0.6, y: 1.05, w: 4.7, h: 3.9, barDir: "bar", catAxisOrientation: "maxMin", chartColors: [MID],
    showTitle: true, title: "Leaderboard score (illustrative)", titleFontSize: 12, titleColor: TEAL, titleFontFace: "+mn-lt",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 10, dataLabelColor: INK, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: INK, catAxisLabelFontSize: 11, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, valAxisMinVal: 1200,
  });
  const perf = [["LMArena", "People vote between two anonymous answers."], ["Artificial Analysis", "Benchmarks, price and speed in one place."], ["Your own evals", "Twenty real examples from your task, with known answers."]];
  for (let i = 0; i < 3; i++) {
    const y = 1.0 + i * 1.37;
    card(s, 5.7, y, 3.85, 1.2, i === 2 ? GOLDSOFT : SOFT, "Source " + (i + 1));
    txt(s, perf[i][0], { x: 5.9, y: y + 0.12, w: 3.5, h: 0.35, fontSize: 15, bold: true, color: i === 2 ? "8A5A0C" : TEAL });
    txt(s, perf[i][1], { x: 5.9, y: y + 0.5, w: 3.5, h: 0.6, fontSize: 12, color: INK });
  }

  // 5. Price: tokens
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "2. Price: you pay per token, and output costs more than input");
  txt(s, "A token is a chunk of text. Here is one sentence split into tokens.", { x: 0.45, y: 0.9, w: 9, h: 0.35, fontSize: 14, color: MUTED });
  const toks = ["Pt", " recv", " vax", " on", " 11", "/20", "/98", ";", " arm", " numb"];
  let tx = 0.45;
  const tcols = [SOFT, GOLDSOFT, "E4E9F5", ROSESOFT];
  for (let i = 0; i < toks.length; i++) {
    const w = 0.28 + toks[i].length * 0.13;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: tx, y: 1.35, w, h: 0.5, rectRadius: 0.05, fill: { color: tcols[i % 4] }, line: { color: "B8C4CC", width: 0.75 } });
    txt(s, toks[i].trim(), { x: tx, y: 1.35, w, h: 0.5, fontSize: 14, align: "center", valign: "middle", fontFace: "Courier New" });
    tx += w + 0.08;
  }
  txt(s, "10 tokens", { x: tx + 0.15, y: 1.35, w: 1.4, h: 0.5, fontSize: 14, bold: true, color: TEAL, valign: "middle" });
  const stats = [["100 tokens", "≈ 75 English words"], ["per 1M tokens", "how prices are listed"], ["3 to 5 ×", "output price compared with input, typically"]];
  for (let i = 0; i < 3; i++) {
    const x = 0.45 + i * 3.08;
    card(s, x, 2.3, 2.88, 1.55, SOFT, "Price fact " + (i + 1));
    txt(s, stats[i][0], { x: x + 0.15, y: 2.45, w: 2.58, h: 0.65, fontSize: 26, bold: true, color: TEAL });
    txt(s, stats[i][1], { x: x + 0.15, y: 3.12, w: 2.58, h: 0.6, fontSize: 13, color: INK });
  }
  card(s, 0.45, 4.1, 9.1, 0.85, GOLDSOFT, "Strategy");
  await circleIcon(s, fa.FaLightbulb, 0.65, 4.2, 0.62, GOLD, "FFFFFF");
  txt(s, "Test a cheap model first. Move to a more expensive model only if the cheap one fails your checks.", { x: 1.45, y: 4.15, w: 7.9, h: 0.75, fontSize: 15, bold: true, color: "8A5A0C", valign: "middle" });

  // 6. Worked cost example
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "Worked example: extracting fields from 4,000 VAERS reports");
  const flow = [["Pilot", "100 reports\n60,000 input tokens\n10,000 output tokens"], ["Scale up", "× 40\n2.4M input tokens\n0.4M output tokens"], ["Price it", "tokens × price per\nmillion tokens,\nfor input and output"]];
  for (let i = 0; i < 3; i++) {
    const x = 0.45 + i * 3.08;
    card(s, x, 0.95, 2.7, 1.75, i === 2 ? GOLDSOFT : SOFT, "Step " + (i + 1));
    txt(s, flow[i][0], { x: x + 0.15, y: 1.05, w: 2.4, h: 0.4, fontSize: 16, bold: true, color: i === 2 ? "8A5A0C" : TEAL });
    txt(s, flow[i][1], { x: x + 0.15, y: 1.5, w: 2.4, h: 1.1, fontSize: 13, color: INK });
    if (i < 2) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 2.76, y: 1.65, w: 0.28, h: 0.35, fill: { color: GOLD }, line: { color: GOLD } });
  }
  const tier = [["Cheap model", "$0.40 in · $1.60 out", "$1.60", MID], ["Flagship model", "$5 in · $25 out", "$22", TEAL]];
  for (let i = 0; i < 2; i++) {
    const x = 0.45 + i * 4.65;
    card(s, x, 2.95, 4.45, 1.55, "FFFFFF", "Tier " + (i + 1));
    txt(s, tier[i][0], { x: x + 0.2, y: 3.05, w: 2.4, h: 0.4, fontSize: 16, bold: true, color: tier[i][3] });
    txt(s, tier[i][1] + "\nper million tokens (illustrative)", { x: x + 0.2, y: 3.5, w: 2.3, h: 0.8, fontSize: 12, color: MUTED });
    txt(s, tier[i][2], { x: x + 2.55, y: 3.1, w: 1.75, h: 0.95, fontSize: 40, bold: true, color: tier[i][3], align: "right" });
    txt(s, "for the full run", { x: x + 2.55, y: 3.98, w: 1.75, h: 0.3, fontSize: 12, color: MUTED, align: "right" });
  }
  txt(s, "Both runs are cheap at this size. At 400,000 reports, the same choice is $160 compared with $2,200.", { x: 0.45, y: 4.62, w: 9.1, h: 0.35, fontSize: 12, italic: true, color: TEAL });
  s.addNotes("Prices are illustrative. Replace them with current prices from openrouter.ai before teaching. Cheap: 2.4 x 0.40 + 0.4 x 1.60 = 1.60. Flagship: 2.4 x 5 + 0.4 x 25 = 22.");

  // 7. Speed and reasoning
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "3. Speed: it matters for live tools, much less for batch jobs");
  const sp = [[fa.FaBolt, "Live use", MID, ["Chatbots and helplines", "Interactive apps", "Choose a small, fast model"]], [fa.FaMoon, "Batch jobs", TEAL, ["Overnight extraction runs", "Re-coding survey answers", "Speed matters less than price and accuracy"]]];
  for (let i = 0; i < 2; i++) {
    const x = 0.45 + i * 3.05;
    card(s, x, 0.95, 2.85, 2.6, i ? "FFFFFF" : SOFT, "Speed " + (i + 1));
    await circleIcon(s, sp[i][0], x + 0.2, 1.1, 0.6, sp[i][2], "FFFFFF");
    txt(s, sp[i][1], { x: x + 0.95, y: 1.18, w: 1.8, h: 0.45, fontSize: 16, bold: true, color: sp[i][2] });
    txt(s, sp[i][3].map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < 2 } })), { x: x + 0.2, y: 1.85, w: 2.5, h: 1.6, fontSize: 13, paraSpaceAfter: 6 });
  }
  card(s, 6.6, 0.95, 2.95, 4.0, GOLDSOFT, "Reasoning card");
  await circleIcon(s, fa.FaBrain, 6.8, 1.1, 0.6, GOLD, "FFFFFF");
  txt(s, "Reasoning models", { x: 7.5, y: 1.18, w: 2.0, h: 0.45, fontSize: 16, bold: true, color: "8A5A0C" });
  txt(s, [
    { text: "They think before they answer.", options: { bullet: true, breakLine: true } },
    { text: "They are better at hard analysis and maths.", options: { bullet: true, breakLine: true } },
    { text: "They are slower, and their thinking tokens are billed.", options: { bullet: true } },
  ], { x: 6.8, y: 1.85, w: 2.6, h: 2.0, fontSize: 13, paraSpaceAfter: 6 });
  txt(s, "Most apps now let you set the effort level.", { x: 6.8, y: 4.05, w: 2.6, h: 0.7, fontSize: 12, italic: true, color: "8A5A0C" });
  card(s, 0.45, 3.75, 5.95, 1.2, "FFFFFF", "Speed note");
  txt(s, "Small models are usually faster and cheaper, but less capable. The trade-off is the same at every provider.", { x: 0.65, y: 3.85, w: 5.6, h: 1.0, fontSize: 14, color: INK, valign: "middle" });

  // 8. Context
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "4. Context limit: how much text the model can read at once");
  s.addChart(pres.charts.BAR, [{ name: "Tokens", labels: ["One paper", "A study protocol", "A PhD thesis", "The Bible"], values: [12000, 120000, 250000, 1000000] }], {
    x: 0.45, y: 0.9, w: 5.6, h: 4.1, barDir: "bar", catAxisOrientation: "maxMin", chartColors: [MID],
    showTitle: true, title: "Approximate length in tokens", titleFontSize: 12, titleColor: TEAL, titleFontFace: "+mn-lt",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 10, dataLabelColor: INK, dataLabelFormatCode: "#,##0", dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: INK, catAxisLabelFontSize: 11, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true, valAxisMaxVal: 1300000,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false,
  });
  const ctx = [["1M tokens", "Many current models can read about this much."], ["Fits ≠ understood", "Details in the middle of long inputs can be missed."], ["RAG", "Search a large document set and send only the relevant parts."]];
  for (let i = 0; i < 3; i++) {
    const y = 0.95 + i * 1.37;
    card(s, 6.3, y, 3.25, 1.2, i === 1 ? ROSESOFT : SOFT, "Context fact " + (i + 1));
    txt(s, ctx[i][0], { x: 6.48, y: y + 0.1, w: 2.95, h: 0.4, fontSize: 16, bold: true, color: i === 1 ? ROSE : TEAL });
    txt(s, ctx[i][1], { x: 6.48, y: y + 0.5, w: 2.95, h: 0.62, fontSize: 12, color: INK });
  }

  // 9. Open vs closed
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Five factors" });
  title(s, "5. Open and closed weights");
  const oc = [[fa.FaLockOpen, "Open-weight models", "Examples: Qwen, Llama, DeepSeek, Mistral", ["Run on your own servers or laptop", "Data can stay inside your institution", "More control, often cheaper", "Usually behind the best closed models"], MID, SOFT],
              [fa.FaLock, "Closed models", "Examples: GPT, Claude, Gemini", ["Used through the provider's apps or API", "Data goes to the provider", "Usually the most capable", "Need a contract for sensitive data"], TEAL, "FFFFFF"]];
  for (let i = 0; i < 2; i++) {
    const x = 0.45 + i * 4.65;
    card(s, x, 0.95, 4.45, 4.0, oc[i][5], "Weights " + (i + 1));
    await circleIcon(s, oc[i][0], x + 0.25, 1.15, 0.7, oc[i][4], "FFFFFF");
    txt(s, oc[i][1], { x: x + 1.1, y: 1.15, w: 3.2, h: 0.4, fontSize: 18, bold: true, color: oc[i][4] });
    txt(s, oc[i][2], { x: x + 1.1, y: 1.55, w: 3.2, h: 0.35, fontSize: 12, italic: true, color: MUTED });
    txt(s, oc[i][3].map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < 3 } })), { x: x + 0.3, y: 2.2, w: 3.9, h: 2.5, fontSize: 15, paraSpaceAfter: 10 });
  }
  s.addNotes("Link back to the trust and privacy lecture: open-weight models are one route for restricted health data.");

  // 10. Section
  section("Comparing models", "Fill in the table with current values before teaching");

  // 11. Comparison table
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Comparing models" });
  title(s, "Fast and cheap compared with most capable, by provider");
  const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: TEAL }, align: "center", fontSize: 11 } });
  const sub = (t) => ({ text: t, options: { bold: true, color: TEAL, fill: { color: SOFT }, align: "center", fontSize: 10 } });
  const cell = (t, o = {}) => ({ text: t, options: Object.assign({ align: "center", fontSize: 11, color: INK }, o) });
  const todo = () => cell("check", { color: "8A5A0C", fill: { color: GOLDSOFT }, italic: true });
  const rows = [
    [{ text: "", options: { fill: { color: TEAL } } }, { text: "OpenAI", options: { colspan: 2, bold: true, color: "FFFFFF", fill: { color: TEAL }, align: "center", fontSize: 11 } }, { text: "Anthropic", options: { colspan: 2, bold: true, color: "FFFFFF", fill: { color: TEAL }, align: "center", fontSize: 11 } }, { text: "Google", options: { colspan: 2, bold: true, color: "FFFFFF", fill: { color: TEAL }, align: "center", fontSize: 11 } }, { text: "Qwen (open)", options: { colspan: 2, bold: true, color: "FFFFFF", fill: { color: TEAL }, align: "center", fontSize: 11 } }],
    [sub(""), sub("Fast"), sub("Capable"), sub("Fast"), sub("Capable"), sub("Fast"), sub("Capable"), sub("Fast"), sub("Capable")],
    [cell("Model", { bold: true, align: "left" }), todo(), todo(), cell("Haiku 5.5"), cell("Opus 5.6"), todo(), todo(), todo(), todo()],
    [cell("Price in / out ($ per 1M)", { bold: true, align: "left" }), todo(), todo(), todo(), todo(), todo(), todo(), todo(), todo()],
    [cell("Context (tokens)", { bold: true, align: "left" }), todo(), todo(), todo(), todo(), todo(), todo(), todo(), todo()],
    [cell("Weights", { bold: true, align: "left" }), cell("Closed"), cell("Closed"), cell("Closed"), cell("Closed"), cell("Closed"), cell("Closed"), cell("Open"), cell("Open")],
  ];
  s.addTable(rows, { x: 0.45, y: 1.0, w: 9.1, colW: [1.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9], rowH: [0.42, 0.36, 0.55, 0.55, 0.55, 0.5], border: { type: "solid", pt: 0.75, color: "D5DEDF" }, valign: "middle", fontFace: "Arial" });
  card(s, 0.45, 4.25, 9.1, 0.7, GOLDSOFT, "Table note");
  txt(s, "Prices and model names change every few months. Take current values from openrouter.ai and artificialanalysis.ai.", { x: 0.65, y: 4.3, w: 8.7, h: 0.6, fontSize: 13, color: "8A5A0C", valign: "middle" });
  s.addNotes("Gold cells are placeholders. Fill them in the week before the course.");

  // 12. Rules of thumb
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Comparing models" });
  title(s, "Rules of thumb");
  const rules = [[fa.FaFlag, "Start with the major providers", "Hundreds of models are available. The flagship models of OpenAI, Anthropic and Google narrow the choice."],
    [fa.FaHome, "Stay with what you use", "The offers are now similar. Pick the company whose apps you already use. Microsoft Copilot runs on OpenAI models."],
    [fa.FaPiggyBank, "Test cheap models first", "Move up only when a cheap model fails your checks on real examples."],
    [fa.FaUniversity, "Check your institution", "Your university may already have a contract with one provider, which matters for sensitive data."]];
  for (let i = 0; i < 4; i++) {
    const x = 0.45 + (i % 2) * 4.65, y = 0.95 + Math.floor(i / 2) * 2.05;
    card(s, x, y, 4.45, 1.85, i % 3 === 0 ? SOFT : "FFFFFF", "Rule " + (i + 1));
    await circleIcon(s, rules[i][0], x + 0.2, y + 0.2, 0.62, i === 3 ? GOLD : TEAL, "FFFFFF");
    txt(s, rules[i][1], { x: x + 1.0, y: y + 0.22, w: 3.3, h: 0.5, fontSize: 15, bold: true, color: TEAL });
    txt(s, rules[i][2], { x: x + 1.0, y: y + 0.75, w: 3.3, h: 1.0, fontSize: 12, color: INK });
  }

  // 13. API vs chat
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Comparing models" });
  title(s, "Chat apps and APIs are priced differently");
  const ac = [[fa.FaComments, "Chat apps", "ChatGPT, Claude, Gemini", ["Monthly subscription", "Deep research, voice, images", "Code runs inside the app", "Best for one task at a time"], TEAL, SOFT],
              [fa.FaPlug, "APIs", "Called from R, Python or a sheet", ["Pay per token", "Any model, any provider", "Suits thousands of records", "Needs an API key, kept secret"], GOLD, GOLDSOFT]];
  for (let i = 0; i < 2; i++) {
    const x = 0.45 + i * 4.65;
    card(s, x, 0.95, 4.45, 4.0, ac[i][5], "Access " + (i + 1));
    await circleIcon(s, ac[i][0], x + 0.25, 1.15, 0.7, ac[i][4], "FFFFFF");
    txt(s, ac[i][1], { x: x + 1.1, y: 1.15, w: 3.2, h: 0.4, fontSize: 18, bold: true, color: i ? "8A5A0C" : TEAL });
    txt(s, ac[i][2], { x: x + 1.1, y: 1.55, w: 3.2, h: 0.35, fontSize: 12, italic: true, color: MUTED });
    txt(s, ac[i][3].map((t, j) => ({ text: t, options: { bullet: true, breakLine: j < 3 } })), { x: x + 0.3, y: 2.2, w: 3.9, h: 2.5, fontSize: 15, paraSpaceAfter: 10 });
  }

  // 14. Models in this course
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Comparing models" });
  title(s, "Why we chose the models in this course");
  const course = [["Exercises 2 and 3 · Agentic analysis", "A capable coding model", "Accuracy matters most, and the data are public.", fa.FaCode],
    ["Exercise 4 · Extraction", "A small, cheap model", "Thousands of calls, so price matters most.", fa.FaLayerGroup],
    ["Exercise 5 · Figures", "A language model and an image model", "Each does a different part of the job.", fa.FaImage]];
  for (let i = 0; i < 3; i++) {
    const y = 0.95 + i * 1.37;
    card(s, 0.45, y, 9.1, 1.2, i % 2 ? "FFFFFF" : SOFT, "Course row " + (i + 1));
    await circleIcon(s, course[i][3], 0.65, y + 0.27, 0.66, TEAL, "FFFFFF");
    txt(s, course[i][0], { x: 1.55, y: y + 0.15, w: 3.2, h: 0.9, fontSize: 14, bold: true, color: TEAL, valign: "middle" });
    txt(s, course[i][1], { x: 4.85, y: y + 0.15, w: 2.3, h: 0.9, fontSize: 14, bold: true, color: "8A5A0C", valign: "middle" });
    txt(s, course[i][2], { x: 7.15, y: y + 0.15, w: 2.25, h: 0.9, fontSize: 12, color: INK, valign: "middle" });
  }
  s.addNotes("Name the exact models here once they are confirmed for the course.");

  // 15. Close
  section("Key points", "Start from the task · test cheap first · check with your own examples");

  await pres.writeFile({ fileName: "lecture-model-selection.pptx" });
  await applyTheme("lecture-model-selection.pptx", THEME);
  console.log("written");
})();
