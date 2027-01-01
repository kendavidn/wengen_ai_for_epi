"""Build the active cheat sheets in cheatsheets/ from the content below.

Run from the repo root:  python3 scripts/build_cheatsheets.py
Then check that each sheet prints on one A4 page:  bash scripts/check_cheatsheets.sh

Markup inside any text:
  {answer/distractor 1/distractor 2}       a blank with three hint options
  {answer=alt one=alt two/d1/d2}           extra accepted spellings after '='
  **bold**                                 bold text
An item that starts with '! ' becomes a note. An item that starts with '<' is raw
HTML (blanks still work inside it). Helpers below build flows, tables, cards,
code, figures and true/misconception rows.
Each box is (colour, heading, [items]). Colours: chapter, navy, orange, gold,
plum, rose, teal. Each group is (label, layout, [boxes]); layout is '', 'cols-2',
'cols-3', 'split-55-45' or 'split-47-53'.
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "scripts" / "cheatsheet_template.html").read_text()


def blank(m):
    parts = m.group(1).split("/")
    answers = parts[0].split("=")
    ans, alts = answers[0].strip(), [a.strip() for a in answers[1:]]
    hint = " / ".join([ans] + [p.strip() for p in parts[1:]])
    alt = f' data-alt="{html.escape("|".join(alts))}"' if alts else ""
    return (f'<span class="b"><input class="fill" data-answer="{html.escape(ans)}"{alt}>'
            f'<span class="hint">{html.escape(hint)}</span></span>')


def fmt(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\{([^{}<>\n]+)\}", blank, s)


def item(p):
    if p.startswith("<"):
        return fmt(p)
    if p.startswith("! "):
        return f'<div class="mini-note chapter">{fmt(p[2:])}</div>'
    return f"<p>{fmt(p)}</p>"


# ---- helpers that return raw HTML items
def FLOW(*steps):
    out = []
    for i, s in enumerate(steps):
        head, _, body = s.partition("|")
        out.append(f'<div class="st"><b>{head}</b>{body}</div>')
        if i < len(steps) - 1:
            out.append('<div class="ar">→</div>')
    return '<div class="flow">' + "".join(out) + "</div>"


def TABLE(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="metric-table"><tr>{h}</tr>{r}</table>'


def CARDS(n, *cards):
    inner = "".join(f'<div class="card"><h4>{h}</h4>{b}</div>' for h, b in cards)
    return f'<div class="grid-{n}">{inner}</div>'


def CODE(s):
    return f'<div class="r-code">{s}</div>'


def FIG(svg, caption, labels=()):
    lbl = "".join(f'<div class="fig-lbl" style="left:{x}%;top:{y}%">{t}</div>' for x, y, t in labels)
    return f'<div class="fig">{svg}{lbl}<div class="fig-caption">{caption}</div></div>'


def V(text, correct, why):
    return (f'<div class="verdict-row" data-correct="{correct}"><div class="v-text">{text}</div>'
            '<div class="verdict-btns"><button class="v-btn yes" data-pick="yes">Correct</button>'
            '<button class="v-btn no" data-pick="no">Misconception</button></div>'
            f'<div class="v-explanation">{why}</div></div>')


def build(slug, title, subtitle, groups):
    out = [f'      <header>\n        <h1>{title}</h1>\n        <div class="subtitle">{subtitle}</div>\n      </header>']
    for label, layout, boxes in groups:
        if label:
            out.append(f'      <div class="group-label"><span>{label}</span></div>')
        out.append(f'      <div class="row {layout}">')
        for colour, head, items in boxes:
            body = "\n".join("            " + item(p) for p in items)
            out.append(f'        <div class="box tag-{colour}">\n          <div class="box-tag"><span>{head}</span></div>\n'
                       f'          <div class="box-body">\n{body}\n          </div>\n        </div>')
        out.append("      </div>")
    out.append('      <footer><a href="https://thegraphcourses.org" target="_blank" rel="noopener">thegraphcourses.org</a></footer>')
    page = TEMPLATE.replace("{{TITLE}}", title).replace("{{SLUG}}", slug).replace("{{BODY}}", "\n".join(out))
    (ROOT / "cheatsheets" / f"{slug}.html").write_text(page)


SHEETS = {}

# =================================================================== lectures
TIMELINE = '''<svg viewBox="0 0 400 34" role="img" aria-label="Timeline of six steps in language model development">
<line x1="15" y1="24" x2="390" y2="24" stroke="#101418" stroke-width="2"/>
<g font-size="9" font-weight="700" text-anchor="middle" fill="#101418">
<circle cx="30" cy="24" r="6" fill="#1d4e79"/><text x="30" y="11">1 · 2018</text>
<circle cx="95" cy="24" r="6" fill="#1d4e79"/><text x="95" y="11">2 · 2022</text>
<circle cx="160" cy="24" r="6" fill="#1d4e79"/><text x="160" y="11">3 · 2023</text>
<circle cx="225" cy="24" r="6" fill="#6b3fa0"/><text x="225" y="11">4 · 2024</text>
<circle cx="290" cy="24" r="6" fill="#d97706"/><text x="290" y="11">5 · 2024</text>
<circle cx="355" cy="24" r="6" fill="#d97706"/><text x="355" y="11">6 · 2025</text></g></svg>'''

SHEETS["llm-history"] = ("Language model history", "From n-gram counts to multimodal models trained in code and data sandboxes", [
    ("What a language model is", "split-47-53", [
        ("chapter", "Predicting the next word", [
            "A language model learns patterns from text in order to {predict/translate/store} the next word.",
            "A fourgram model predicts a word from the {three/ten/hundred} words that come before it.",
            "It learns only by {counting/reasoning/searching} word sequences, so it has no understanding of meaning.",
            "Phone autocomplete is an everyday example of an {n-gram=ngram/transformer/diffusion} model.",
        ]),
        ("navy", "A worked fourgram example", [
            "In the training text, the phrase <i>what is the</i> was followed by these words.",
            TABLE(["Next word", "Count", "Probability"], [["capital", "2", "{50%=0.5/25%/75%}"], ["weather", "1", "25%"], ["best", "1", "25%"]]),
            "The model therefore predicts <i>{capital/weather/best}</i> as the most likely next word.",
        ]),
    ]),
    ("What GPT stands for", "cols-3", [
        ("plum", "Generative", [
            "Earlier language models mostly did {classification/generation/translation}, such as spam detection.",
            "A generative model produces new {text/labels/rules} from a prompt.",
        ]),
        ("plum", "Pre-trained", [
            "The model is first trained on massive {unlabeled=unlabelled/labelled/private} text from the web.",
            "Pre-training produces a {foundation/local/small} model that is later fine-tuned.",
        ]),
        ("plum", "Transformer", [
            "The transformer was published by a Google team in {2017/2007/2022}.",
            "Its attention mechanism decides which earlier words {matter/repeat/rhyme} for the prediction.",
        ]),
    ]),
    ("Six steps in development", "", [
        ("orange", "The question used throughout: <i>Can you tell me who the current pope is?</i>", [
            FIG(TIMELINE, "Blue: text-first steps. Purple: reasoning. Orange: beyond text and beyond human labels."),
            TABLE(["Step", "What changed", "What the model does with the question"], [
                ["1 · GPT-1 to GPT-3", "Next-token prediction on internet text", "It continues the text and ignores the {intent/spelling/length} of the question."],
                ["2 · ChatGPT-3.5", "Instruction tuning and RLHF, which uses human {rankings=ratings/code/images}", "It answers, but its knowledge can be {stale=outdated/random/private}."],
                ["3 · GPT-4", "Tool use", "It calls {search=web search/printers/sensors} to find recent information."],
                ["4 · o1 and o3", "Reasoning trained with reinforcement learning", "It writes a chain of {thought/custody/command} before it answers."],
                ["5 · Multimodal models", "Images, audio and video become tokens", "It can read a photo of a news page."],
                ["6 · RL in sandboxes", "Automatic {tests/humans/surveys} grade code and data work", "It improves on tasks where an answer can be checked."],
            ]),
        ]),
    ]),
    ("Beyond text", "cols-2", [
        ("teal", "Everything becomes tokens", [
            "An image is split into small square {patches/files/columns}, and each patch becomes one vector.",
            "Audio is cut into short {slices/pages/rows} of 20 to 50 milliseconds.",
            "CLIP learns to place an image and its {caption/pixel/file name} close together in the same vector space.",
        ]),
        ("gold", "Why the history matters", [
            "Each step fixed a weakness of the step before. Knowing them helps you predict where models still {fail/win/stop}.",
            "! A model without tools only knows what was in its training data up to its {cutoff/launch/licence} date.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("rose", "Check your understanding", [
            V("An n-gram model understands what the user means.", "no", "It only counts word sequences."),
            V("Pre-training uses large amounts of raw, unlabelled text.", "yes", "Labelled data comes later, in fine-tuning."),
            V("A model with search can answer questions about events after its training cutoff.", "yes", "Tool use gives it access to current information."),
            V("Reinforcement learning in code sandboxes needs a human to grade every answer.", "no", "Tests and compilers grade the answers automatically."),
        ]),
    ]),
])

CHECKS_SVG = '''<svg viewBox="0 0 300 50" role="img" aria-label="Three runs of the same prompt give 33.8, 33.8 and 30.5 percent">
<g font-size="12" font-weight="800" text-anchor="middle">
<rect x="10" y="5" width="80" height="38" rx="6" fill="#e3f3f3" stroke="#101418" stroke-width="1.5"/><text x="50" y="29">33.8%</text>
<rect x="110" y="5" width="80" height="38" rx="6" fill="#e3f3f3" stroke="#101418" stroke-width="1.5"/><text x="150" y="29">33.8%</text>
<rect x="210" y="5" width="80" height="38" rx="6" fill="#fdeef1" stroke="#b83b5e" stroke-width="2"/><text x="250" y="29" fill="#b83b5e">30.5%</text></g></svg>'''

SHEETS["trust-privacy"] = ("Trust and privacy", "How to check agent output, and how to keep health data away from AI providers", [
    ("Two issues", "cols-2", [
        ("chapter", "Trust", [
            "Agents now write good analysis code quickly, but they make many {hidden/printed/visible} decisions along the way.",
            "Examples are the definition of a positive result, the age {cut-offs=cutoffs/colours/fonts} and the handling of duplicates.",
            "Another example is whether to adjust for household {clustering/colour/rounding}.",
        ]),
        ("rose", "Privacy", [
            "Most medical data cannot be {shared/printed/plotted} with an AI provider.",
            "Sending identifiable data to a provider needs a {contract=agreement/password/poster} and ethics approval that allow it.",
            "Never paste an API {key/chart/table} into a chat or into a published page.",
        ]),
    ]),
    ("Eight ways to check agent work", "", [
        ("navy", "From quick checks to long-term habits", [
            CARDS(3,
                ("Quick checks", "1. <b>Rerun</b> the same prompt, because models are not {deterministic/accurate/private}.<br>2. <b>Cross-examine</b> several {models/users/files}.<br>3. Make <b>simple figures</b> that show wrong numbers.<br>4. <b>Spot-check</b> a few values by {hand/model/eye}."),
                ("Thorough checks", "5. Read an <b>auditable notebook</b>, such as a {Quarto=quarto/PDF/Word} document.<br>6. Run an <b>eval</b> with a {planted/missing/random} effect in fake data."),
                ("Over time", "7. Use <b>stronger models</b>, which make fewer errors.<br>8. <b>Build familiarity</b> with where models tend to {fail/win/stop}."),
            ),
        ]),
    ]),
    ("Rerunning a prompt", "split-55-45", [
        ("chapter", "Same prompt, three runs", [
            FIG(CHECKS_SVG, "Share of participants who were seropositive, from three runs of one prompt."),
            "Two runs agree, which gives {some/full/no} reassurance.",
            "The third run differs. This points to an error or a hidden {judgement=judgment/typing/font} call.",
        ]),
        ("gold", "What to do when runs disagree", [
            "Ask the agent to list every {decision/file/colour} it made.",
            "Compare the code of the two runs line by line, or ask a {second/smaller/cheaper} model to compare them.",
            "! Agreement between runs does not prove that the answer is {correct=right/fast/new}.",
        ]),
    ]),
    ("Keeping data private", "", [
        ("rose", "A decision path for health data", [
            FLOW("Is the data identifiable?|If no, it may be used with approved tools.", "If yes|Is there a contract with the provider?", "No contract|Use a {local/frontier/cloud} model or synthetic data.", "Synthetic data|The agent writes code on fake data. You run it on the {real/fake/public} data."),
            "Synthetic data have the same columns and {structure/patients/identities} as the real data, but no real people.",
        ]),
    ]),
    ("A spot-check from our own paper", "split-55-45", [
        ("teal", "Participants aged 65 and over", [
            TABLE(["", "Published paper", "Recount"], [["Women 65+", "24", "{26/24/16}"], ["Men 65+", "16", "19"]]),
            "Two agents reproduced the 2021 figure in a few minutes and found this {error/feature/font}.",
        ]),
        ("chapter", "The lesson", [
            "Humans also make errors, so a check by an agent can be {useful/harmful/pointless}.",
            "! Choose a few numbers you can check {by hand=manually/with AI/twice}, and check them every time.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("plum", "Check your understanding", [
            V("If three models give the same number, the number is certainly correct.", "no", "Models can share the same hidden assumption."),
            V("A Positron extension can read the files in the folder you open.", "yes", "Agents work inside your project folder, so keep restricted data out of it."),
            V("Removing names from a dataset always makes it anonymous.", "no", "Combinations of age, place and dates can still identify people."),
            V("An eval with a planted effect tests whether the analysis can find a known answer.", "yes", "This is a strong check of a whole pipeline."),
        ]),
    ]),
])

SHEETS["model-choice"] = ("Model selection", "Choosing a model by performance, price, speed, context and openness", [
    ("Different tasks, different priorities", "", [
        ("chapter", "Match the factor to the task", [
            TABLE(["Task", "Example", "What matters most"], [
                ["Bulk operations", "Extracting fields from 4,000 reports", "{Price/Speed/Context}"],
                ["Chatbots", "A study helpline for participants", "{Speed/Price/Openness}"],
                ["Code and data analysis", "Reproducing a regression", "{Accuracy/Speed/Price}"],
                ["Document understanding", "Reading a 300-page protocol", "{Context=context limit/Speed/Price}"],
            ]),
        ]),
    ]),
    ("Five factors", "cols-3", [
        ("navy", "Performance", [
            "Public {leaderboards/journals/forums} such as LMArena and Artificial Analysis help you shortlist models.",
            "The final test is your own {evals=evaluation/opinion/budget} on your own task.",
        ]),
        ("navy", "Price", [
            "Prices are listed per {million/thousand/single} tokens.",
            "About 100 tokens equal {75/10/500} words.",
            "Output tokens usually cost {more/less/the same} than input tokens.",
        ]),
        ("navy", "Speed", [
            "Small, cheap models are usually {faster/slower/larger}.",
            "Speed matters for live apps, and much {less/more/always} for overnight batch jobs.",
        ]),
    ]),
    ("", "cols-2", [
        ("orange", "Context limit", [
            "The context window is the number of {tokens/files/users} the model can read at once.",
            "Text that fits in the window does not always give {good/long/short} answers.",
            "Retrieval-augmented generation, or {RAG/RLHF/API}, lets an application search a large document set instead.",
        ]),
        ("orange", "Open and closed weights", [
            "Open-weight models such as Qwen and Llama can run on your own {servers=infrastructure/phone plan/browser tab}.",
            "This gives more {control/speed/accuracy}, which helps with private data.",
            "Closed models are usually more {powerful=capable/private/open}, but they cost more.",
        ]),
    ]),
    ("Estimating cost", "split-55-45", [
        ("gold", "A worked example", [
            "A pilot of 100 reports used 60,000 input tokens and 10,000 output tokens.",
            "For 4,000 reports, multiply by {40/4/400}. This gives 2.4 million input tokens and 0.4 million output tokens.",
            "At $0.40 per million input tokens and $1.60 per million output tokens, the input costs $0.96 and the output costs ${0.64=.64/6.40/0.16}.",
            "! Total cost = calls × tokens per call × {price/speed/context} per token, added up for input and output.",
        ]),
        ("teal", "Rules of thumb", [
            "Test {cheap/large/old} models first, and move up only if they fail your checks.",
            "Start with the flagship models of the major {providers/journals/universities}.",
            "Reasoning models are more accurate on hard tasks, but their thinking tokens are {billed/free/hidden}.",
        ]),
    ]),
    ("Chat apps and APIs", "cols-2", [
        ("plum", "Two ways to use a model", [
            "In a chat app such as ChatGPT or Claude, you pay a monthly {subscription/fee per token/licence}.",
            "Through an API, you pay for each {token/month/user}, which suits batch jobs.",
            "Chat apps add features such as deep research, voice and code {execution/printing/storage}.",
        ]),
        ("teal", "Choosing a provider", [
            "The offers of the major providers are now quite {similar/different/cheap}.",
            "It is reasonable to pick the company whose {apps/journals/servers} you already use.",
            "! Your institution may already have a {contract/password/website} with one provider. Check before you choose.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("rose", "Check your understanding", [
            V("The model at the top of a leaderboard is the best choice for every task.", "no", "Price, speed and your own evals also matter."),
            V("A small price difference per call can become large over thousands of calls.", "yes", "This is why bulk tasks start with cheap models."),
            V("A model with a 1 million token context reads every part of a long document equally well.", "no", "Long contexts can still miss details."),
        ]),
    ]),
])

# ================================================================== exercises
HTML_FILE = '''<svg viewBox="0 0 200 120" role="img" aria-label="An HTML file with head, style, body and script parts">
<rect x="5" y="5" width="190" height="110" rx="6" fill="#fffef9" stroke="#101418" stroke-width="2"/>
<g font-size="9" font-weight="700" font-family="monospace">
<rect x="15" y="14" width="170" height="20" rx="3" fill="#e7eef7" stroke="#2f5f98"/><text x="22" y="28">&lt;head&gt; title, libraries</text>
<rect x="15" y="38" width="170" height="20" rx="3" fill="#fff1dc" stroke="#d97706"/><text x="22" y="52">&lt;style&gt; colours, layout</text>
<rect x="15" y="62" width="170" height="20" rx="3" fill="#e6eff7" stroke="#1d4e79"/><text x="22" y="76">&lt;body&gt; text, images</text>
<rect x="15" y="86" width="170" height="20" rx="3" fill="#f1e8f8" stroke="#6b3fa0"/><text x="22" y="100">&lt;script&gt; charts, quizzes</text></g></svg>'''

SHEETS["websites"] = ("Research websites", "Exercise 1 · Building and publishing a one-file HTML page with an LLM", [
    ("Why HTML", "split-55-45", [
        ("chapter", "Three reasons", [
            "Models write HTML well because they saw a great deal of it during {training/inference/review}.",
            "One HTML file can hold the text, the styling and the {code/server/database} for a whole page.",
            "Free JavaScript {libraries/servers/licences} add charts, maps and quizzes. Some even run R or Python in the browser.",
            "! You open an HTML file in any {browser/terminal/spreadsheet}. No installation is needed.",
        ]),
        ("navy", "Inside one HTML file", [
            FIG(HTML_FILE, "The four parts of a typical single-file page."),
        ]),
    ]),
    ("The workflow", "", [
        ("orange", "From prompt to public page", [
            FLOW("1. Prompt|Describe the page and give your {sources/password/budget}.", "2. Preview|Open the downloaded file.", "3. Check|Compare every fact with the source.", "4. Restyle|Point to an existing {design/dataset/model}.", "5. Publish|Upload to GitHub Pages."),
            "For a paper explorer, give the model the paper and ask for one feature at a time, such as a quiz or a {glossary/password/server}.",
        ]),
    ]),
    ("What a single page can and cannot do", "cols-2", [
        ("plum", "Limits and workarounds", [
            TABLE(["You want", "Problem", "Workaround"], [
                ["Survey responses", "No server to {store=save/display/link} them", "Embed a Google Form or {REDCap/Excel/PDF}"],
                ["An AI chat box", "Your key would be {visible/hidden/deleted}", "Visitors bring their own key"],
                ["A password", "Plain pages are public", "Deploy on Netlify with protection"],
            ]),
        ]),
        ("teal", "GitHub Pages", [
            "The main file of the site must be called {index.html=index/home.html/main.html}.",
            "You turn on Pages in the repository {settings/issues/wiki}.",
            "The address of the site has this form.",
            CODE("https://username.{github.io/gitlab.com/netlify.app}/repository/"),
            "To update the page, upload a new version of the file and wait a few {minutes/weeks/years}.",
        ]),
    ]),
    ("Issues and mitigations", "", [
        ("rose", "Four common issues", [
            TABLE(["Issue", "Mitigation"], [
                ["Hallucinations", "Build pages about topics you already {know/like/teach}, so you can spot errors."],
                ["Generic AI style", "Use a minimal style, an open-source template and real {photos/emojis/icons}."],
                ["Too little review", "Only share what you can {co-sign=cosign/delete/translate}."],
                ["Privacy", "Use only published material and your own content, because the page is {public/private/temporary}."],
            ]),
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("A published HTML page is a safe place to keep an API key.", "no", "Anyone can read the page source."),
            V("Restyling a page after an existing website often gives a less generic result.", "yes", "A concrete reference gives the model a clear target."),
            V("If the page looks professional, the facts in it are probably correct.", "no", "Check every fact against the source."),
        ]),
    ]),
])

LOOP = '''<svg viewBox="0 0 220 120" role="img" aria-label="The agent loop: write, run, observe, refine">
<ellipse cx="110" cy="60" rx="80" ry="42" fill="none" stroke="#101418" stroke-width="1.5" stroke-dasharray="4,3"/>
<g fill="#fffef9" stroke="#101418" stroke-width="1.5">
<rect x="80" y="6" width="60" height="22" rx="5"/><rect x="160" y="49" width="56" height="22" rx="5"/>
<rect x="80" y="92" width="60" height="22" rx="5"/><rect x="4" y="49" width="56" height="22" rx="5"/></g>
<g font-size="10" font-weight="800" text-anchor="middle"><text x="110" y="21">Write</text><text x="188" y="64">Run</text>
<text x="110" y="107">Observe</text><text x="32" y="64">Refine</text></g>
<text x="110" y="64" text-anchor="middle" font-size="10" font-weight="800" fill="#1d4e79">agent loop ↻</text></svg>'''

MAP = '''<svg viewBox="0 0 200 110" role="img" aria-label="A choropleth map with four areas shaded by seroprevalence">
<g stroke="#101418" stroke-width="1.5">
<path d="M10,10 L90,8 L95,55 L12,60 Z" fill="#c9dcec"/><path d="M90,8 L170,15 L160,50 L95,55 Z" fill="#5f8fbf"/>
<path d="M12,60 L95,55 L100,100 L20,104 Z" fill="#1d4e79"/><path d="M95,55 L160,50 L175,98 L100,100 Z" fill="#8fb3d6"/></g>
<g font-size="10" font-weight="800" text-anchor="middle"><text x="52" y="38">22%</text><text x="128" y="35" fill="#fff">35%</text>
<text x="58" y="84" fill="#fff">44%</text><text x="135" y="80">29%</text></g>
<g><rect x="182" y="20" width="10" height="10" fill="#c9dcec" stroke="#101418"/><rect x="182" y="34" width="10" height="10" fill="#8fb3d6" stroke="#101418"/>
<rect x="182" y="48" width="10" height="10" fill="#5f8fbf" stroke="#101418"/><rect x="182" y="62" width="10" height="10" fill="#1d4e79" stroke="#101418"/></g></svg>'''

SHEETS["agent-map"] = ("Agentic analysis 1: data visualization", "Exercise 2 · Reproducing a choropleth map with a coding agent in Positron", [
    ("Chat tools and coding agents", "split-55-45", [
        ("chapter", "What changes with an agent", [
            "A chat tool cannot see your data or {run/read/save} its own code, so it cannot learn from its mistakes.",
            "A coding agent works inside your project {folder/inbox/browser}.",
            "The cycle of writing code, running it, reading the result and fixing it is called a {REPL/API/CSV} loop.",
            "Agents in Positron include Positron Assistant, Claude Code and {Codex/Excel/Zotero}.",
        ]),
        ("navy", "The agent loop", [
            FIG(LOOP, "The agent repeats these four steps until the task is done."),
        ]),
    ]),
    ("The map", "split-55-45", [
        ("orange", "Choropleth maps", [
            "A map that shades areas by a value is called a {choropleth/histogram/scatter} map.",
            "The area boundaries come from a {shapefile/spreadsheet/photo}, which R reads with the sf package.",
            "Panel c shows the crude IgG {seroprevalence/mortality/incidence} in each health area of Cité Verte.",
            "A crude estimate does not adjust for age, sex or {clustering/colour/scale}.",
        ]),
        ("teal", "What the output looks like", [
            FIG(MAP, "Darker areas have a higher share of people with IgG antibodies. The values are illustrative."),
        ]),
    ]),
    ("Writing a good prompt", "", [
        ("plum", "Four parts of the prompt in this exercise", [
            CARDS(2,
                ("1. Context", "Say what the files {contain/cost/weigh} and where the data come from."),
                ("2. Explore first", "Ask the agent to describe the files {before/after/instead of} it writes analysis code."),
                ("3. Clear deliverable", "Name the packages, the labels and the {file/model/colour} name of the output."),
                ("4. List decisions", "Ask for every {decision/error/token} the agent made about the data."),
            ),
        ]),
    ]),
    ("Joining data to the map", "split-55-45", [
        ("navy", "The key step in R", [
            CODE('<span class="cm"># join the prevalence table to the shapes</span>\nmap_data &lt;- areas |&gt;\n  <span class="fn">left_join</span>(prev, by = <span class="st">"{health_area/igg/age}"</span>)\n<span class="fn">ggplot</span>(map_data) + <span class="fn">{geom_sf/geom_bar/geom_line}</span>(aes(fill = prev))'),
            "If an area name is spelled differently in the two files, that area gets a {missing=NA/zero/double} value.",
        ]),
        ("rose", "Checks", [
            "Check that the area names in the survey {match/exceed/replace} the names in the shapefile.",
            "Check that each percentage is {plausible/large/round} and that the denominators add up to the sample.",
            "! Note every decision the agent made {without/after/before} asking you.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("A coding agent can see the error messages from its own code.", "yes", "This is what lets it fix its mistakes."),
            V("If the map looks right, the join between the two files must be correct.", "no", "A missing area can be easy to overlook."),
            V("Asking the agent to explore the files first helps it make fewer wrong assumptions.", "yes", "It then plans with real column names."),
        ]),
    ]),
])

FOREST = '''<svg viewBox="0 0 260 110" role="img" aria-label="Forest plot of odds ratios with a reference line at 1">
<line x1="120" y1="8" x2="120" y2="96" stroke="#b83b5e" stroke-width="1.5" stroke-dasharray="4,3"/>
<line x1="40" y1="96" x2="250" y2="96" stroke="#101418" stroke-width="1.2"/>
<g font-size="9" fill="#101418"><text x="2" y="24">15–29</text><text x="2" y="46">30–44</text><text x="2" y="68">45–64</text><text x="2" y="90">Male</text>
<text x="117" y="107">1</text><text x="62" y="107">0.5</text><text x="212" y="107">3</text></g>
<g stroke="#1d4e79" stroke-width="2"><line x1="128" y1="20" x2="190" y2="20"/><line x1="140" y1="42" x2="215" y2="42"/>
<line x1="135" y1="64" x2="225" y2="64"/><line x1="95" y1="86" x2="140" y2="86"/></g>
<g fill="#1d4e79"><rect x="152" y="16" width="8" height="8"/><rect x="172" y="38" width="8" height="8"/><rect x="176" y="60" width="8" height="8"/><rect x="113" y="82" width="8" height="8"/></g></svg>'''

SHEETS["reproduction"] = ("Agentic analysis 2: regression", "Exercise 3 · Reproducing Figure 2 of the Yaoundé serosurvey with a coding agent", [
    ("Setting up the project", "split-47-53", [
        ("chapter", "Project files", [
            CODE('fig2_project/\n├── data/            <span class="cm"># the survey data</span>\n├── AGENTS.md        <span class="cm"># rules for the agent</span>\n├── analysis.qmd     <span class="cm"># the notebook</span>\n└── .git/            <span class="cm"># version history</span>'),
            "AGENTS.md is a file of instructions that the agent reads at the {start/end/middle} of every session.",
            "Git records each version of your files, so you can see {what/who/why} changed.",
        ]),
        ("navy", "Good rules for AGENTS.md", [
            "Write the analysis in a {Quarto=quarto/Word/PDF} notebook so that a person can read it.",
            "Do not change the files in the {data/output/notes} folder.",
            "Ask before making a decision about categories, missing values or the {reference/colour/font} level.",
            "Commit to Git after each {step/day/week}, with a clear message.",
            "! Do not give the agent the published {figure/data/methods}, so that you can compare its result with it.",
        ]),
    ]),
    ("The workflow", "", [
        ("orange", "Plan, analyse, check, review", [
            FLOW("A. Set up|Folder, Git, AGENTS.md", "B. Plan first|Ask for a {plan/figure/summary} before any code.", "B. Analyse|The agent writes the notebook.", "C. Check|Second model and a count by hand.", "D. Review|Write what went right and wrong."),
        ]),
    ]),
    ("Reading Figure 2", "split-55-45", [
        ("plum", "Odds ratios from logistic regression", [
            FIG(FOREST, "A forest plot of odds ratios with 95% confidence intervals. The values are illustrative."),
            "The dashed line marks an odds ratio of {1/0/100}, which means no difference from the reference group.",
            "A confidence interval that crosses this line is {compatible/incompatible/identical} with no difference.",
        ]),
        ("teal", "The model in R", [
            CODE('fit &lt;- <span class="fn">glm</span>(igg_pos ~ age_group + sex,\n           family = <span class="ar">{binomial/gaussian/poisson}</span>,\n           data = survey)\n<span class="fn">exp</span>(<span class="fn">coef</span>(fit))  <span class="cm"># odds ratios</span>'),
            "Logistic regression coefficients are log odds, so we use {exp=exp()/log/sqrt} to get odds ratios.",
            "An odds ratio of 2 means the odds of being seropositive are {twice/half/equal} those of the reference group.",
            "Households contain several people, so standard errors should account for {clustering/colour/rounding}.",
        ]),
    ]),
    ("Checking the work", "cols-3", [
        ("rose", "Second model", [
            "Run the same plan with a {second/smaller/cheaper} model in a fresh folder.",
            "Differences between the two point to {hidden/printed/shared} decisions.",
        ]),
        ("rose", "By hand", [
            "Count the people in one age and sex group {yourself=manually/with AI/twice}, without help from AI.",
            "In the published paper, one count in the 65+ group was {wrong/missing/rounded}.",
        ]),
        ("rose", "Read the notebook", [
            "Look for the reference level, category boundaries and the rule for {missing/rare/large} data.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("If two models give the same odds ratios, the analysis needs no further checking.", "no", "They may share the same wrong assumption."),
            V("Changing the reference group changes the odds ratios that are reported.", "yes", "Each odds ratio is relative to the reference."),
            V("Git lets you go back to an earlier version if the agent breaks something.", "yes", "This is one reason to commit after each step."),
        ]),
    ]),
])

SHEETS["extraction"] = ("Extraction from case reports", "Exercise 4 · Extracting days to onset and hospitalisation from VAERS narratives with an LLM", [
    ("The data", "split-55-45", [
        ("chapter", "VAERS", [
            "VAERS is a {passive/active/random} reporting system for health problems after vaccination.",
            "A report of an event after vaccination does not show that the vaccine {caused/prevented/delayed} it.",
            "We use 4,000 reports about influenza vaccines from 1996 to 2000. You will work with the first {100/10/1000} reports.",
            "The reporters also filled in structured fields. We kept them back as the {reference/model/prompt}.",
        ]),
        ("navy", "From narrative to fields", [
            '<p class="v-text">Pt recv vax on 11/20/98; 45 min post vax pt exp Rt Arm heavy &amp; numb; pt imp 11/22/98</p>',
            CODE('{"days_to_onset": <span class="st">{0=zero/1/2}</span>, "hospitalised": <span class="st">"{no/yes/unknown}"</span>}'),
            "Asking for fixed fields in a set format is called {structured/creative/free} output.",
        ]),
    ]),
    ("Definitions", "cols-2", [
        ("plum", "Days to onset", [
            "Count whole calendar days from vaccination to the first {symptom/report/visit}.",
            "A symptom on the same day as vaccination counts as {0/1/-1}.",
        ]),
        ("plum", "Hospitalised", [
            "The answer is yes only if the text describes an {inpatient/outpatient/emergency} admission.",
            "When the text does not say, the answer is {unknown/no/yes}.",
        ]),
    ]),
    ("Two tracks", "cols-2", [
        ("orange", "Track A · Google Sheets", [
            CODE('=<span class="fn">MYGPT</span>(<span class="st">"Days from vaccination to onset. Number only."</span>, B2)'),
            "MYGPT is a custom function that sends each row to the model through its {API/website/app}.",
            "After the run, paste the results as {values/formulas/images}, so they do not run again.",
        ]),
        ("orange", "Track B · R with ellmer", [
            CODE('spec &lt;- <span class="fn">type_object</span>(\n  days_to_onset = <span class="fn">type_integer</span>(),\n  hospitalised  = <span class="fn">{type_enum/type_image/type_date}</span>(c(<span class="st">"yes"</span>, <span class="st">"no"</span>, <span class="st">"unknown"</span>)))'),
            "Sending ten reports in one request reduces the number of {calls/reports/fields}.",
        ]),
    ]),
    ("Comparing with the reference", "split-55-45", [
        ("teal", "An agreement table for hospitalised", [
            TABLE(["", "Reference yes", "Reference no"], [["<b>Model yes</b>", "12", "3"], ["<b>Model no</b>", "2", "83"]]),
            "The model and the reference agree on 12 + 83 = {95/97/83} of the 100 reports.",
            "Set the temperature to {0=zero/1/2} for the most repeatable answers, then rerun a sample to check stability.",
        ]),
        ("rose", "When they disagree", [
            "Read the narratives where the model and the reference {disagree/agree/match}.",
            "Sometimes the {reference/model/prompt} is wrong, because reporters also make mistakes.",
            "! Do not try to identify anyone, and do not estimate {incidence/agreement/cost} from this sample.",
        ]),
    ]),
    ("Writing the prompt", "split-55-45", [
        ("navy", "An example prompt", [
            CODE('You extract data from vaccine adverse event reports.\nReturn days_to_onset: whole calendar days from\nvaccination to the first symptom (same day = 0).\nReturn hospitalised: yes, no or unknown.\nIf the text does not say, return {unknown/zero/yes}.'),
        ]),
        ("chapter", "What makes it work", [
            "Give the model a {role/name/budget} and the exact definitions.",
            "Say what to return when the information is {missing/long/correct}.",
            "Test the prompt on a {few/thousand/million} reports before the full run.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("A high agreement on 100 reports guarantees the same agreement on all 4,000.", "no", "Later reports can differ, so check a sample of them too."),
            V("Clear definitions agreed before the run make the results easier to compare.", "yes", "Vague definitions cause disagreement that is not the model's fault."),
            V("VAERS reports can show how often a vaccine causes an event.", "no", "Passive reports have no denominator and no control group."),
        ]),
    ]),
])

PIXELS = '''<svg viewBox="0 0 240 90" role="img" aria-label="A vector circle stays smooth when zoomed, a raster circle shows pixels">
<circle cx="55" cy="45" r="35" fill="#8fb3d6" stroke="#1d4e79" stroke-width="3"/>
<g fill="#8fb3d6" stroke="#fffef9" stroke-width="0.5">'''
for _x in range(6):
    for _y in range(6):
        _cx, _cy = 140 + _x * 12 + 6, 9 + _y * 12 + 6
        if (_cx - 176) ** 2 + (_cy - 45) ** 2 <= 36 ** 2:
            PIXELS += f'<rect x="{140 + _x * 12}" y="{9 + _y * 12}" width="12" height="12"/>'
PIXELS += '</g></svg>'

SHEETS["graphics"] = ("Generative AI vector and raster figures", "Exercise 5 · Comparing SVG code with image-model output for a visual abstract", [
    ("Two kinds of image", "split-55-45", [
        ("chapter", "Vector and raster", [
            "A {vector/raster/audio} image describes shapes, lines and text as code.",
            "A {raster/vector/text} image is a grid of coloured pixels.",
            "When you zoom in, a vector image stays {sharp/blurry/dark}.",
            "SVG stands for scalable {vector/visual/video} graphics.",
        ]),
        ("navy", "Zooming in", [
            FIG(PIXELS, "Left: a vector circle. Right: the same circle as a raster image at low resolution."),
        ]),
    ]),
    ("The two methods in this exercise", "cols-2", [
        ("orange", "Method 1 · SVG from a language model", [
            FLOW("Prompt|Describe the abstract.", "Code|The LLM writes SVG.", "Edit|Open it in {Inkscape/Excel/Zotero}."),
            "The text in an SVG is {exact/blurred/missing}, and each element can be edited.",
            "The style is usually {simpler/richer/darker} than an image model's output.",
        ]),
        ("orange", "Method 2 · An image model", [
            FLOW("Prompt|Describe the abstract.", "Pixels|The model paints an image.", "Fix|Regenerate or edit by hand."),
            "Image models often get {text/colour/size} and small details wrong.",
            "You cannot click on one element of the image to {edit/print/save} it.",
        ]),
    ]),
    ("Comparing the results", "", [
        ("plum", "Fill in the comparison", [
            TABLE(["", "Image-based", "SVG-based"], [
                ["Look of the illustration", "Usually more {polished/plain/broken}", "Clean and simple"],
                ["Accuracy of text and numbers", "Often wrong", "Usually {exact=correct/wrong/missing}"],
                ["Ease of editing", "Hard", "{Easy/Hard/Impossible}"],
                ["Best for", "Mood images and illustrations", "Diagrams, flows and {labels/photos/portraits}"],
            ]),
        ]),
    ]),
    ("Issues", "cols-2", [
        ("rose", "Accuracy and disclosure", [
            "Check every number and label in the figure against the {paper/prompt/model}.",
            "Many journals ask authors to {disclose/hide/avoid} AI-generated images, and some do not accept them.",
        ]),
        ("teal", "A practical approach", [
            "Use the image model for the background art, and add the text as {vector/raster/scanned} elements.",
            "! An impressive figure can still contain {errors/vectors/layers}.",
        ]),
    ]),
    ("Prompting for a visual abstract", "split-55-45", [
        ("navy", "Inside an SVG", [
            CODE('&lt;svg viewBox="0 0 800 400"&gt;\n  &lt;rect x="20" y="20" width="240" height="120"\n        fill="#dceaf5"/&gt;\n  &lt;{text/image/table} x="40" y="80"&gt;971 residents&lt;/text&gt;\n&lt;/svg&gt;'),
            "Each shape is one line of code, so you can change a {number/pixel/photo} by hand.",
        ]),
        ("chapter", "What to put in the prompt", [
            "Give the main {finding/title/author} of the paper and the key numbers.",
            "Describe the layout, for example three panels from left to {right/top/centre}.",
            "Name the colours and the {size/price/licence} of the final figure.",
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("A PNG file from an image model can be edited element by element.", "no", "It is a grid of pixels with no separate elements."),
            V("An SVG can be opened and edited in a text editor.", "yes", "It is code that describes the shapes."),
            V("If an image model spells a label correctly once, it will do so every time.", "no", "Image models are not reliable with text."),
        ]),
    ]),
])

SHEETS["peer-review"] = ("Peer review of AI work", "Exercise 6 · Auditing one artifact under six headings and proposing safeguards", [
    ("The process", "", [
        ("chapter", "Four steps", [
            FLOW("1. Choose|Pick one of your {artifacts/papers/models} and swap with a partner.", "2. Audit|Review it under the six headings.", "3. Fix|Agree on one or two {safeguards/features/prompts} per problem.", "4. Discuss|Share findings with the group."),
        ]),
    ]),
    ("The six headings", "", [
        ("navy", "What to check under each heading", [
            CARDS(3,
                ("Accuracy", "Check numbers, dates and {citations/fonts/colours} against the source."),
                ("Hidden decisions", "Find choices such as a category {boundary/colour/font} that the AI made without asking."),
                ("Reproducibility", "Could someone {rerun/read/print} the work from the files, prompts and Git history?"),
                ("Privacy", "Would the workflow expose {identifiers/fonts/figures} if used on a real study?"),
                ("Fragility", "Look for answers that {change/stay/vanish} between runs, and untested edge cases."),
                ("Disclosure", "Does the artifact say which tool and {model/font/journal} were used, and what a person checked?"),
            ),
        ]),
    ]),
    ("Practice: which heading?", "", [
        ("orange", "Match each finding to a heading", [
            TABLE(["Finding", "Heading"], [
                ["The website lists a paper from 2019 as published in 2021.", "{Accuracy/Privacy/Disclosure}"],
                ["The regression used 65+ as one group, but nobody chose that.", "{Hidden decisions=hidden decision/Accuracy/Fragility}"],
                ["The extraction gave different answers when it was rerun.", "{Fragility/Disclosure/Privacy}"],
                ["The notebook reads a file that is only on the author's laptop.", "{Reproducibility/Accuracy/Privacy}"],
                ["The prompt pasted participants' dates of birth into a chatbot.", "{Privacy/Fragility/Accuracy}"],
                ["The visual abstract does not say it was made with an image model.", "{Disclosure/Accuracy/Fragility}"],
            ]),
        ]),
    ]),
    ("Writing safeguards", "cols-2", [
        ("plum", "A good safeguard", [
            "A good safeguard is a step that a {person=human/model/computer} can check.",
            "It names {who/why/where} does the check and when.",
            "Example: <i>Recount the 65+ group by hand before submitting the figure.</i>",
        ]),
        ("teal", "Examples", [
            "For fragility: rerun a {sample/model/paper} of the records and compare.",
            "For disclosure: add one sentence on the {tools=tool/budget/team} used and what was checked.",
        ]),
    ]),
    ("A worked example", "", [
        ("teal", "From finding to safeguard", [
            TABLE(["Artifact", "Finding", "Heading", "Safeguard"], [
                ["Paper explorer", "The quiz says the survey had 917 people. The paper says 971.", "{Accuracy/Privacy/Fragility}", "Check every number in the quiz against the {paper/model/prompt}."],
                ["Figure 2 notebook", "The agent dropped people with a missing age without saying so.", "Hidden decisions", "Add a rule to {AGENTS.md=agents.md/the paper/the figure} to ask before dropping data."],
            ]),
        ]),
    ]),
    ("Correct or misconception?", "", [
        ("gold", "Check your understanding", [
            V("An artifact that looks polished needs less review.", "no", "Polish can hide errors."),
            V("A safeguard should be specific enough that someone else could carry it out.", "yes", "Vague advice such as 'be careful' does not help."),
            V("Disclosure is only needed when AI wrote most of the work.", "no", "Say what the tool did, whatever the share."),
        ]),
    ]),
])

if __name__ == "__main__":
    for old in (ROOT / "cheatsheets").glob("*.html"):
        old.unlink()
    for slug, (title, subtitle, groups) in SHEETS.items():
        build(slug, title, subtitle, groups)
    print("built", len(SHEETS), "cheat sheets")
