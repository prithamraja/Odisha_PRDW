# Ask orchestrator: how it works, and the prompts

Built on 23 December 2026 behind an on/off switch, and tested on 40 conversations. It is not switched on, not committed, and not on the live service. The code is in `C:\dev\odisha-ask-orch` (branch `ask-orchestrator`), in `Ask/orchestrator/`. Results are under **Test on 40 conversations**.

Odia is left out for now (user, 23 December). Hindi in Roman letters stays.

## What it does

It sits between the officer and the Ask engine. For each message it:

1. works out how many questions the officer is asking,
2. works out which of them lean on something earlier,
3. fetches the missing pieces from the saved conversation,
4. sends the engine a complete question for each part, and
5. saves the questions and the answers.

**Main rule: the model reads and words things; code does everything else.** Code decides what carries over, fills in places and years, runs the engine, does the arithmetic and saves the results. The model never sees a figure from an answer.

## The steps

**Step 1. Load the conversation.** The last two exchanges with their answers, a one-line list of up to 10 older questions, and any question Ask is still waiting on. If the officer has been away for more than 30 minutes, load nothing and start fresh. The old conversation stays saved.

**Step 2. Try the shortcuts.** These need no orchestrator model call.

| The message is | What happens |
|---|---|
| A tapped button, or word for word a prepared question | Goes straight to the engine |
| A valid reply to the question Ask is waiting on ("Khordha" after "Which district?") | The waiting question is completed and run |
| Only a place, a year or both ("and in Ganjam?", "2023-24?", "last year?") | The last question is run again with that one thing changed. No search. If the last message had two parts, both are run again |
| Only another type of work, theme, scheme or status ("and for sanitation?", "only roads") | The same prepared question is run again with that one detail changed. No search |
| Only another breakdown ("GP wise", "show it block wise") | The same prepared question is run again, split that way. No search |
| The first message, with no joining word ("and", "also", "aur") | Goes straight to the engine |

**Step 3. Read.** Prompt 1 splits the message into parts and labels each one.

**Step 4. Tidy the labels (code).**
- Ignore any line that is not in the right form, or that uses words the officer did not type. If no line is left, treat the whole message as one new question.
- Drop an OTHER part ("ok", "thanks") when there is also a real question.
- If parts differ only by place, year, scheme or type of work, join them again and use the officer's own sentence. Most prepared questions can take several of these at once.
- There are two exceptions: Gram Panchayats, and tied or untied funds. The prepared questions take one of these at a time, so two of them stay as two parts.

**Step 5. Handle each part by its label.**

| Label | What happens |
|---|---|
| NEW | Work out the details (step 6), then go to the engine with the officer's own words |
| FOLLOW_UP | Work out the details, write a fresh question (Prompt 2), check it (step 7), then go to the engine |
| TABLE | Prompt 3 names the calculation and code runs it on the saved table. If the answer is NOT IN TABLE, treat the part as FOLLOW_UP |
| GO_BACK | Show the saved answer again. It becomes the latest question for follow-ups |
| WHY | Offer a button that opens the question in Research |
| OTHER | Short fixed reply |

Parts that do not depend on each other run at the same time. A part that leans on PART 1 waits for that answer.

**Step 6. Work out the details (code).** See **What carries over**.

**Step 7. Check the fresh question (code).**
- Replace [PLACE], [YEAR] and [ROW n] with the real values. If the model left out [PLACE] or [YEAR], add it at the end.
- Every place and year in the question must come from the officer's message or the saved conversation.
- Any scheme, theme or status in it must come from the officer's words or the earlier question.
- If a check fails, ask the model once more. If it fails again, or the model says UNCLEAR, ask the officer.

**Step 8. Ask the engine.** Send three things: the question, the place and year separately, and a neutral wording for the search ("How much was spent in a given district in a given year?"). The catalogue is written that way. With a real name in the search, examples that happen to mention Khordha pushed the right question off the shortlist. The neutral wording is used only when the question names a place. If the engine finds no place or year in the wording, it uses the ones sent. Afterwards, code checks that the answer really used them. If the matched question cannot filter by that place, Ask says so instead of quietly showing a wider answer.

**Step 9. Reply and save.** Each part gets its own answer, headed by the question it answers. If two parts turn out to be one prepared question ("receipts and payments of Itipur"), it is shown once. Anything carried over is shown beside it, with one tap to remove it. All parts of a message are saved together.

## What carries over

Code decides this, not the model. In published tests, small models often kept old details after the topic had changed.

