# Model trial, 25 November 2026 — replacing gpt-6.2-sol in the Discover chat

Everything from the trial is in this folder: every prompt sent, every reply,
every scored result, the scripts that ran it and the report.

**Start with `MODEL_TRIAL_REPORT_v3.pdf`.** It has the findings, the tables
and, in its appendix, five questions answered by each model.

`MODEL_TRIAL_REPORT.pdf` is the earlier version, without the Gemma retry on
8-bit hosts. It could not be replaced because it was open in a viewer when the
retry finished. Once it is closed, `python scripts/build_pdf.py` rebuilds it
with everything, and the `_v3` copy can be deleted.

## What was tested

gpt-6.2-sol does two jobs in the Discover chat. Seven other models were tried
in each job (five first, then Muse Spark Open and Inkling the same day), through OpenRouter, using the project's own tests unchanged, on
the tree at commit `cf40941`.

| Job | Test | Questions |
|---|---|---|
| Picking the relevant findings (the judge) | `DiscoverChat/experiments/run_judge_arm.py` | 61 |
| Writing the answer | `DiscoverChat/experiments/run_writer_trial.py --sheets`, on the held judge picks | 50 |

One run per model. The main results are in `tables.txt` and in the report.

## The runs, by folder name

`writer/<label>/` and `judge/<label>/`. The label says the model and the
reasoning setting sent to OpenRouter.

| Label | Model on OpenRouter | Reasoning setting | Use |
|---|---|---|---|
| `sol` (judge only) | `openai/gpt-6.2-sol` | default | Baseline for picking |
| `gemma` | `google/gemma-4-31b-it` | none sent; any host. In practice almost all calls went to NextBit (4-bit) and KT (quantization not stated) | **Main result** |
| `gemma-q8-none` | `google/gemma-4-31b-it` | `{"effort":"none"}`; hosts limited to 8-bit or better (`PM_PROVIDER={"quantizations":["int8","fp8","fp16","bf16","fp32"]}`; served by Parasail and PrimeIntellect, both fp8) | **Main result** |
| `gemma-q8-high` | `google/gemma-4-31b-it` | `{"effort":"high"}`; same host limit | **Main result** |
| `dspro-none` | `deepseek/deepseek-v4-pro-0813` | `{"effort":"none"}` | **Main result** |
| `dsflash-low` | `deepseek/deepseek-v4.1-flash-1017` | `{"effort":"low"}` | **Main result** |
| `dsflash-none` | `deepseek/deepseek-v4.1-flash-1017` | `{"effort":"none"}` | **Main result** |
| `kimi-low` | `moonshotai/kimi-k3.1-pro` | `{"effort":"low"}` | **Main result** |
| `glm-low` | `z-ai/glm-5.3` | `{"effort":"low"}` | **Main result** |
| `muse-low` | `meta/muse-spark-open` | `{"effort":"low"}` (cannot be switched off) | **Main result** |
| `inkling-low` | `thinkingmachines/inkling` | `{"effort":"low"}` | **Main result** |
| `inkling-none` | `thinkingmachines/inkling` | `{"effort":"none"}` | **Main result** |
| `p-*` (writer only) | as named | as named | Three-question pilots used to choose the settings above |
| `dspro`, `dsflash`, `kimi`, `glm` (writer), `dsflash` (judge) | as named | default | **The stopped first attempt.** Most replies are empty: the models spent the whole output allowance on hidden reasoning. Kept as evidence, not as a result |

The baseline for **writing** is not in this folder. It is the previous day's
run of the same 50 questions on the same data:
`handoffs/WPD17_cautions/live/after.json`.

`replay-writer/` and `replay-judge/` score the stopped first attempt from its
saved replies, with no model call. A question whose reply was not saved is
listed in `not_run.json` and left out.

## What is in a run folder

| File | What it holds |
|---|---|
| `writer/<label>/<label>.json` | One record per question: the answer shown, the tagged draft of each attempt, which check refused it, tokens, seconds |
| `writer/<label>/<label>.md` | The same answers, readable |
| `judge/<label>/judge_arm_results.json` | Per question: the 100 candidates offered, the ids kept, seconds; and the test's own metrics |
| `router_calls.jsonl` | One line per call: tokens, seconds, what OpenRouter charged, which host served it, and any transport error that was retried |
| `logs/calls.jsonl.gz` | **Every prompt and every reply in full**, as the chat's own call log writes them. Compressed; open with `gzip -dc` |
| `logs/citation_failures.jsonl` | Drafts the number check refused, with the reason |

Other files: `tables.txt` (the comparison tables as printed),
`judge_query_vectors.npz` (the 61 test questions' search vectors, so every
model picked from the same candidates), `kept_ids.json` (which writing
questions each model passed), `out/` (console output of each run).

## Scripts

In `scripts/`, exactly as they were run. They are a record first; to run them
again, change the two paths at the top (`MIRROR`, a copy of the repository with
the view files, and `OUT`, where results go).

| Script | What it does |
|---|---|
| `pm_sub_trial.py` | Runs one test on one model. Adds only a router: a model id with a `/` goes to OpenRouter. Reads `PM_REASONING`, `PM_ONLY`, `PM_FLOOR` (stops the run when the account's credit falls under this) |
| `pm_sub_replay.py` | Scores a stopped run from its saved replies. No model call |
| `pm_sub_analyse.py`, `pm_sub_readable.py` | Print the tables in `tables.txt` |
| `build_pdf.py` | Builds `MODEL_TRIAL_REPORT.pdf` from the data in this folder. Runs as it stands: `python handoffs/MODEL_TRIAL_2026-11-25/scripts/build_pdf.py` |

No key is stored anywhere in this folder. The scripts read
`OPENROUTER_API_KEY` from `Insights/.env`.

## Things to know before reusing this

- **GPT models go through the OpenAI key, not OpenRouter** (operator's rule,
  25 November 2026). The `sol` picking baseline here was run through OpenRouter
  before that rule was given. Do not repeat that.
- **The four reasoning models need a reasoning setting.** At OpenRouter's
  default they return empty replies on most calls within the chat's limits.
  GLM 5.3 and Muse Spark Open cannot have reasoning switched off, only limited.
- **Pilot before a full run and watch the balance.** The stopped first attempt
  cost $10.37 in ten minutes. The whole trial cost $25.03.
- **For Gemma, the host matters.** `gemma_hosts_on_openrouter.json` lists the
  18 hosts and their quantization on the day. Left to itself, OpenRouter sent
  Gemma to 4-bit and unstated hosts. On 8-bit hosts its picking improved
  (33 of 34 places against 31; 3 made-up ids against 25). Reasoning set to
  high changed neither picking nor the share of written answers that pass, and
  was many times slower.
- **Credit errors in the Muse and Inkling runs were retried, not lost.** The
  account was low, so OpenRouter refused some calls (error 402); each was
  retried until it went through. They are in `router_calls.jsonl`.
- **Not tested:** a cheap model picking with gpt-6.2-sol still writing. The
  writing test used gpt-6.2-sol's own picks.
- The writing instructions were not adapted for any model.
