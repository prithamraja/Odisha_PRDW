# WP-D31 brief: how the 60 insights are shared out

**Written:** 24 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D30 (commit becab3f). The rules of the earlier packages still hold. Where they differ, this brief wins.

## Goal

For "How are toilets doing in Cuttack?" the list holds 6 insights about sanitation in Cuttack, then 54 about Cuttack overall, many of them off the point. 54 about sanitation everywhere are left out. The room is to be shared between the matches, and the order inside a match is to take the subject into account.

Facts do not change: same 20, same order, same headings.

## The operator's decisions

### 1. Rank the matches

A match is a set of the names in the question. Rank them from closest to loosest:

- the match with everything named comes first;
- then matches with more of the names;
- ties are settled by the order of kinds already in the settings (`match_order`: places first, then sector, then the rest, year late), compared name by name.

At most **5 ranks**. Put the number in `counts`.

| Question | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 |
|---|---|---|---|---|---|
| toilets in Cuttack | both | Cuttack | toilets | | |
| toilets in Cuttack in 2022-2023 | all three | toilets in Cuttack | Cuttack in 2022-2023 | toilets in 2022-2023 | Cuttack |
| Kalimela | Kalimela | | | | |

- Several names of one kind side by side ("Compare Cuttack and Khordha") count as one name, as today.
- Rank 1 is always everything named, even when it holds no insight or cannot exist (a GP and a block it is not in). Any other match that cannot exist is left out of the ranking.
- A question with no names is handled as today.

### 2. Share the room

1. Rank 1 gives all its insights, up to 60. Then it is out of the split.
2. With N ranks, rank 2 scores N-1, rank 3 scores N-2, and so on down to 1.
3. A rank's share of the room left is its score over the sum of the scores. 3 ranks: 2/3 and 1/3. 5 ranks: 40%, 30%, 20%, 10%.
4. Whole numbers: round down, then give the places left over to the largest remainders, and the closer rank on a tie. 54 places over 3 ranks is 36 and 18.
5. A rank that has fewer insights than its share passes the spare to the ranks that still have some, in the same ratio, until the room is full or nothing is left. "How much was spent on roads in Kalimela?": the 60 are shared 40 and 20; roads everywhere has 6, so Kalimela gets 54.

An insight counts once, in the closest match that holds it.

### 3. Order inside a rank

The rules of today stay first: lines on the question's topic before the others, and a match without the leading name gives only lines on topic. Within those:

- **The match holds the name the subject was read as** (toilets → Sanitation), or the question has no subject: by insight score, as today.
- **It does not:** half insight score, half closeness in meaning. Rank the rank's lines by score and by closeness, scale both ranks to 0 to 1, and add them with equal weight. The weight is a setting.

Closeness compares the insight with the **subject and the name it was read as**, for example `toilets (Sanitation)`, not with the whole question. With no name found for the subject, use the subject alone.

If the embedding service fails or takes longer than 2 seconds: insight score only, and a line in the log. Never an error for the officer.

## Building it

- **Embeddings:** the project's own pin (`qwen/qwen3-embedding-8b`, 1024 numbers, the same host and query instruction as `Insights/src/phase5d_retrieval_corpus.py`). Do not copy the instruction into code: it comes from there or from the settings.
- **One vector for each insight line in the pattern store,** made once for each data refresh by a build step, on the line's own sentence as said for the General topic. Key them so that a store and vectors that do not belong together are refused. A line merged from copies takes the best closeness of its copies.
- Save the vectors in `local_only/`. They never go to GitHub.
- **At question time, one call:** the subject text. It is passed in like `ask` is, so that tests use a fake and the list still works without it.
- Code and templates hold no name or word of this deployment, as before.
- Ranks are for insights only. Keep the groups of the facts as they are. Headings of the insights name their match, as today.
- The original reading prompt (`version: base`) does not ask for a subject, so with it every rank goes by score. **Changed later the same day by the operator: make `v4` the default** (`version: v4`), in a commit of its own, and say so in the report.

## Checks

No Gemma calls: the operator wants no more model tests. Use the saved readings of WP-D29's version 3 (`d29_old182_gemma3.json`, `d29_new64_gemma3.json`, run 1) for subject, names and topics.

The only paid step is the embeddings: at most **USD 0.10**, from the OpenRouter balance. Check the balance first. Do 64 lines first, work out the full cost from what they cost, and stop and report if it will not fit. Run the rest side by side, at most four processes.

1. **Tests** for: the ranking (one, two, three and four names; side by side; a match that cannot exist; the limit of 5), the shares (3 ranks 36 and 18 of 54; 5 ranks 40/30/20/10; rounding; spare places passed on; rank 1 over 60; rank 1 empty), each insight once, the order with and without a subject, and the fallback when the service fails.
2. **The PM's three questions**, inside the match on the place overall: toilets in Cuttack, roads in Cuttack ("Katak mein sadak ka kaam kaisa chal raha hai?"), drinking water in Laxmipur. The first 27, 27 and 11 places kept 13 of 14 insights on the subject and 23 of the 24 strongest. Say what you get. A small difference is fine; explain a large one.
3. **Every asked question** (178) before and after: facts the same to the letter; how many insights in all and in each rank; no insight twice; no list longer than 80; the time to build a list (middle and slowest), with and without the call.
4. **The 12 scored questions:** which of the wanted lines are in the list before and after (`bench coverage`, free). Report any that is lost by name.
5. 52 of 54 gates with the same two known reds, the existing tests, and the picker tests. Update a test only where this brief changes what it checks, and say which.

## What to report

Write `handoffs/WPD31_REPORT.md`, in plain English for the operator, at most two pages before any appendix:

1. What was built, and which checks passed or failed.
2. For three questions, how the 60 were shared before and after, and the first five insights of each rank: toilets in Cuttack; "How were untied funds used in Khordha in 2022-2023?"; roads in Kalimela.
3. Questions where the new list looks worse, with the reason.
4. Your choices, the cost and the time.

Copy it to the Drive folder and leave it uncommitted. Commit the code locally on `report_tests` in both repositories as before. **Do not push.** Do not touch `master`, other sessions' files (`handoffs/ASK_ORCHESTRATOR.md` among them) or `C:\dev\odisha-d25`.
