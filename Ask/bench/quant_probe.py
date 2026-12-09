"""Which precision does a host serve Gemma 4 31B at? A logprob fingerprint.

Hosts rarely say how they quantise a model, but quantisation shifts the
model's next-token probabilities. Same prompts, temperature 0, top-5 logprobs
at each of the first few generated tokens, from:
  - hosts that DECLARE a precision on OpenRouter (bf16 / fp8 / fp4), pinned
    with allow_fallbacks off, and
  - the host under test (Sarvam Token Factory, `gemma4`), which declares none.
Every target runs twice, so each one's own run-to-run noise is measured too.

Distance between two runs = mean |logprob difference| over tokens that appear
in both top-5 lists, at positions where the two greedy outputs still agree.
Read the result as "which reference is the unknown host closest to", against
the noise floor of a host compared with itself. It is evidence, not proof:
the inference engine and batching move logprobs too.

    python quant_probe.py run      # calls the APIs, writes quant_probe_raw.json
    python quant_probe.py report   # distances from the saved file, no API calls
"""
import json, os, sys, time, itertools, statistics
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import httpx

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("ASK_BENCH_ROOT",
                          r"I:\My Drive\ASC Lab\LMIC AI Code repo\Odisha_PRDW"))
RAW = HERE / "quant_probe_raw.json"
N_TOKENS, TOP_K, REPEATS = 8, 5, 2