| Detail | Rule |
|---|---|
| Place | Carried into follow-ups and new questions, unless the message names a place or says "whole state" |
| A smaller place inside it | Dropped when a larger place is named. "In Ganjam?" after a Khordha block question means all of Ganjam |
| Place, when the question compares places | Only wider places carry. "Which block spent the most?" after a Khordha question keeps Khordha. "Which district spent the most?" does not |
| Year | Carried in the same way, unless the message names one |
| "Last year" | The financial year before the current one, by today's date, whatever is on screen. See below |
| "Compare with Ganjam" | Ganjam is added to Khordha, not swapped for it |
| Scheme, theme, type of work, status | Carried only into a FOLLOW_UP, through the earlier question's wording. Never into a NEW question |
| "It", "that district", "the second one" | The name is read from the saved table, using the row the model points to. If the latest answer has only one row, use the latest answer that was a list |

### When a message is a new question

If Prompt 1 labels a part NEW, that part starts fresh. The earlier subject, scheme, theme, type of work, status and table are left behind. Only place and year stay, shown with one tap to remove. Later follow-ups lean on the new question. The officer can still return to an older question by naming it ("go back to the Khordha one").

After 30 minutes away, nothing carries over, not even place and year.

### "Last year" and "this year"

These follow the calendar, using India's date and a financial year that starts on 1 April. On 23 December 2026:

| Officer says | Means |
|---|---|
| "this year" | 2026-27 |
| "last year" | 2025-26 |
| "last two years" | 2024-25 and 2025-26 |

- If that year has no data, say so and offer the latest year that has some. Never swap the year silently.
- If the answer on screen is already for last year, say so and offer a button for the year before it.
- "The year before that" is different. It means the year before the one on screen.

**This changes how Ask works today, for ordinary questions too.** Ask now counts from the newest year in the data, not from today's date. The sample's plans end at 2025-26, so today "this year" gives 2025-26 and "last year" gives 2024-25. The rule is in `date_phrase.py`, and its tests must change with it. Test questions 1013 and 1016 say "last year", so their expected answers need checking.

## Worked example

| Officer says | Prompt 1 gives | Details from code | Question sent to the engine |
|---|---|---|---|
| How much was spent in Khordha in 2024-25? | (shortcut) | none | As typed |
| And the unspent amount? Also, how many works are completed? | FOLLOW_UP, Q1 and FOLLOW_UP, Q1 | Khordha, 2024-25 | What is the unspent amount in Khordha in 2024-25? / How many works are completed in Khordha in 2024-25? |
| Which district spent the most? | NEW | 2024-25 | As typed, with 2024-25 sent alongside |
| Which one spent the least? | TABLE, Q4 | none | None. Code finds the lowest in the saved table for Q4 |
| How many works did the first one complete? | FOLLOW_UP, Q4 | 2024-25, and row 1 of the table for Q4 | How many works did Ganjam complete in 2024-25? |

Each part gets its own number, so the second message is Q2 and Q3. Ganjam is only an illustration here, not a real result.

## Prompt 1: Read the message

**Sent with it:** the conversation, then the message, in this form.

```
Conversation so far:
Q1: How much was spent in Khordha in 2024-25?
Answer to Q1: one row. Columns: planned_cost, actual_expenditure
Q2: Which district spent the most in 2024-25?
Answer to Q2 (the last table shown): 9 rows. Columns: district_name, actual_expenditure, works
Rows: [ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha ... [ROW 9] Sundargarh

Officer's new message: how many works did it complete?
```

The rows show names only, never figures.

**Prompt:**

