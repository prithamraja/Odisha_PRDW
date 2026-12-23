"""WP-D22 gate 2: do the brief's sample figures (6.1) come out of the code?

The figures below belong to the 20-GP sample. They live here, in the test's own
folder, and not in the key file or in the picker's code. Each row: question id,
where to look (subject, and a word that the line or detail must hold), and the
figures as the picker writes them. `differs` explains a known difference.

    python handoffs/WPD22_small_model_picker/scripts/check_sample_figures.py [--rate-rows all]
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from DiscoverChat.picker import bench  # noqa: E402

SANC = "brief counts spending on works with no sanction record too (rate_rows: all)"
CHECKS = [
    ("K01", "shortfall", "", ["Rs 1.61 crore below plan", "52% of the plan", "5th highest of 20"], None),
    ("K01", "shortfall", "Sector:", [r"Drinking water Rs [\d.]+ lakh \(30%\)", r"Sanitation Rs [\d.]+ lakh \(28%\)"], None),
    ("K01", "shortfall", "Year:", [r"2025-2026 .*?\(41%\)", r"2023-2024 .*?\(38%\)"], None),
    ("K01", "missing", "", [r"\(79%\) have no sanction", "hold 90%"], None),
    ("K01", "sanctioned", "", ["93% of it is spent", "3rd highest of 19"], SANC),
    ("K02", "planned", "", ["Rs 7.65 crore", "2nd largest"], None),
    ("K02", "shortfall", "", ["23% of the plan", "5th lowest"], None),
    ("K02", "planned", "Sector:", [r"Drinking water .*?\(49%\)"], None),
    ("K02", "shortfall", "Sector:", ["Drinking water 16%", "Land improvement 0%"], None),
    ("K02", "missing", "", [r"\(80%\)", "hold 94%"], None),
    ("K02", "stage", "", ["13 of the 17"], None),
    ("K03", "shortfall", "", ["Rs 51.96 crore below plan", "33% of the plan"], None),
    ("K03", "missing", "", ["hold 90%"], None),
    ("K03", "shortfall", "by GP:", ["Biswamathpur GP 14%", "Kalimela GP 11%", "Bheden GP 11%", "lowest Biswamathpur GP 16%"], None),
    ("K03", "shortfall", "by sector:", ["Drinking water 21%", "Sanitation 16%", "Maintenance of community system 14%", "Rural housing 0%, Water Conservation 10%, Land improvement 16%"], None),
    ("K03", "shortfall", "by year:", ["2023-2024 34%"], None),
    ("K03", "shortfall", "by stage:", ["abandoned 11%"], None),
    ("K04", "count", "", ["11% of the total"], None),
    ("K04", "planned", "", ["23% of the total"], None),
    ("K04", "shortfall", "", ["39% of the plan", "33% across", "Rs 10.69 crore below plan"], None),
    ("K04", "shortfall", "GP:", [r"Kalimela GP .*?\(29%\)"], None),
    ("K04", "grants", "", ["48% of the total"], None),
    ("K05", "shortfall", "", ["56% of the plan", "the highest of 9"], None),
    ("K05", "sanctioned", "", ["82% of it", "3rd lowest of 9"], SANC),
    ("K05", "spending", "", ["Roads: 26%"], None),
    ("K05", "shortfall", "", ["Maintenance works: 52% of it, with 16%"], None),
    ("K05", "shortfall", "GP:", ["Barimunda GP 61%", "Itipur GP 46%"], None),
    ("K05", "stage", "Abandoned", ["21 activities", "14% of the shortfall"], None),
    ("K06", "shortfall", "", ["Rural housing: 45% of it, with 1%", "23% of the plan", "4th lowest"], None),
    ("K06", "shortfall", "Year:", [r"2023-2024 .*?\(80%\)"], None),
    ("K06", "planned", "Sector:", [r"Drinking water .*?\(27%\)"], None),
    ("K06", "shortfall", "Sector:", ["Drinking water 24%"], None),
    ("K06", "missing", "", [r"\(82%\)", "hold 95%"], None),
    ("K07", "shortfall", "", ["16% of the plan", "the lowest of 20", "Rs 7.23 crore below plan", "2023-2024: 69%"], None),
    ("K07", "planned", "", ["Rs 8.65 crore", "the largest"], None),
    ("K07", "shortfall", "Sector:", [r"Sanitation .*?\(29%\)", "Sanitation 11%", "Water Conservation 0%"], None),
    ("K07", "sanctioned", "", ["77% of it"], None),
    ("K07", "sanctioned", "is 21%", ["the lowest of 19"], None),
    ("K08", "planned", "", ["Rs 1.66 crore", "the smallest of 16"], None),
    ("K08", "shortfall", "", ["45% of the plan"], None),
    ("K08", "photos", "", [r"\(58%\), 3rd lowest"], None),
    ("K09", "shortfall", "", ["56% of the plan", "41% of the plan"], None),
    ("K09", "sanctioned", "", ["82% of it", "93% of it"], SANC),
    ("K09", "stage", "", ["21 in Khordha", "125 in Cuttack", r"11% of its activities, the highest of 9"], None),
    ("K09", "planned", "Cuttack district: Sector:", [r"Roads .*?\(29%\)"], None),
    ("K09", "planned", "Khordha district: Sector:", [r"Roads .*?\(18%\)"], None),
    ("K09", "missing", "", ["hold 72%", "hold 94%"], None),
    ("K10", "shortfall", "", ["23% of the plan", "22% of the plan", "Rs 5.90 crore", "Rs 5.60 crore"], None),
    ("K10", "planned", "Kalimela GP: Sector:", [r"Drinking water .*?\(49%\)"], None),
    ("K10", "planned", "Bheden GP: Sector:", [r"Sanitation .*?\(18%\)"], None),
    ("K10", "shortfall", "Bheden GP: Sector:", ["Drinking water 50%"], None),
    ("K10", "shortfall", "Bheden GP: Year:", [r"2025-2026 .*?\(57%\)"], None),
    ("K10", "stage", "Bheden GP: Abandoned", ["16% of the shortfall"], None),
    ("K11", "sanctioned", "", ["Rs 16.94 crore", "86% of it"], None),
    ("K11", "sanctioned", "Theme:", [r"Theme 6 .*?\(63%\)"], None),
    ("K11", "sanctioned", "Sector:", [r"Roads .*?\(18%\)", r"Maintenance of community system .*?\(17%\)", r"Education .*?\(12%\)", "Roads 93%", "Maintenance of community system 70%"], None),
    ("K11", "sanctioned", "GP:", ["Dutimendi GP 47%", "Sharagada GP 64%"], None),
    ("K12", "photos", "", [r"ongoing works \(78%\)"], None),
    ("K12", "photos", "by GP:", ["Chikilli GP 0%", "Dutimendi GP 55%", "Haldikudar GP 58%"], None),
    ("K12", "photos", "GP: Itipur", [r"\(44%\)"], "3,596 of 8,267 is 43.498%, so 43% to the nearest whole; the brief rounded 43.5 up"),
    ("K12", "photos", "by year:", ["2025-2026 64%", "2023-2024 84%"], None),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate-rows")
    a = ap.parse_args()
    args = argparse.Namespace(
        pack=str(ROOT / "Insights/domain_pack_prdw"), view="view1", keys=None, ids=None, tune=False,
        views_dir=str(ROOT / "local_only/views_clean"), patterns=None, templates=None, model=None)
    p = bench.load(args)
    if a.rate_rows:
        p.st.rate_rows = a.rate_rows
    _, qs = bench.keys(args)
    runs = {q["id"]: p.run(q["question"], None, bench.given(p, q)) for q in qs}
    ok = diff = bad = 0
    for qid, subj, word, figs, differs in CHECKS:
        texts = [t for ln in runs[qid].lines if ln.subject == subj
                 for t in [ln.text] + [d["text"] for d in ln.details] if word in t]
        for f in figs:
            hit = any(re.search(f if re.search(r"\\|\.\*", f) else re.escape(f), t) for t in texts)
            if hit:
                ok += 1
            else:
                diff, bad = diff + bool(differs), bad + (not differs)
                print("DIFFERS" if differs else "MISSING", qid, subj, repr(f),
                      "|", differs or (texts[0][:300] if texts else "no such line"))
    # Laxmipur, drinking water opened
    k1 = next(q for q in qs if q["id"] == "K01")
    part = p.facts.build([tuple(n) for n in k1["names"]], [], ("focus_area_name", "Drinking water"))
    print("opened part:", next(d["text"] for ln in part for d in ln.details if ln.subject == "stage"))
    print(f"{ok} figures match, {diff} differ with a known reason, {bad} missing")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
