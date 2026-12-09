"""How easy is each model's writing to read? Code-only measures on kept answers."""
import json, os, re, statistics as st

OUT = r"C:\dev\odisha-sub-trial"
RUNS = {"gpt-6.2-sol": r"C:\dev\odisha-d15d-pm\handoffs\WPD17_cautions\live\after.json"}
for lab, name in (("gemma", "Gemma 4 31B"), ("dspro-none", "DeepSeek V4 Pro (off)"),
                  ("dsflash-low", "DS V4.1 Flash (low)"), ("dsflash-none", "DS V4.1 Flash (off)"),
                  ("kimi-low", "Kimi K3.1 Pro (low)"), ("glm-low", "GLM 5.3 (low)"),
                  ("muse-low", "Muse Spark Open (low)"), ("inkling-low", "Inkling (low)"),
                  ("inkling-none", "Inkling (off)"),
                  ("gemma-q8-high", "Gemma 8-bit (high)"), ("gemma-q8-none", "Gemma 8-bit (off)")):
    p = rf"{OUT}\writer\{lab}\{lab}.json"
    if os.path.exists(p):
        RUNS[name] = p

TAG = re.compile(r"\[[^\]\s]+\]")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
MD = re.compile(r"(^|\n)\s*(#{1,6} |[-*] |\d+\. |\|)|\*\*")
STAMP = re.compile(r"\(as of \d{4}-\d{2}-\d{2}\)")
LABELS = re.compile(r"\bvalues?\b|\(not recorded\)|\bLSDG\b|among focus area|asset category", re.I)


def sentences(text):
    text = STAMP.sub("", text)
    text = re.sub(r"(?<=\d)\.(?=\d)", "\x00", text)
    parts = [p.strip().replace("\x00", ".") for p in re.split(r"(?<=[.!?])\s+|\n+", text) if p.strip()]
    return [p for p in parts if len(p.split()) >= 3]


def measure(text):
    plain = TAG.sub("", text)
    ss = sentences(plain)
    words = [len(s.split()) for s in ss]
    figs = [len(NUM.findall(s)) for s in ss]
    return {"words": sum(words), "sent": len(ss), "wps": sum(words) / max(1, len(ss)),
            "long": sum(1 for w in words if w > 25), "vlong": sum(1 for w in words if w > 40),
            "figs": sum(figs), "many": sum(1 for f in figs if f > 3),
            "semi": plain.count(";"), "md": bool(MD.search(plain)),
            "labels": len(LABELS.findall(plain)), "paren": plain.count("(")}


data = {}
for name, p in RUNS.items():
    rs = json.load(open(p, encoding="utf-8"))["results"]
    data[name] = {r["id"]: measure(r["shown_text"]) for r in rs if not r["lost"]}
common = set.intersection(*[set(d) for d in data.values()])


def table(title, pick):
    print("\n" + title)
    print(f"{'model':24} {'answers':>7} {'words':>6} {'words/sentence':>14} {'over 25 words':>13} {'over 40':>8} {'figures/sentence':>16} {'4+ figures':>10} {'semicolons':>10} {'brackets':>8} {'data labels':>11} {'markdown':>8}")
    for name, d in data.items():
        ms = [m for i, m in d.items() if pick(i)]
        if not ms:
            continue
        S = sum(m["sent"] for m in ms)
        print(f"{name:24} {len(ms):7} {st.median(m['words'] for m in ms):6.0f} {st.median(m['wps'] for m in ms):14.1f} "
              f"{sum(m['long'] for m in ms) / S:13.0%} {sum(m['vlong'] for m in ms) / S:8.0%} "
              f"{sum(m['figs'] for m in ms) / S:16.1f} {sum(m['many'] for m in ms) / S:10.0%} "
              f"{st.median(m['semi'] for m in ms):10.0f} {st.median(m['paren'] for m in ms):8.0f} {st.median(m['labels'] for m in ms):11.0f} "
              f"{sum(1 for m in ms if m['md']):5} of {len(ms)}")


table("EVERY KEPT ANSWER, each model's own", lambda i: True)
table(f"ONLY THE {len(common)} QUESTIONS EVERY MODEL ANSWERED: {sorted(common)}", lambda i: i in common)