```
You read messages that government officers type to Ask, an assistant that answers questions about Gram Panchayat data in Odisha: plans, budgets, spending, works, sanctions, assets and sanitation.
Officers write in English, Odia, Hindi or a mix, often in short, incomplete phrases.

You get the conversation so far and the officer's new message. Do not answer it. Split it into parts and label each part.

Write one line for each part, exactly like this:
LABEL | LEANS ON | WORDS

LABEL is one of:
NEW - a full question that names its own subject and makes sense without the conversation.
FOLLOW_UP - a question that needs an earlier question, or its answer, to make sense.
TABLE - a total, ranking, sort or filter that can be worked out from the last table shown, using only its columns.
GO_BACK - the officer wants to see an earlier answer again.
WHY - asks for a reason or an explanation.
OTHER - a greeting, thanks, or something not about this data.

LEANS ON is the earlier question the part needs: Q1, Q2 and so on. Write PART 1 if it needs the answer to the first part of this same message. Write - for NEW and OTHER.

WORDS is the officer's own words for that part, copied exactly.

How to split:
1. Count the different things being asked for. Two things measured or two lists wanted means two parts, even in one sentence joined by "and".
2. Several places, years, schemes or types of work for the same thing are ONE part.
3. If the officer wants two things compared with each other, or one as a share of the other, that is ONE part.
4. If the second part says "it", "they" or "that one" and means the answer to the first part, it is FOLLOW_UP and leans on PART 1.

How to label:
5. If a part could lean on more than one question, choose the most recent one that fits.
6. "It" or "that one" followed by a new thing to find out is FOLLOW_UP, even if the table has a similar column.
7. If the last table does not have the column that is needed, the part is FOLLOW_UP, not TABLE.
8. Write at most 3 lines, and nothing else.

Examples, where Q1 was "How many toilets were built in Puri in 2023-24?":
Message: what about Balasore?
FOLLOW_UP | Q1 | what about Balasore?
Message: How many Gram Panchayats have a bank account?
NEW | - | How many Gram Panchayats have a bank account?
Message: Which block sanctioned the least in 2023-24 and how many assets does it have?
NEW | - | Which block sanctioned the least in 2023-24
FOLLOW_UP | PART 1 | how many assets does it have?
Message: Roads planned and drains repaired in Puri and Balasore
NEW | - | Roads planned in Puri and Balasore
NEW | - | drains repaired in Puri and Balasore
```

## Prompt 2: Write the fresh question

Used only for FOLLOW_UP parts. Code hides the place and year in the earlier question before sending it, so the model cannot copy an old one by mistake.

**Sent with it:**

```
Earlier question: Which district spent the most in [YEAR]?
Its answer listed: [ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha
Officer's new words: how many works did it complete?
```

**Prompt:**

```
You turn an officer's short follow-up into one complete question about Gram Panchayat data in Odisha.

The officer has already been given the answer to the earlier question. They now want something different. Never ask the earlier question again.

A follow-up that starts with "and", "aur" or "what about" means: the same question, with one thing REPLACED by the new words. It does not mean both.

Write ONE question, in simple English, that someone who has not seen the conversation would understand.

Rules:
1. Find what the new words replace in the earlier question. Take the old words out and put the new ones in. Keep the rest, including any scheme, theme or type of work.
2. If the new words ask for a different thing altogether, ask only for that. When "it", "its" or "there" stands for a place, ask about that place only: leave out the scheme, theme, type of work or status of the earlier question.
3. Keep the officer's own word for what is measured. Spent, sanctioned, planned and approved are different things. Never swap one for another.
4. [PLACE] and [YEAR] stand for the place and year. Keep them as they are, and never write a year yourself.
5. If the new words point at something the earlier answer listed ("it", "that district", "the second one"), write its tag, such as [ROW 1], in place of [PLACE].
6. "List them" and "which ones" ask for the works or places themselves, not how many there are. "GP wise" or "block wise" adds only those words to the earlier question.
7. Write only the question. If you cannot tell what the officer means, write only: UNCLEAR

Examples:
Earlier question: How many rural roads were planned in [PLACE] in [YEAR]?
New words: and drains?
How many drains were planned in [PLACE] in [YEAR]?

Earlier question: Which block has the most toilets in [YEAR]?
New words: aur sabse kam?
Which block has the fewest toilets in [YEAR]?

Earlier question: What share of approved works in [PLACE] had started by [YEAR]?
New words: and the number approved?
How many works were approved in [PLACE] in [YEAR]?

Earlier question: Which block has the most toilets under repair in [YEAR]?
Its answer listed: [ROW 1] Soro
New words: how much did it spend?
How much did [ROW 1] spend in [YEAR]?

Earlier question: How many drains were repaired in [PLACE] in [YEAR]?
New words: list them
Which drains were repaired in [PLACE] in [YEAR]?
```

## Prompt 3: Pick the calculation

Used only for TABLE parts.

**Sent with it:**

```
Columns: district_name (name), actual_expenditure (number), works (number)
Rows: 9
Officer's words: which one has the fewest works?
```

**Prompt:**

```
An officer is looking at a table and wants something worked out from it. Say which calculation to run. Do not work it out yourself.

Write ONE line, exactly like this:
CALCULATION | COLUMN | DETAIL

CALCULATION is one of:
sum, average, median, highest, lowest, count
top or bottom - DETAIL is how many rows
sort - DETAIL is asc or desc
share - one row's share of the total; DETAIL is the row's name
keep - show only some rows; DETAIL is the test, such as > 100 or = Puri

COLUMN is the column the officer means, copied exactly from the list. If the officer does not say which column, write - and the usual one will be used.
Write - for DETAIL if it is not needed.

If none of the columns measures what the officer asks about, write only: NOT IN TABLE
Planned, sanctioned, approved, spent, ongoing and completed are all different things. A column for one of them can never answer a question about another.

Examples, where the columns are block_name, toilets, approved_cost:
total? gives: sum | - | -
which has the highest cost? gives: highest | approved_cost | -
top 5 gives: top | - | 5
which has the most roads? gives: NOT IN TABLE
which had the highest sanctioned cost? gives: NOT IN TABLE
```

