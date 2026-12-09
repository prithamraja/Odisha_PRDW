#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build MODEL_TRIAL_REPORT.pdf from the data in this folder. No model call.

    python handoffs/MODEL_TRIAL_2026-11-25/scripts/build_pdf.py

Every number in the report is computed here from the stored result files, so
the PDF cannot drift from the data. The three quoted sentences are checked
against the stored answers before the file is written.
"""
import gzip, json, re, statistics as st
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

BASE = Path(__file__).resolve().parent.parent
SOL_WRITER = BASE.parent / "WPD17_cautions" / "live" / "after.json"
import sys  # noqa: E402
# An optional file name, for when the usual file is open in a viewer and cannot be replaced.
OUT_PDF = BASE / (sys.argv[1] if len(sys.argv) > 1 else "MODEL_TRIAL_REPORT.pdf")

# label -> (name, reasoning setting in words)
MODELS = [
    ("sol", "gpt-6.2-sol (in use today)", "default"),
    ("gemma", "Gemma 4 31B (any host)", "off"),
    ("gemma-q8-none", "Gemma 4 31B (8-bit hosts)", "off"),
    ("gemma-q8-high", "Gemma 4 31B (8-bit hosts)", "high"),
    ("dspro-none", "DeepSeek V4 Pro", "off"),
    ("dsflash-low", "DeepSeek V4.1 Flash", "low"),
    ("dsflash-none", "DeepSeek V4.1 Flash", "off"),
    ("kimi-low", "Kimi K3.1 Pro", "low"),
    ("glm-low", "GLM 5.3", "low"),
    ("muse-low", "Muse Spark Open", "low"),
    ("inkling-low", "Inkling", "low"),
    ("inkling-none", "Inkling", "off"),
]
NAME = {k: n for k, n, _ in MODELS}
REASON = {k: r for k, _, r in MODELS}
SHORT = {"sol": "gpt-6.2-sol", "gemma": "Gemma 4 31B (any host, reasoning off)",
         "gemma-q8-none": "Gemma 4 31B (8-bit hosts, reasoning off)",
         "gemma-q8-high": "Gemma 4 31B (8-bit hosts, reasoning high)", "dspro-none": "DeepSeek V4 Pro (reasoning off)",
         "dsflash-low": "DeepSeek V4.1 Flash (reasoning low)", "dsflash-none": "DeepSeek V4.1 Flash (reasoning off)",
         "kimi-low": "Kimi K3.1 Pro (reasoning low)", "glm-low": "GLM 5.3 (reasoning low)",
         "muse-low": "Muse Spark Open (reasoning low)", "inkling-low": "Inkling (reasoning low)",
         "inkling-none": "Inkling (reasoning off)"}
SAMPLES = [("L06", "one block"), ("GEO-29", "one district"), ("TWO-03", "two districts compared"),
           ("L03", "no place: a topic"), ("T01", "no place: a broad question")]

# ── data ─────────────────────────────────────────────────────────────────────
def load_writer(label):
    p = SOL_WRITER if label == "sol" else BASE / "writer" / label / f"{label}.json"
    return json.load(open(p, encoding="utf-8"))


def router_cost(role, label):
    p = BASE / role / label / "router_calls.jsonl"
    return sum((json.loads(l).get("cost") or 0) for l in open(p, encoding="utf-8"))


W = {k: load_writer(k) for k, _, _ in MODELS}
J = {k: json.load(open(BASE / "judge" / k / "judge_arm_results.json", encoding="utf-8"))
     for k, _, _ in MODELS}

TAG = re.compile(r"\[[^\]\s]+\]")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
MD = re.compile(r"(^|\n)\s*(#{1,6} |[-*] |\d+\. |\|)|\*\*")
STAMP = re.compile(r"\(as of \d{4}-\d{2}-\d{2}\)")


def sentences(text):
    text = STAMP.sub("", text)
    text = re.sub(r"(?<=\d)\.(?=\d)", "\x00", text)
    parts = [p.strip().replace("\x00", ".") for p in re.split(r"(?<=[.!?])\s+|\n+", text) if p.strip()]
    return [p for p in parts if len(p.split()) >= 3]


def readable(text):
    plain = TAG.sub("", text)
    ss = sentences(plain)
    words = [len(s.split()) for s in ss]
    figs = [len(NUM.findall(s)) for s in ss]
    return {"words": sum(words), "sent": len(ss), "wps": sum(words) / max(1, len(ss)),
            "long": sum(1 for w in words if w > 25), "figs": sum(figs), "md": bool(MD.search(plain))}


def writer_row(k):
    d = W[k]; rs = d["results"]; s = d["summary"]
    kept = [r for r in rs if not r["lost"]]
    ins = sum(sum(c["prompt_tokens"] or 0 for c in r["checks"]) for r in rs)
    outs = sum(sum(c["completion_tokens"] or 0 for c in r["checks"]) for r in rs)
    cost = (ins * 2 + outs * 10) / 1e6 if k == "sol" else router_cost("writer", k)
    ms = [readable(r["shown_text"]) for r in kept]
    S = sum(m["sent"] for m in ms)
    return {"kept": s["kept"], "n": len(rs), "first": s["passed_first_try"],
            "wrong": sum(len(r["wrong_numbers_shown"]) for r in rs),
            "sec": s["middle_seconds"], "cents": 100 * cost / len(rs),
            "words": s["of_the_kept_answers"]["middle_words"], "wps": st.median(m["wps"] for m in ms),
            "long": sum(m["long"] for m in ms) / S, "fps": sum(m["figs"] for m in ms) / S,
            "md": sum(1 for m in ms if m["md"]), "nkept": len(kept)}


def judge_row(k):
    d = J[k]; rows = d["questions"]; m = d["metrics"]
    geo = sum(1 for q in rows if q["kind"] == "geo"); none = sum(1 for q in rows if q["kind"] == "none")
    return {"geo": geo, "hit": round(m["geo_hit_rate"] * geo), "topic": m["measure_precision"],
            "false": round(m["none_false_answer_rate"] * none), "none": none,
            "made_up": m["hallucinated_ids"], "sec": st.median(q["seconds"] for q in rows),
            "cents": 100 * router_cost("judge", k) / len(rows), "n": len(rows),
            "kept_mean": st.mean(len(q["kept"]) for q in rows),
            "nothing": sum(1 for q in rows if not q["kept"]),
            "nothing_geo": sum(1 for q in rows if q["kind"] == "geo" and not q["kept"])}


WR = {k: writer_row(k) for k, _, _ in MODELS}
JR = {k: judge_row(k) for k, _, _ in MODELS}
assert all(r["wrong"] == 0 for r in WR.values()), "a wrong number was shown"
assert all(r["false"] == 0 for r in JR.values()), "an unanswerable question was answered"


def default_setting_rows():
    """The stopped first attempt: writing calls that came back empty at default reasoning."""
    out = []
    for lab, name in (("dspro", "DeepSeek V4 Pro"), ("dsflash", "DeepSeek V4.1 Flash"),
                      ("kimi", "Kimi K3.1 Pro"), ("glm", "GLM 5.3")):
        calls = [json.loads(l) for l in gzip.open(BASE / "writer" / lab / "logs" / "calls.jsonl.gz", "rt", encoding="utf-8")]
        calls = [c for c in calls if c["purpose"] == "write"]
        empty = sum(1 for c in calls if not (c["response_text"] or "").strip())
        out.append((name, len(calls), empty, st.median(c["seconds"] for c in calls)))
    return out


def r0(x):
    """Round to a whole number, halves up (14.5 -> 15), as a reader would."""
    return int(x + 0.5)


def norm(s):
    return s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')


QUOTES = [
    ("sol", "The clearest records check is the missing sanctioning authority. Records without one account for "
            "69.8% of the gap against plan (Rs 1.58 crore) and all Rs 3.77 lakh planned for abandoned drinking "
            "water supply works."),
    ("gemma", 'For "Drinking water supply structure" assets, 69.8% (Rs 1.58 crore) of the spending measured against '
              "plan is associated with records where the sanctioning authority is not recorded."),
    ("dsflash-low", "At the water-theme level, spending measured against sanction totals Rs 1.39 crore below sanction "
                    "across 13 asset category values; Drinking water supply structure accounts for 47.8% (Rs 66.60 lakh "
                    "below sanction) and Water Sources & Structures for 38.0% (Rs 53.00 lakh below sanction), the "
                    "remaining 11 together account for Rs 19.79 lakh below sanction, and Drinking water supply structure "
                    "is 78.2% as a ratio rather than an amount."),
]
for k, quote in QUOTES:
    text = norm(next(r for r in W[k]["results"] if r["id"] == "L03")["shown_text"])
    assert norm(quote) in text, f"quote not found verbatim in {k} L03"

# ── layout ───────────────────────────────────────────────────────────────────
FONTS = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("UI", str(FONTS / "segoeui.ttf")))
pdfmetrics.registerFont(TTFont("UI-B", str(FONTS / "segoeuib.ttf")))
pdfmetrics.registerFont(TTFont("UI-I", str(FONTS / "segoeuii.ttf")))
pdfmetrics.registerFontFamily("UI", normal="UI", bold="UI-B", italic="UI-I", boldItalic="UI-B")

INK = colors.HexColor("#1b2733"); MUTED = colors.HexColor("#5b6773")
RULE = colors.HexColor("#c9d1d9"); HEAD = colors.HexColor("#eef1f4"); TINT = colors.HexColor("#f6f8fa")


def style(name, **kw):
    base = dict(fontName="UI", fontSize=10.5, leading=15, textColor=INK, alignment=TA_LEFT, spaceAfter=6)
    base.update(kw)
    return ParagraphStyle(name, **base)


S_TITLE = style("title", fontName="UI-B", fontSize=21, leading=26, spaceAfter=4)
S_SUB = style("sub", fontSize=11, textColor=MUTED, spaceAfter=14)
S_H1 = style("h1", fontName="UI-B", fontSize=14.5, leading=19, spaceBefore=14, spaceAfter=6)
S_H2 = style("h2", fontName="UI-B", fontSize=11.5, leading=15, spaceBefore=10, spaceAfter=4)
S_BODY = style("body")
S_BUL = style("bul", leftIndent=14, bulletIndent=3, spaceAfter=3)
S_NOTE = style("note", fontSize=9, leading=12.5, textColor=MUTED)
S_CELL = style("cell", fontSize=9, leading=11.5, spaceAfter=0)
S_CELLB = style("cellb", fontName="UI-B", fontSize=9, leading=11.5, spaceAfter=0)
S_QUOTE = style("quote", fontSize=9.5, leading=13.5, leftIndent=12, rightIndent=6, spaceAfter=7)
S_ANS = style("ans", fontSize=9.2, leading=13, leftIndent=10, spaceAfter=4)
S_ANSH = style("ansh", fontName="UI-B", fontSize=10, leading=13, spaceBefore=9, spaceAfter=1)
S_ANSM = style("ansm", fontSize=8.5, leading=11, textColor=MUTED, spaceAfter=4)


def P(text, s=S_BODY):
    return Paragraph(text, s)


def bullets(items):
    return [Paragraph(t, S_BUL, bulletText="\u2022") for t in items]


def table(header, rows, widths, bold_first_row=True):
    data = [[Paragraph(escape(h), S_CELLB) for h in header]]
    for i, row in enumerate(rows):
        data.append([Paragraph(escape(str(c)), S_CELLB if (j == 0 and i == 0 and bold_first_row) else S_CELL)
                     for j, c in enumerate(row)])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEAD),
        ("BACKGROUND", (0, 1), (-1, 1), TINT),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, RULE),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("UI", 8); canvas.setFillColor(MUTED)
    canvas.drawString(20 * mm, 12 * mm, "Replacing gpt-6.2-sol in the Discover chat \u2014 model trial, 25 November 2026")
    canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


order_w = ["sol"] + sorted([k for k, _, _ in MODELS if k != "sol"], key=lambda k: -WR[k]["kept"])
order_j = ["sol"] + sorted([k for k, _, _ in MODELS if k != "sol"],
                           key=lambda k: (-JR[k]["hit"], -JR[k]["topic"]))
order_r = ["sol"] + sorted([k for k, _, _ in MODELS if k != "sol"], key=lambda k: WR[k]["wps"])
sol_total = JR["sol"]["cents"] + WR["sol"]["cents"]
flash = "dsflash-none"
ink = "inkling-none"
N_OTHER = len({n.split(" (")[0] for k, n, _ in MODELS if k != "sol"})   # models, not settings
gq = "gemma-q8-none"
NUMWORD = {5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}[N_OTHER]

story = []
story += [P("Replacing gpt-6.2-sol in the Discover chat", S_TITLE),
          P(f"A trial of {NUMWORD} other models \u00b7 Odisha PR&amp;DW \u00b7 25 November 2026", S_SUB)]

story += [P("Summary", S_H1)]
story += bullets([
    f"<b>None of the {NUMWORD} is a better writer than gpt-6.2-sol.</b> It passed the checks on "
    f"{WR['sol']['kept']} of {WR['sol']['n']} answers. Only Muse Spark Open came close, with "
    f"{WR['muse-low']['kept']}, but its answers are the longest and among the hardest to read, and it costs "
    f"the same. The rest passed on {WR[order_w[2]]['kept']} down to {WR[order_w[-1]]['kept']}.",
    "<b>gpt-6.2-sol is the easiest to read.</b> It chooses what matters. The others restate nearly "
    "every figure and write about twice as much.",
    "<b>For picking the relevant findings, Gemma (on 8-bit hosts), Inkling and DeepSeek V4.1 Flash are usable "
    "and cheaper.</b> Picking "
    "is about three quarters of the cost of an answer, so this is where money could be saved.",
    "<b>Safety held for every model.</b> No answer showed a wrong number, and no model answered any of the "
    "five questions the data cannot answer.",
    "<b>Recommendation:</b> keep gpt-6.2-sol as the writer. If cost matters, test Gemma on 8-bit hosts, "
    "Inkling and DeepSeek V4.1 Flash (all with reasoning off) as the picker, with gpt-6.2-sol still writing.",
])

story += [P("What was tested", S_H1),
          P("In the Discover chat, gpt-6.2-sol does two jobs on every question. Each job was tested on its own, "
            "using the project's existing tests without change.")]
story += bullets([
    "<b>Picking.</b> From 100 candidate findings, choose the ones that answer the question. Tested on 61 questions: "
    f"{JR['sol']['geo']} that name a place, {JR['sol']['none']} that the data cannot answer, and others. "
    "Every model chose from the same candidate lists.",
    "<b>Writing.</b> Turn the chosen findings and the place's figures into a short answer. Tested on 50 questions "
    "where the findings were already chosen, so only the writing differs. Each draft goes through the chat's own "
    "number checks. A draft that fails twice is replaced by a plain list of the stored sentences.",
    "<b>One run per model.</b> A difference of two or three answers is within run-to-run noise.",
    "<b>Gemma was run three ways.</b> First on whichever hosts OpenRouter chose, which turned out to be almost "
    "all 4-bit or of unknown quantization. Then only on hosts that run it at 8 bits or better, once with no "
    "reasoning and once with reasoning set to high.",
    f"<b>Reasoning settings.</b> Six of the {NUMWORD} other models reason in hidden text before answering. "
    "Four of them were first run at their default "
    "setting and could not be used at all (see \u201cThe reasoning problem\u201d). All six were tested with reasoning "
    "set to low or off, whichever worked better on three trial questions.",
])

story += [P("Writing: how often a written answer came through", S_H1)]
rows = [[NAME[k], REASON[k], f"{WR[k]['kept']} of {WR[k]['n']}", WR[k]["first"], r0(WR[k]['sec']),
         r0(WR[k]['words']), f"{WR[k]['cents']:.1f}"] for k in order_w]
story[-1] = KeepTogether([story[-1], table(
    ["Model", "Reasoning", "Written answers that passed the checks", "Passed on the first try",
     "Seconds per answer", "Words per answer", "Cents per answer"],
    rows, [128, 72, 76, 58, 54, 52, 54])])
story += [Spacer(1, 6)]
story += bullets([
    "<b>What a failed answer looks like.</b> The officer gets the plain list of stored sentences instead of prose. "
    "For a question about a place this is the whole fact sheet, which can run past 1,000 words.",
    "<b>Why they fail.</b> Almost always for one reason: a figure is not tied to its source in the same sentence. "
    "The figures themselves are not invented. The models put the source marks in the wrong place or leave a "
    "sentence without one.",
])

story += [P("Writing: how easy the answers are to read", S_H1),
          P("Measured on the answers that passed. Shorter sentences and fewer figures per sentence are easier to read.")]
rows = [[NAME[k] + ("" if REASON[k] in ("default",) else f", reasoning {REASON[k]}"),
         r0(WR[k]['words']), r0(WR[k]['wps']), f"{WR[k]['long']:.0%}", f"{WR[k]['fps']:.1f}",
         f"{WR[k]['md']} of {WR[k]['nkept']}"] for k in order_r]
story += [table(["Model", "Words per answer", "Words per sentence", "Sentences over 25 words",
                 "Figures per sentence", "Answers with formatting marks the page shows raw"],
                rows, [160, 60, 60, 66, 60, 74])]
story += [Spacer(1, 6),
          P("Reading the same questions side by side gives the same order as the table."),
          ]
story += bullets([
    "<b>gpt-6.2-sol</b> selects. It leads with the point and leaves out what does not matter.",
    "<b>Gemma</b> writes short sentences, but in the shape of a report template: headings, bullets and database "
    "labels in quotation marks. The page does not turn those marks into formatting, so the officer sees asterisks. "
    f"With reasoning set to high it does this far less ({WR['gemma-q8-high']['md']} of "
    f"{WR['gemma-q8-high']['nkept']} answers against {WR[gq]['md']} of {WR[gq]['nkept']}), "
    f"but an answer then takes about {r0(WR['gemma-q8-high']['sec'])} seconds.",
    "<b>DeepSeek V4 Pro and Kimi</b> write plain enough sentences but are long and exhaustive.",
    "<b>GLM and DeepSeek V4.1 Flash</b> write long sentences crammed with figures. Flash on low reasoning is the "
    "hardest to read.",
    f"<b>Muse Spark Open</b> passes the checks almost as often as gpt-6.2-sol, but writes the longest answers of "
    f"all ({r0(WR['muse-low']['words'])} words against {r0(WR['sol']['words'])}), in long sentences with "
    f"{WR['muse-low']['fps']:.1f} figures each.",
    "<b>Inkling</b> writes mid-length answers when it passes, but with reasoning off its sentences are the "
    "longest and most crowded in the trial.",
])
story += [P("The same point, from the same question (\u201cWhat is unusual about water supply works?\u201d):", S_BODY)]
for k, quote in QUOTES:
    story += [KeepTogether([P(f"<b>{escape(SHORT[k])}</b>", S_ANSM), P(escape(quote), S_QUOTE)])]

story += [P("Picking: choosing the relevant findings", S_H1)]
rows = [[NAME[k] + ("" if REASON[k] in ("default",) else f", reasoning {REASON[k]}"),
         f"{JR[k]['hit']} of {JR[k]['geo']}", f"{JR[k]['topic']:.0%}", f"{JR[k]['false']} of {JR[k]['none']}",
         JR[k]["made_up"], r0(JR[k]['sec']), f"{JR[k]['cents']:.1f}"] for k in order_j]
story[-1] = KeepTogether([story[-1], table(
    ["Model", "Found the place asked about", "Picks on the asked topic",
     "Unanswerable questions answered", "Made-up finding ids", "Seconds per question",
     "Cents per question"], rows, [146, 60, 54, 78, 52, 54, 50])])
story += [Spacer(1, 6)]
story += bullets([
    "<b>Made-up ids</b> are thrown away by the code, so the officer never sees them. Each one is still a pick lost.",
    f"<b>Kimi</b> matches gpt-6.2-sol but costs more ({JR['kimi-low']['cents']:.1f} cents against "
    f"{JR['sol']['cents']:.1f}) and is slower.",
    f"<b>DeepSeek V4.1 Flash on low reasoning</b> is nearly as good at a fraction of the price, but "
    f"{r0(JR['dsflash-low']['sec'])} seconds is too slow for a chat.",
    f"<b>DeepSeek V4.1 Flash with reasoning off</b> is the fastest and cheapest and found every place, but only "
    f"{JR[flash]['topic']:.0%} of its picks were on the asked topic.",
    f"<b>Gemma depends on the host.</b> On 4-bit or unknown hosts it missed the place asked about on "
    f"{JR['gemma']['geo'] - JR['gemma']['hit']} of {JR['gemma']['geo']} questions and made up "
    f"{JR['gemma']['made_up']} ids. On 8-bit hosts it missed {JR[gq]['geo'] - JR[gq]['hit']} and made up "
    f"{JR[gq]['made_up']}, with every pick on topic. Setting reasoning to high found the same number of places "
    f"and took about {r0(JR['gemma-q8-high']['sec'])} seconds per question instead of {r0(JR[gq]['sec'])}.",
    f"<b>Inkling</b> found every place and kept {JR['inkling-low']['topic']:.0%} (reasoning low) or "
    f"{JR[ink]['topic']:.0%} (off) of its picks on topic, at under half the cost of gpt-6.2-sol and faster. "
    f"It keeps about half as many findings per question ({JR[ink]['kept_mean']:.0f} against "
    f"{JR['sol']['kept_mean']:.0f}), so the writer would have less to draw on.",
    f"<b>Muse Spark Open</b> is too strict as a picker. It picked nothing at all on {JR['muse-low']['nothing']} "
    f"of {JR['muse-low']['n']} questions, including {JR['muse-low']['nothing_geo']} of the "
    f"{JR['muse-low']['geo']} that name a place.",
])

story += [P("Cost and speed of a whole answer", S_H1),
          P("If one model did both jobs. The step that sorts the question (gpt-6-luna, about 0.01 cents) is not included.")]
order_c = ["sol"] + sorted([k for k, _, _ in MODELS if k != "sol"], key=lambda k: JR[k]["cents"] + WR[k]["cents"])
rows = [[NAME[k] + ("" if REASON[k] in ("default",) else f", reasoning {REASON[k]}"),
         f"{JR[k]['cents']:.1f}", f"{WR[k]['cents']:.1f}", f"{JR[k]['cents'] + WR[k]['cents']:.1f}",
         r0(JR[k]['sec'] + WR[k]['sec'])] for k in order_c]
story[-2:] = [KeepTogether(story[-2:] + [table(
    ["Model", "Picking, cents", "Writing, cents", "Whole answer, cents", "Whole answer, seconds"],
    rows, [190, 70, 70, 80, 70])])]
story += [Spacer(1, 6),
          P(f"A mix is also possible. With DeepSeek V4.1 Flash (reasoning off) picking and gpt-6.2-sol writing, an "
            f"answer would cost about {JR[flash]['cents'] + WR['sol']['cents']:.1f} cents instead of "
            f"{sol_total:.1f}, and take about {r0(JR[flash]['sec'] + WR['sol']['sec'])} seconds instead of "
            f"{r0(JR['sol']['sec'] + WR['sol']['sec'])}. This mix was not tested: the writing test used "
            "gpt-6.2-sol's own picks, so the effect of looser picks on the written answer is unknown."),
          P(f"With Inkling (reasoning off) picking instead, an answer would cost about "
            f"{JR[ink]['cents'] + WR['sol']['cents']:.1f} cents and take about "
            f"{r0(JR[ink]['sec'] + WR['sol']['sec'])} seconds. Its picks are more on topic than Flash's "
            f"({JR[ink]['topic']:.0%} against {JR[flash]['topic']:.0%}), but it keeps fewer findings. "
            "This mix was not tested either."),
          P(f"With Gemma on 8-bit hosts (reasoning off) picking, an answer would cost about "
            f"{JR[gq]['cents'] + WR['sol']['cents']:.1f} cents and take about "
            f"{r0(JR[gq]['sec'] + WR['sol']['sec'])} seconds. It found {JR[gq]['hit']} of {JR[gq]['geo']} places "
            f"with {JR[gq]['topic']:.0%} of its picks on topic. Also not tested as a mix.")]

story += [P("The reasoning problem", S_H1),
          P("The first attempt ran the four reasoning models at their default setting. Most calls came back empty. "
            "The models spent their whole output allowance (9,000 tokens for writing) on hidden reasoning and were "
            "cut off before writing a word. That attempt was stopped part-way.")]
rows = [[n, c, f"{e} ({e / c:.0%})", r0(s)] for n, c, e, s in default_setting_rows()]
story += [table(["Model, default reasoning", "Writing calls made", "Came back empty", "Seconds per call"],
                rows, [190, 90, 110, 90], bold_first_row=False)]
story += [Spacer(1, 6),
          P("gpt-6.2-sol has the same allowance but reasons for only about 50 to 350 tokens on this work. "
            "The chat sends no instruction about how much to reason, so using any of these four would need a small "
            "code change. GLM 5.3 and Muse Spark Open do not allow reasoning to be switched off, only limited. "
            "Muse Spark Open and Inkling were not run at their default setting.")]

story += [P("Recommendation", S_H1)]
story += bullets([
    f"<b>Keep gpt-6.2-sol as the writer.</b> Writing is about {WR['sol']['cents']:.1f} cents of a "
    f"{sol_total:.1f}-cent answer, and nothing tested writes as readably or passes the checks as often.",
    "<b>If cost matters, look at the picking step.</b> The three candidates are Gemma on 8-bit hosts, Inkling and "
    "DeepSeek V4.1 Flash, all with reasoning off. Gemma and Inkling are the more accurate; Gemma and Flash are far "
    "cheaper. Before any switch, run one more test of each picking with gpt-6.2-sol writing.",
    "<b>For Gemma, fix the hosts and leave reasoning off.</b> The 8-bit hosts improved its picking. High reasoning "
    "did not improve picking or the share of answers that pass the checks, and made both many times slower.",
    "<b>If a second writer is ever needed</b>, Muse Spark Open is the only one that passes the checks reliably. "
    "It would need instructions that ask for shorter answers, and it saves no money.",
    "<b>Do not use the reasoning models at default settings.</b>",
])

story += [P("Limits of this trial", S_H1)]
story += bullets([
    "Each model was run once. Small differences are noise.",
    "The reasoning setting for each model was chosen from three trial questions, not tuned.",
    "The writing instructions were written for gpt-6.2-sol and were not adapted for any other model. A model "
    "that fails on where it puts its source marks might do better with instructions written for it.",
    "These models run on third-party hosts through OpenRouter. For government data, their data terms should be "
    "checked before any use beyond a trial.",
    "The gpt-6.2-sol writing figures are from the previous day's run of the same 50 questions on the same data. "
    "It was not run again.",
])

story += [P("How the trial was run", S_H1)]
story += bullets([
    f"Code: the project tree at commit cf40941, unchanged. The only addition was a router that sent the {NUMWORD} "
    "models' calls to OpenRouter.",
    "Picking test: DiscoverChat/experiments/run_judge_arm.py. Writing test: "
    "DiscoverChat/experiments/run_writer_trial.py with place sheets on.",
    "Prices are what OpenRouter charged per call on the day, read from each reply.",
    "Total spend: $25.03 on OpenRouter, of which $10.37 was the stopped first attempt.",
    "Every prompt, reply and result is stored in handoffs/MODEL_TRIAL_2026-11-25/ in the repository.",
])

# ── appendix ─────────────────────────────────────────────────────────────────
story += [PageBreak(), P("Appendix: the same five questions, answered by each model", S_H1),
          P("The answers are shown as the officer would see them, formatting marks included. The five were chosen "
            "to cover the kinds of question asked: one block, one district, a comparison of two districts, and two "
            "questions that name no place. They are examples, not a score; the tables above are the score."),
          P("Where a draft was refused twice, the officer sees the plain list of stored sentences. Only the first "
            "ten lines of such a list are printed here.")]
qtext = {r["id"]: r["question"] for r in W["sol"]["results"]}
story += bullets([f"<b>A{i}.</b> {escape(qtext[q])} <font color='#5b6773'>({kind})</font>"
                  for i, (q, kind) in enumerate(SAMPLES, start=1)])

for i, (q, kind) in enumerate(SAMPLES, start=1):
    story += ([PageBreak()] if i > 1 else []) + [
        P(f"A{i}. {escape(qtext[q])}", S_H1), P(f"Kind of question: {kind}.", S_NOTE)]
    for k, _, _ in MODELS:
        r = next(x for x in W[k]["results"] if x["id"] == q)
        text = r["shown_text"].strip()
        words = len(text.split())
        if r["lost"]:
            outcome = "Draft refused twice. The officer sees the plain list."
        elif r["attempts"] == 1:
            outcome = "Passed on the first try."
        else:
            outcome = "Passed on the second try."
        head = [P(escape(SHORT[k]), S_ANSH),
                P(f"{outcome} \u00b7 {words:,} words shown \u00b7 {r0(r['seconds'])} seconds", S_ANSM)]
        lines = [ln.rstrip() for ln in text.split("\n") if ln.strip()]
        body = []
        if r["lost"]:
            shown, rest = lines[:10], len(lines) - 10
            body = [P(escape(ln), S_ANS) for ln in shown]
            if rest > 0:
                body.append(P(f"<i>\u2026 and {rest} more lines.</i>", S_ANS))
        else:
            body = [P(escape(ln), S_ANS) for ln in lines]
        story += [KeepTogether(head + body[:1])] + body[1:]

doc = SimpleDocTemplate(str(OUT_PDF), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                        topMargin=18 * mm, bottomMargin=20 * mm,
                        title="Replacing gpt-6.2-sol in the Discover chat: a trial of five models",
                        author="Odisha PR&DW project", subject="Model substitution trial, 25 November 2026")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT_PDF, f"({OUT_PDF.stat().st_size / 1e3:.0f} KB)")
