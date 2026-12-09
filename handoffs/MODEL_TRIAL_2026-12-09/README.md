# Three-question trial, 9 December 2026: Gemma 4 31B, Haiku 5.5, DeepSeek V4.1 Flash 1017

Each model did both jobs in the Discover chat, judge (picking findings) and writer, on
three held questions: L06 "What should I know about Kalimela?", T03 "Where is money
planned but not spent?", TWO-03 "Compare Khordha and Cuttack districts". Run on the
user's OpenRouter key from the mirror `C:\dev\odisha-d19` (code at cc69020); no repo
code was changed. Cost $0.08 in total.

Read `ANSWERS_SIDE_BY_SIDE.md` first.

| Folder | What it holds |
|---|---|
| `pools.json` | The 100 candidates per question, built once and given to every judge, plus gpt-6.2-sol's held picks |
| `judge/<label>/judge.json` | Each model's picks, the first 20 (what the writer gets), made-up ids, overlap with sol |
| `writer-own/<label>/` | **Main result.** The model writes from its OWN picks: it does both jobs |
| `writer/<label>/` | Side check: the same model writes from sol's held picks |
| `*/logs/calls.jsonl.gz` | Every prompt and reply in full |
| `*/router_calls.jsonl` | Tokens, seconds, cost and host per call |
| `scripts/trial.py` | The runner (adapted from `MODEL_TRIAL_2026-11-25/scripts/pm_sub_trial.py`) |

Labels: `haiku` = anthropic/claude-haiku-5.5, default settings (it thinks without
being asked: about 3,700 hidden tokens per writer call; OpenRouter reported its cost as
0, so its cost was worked out from tokens at $0.10 / $0.50 per 1M). `gemma` =
google/gemma-4-31b-it, 8-bit-or-better hosts, reasoning off. `dsflash-off` /
`dsflash-low` = deepseek/deepseek-v4.1-flash-1017, reasoning off / low.

The sol baseline was not re-run: its picks are the held set
(`DiscoverChat/experiments/judge_picks.json`) and its answers are the 24 Nov run in
`handoffs/WPD17_cautions/live/after.json`. 55 of sol's 57 held picks are in today's
candidate lists.