## Model calls per message

These come on top of the engine's own calls. Today's follow-up step, which this replaces, already makes one call on every typed message after the first answer.

| Message | Extra calls |
|---|---|
| Shortcut | 0 |
| New question | 1 (Read) |
| Follow-up | 2 (Read, Write) |
| Question about the table | 2 (Read, Pick), and no engine call |

A message with several parts makes one Write or Pick call for each part that needs it, at the same time where possible.

## If a model call fails

- **Read fails or times out:** treat the message as one new question, as typed. The place and year still carry over and are shown.
- **Write fails:** join the earlier question and the officer's words, as Ask does today.
- **Pick fails:** ask the officer which column they mean.

## What gets saved

One small table, with one row for each part of each message.

| Saved | Example |
|---|---|
| Conversation, message number, part number, time | conversation 8f2…, message 2, part 1 |
| What the officer typed | "And the unspent amount? Also…" |
| Label, and the question it leaned on | FOLLOW_UP, Q1 |
| Fresh question | What is the unspent amount in Khordha in 2024-25? |
| Prepared question matched, with place, year and other filters | EXP-004; Khordha; 2024-25 |
| Result table, with its columns | All rows, up to 1,000. Beyond that, the question is run again when needed |
| Calculated answer, if any | Lowest works: Puri |
| State | Answered, refused, or waiting for a reply |

It needs a database Ask can write to. The sample data file is opened for reading only, so the table should live elsewhere.

## Trial

Gemma 4 31B through OpenRouter (host: Crusoe), temperature 0. Each message was run three times, with the same pass or fail every time.

| Prompt | All messages right | Right among the 30 unseen messages | Typical time |
|---|---|---|---|
| 1. Read | 45 of 49 | 11 of 13 | 0.7 s |
| 2. Write | 28 of 29 | 8 of 8 | 0.6 s |
| 3. Pick | 26 of 26 | 9 of 9 | 0.6 s |

"Unseen" means the third set, written together with the last corrections to the prompts. The prompts were not changed after it was run.

**What it still gets wrong:**
1. It splits "water and sanitation" into two questions. Step 4 joins them again. It also splits "tied and untied", which is what the engine needs anyway.
2. It labels "ok." as a separate part. Step 4 drops it.
3. It once labelled "Also, how many works are completed?" as NEW instead of FOLLOW_UP. The place and year carry over either way.
4. Given only "Bhubaneswar block ru?", the Write prompt repeats the place name. Once the place-or-year shortcut is widened, that message will not reach the prompt.

**Limits:** the messages were written for this trial, not taken from officers. Only 11 of the 104 were in Hindi or Odia (all in Roman letters), and none were in Odia script. The trial tested the prompts alone. It did not test the code steps, or whether the engine then finds the right prepared question.

The test messages, script and replies are in `handoffs/ASK_ORCHESTRATOR_trial/`.

## Test on 40 conversations

195 messages, each checked against the expected question, place, year and other details. The same messages were run with the switch off and on.

| | Off | On |
|---|---|---|
| Messages right | 43 of 195 | 152 of 195 |
| First messages | 23 of 40 | 31 of 40 |
| Later messages | 20 of 155 | 121 of 155 |
| Whole conversations right | 1 of 40 | 20 of 40 |
| Typical time per message | 3.6 s | 3.0 s |

- **Cost and time are about the same with the switch on or off.** The bills were $1.06 off and $0.45 on, but the "on" run came last, when OpenAI already had most of the text in its cache and charged a tenth for it. Without that discount both would cost about $1.00 to $1.10. The cache may also explain part of the time difference: the first "on" run took 4.1 s per message.
- Almost all of the cost is the engine's own calls to gpt-5.4-mini (choosing the prepared question and reading details). The orchestrator's Gemma calls cost 2 cents a run.
- A run varies by a few messages either way, because the engine does not always choose the same prepared question. The run before this one gave 153.
- The faults found in earlier runs were fixed and the same conversations run again. So the "on" score is on messages the code has been corrected against. New conversations will score lower.
- After the final run, one more rule was corrected (the place in force is always the latest one). Twelve conversations were run again: 49 of 62 right, against 48 before.
- Read by eye, 11 of the 43 misses gave the right figures through a prepared question the checker did not expect. Of the other 32, 27 come from the engine and 5 from the orchestrator.
- 314 ordinary questions (`WP6_eval1_questions.json`) went through the reading step. None was split or misread. They were not run through the engine with the switch on.