def env():
    out = {}
    for line in (ROOT / "Insights" / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


# Prompts whose next token is NOT near-certain, so probabilities have room to
# move; plus Ask-shaped template picks, Hindi/Hinglish and Odia.
PROMPTS = [
    "Describe the monsoon in Odisha in one sentence.",
    "Give one word that best describes a village meeting.",
    "Name a vegetable commonly grown in eastern India.",
    "Write the first line of a short poem about rain.",
    "Suggest a name for a rural sanitation campaign.",
    "What is a good first step in planning a village road?",
    "List three causes of delay in public works projects.",
    "Explain what a Gram Panchayat is, in one sentence.",
    "Finish this sentence: The best thing about small towns is",
    "What colour is most often used on government buildings in India, and why?",
    "Give a one-line tip for saving water at home.",
    "Pick a random number between 1 and 100 and explain why you chose it.",
    "Write a headline about a new school building in a village.",
    "Which is more useful to a farmer, a tractor or a well? Answer briefly.",
    "Translate to Hindi: The road work is not finished yet.",
    "Bhubaneswar me sabse accha khana kahan milta hai? Ek line me batao.",
    "Gaon me safai ke liye ek nara likho.",
    "ଓଡ଼ିଶାର ଏକ ପ୍ରସିଦ୍ଧ ମନ୍ଦିରର ନାମ କୁହ।",
    "ବର୍ଷା ବିଷୟରେ ଗୋଟିଏ ବାକ୍ୟ ଲେଖ।",
    "Summarise in five words: funds were sanctioned but the work never started.",
    'Templates: A) count of GPs that uploaded the GPDP  B) list of GPs that did not upload the GPDP  C) GPDP approval rate. Question: "kaun se GP ne GPDP upload nahi kiya?" Answer with the letter only, then one short reason.',
    'Templates: A) total expenditure by scheme  B) unspent balance by GP  C) activity count by status. Question: "how much money is left unused in Andhrua?" Answer with the letter only, then one short reason.',
    'Templates: A) activities not yet started  B) completed activities  C) activities awaiting approval. Question: "which works are stuck under approval in Bhubaneswar?" Answer with the letter only, then one short reason.',
    'Extract the place names as JSON {"district": ..., "block": ..., "gp": ...} from: "Khordha jillare Bhubaneswar block re Andhrua GP ra kharcha kete?"',
    'Extract the year as JSON {"fiscal_year": ...} from: "24-25 me kitna fund aaya?"',
    "Is 2024-25 a calendar year or a financial year in India? One sentence.",
    "Write a polite one-line reminder to a Sarpanch about an overdue report.",
    "Give an example of an asset a Gram Panchayat might create.",
    "What does 'tied grant' mean, in one sentence?",
    "Continue the list: roads, drains, wells,",
]

# name -> request settings. OpenRouter refs pin host AND precision.
OR_URL = "https://openrouter.ai/api/v1/chat/completions"
SV_URL = "https://api.sarvam.ai/v2/chat/completions"
TARGETS = {
    "novita_bf16":    ("or", "Novita", "bf16"),
    "parasail_fp8":   ("or", "Parasail", "fp8"),
    "coreweave_fp4":  ("or", "CoreWeave", "fp4"),
    "nextbit_fp4":    ("or", "NextBit", "fp4"),
    "sarvam":         ("sv", None, None),
}


def call(target, prompt, keys):
    kind, host, quant = TARGETS[target]
    body = {"messages": [{"role": "user", "content": prompt}], "temperature": 0,
            "max_tokens": N_TOKENS, "logprobs": True, "top_logprobs": TOP_K}
    if kind == "or":
        body["model"] = "google/gemma-4-31b-it"
        body["provider"] = {"order": [host], "quantizations": [quant],
                            "allow_fallbacks": False, "require_parameters": True}
        url, headers = OR_URL, {"Authorization": f"Bearer {keys['OPENROUTER_API_KEY']}"}
    else:
        body["model"] = "gemma4"
        url, headers = SV_URL, {"api-subscription-key": keys["SARVAM_API_KEY"]}
    for attempt in range(4):
        r = httpx.post(url, json=body, headers=headers, timeout=60)
        if r.status_code == 429:
            time.sleep(5 * (attempt + 1)); continue
        d = r.json()
        if "error" in d:
            return {"error": str(d["error"])[:300]}
        ch = d["choices"][0]
        lp = (ch.get("logprobs") or {}).get("content") or []
        return {"text": ch["message"].get("content"), "provider": d.get("provider"),
                "steps": [{"tok": s["token"],
                           "top": {t["token"]: t["logprob"] for t in s.get("top_logprobs") or []}}
                          for s in lp]}
    return {"error": "429 after retries"}


def run(only=None):
    keys = env()
    names = [only] if only else list(TARGETS)
    jobs = [(t, rep, i) for t in names for rep in range(REPEATS) for i in range(len(PROMPTS))]
    raw = json.loads(RAW.read_text(encoding="utf-8")) if RAW.exists() else {}
    def one(job):
        t, rep, i = job
        return job, call(t, PROMPTS[i], keys)
    workers = 3 if only == "sarvam" else 6
    with ThreadPoolExecutor(workers) as ex:
        for (t, rep, i), res in ex.map(one, jobs):
            raw.setdefault(f"{t}#{rep}", {})[str(i)] = res
    RAW.write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in raw.items():
        errs = [r["error"] for r in v.values() if "error" in r]
        nolp = sum(1 for r in v.values() if "error" not in r and not r["steps"])
        print(f"{k:18} prompts={len(v)} errors={len(errs)} no_logprobs={nolp}"
              + (f"  first error: {errs[0]}" if errs else ""))


def distance(a, b):
    """Mean |dlogprob| on shared top-k tokens while the greedy paths agree;
    plus how many prompts produced identical greedy text."""
    diffs, same_text, n = [], 0, 0
    for i in a:
        ra, rb = a[i], b.get(i)
        if not rb or "error" in ra or "error" in rb or not ra["steps"] or not rb["steps"]:
            continue
        n += 1
        same_text += ra["text"] == rb["text"]
        for sa, sb in zip(ra["steps"], rb["steps"]):
            shared = set(sa["top"]) & set(sb["top"])
            diffs += [abs(sa["top"][t] - sb["top"][t]) for t in shared]
            if sa["tok"] != sb["tok"]:
                break
    return (statistics.mean(diffs) if diffs else None), same_text, n


def report():
    raw = json.loads(RAW.read_text(encoding="utf-8"))
    runs = sorted(raw)
    print("\nSelf-noise (same host, run 0 vs run 1):")
    for t in TARGETS:
        if f"{t}#0" in raw and f"{t}#1" in raw:
            d, s, n = distance(raw[f"{t}#0"], raw[f"{t}#1"])
            print(f"  {t:15} mean|dlogprob|={d if d is None else round(d, 4)}  same text {s}/{n}")
    print("\nPairwise (run 0 of each), mean |dlogprob| on shared top-5 tokens:")
    names = [t for t in TARGETS if f"{t}#0" in raw]
    print(" " * 16 + "".join(f"{t[:13]:>15}" for t in names))
    for a in names:
        row = []
        for b in names:
            d, s, n = distance(raw[f"{a}#0"], raw[f"{b}#0"])
            row.append("-" if d is None else f"{d:.4f} {s}/{n}")
        print(f"  {a:14}" + "".join(f"{c:>15}" for c in row))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "run":
        run(sys.argv[2] if len(sys.argv) > 2 else None)
    report()