**What the orchestrator still gets wrong:**
1. "Which GPs are these in the first one?" It does not work out that "these" means the abandoned works in the table.
2. "Only the bins, in Ganjam" sometimes loses "money spent".
3. A full question asked in passing ("Which activities have the highest expenditure?") is sometimes taken as a follow-up and keeps the earlier scheme. The scheme is shown in the answer.

**What the engine gets wrong (switch on or off):**
1. "How many activities got administrative approval in Barpali block in 2024-25?" gives 0. The right figure is 29. The engine adds the status filter "Activity Approved" by itself. "Waiting for administrative approval" has the same fault. The live service runs the same code.
2. "Which block has the most abandoned works?" and "which district…?" often find no match, or are answered by Gram Panchayat.
3. Two types of work in one question ("roads and drinking water"): only one is used.

The runner and its results are in `eval/conversations/` in the local copy (`run.py`, `results/`).

## What changes in Ask

| Piece | Today | Change |
|---|---|---|
| Deciding what a message means | Inside one long function (`query_endpoint` in `Ask/main.py`) | Moves to a new orchestrator file |
| Follow-up prompt (`followup_classifier.py`) | One large prompt, still describing Andhra Pradesh | Replaced by prompts 1 and 3 |
| Memory (`context_store.py`) | Held in the running program, one current answer | Saved table, several parts per message |
| Replies to a waiting question (`pending_resolver.py`) | Works, but the question is dropped after one other message | Kept. A short reply answers it only if it comes straight after. Later, the officer has to name it |
| Place-or-year shortcut (`fragment_reroute.py`) | Misses "2023-24?" and Hindi or Odia joining words | Widened |
| "Last year" and "this year" (`date_phrase.py`) | Counted from the newest year in the data | Counted from today's date |
| Place, year and subject readers | Work | Reused for the checks |
| Calculations (`operations.py`) | Work | Reused, and results are now saved |
| Engine (`route` in `router.py`) | Takes the question text and calendar dates | Also accepts a place, a financial year and a neutral search wording sent alongside |
| Ask page | One answer per message | Shows several answers per message |

## Order of building

1. Write about 40 test conversations. **Done** and accepted by the user on 23 December ("let's just test as is"). Two in Odia are parked.
2. Build the saved table and the orchestrator, behind an on/off switch. **Done.** Set `ASK_ORCHESTRATOR=1` and `OPENROUTER_API_KEY` to turn it on.
3. Run the test conversations with the switch off and on, and compare. **Done**, see above.
4. Run the project's marked single questions with the switch off and on, to be sure they do not get worse. Two of them say "last year" and need new expected years under ruling 3: G1013 (now 2025-26) and G1016 (now 2025-26).
5. Change the page to show several answers for one message.
6. Switch on. The live service needs `OPENROUTER_API_KEY` and a place to keep the conversations file.

## Settled

Ruled by the user on 22 and 23 December 2026:

1. Conversations are saved in a small separate table, with the answers.
2. Place and year carry over, into new questions too, and are shown with one tap to remove.
3. "Last year" means the year before the current actual year, not the year before the one on screen.
4. Up to three parts, each with its own table and no combined summary.
5. After a two-part answer, "and in Ganjam?" applies to both parts.
6. If one part is clear and another is not, answer the clear one and ask about the other.
7. Saved conversations are kept with no end date for now.
8. A conversation starts fresh after 30 minutes without a message, and also when the message looks like a new question.
9. Gemma 4 31B runs these three prompts. The rest of Ask stays on its current model.
10. A new question drops everything from the earlier one except place and year. This is how rulings 2 and 8 fit together.
11. "This year" follows the calendar in the same way as "last year", in ordinary questions as well as follow-ups. If that year has no data, or is already on screen, Ask says so and offers another year.

**Follows from ruling 11, not discussed separately:** "last two years" means the two financial years before the current one.

**Rules added while writing the test conversations, accepted on 23 December:**

12. "The year before that" means the year before the one on screen (C05).
13. "The second one" points at the latest list, even if a one-line answer came in between (C13). A ranking worked out from a table counts as a list (C17).
14. If the officer ignores a question from Ask and asks something else, a short reply such as "2025-26" belongs to the newer question (C33).
15. The place that carries over is the one in the latest answer, even if it came from a row of a table (C40).
