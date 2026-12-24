# Ask orchestrator: how it works, and the prompts

**Parked on 24 December 2026 (user): saved, not in use.** Ask keeps working as it does today, without it.

Built on 23 December 2026 behind an on/off switch, and rewritten on 24 December so that the model decides what the officer means and code only carries it out (ruling 16). With the real engine, 43 of 111 messages in the hardest test set came out right, and about 48 when read by eye (see **The fifth set with the real engine**). Scores with a stand-in for the engine are much higher (75% on the same set), and too kind. It is not switched on and not on the live service. The code is saved on its own branch and is not merged. The code is in `C:\dev\odisha-ask-orch` (branch `ask-orchestrator`), in `Ask/orchestrator/`. Results with the real engine are under **Test on 40 conversations**; they are from the 23 December version.

Odia is left out for now (user, 23 December). Hindi in Roman letters stays.

## What it does

It sits between the officer and the Ask engine. For each message it:

1. works out how many questions the officer is asking,
2. works out which of them lean on something earlier,
3. fetches the missing pieces from the saved conversation,
4. sends the engine a complete question for each part, and
5. saves the questions and the answers.

**Main rule: the model decides what the officer means; code carries it out.** The model says how many questions there are, what each one leans on, and which place, year, row, calculation and column is meant. Code looks those up, runs the engine, does the arithmetic and saves the results. Code never replaces the model's choice with its own reading of the officer's words. The model never sees a figure from an answer.

## The steps

**Step 1. Load the conversation.** Up to 12 earlier questions, with their answers for the last two messages and the last three tables, and any question Ask is still waiting on. If the officer has been away for more than 30 minutes, load nothing and start fresh. The old conversation stays saved.

**Step 2. A tapped button** is text that Ask wrote itself, so it is looked up without a model call. Everything else goes to Prompt 1.

**Step 3. Read (Prompt 1).** The model splits the message into parts, labels each one and says which earlier question it leans on.

**Step 4. Handle each part by its label.**

| Label | What happens |
|---|---|
| NEW | Prompt 2 says which place and year count, then the officer's own words go to the engine. A first message with one place and one year skips Prompt 2 |
| FOLLOW_UP | Prompt 2 writes the complete question, the place, the year, and whether to compare with the ones on screen |
| TABLE | Prompt 3 names the calculation and the column, and code works it out from the saved table. If the table cannot give it, Prompt 1 reads the message once more, knowing that |
| GO_BACK | Show the saved answer again. It becomes the latest question for follow-ups |
| REPLY | Offered only while Ask is waiting for an answer. Prompt 2 fills in the waiting question |
| WHY | Offer a button that opens the question in Research |
| OTHER | Short fixed reply |

Parts that do not depend on each other run at the same time. A part that leans on PART 1 waits for that answer.

**Step 5. Check that it can be carried out (code).** Each check is about a fact, not about meaning:
- Does the place, the year, the row or the column exist?
- Is a place that stands in the question also on the PLACE line?
- Does the question name a scheme, theme or status that nobody mentioned?
- Are the lines in the right form, and in the officer's own words?

If a check fails, the model is told what is wrong and tries once more. If it fails again, or the model says UNCLEAR, Ask asks the officer.

**Step 6. Ask the engine.** If only the place or the year changed, the same prepared question is run again, with no search. Otherwise three things are sent: the question, the place and year separately, and a neutral wording for the search ("How much was spent in a given district in a given year?"). The catalogue is written that way. With a real name in the search, examples that happen to mention Khordha pushed the right question off the shortlist.

**Step 7. Reply and save.** Each part gets its own answer, headed by the question it answers. If two parts turn out to be one prepared question ("receipts and payments of Itipur"), it is shown once. Anything carried over is shown beside it, with one tap to remove it. All parts of a message are saved together.

## What carries over

The model says SAME, or names something else. Code tells it the place and year in force, the rows of the latest list, and the places used before.

| Detail | Rule given to the model |
|---|---|
| Place and year | SAME, unless the officer names or points at another one. A new one replaces the old one, also after "also" or "too" |
| Which place is in force | The one in the latest answer. Two questions asked together each keep their own |
| Side by side | A separate line, COMPARE. It is NO unless the officer asks to compare or to add a place |
| "Last year" | The model writes LAST YEAR; code turns it into a year by today's date. See below |
| "It", "the second one", "the one for roads" | The model writes the row, such as [ROW 2]; code reads the name from the saved table |
| Scheme, theme, type of work, status | Kept in a FOLLOW_UP. Left behind when the officer asks for something else altogether |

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

| Officer says | Prompt 1 gives | Prompt 2 or 3 gives | Question sent to the engine |
|---|---|---|---|
| How much was spent in Khordha in 2024-25? | NEW | not needed | As typed |
| And the unspent amount? Also, how many works are completed? | FOLLOW_UP, Q1 and FOLLOW_UP, Q1 | Place SAME, year SAME, for both | What is the unspent amount in Khordha in 2024-25? / How many works are completed in Khordha in 2024-25? |
| Which district spent the most? | NEW | Place WHOLE STATE, year SAME | As typed, with 2024-25 sent alongside |
| Which one spent the least? | TABLE, Q4 | lowest, actual_expenditure | None. Code finds the lowest in the saved table for Q4 |
| How many works did the first one complete? | FOLLOW_UP, Q4 | Place [ROW 1], year SAME | How many works did Ganjam complete in 2024-25? |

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
FOLLOW_UP - a question that needs an earlier question, or its answer, to make sense, even if there is none yet.
TABLE - a total, average, share (one row as a % of the total), ranking, sort or filter that can be worked out from a table already shown, using only its rows and columns.
GO_BACK - the officer only wants to see an earlier answer again, and asks nothing else.
WHY - the officer says "why" or asks for the reason. Asking who, which, when or how much, or to check something, is FOLLOW_UP.
OTHER - a greeting, thanks, a remark that asks for nothing, or something not about this data. Words that name a place, a year or a type of work are never OTHER.

LEANS ON is the earlier question the part needs: Q1, Q2 and so on. For TABLE it is the question whose table has all the rows that are needed. Write PART 1 if it needs the answer to the first part of this same message. Write - for NEW and OTHER.

WORDS is the officer's own words for that part, copied exactly.

How to split:
1. Count the different things being asked for. Two things measured or two lists wanted means two parts, even in one sentence joined by "and".
2. Several places, years, schemes or types of work for the same thing are ONE part.
3. If the officer wants two things compared with each other, or one as a share of the other, that is ONE part, also when it comes in two pieces ("and how does that compare with ...").
4. If the second part says "it", "they" or "that one" and means the answer to the first part, it is FOLLOW_UP and leans on PART 1.
5. One question given in several short pieces is ONE part. Pieces that only say where, when, which row or how to show it are not questions.

How to label:
6. If a part could lean on more than one question, choose the most recent one that fits. When the officer goes on to another row of a list ("and sl 4", "the last one?"), that is the question marked "about [ROW ...]", not the list itself.
7. "It" or "that one" followed by a new thing to find out is FOLLOW_UP, even if the table has a similar column.
8. If no table shown has the column, the places, the years or the kind of rows (districts, works, sectors) that are needed, the part is not TABLE.
9. A change to the question before is FOLLOW_UP, even without a question word: another place, year or measure, one left out, one added. A change to something worked out from a table is TABLE.
10. Leave out remarks that ask for nothing, such as "I think it was about 6 lakh", "0??", "back to the table" or "the first table was right".
11. Only when the conversation says that several questions were asked together in the last message, and the officer now gives just another place, year or type of work for them, or says "both" or "the same": write one line for each of them, with the same words.
12. Write at most 3 lines, and nothing else.

Examples, where Q1 was "How many toilets were built in Puri in 2023-24?":
Message: what about Balasore?
FOLLOW_UP | Q1 | what about Balasore?
Message: How many Gram Panchayats have a bank account?
NEW | - | How many Gram Panchayats have a bank account?
Message: Which block sanctioned the least in 2023-24 and how many assets does it have?
NEW | - | Which block sanctioned the least in 2023-24
FOLLOW_UP | PART 1 | how many assets does it have?
Message: i remember it was less last time. and in Balasore?
FOLLOW_UP | Q1 | and in Balasore?
Message: drains also, block wise pls, and take 2022-23
FOLLOW_UP | Q1 | drains also, block wise pls, and take 2022-23
Message: Which blocks have the most drains?
NEW | - | Which blocks have the most drains?

After that, where Q2 is that list and Q3 is "How much did Soro block spend? (about [ROW 1] of Q2)":
Message: and the next one?
FOLLOW_UP | Q3 | and the next one?
Message: the third one, how many toilets were built there
FOLLOW_UP | Q2 | the third one, how many toilets were built there
Message: which has the least?
TABLE | Q2 | which has the least?

With no earlier questions:
Message: same for Puri
FOLLOW_UP | - | same for Puri

Message: What is the average cost of a drain in Puri and how does it compare with Balasore?
NEW | - | What is the average cost of a drain in Puri and how does it compare with Balasore?

Message: Roads planned and drains repaired in Puri and Balasore
NEW | - | Roads planned in Puri and Balasore
NEW | - | drains repaired in Puri and Balasore

After that, where those two are Q2 and Q3 and "Q2 and Q3 were asked together":
Message: and in Gajapati?
FOLLOW_UP | Q2 | and in Gajapati?
FOLLOW_UP | Q3 | and in Gajapati?
Message: only the drains, for Gajapati
FOLLOW_UP | Q3 | only the drains, for Gajapati
```

**Added only while Ask is waiting for a reply:**

```
Ask has just asked the officer: "{asked}"
If the new message answers that, write one line only, for the whole message, whatever else it adds:
REPLY | - | WORDS
If it does not answer it, use the other labels.
```

## Prompt 2: Write the fresh question

Used for FOLLOW_UP parts, for replies to a question from Ask, and for a NEW question once a place and year are in force (then only its PLACE and YEAR lines count, and the officer's own words go to the engine). Code hides the place and year in the earlier question before sending it, so the model cannot copy an old one by mistake.

**Sent with it:**

```
Earlier question: Which district spent the most in [YEAR]?
Its answer listed: [ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha
Officer's new words: how many works did it complete?
```

**Prompt:**

```
An officer is talking to Ask, an assistant that answers questions about Gram Panchayat data in Odisha. Say which question the officer wants answered now, for which place and for which year. Do not answer it.

Write four lines, exactly like this:
QUESTION: one complete question in simple English
PLACE: the place it is about
YEAR: the year it is about
COMPARE: NO, WITH PLACE NOW or WITH YEAR NOW

QUESTION
1. Someone who has not seen the conversation must understand it.
2. "And", "aur" or "what about" means the earlier question with one thing REPLACED by the new words. Take the old words out and put the new ones in. Keep the rest, including any scheme, theme or type of work. When "it", "that" or "those" stands for works, name those works again.
3. If only the place or the year changes, copy the earlier question as it is.
4. If the new words ask for a different thing altogether, ask only for that. When "it", "its" or "there" stands for a place, leave out the scheme, theme, type of work or status of the earlier question.
5. Keep the officer's own word for what is measured. Spent, sanctioned, planned and approved are different things. Never swap one for another.
6. Write [PLACE] and [YEAR] in the question where the place and the year go. Never write a year or the name of a place there. A question about which place comes first says "which district" or "which block", not "which [PLACE]".
7. "List them" and "which ones" ask for the works or places themselves, not how many there are. "GP wise", "block wise" or "do its blocks differ" adds only "in each GP" or "in each block" to the earlier question.
8. If the officer points at a work, a scheme or a theme in the list, write its tag in the question, such as [ROW 1].
9. SC and ST are Scheduled Castes and Scheduled Tribes. "Nos" is the number. "Balance" is what is left over from the earlier question: not started, not approved or not spent.
10. Only if no question can be made from the officer's words, write: UNCLEAR

PLACE is one of these:
SAME - the officer does not name or point at another place
the name, whenever the officer gives one, with "block" or "GP" only if the officer said it: Soro block. "Full Puri" is Puri. "Village level" and "panchayat" mean GP.
the tag of a place in the list: [ROW 2] or [OLD 2]. If the officer points at several, write them all: [ROW 1], [ROW 3]
the place in "Its answer", when the officer says "it", "there" or "that one" about it. A question such as "which block has the least" has its answer on top of the list: [ROW 1].
a place from "Places before that", only if the officer goes back to it
WHOLE STATE - all of Odisha, when no district, block or GP is named, and when the officer asks which district comes first
UNCLEAR - the officer means another place but does not say which one, such as "the block beside it"
Never write the place now next to a new one. If the officer takes one out, write only the ones left.

YEAR is one of these:
SAME - the officer does not mention another year, also when no year is known yet
LAST YEAR, THIS YEAR, LAST 2 YEARS - when the officer says it that way, in any language: "pichle saal" is LAST YEAR
YEAR BEFORE, YEAR AFTER - counted from the year now: "the year before that"
the year in figures, whenever the officer gives it: 2022-23. If the officer gives several, write them all: 2021-22, 2022-23
ALL YEARS - only when the officer asks for all years or year by year, and gives none in figures
Never write the year now next to a new one.

COMPARE is one of these:
NO - the usual case. Also when the officer says "also", "too", "both" or "bhi": the place and year now have been answered already, so only the new one is needed. Also for "the same comparison for ...": the earlier question already says what is compared. Also when the officer corrects a place or a year.
WITH PLACE NOW - the officer wants the new place and the one now side by side: "compare it with", "against", "which of them is more", "add Balasore"
WITH YEAR NOW - the same, for the new year and the one now

Examples:
Earlier question: How many rural roads were planned in [PLACE] in [YEAR]?
Place now: Puri. Year now: 2023-24
Officer's words: and drains?
QUESTION: How many drains were planned in [PLACE] in [YEAR]?
PLACE: SAME
YEAR: SAME
COMPARE: NO

Earlier question: How many drains were planned in [PLACE] in [YEAR]?
Place now: Puri. Year now: 2023-24
Officer's words: how much money went into that
QUESTION: How much money was spent on drains in [PLACE] in [YEAR]?
PLACE: SAME
YEAR: SAME
COMPARE: NO

Earlier question: How many drains were repaired in [PLACE] in [YEAR]?
Place now: Puri. Year now: 2023-24
Officer's words: Balasore also, and take the year before
QUESTION: How many drains were repaired in [PLACE] in [YEAR]?
PLACE: Balasore
YEAR: YEAR BEFORE
COMPARE: NO

Earlier question: How many drains were repaired in [PLACE] in [YEAR]?
Place now: Puri. Year now: 2023-24
Officer's words: set it against Balasore, 2022-23 this time
QUESTION: How many drains were repaired in [PLACE] in [YEAR]?
PLACE: Balasore
YEAR: 2022-23
COMPARE: WITH PLACE NOW

Earlier question: Which block has the most toilets under repair in [PLACE] in [YEAR]?
Place now: Puri. Year now: 2023-24
List: [ROW 1] Soro block, [ROW 2] Nimapara block, [ROW 3] Gop block
Officer's words: how much did the second one spend?
QUESTION: How much did [PLACE] spend in [YEAR]?
PLACE: [ROW 2]
YEAR: SAME
COMPARE: NO

Earlier question: How much did [PLACE] spend in [YEAR]?
Place now: Nimapara block. Year now: 2023-24
List: [ROW 1] Soro block, [ROW 2] Nimapara block, [ROW 3] Gop block
The officer last asked about [ROW 2]
Officer's words: the next one also
QUESTION: How much did [PLACE] spend in [YEAR]?
PLACE: [ROW 3]
YEAR: SAME
COMPARE: NO

Earlier question: What share of approved works in [PLACE] had started by [YEAR]?
Place now: Puri. Year now: 2023-24
Officer's words: and the number approved in the state
QUESTION: How many works were approved in [PLACE] in [YEAR]?
PLACE: WHOLE STATE
YEAR: SAME
COMPARE: NO
```

## Prompt 3: Pick the calculation

Used only for TABLE parts. The model only names the calculation. The existing tool (`operations.py`) does the arithmetic. "change" and "different" were added on 24 December; "change" runs only on a table with one row for each year.

**Sent with it:**

```
The table was made for: Which district spent the most in 2024-25?
Columns: district_name (name), actual_expenditure (number), works (number)
Rows: 9
Officer's words: which one has the fewest works?
```

**Prompt:**

```
An officer is looking at a table and wants something worked out from it. Say which calculation to run. Do not work it out yourself.

Write two lines, exactly like this:
ABOUT | the column that answers the question the table was made for
DO | CALCULATION | COLUMN | DETAIL

CALCULATION is one of:
sum, average, median, highest, lowest, count
change - how much a column went up or down from the first year in the table to the last
different - how many different names a column has
top or bottom - DETAIL is how many rows
sort - DETAIL is desc for highest first, which is the usual way, or asc for lowest first
share - one row's share of the total; DETAIL is the row's name
keep - show only some rows; DETAIL is the test, such as > 100 or = Puri

COLUMN is the column the officer means, copied exactly from the list. If the officer does not name one, it is the ABOUT column, or the column of "Just worked out". "Percentage wise" means a column marked percentage. If the officer only names another column ("and by cost?"), repeat the calculation of "Just worked out" for that column.
Write - for DETAIL if it is not needed.

Write only NOT IN TABLE
- if none of the columns measures what the officer asks about
- if the rows are another kind of thing: sectors, when the officer asks about districts or works
- if the officer asks about more places than the table was made for, such as the whole state
- if the officer names a place or a year that has no row
Planned, sanctioned, approved, spent, ongoing and completed are all different things. A column for one of them can never answer a question about another.

Examples, where the table was made for "How many toilets does each block have?" and the columns are block_name (name), toilets (number), approved_cost (number), pct_built (percentage):
total?
ABOUT | toilets
DO | sum | toilets | -
which has the highest cost?
ABOUT | toilets
DO | highest | approved_cost | -
top 5
ABOUT | toilets
DO | top | toilets | 5
how many different blocks?
ABOUT | toilets
DO | different | block_name | -
which has the most roads?
NOT IN TABLE
which had the highest sanctioned cost?
NOT IN TABLE
which GP is the lowest?
NOT IN TABLE
list the costliest works there
NOT IN TABLE
```

**Added only when the table is part of a longer one:**

```
The table has {part_of}. Write one more line:
ROWS | THESE - the officer means only the rows shown here
ROWS | ALL - the officer means all of them, also the ones not shown ("full", "in all", "of every ...")
```

## Model calls per message

These come on top of the engine's own calls. Today's follow-up step, which this replaces, already makes one call on every typed message after the first answer.

| Message | Calls |
|---|---|
| A tapped button | 0 |
| First question, one place and one year | 1 (Read) |
| New question later on, or a follow-up | 2 (Read, Write) |
| Question about the table | 2 (Read, Pick), and no engine call |
| Something had to be sent back | 1 more. This happened in about 1 message in 25 |

Typically 1.7 seconds a message for the orchestrator alone, against 1.6 before the rewrite. A message with several parts makes one Write or Pick call for each part, at the same time where possible. A run of 111 messages costs about 3 cents.

## If a model call fails

- **Read fails or times out:** treat the message as one new question, as typed. The place and year still carry over and are shown.
- **Write fails:** use the officer's words as typed, with the same place and year.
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

## Trial of the first prompts, 23 December

These are the first versions of the prompts, tested on their own. They have changed since. For how the whole thing does now, see **Tests on unseen conversations**.

Gemma 4 31B through OpenRouter (host: Crusoe), temperature 0. Each message was run three times, with the same pass or fail every time.

| Prompt | All messages right | Right among the 30 unseen messages | Typical time |
|---|---|---|---|
| 1. Read | 45 of 49 | 11 of 13 | 0.7 s |
| 2. Write | 28 of 29 | 8 of 8 | 0.6 s |
| 3. Pick | 26 of 26 | 9 of 9 | 0.6 s |

"Unseen" means the third set, written together with the last corrections to the prompts. The prompts were not changed after it was run.

**What the first prompts got wrong:**
1. It splits "water and sanitation" into two questions. It also splits "tied and untied", which is what the engine needs anyway.
2. It labels "ok." as a separate part.
3. It once labelled "Also, how many works are completed?" as NEW instead of FOLLOW_UP. The place and year carry over either way.
4. Given only "Bhubaneswar block ru?", the Write prompt repeats the place name.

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

**What the orchestrator got wrong in that run:**
1. "Which GPs are these in the first one?" It does not work out that "these" means the abandoned works in the table.
2. "Only the bins, in Ganjam" sometimes loses "money spent".
3. A full question asked in passing ("Which activities have the highest expenditure?") is sometimes taken as a follow-up and keeps the earlier scheme. The scheme is shown in the answer.

**What the engine gets wrong (switch on or off):**
1. "How many activities got administrative approval in Barpali block in 2024-25?" gives 0. The right figure is 29. The engine adds the status filter "Activity Approved" by itself. "Waiting for administrative approval" has the same fault. The live service runs the same code.
2. "Which block has the most abandoned works?" and "which district…?" often find no match, or are answered by Gram Panchayat.
3. Two types of work in one question ("roads and drinking water"): only one is used.

The runner and its results are in `eval/conversations/` in the local copy (`run.py`, `results/`).

## Tests on unseen conversations

Run on 24 December. An agent that had not seen the orchestrator's code wrote four new sets of conversations. The engine was replaced by a stand-in that already knows the right prepared question, so these scores are for the orchestrator alone. **They are too high for both versions:** the stand-in hands over the right prepared question even when the orchestrator worded its question badly. Use them to compare versions, not to say how good Ask is.

**The fair comparison is the fifth set.** Both versions were frozen before it was run, and each was run three times.

| Fifth set, 111 messages | Three runs | Average |
|---|---|---|
| Old version (code decides) | 75, 77, 76 | 68% |
| New version (model decides) | 85, 81, 82 | 75% |

The new version showed 16 to 20 wrong or extra answers a run, the old one 23 to 25. In the other misses Ask asked something back or gave no answer.

**The 26 misses of the new version's first run:**

| Where | Misses | What went wrong |
|---|---|---|
| Engine | 6 | It asks "Did you mean the Education focus area?" about schools, anganwadis and finished works. The old version gets the same |
| Follow from an earlier miss | 7 | |
| Debatable | 2 | "What does unmapped theme mean?", which Ask has no way to answer, and "What is the position?" |
| Prompt 1, Read | 5 | Chopped a request in pieces, took a hint for small talk, or leaned on the wrong question |
| Prompt 2, Write | 3 | Guessed "the district next to it"; left Cuttack inside the question; read "pichle saal" as the year before the one on screen |
| What the model was shown | 1 | The list had GP names but not the theme beside each one |
| Code | 2 | A check added that morning told the model that two questions "were not asked together". The model had been right both times. The check is gone |

Some of these were then fixed (the check, the missing themes, "pichle saal", Cuttack), so later scores on the fifth set are no longer a fair test.

**One caution:** the agent's report quoted about 24 of the 111 messages before the runs. Nothing was changed after reading it, and both versions were already frozen.

**All five sets.** The old version had been corrected against the first three sets, and the new one was built with the first four in view.

| Set | Messages | Old version, first try | Old version, last | New version, last |
|---|---|---|---|---|
| First | 195 | - | 195 | 192 |
| Second | 130 | 100 | 127 | 124 |
| Third | 112 | 83 | 112 | 107 |
| Fourth | 108 | 77 | 77 to 79 | 95 |
| Fifth | 111 | 75 to 77 | 75 to 77 | 92 |

A run varies by about 4 messages either way.

**What it still gets wrong:**
1. Prompt 1 chops one request into pieces ("the first one now, in which GPs are its pits"). The officer sees an extra table next to the right one.
2. "Next after that?" following a calculation is looked up instead of read from the table.
3. A name that is both a block and a GP is asked about, even when the officer hints at one ("the bigger one").

**Learned:**
1. Fixing phrases one at a time in code hardly helps new conversations. Fixing a prompt, or what the model is shown, helps several at once.
2. A plain question works better than a rule. The model kept adding the new year to the old one, until COMPARE became a line of its own that it has to fill in.
3. Even a sensible-looking check in code can overrule a right reading. Checks should be about facts (does this row exist?), never about meaning.
4. The first prompt is sensitive. Test every change to it on all the sets. Having the model count the questions first was tried and did not help.
5. OpenRouter was sending many Gemma calls to servers with cut-down (4-bit) copies. These are now barred, with Parasail first.

## The fifth set with the real engine

Run once on 24 December, with the final version and the real engine. The set had already been seen by then, but only with the stand-in.

| | |
|---|---|
| Messages right, by the marker | 43 of 111 (39%) |
| Right or acceptable when read by eye | 48 of 111 |
| First messages of a conversation | 11 of 20 |
| Typical time per message | 5.4 s, with 10 conversations running at once |
| Cost | $0.68 OpenAI and $0.03 Gemma |

**Where the 68 misses come from** (read one by one; the split is a judgement):

| Cause | Direct | Follow from it | Total |
|---|---|---|---|
| Engine | 20 | 13 | 33 |
| Orchestrator | 16 | 14 | 30 |
| Acceptable answer that the marker rejected | | | 5 |

**Engine, 20 direct:**
- 9 times it found no match for a complete question, such as "What was the spent amount in Kalimela block in 2024-25?" (V02.1, V02.2, V02.4, V06.2, V08.2, V14.1, V14.2, V16.1, V18.3).
- 5 times it added a status filter that nobody asked for (V05.2, V05.5, V15.2, V15.3, V18.2). The approved amount of Kalimela block came out as 0 instead of 33,46,250.
- 6 times it chose the wrong prepared question or detail (V06.1, V06.3, V06.5, V08.3, V09.1, V20.1). The average cost of an anganwadi came out as 58,353 instead of 1,13,488.

**Orchestrator, 30 with what follows:**
- 10: a word that matters was lost in the rewriting. "Upkeep of community toilets", then "segregation sheds", became "How much money was spent on segregation sheds", without "upkeep" (V06.4, V07.2 to V07.6, V08.5, V08.6, V17.2, V20.5).
- 9: one request was cut into two or three (V04.1, V04.2, V10.1, V12.1 to V12.6).
- 6: it leaned on the wrong earlier question or table (V10.4, V13.4, V13.6, V15.5, V18.4, V18.5).
- 4: a remark that carries a request was taken for small talk (V04.3, V04.4, V13.2, V13.3).
- 1: it cannot explain a term (V09.4).

**By prompt:** Prompt 1 causes 19 of the 30 (the cuts, the wrong earlier question, the small talk; 9 direct). Prompt 2 causes 10 (the lost words; 6 direct). Prompt 3 causes none. The last one is a missing feature. In one of Prompt 2's ten (V20.5) the code is probably at fault: it named the row by its panchayat instead of by the work.

The old version makes the same cuts and drops the same "upkeep". The stand-in hid both.

**After an engine miss** the orchestrator could do better too. When the engine widened "Attabira block" to the whole state, the next three questions stayed on the whole state (V20.2 to V20.4).

Results: `eval/conversations/results/fifth_on.json` in the local copy.

## Ready-made packages

Looked at on 24 December, at the user's request. None does the whole job. The closest is Rasa (CALM), where the model also gives commands and code carries them out, but it is built around fixed tasks and is free only up to 1,000 outside or 100 internal conversations a month.

The follow-up prompts of LlamaIndex and LangChain were tried on Gemma, on the 66 later messages of the fifth set that expect one new answer. Each saw the whole conversation: the officer's messages, the title of each answer and the row names, no figures. Read by eye:

| | Complete and right |
|---|---|
| LlamaIndex's prompt | 51 of 66 |
| LangChain's prompt | 50 of 66 |
| Our Prompts 1 and 2 | 52 of 66 |

- Ours had been corrected against this set and theirs had not, so theirs are at least as good at wording.
- They fail in different places. In 64 of the 66, LlamaIndex's prompt or ours was right.
- Theirs keep "upkeep", "(a)" and all the columns of a table. Ours loses them. They see the title of the earlier answer; Prompt 2 sees only the earlier question.
- Ours is better at rows of a list, "last year" and carrying the year.

Script and replies: `C:\dev\odisha-ask-orch-notes\packages.py`, `runs/packages.json`.

## LlamaIndex's chat engine in place of the orchestrator

Asked for by the user on 24 December ("just use the package pls"). `CondenseQuestionChatEngine` from llama-index-core 0.14.26, unchanged, with its own prompt and memory, on the same Gemma. Only the connection to Ask was written (`Ask/orchestrator/llama_chat.py`, 106 lines). It is switched on with `ASK_ORCHESTRATOR=llama` and has its own environment, `C:\dev\odisha-ask-orch-venv`. What it remembers of an answer is the title and up to 12 row names, no figures.

Fifth set, 111 messages, real engine, one run each:

| | Ours | LlamaIndex |
|---|---|---|
| Right, by the marker | 43 | 39 |
| Right or acceptable when read by eye | 48 | 45 |
| Wrong or partly wrong answer shown | 39 | 33 |
| "I couldn't match that exactly" | 14 | 25 |
| Another year | 6 of 10 | 10 of 10 |
| Another thing measured | 4 of 17 | 7 of 17 |
| Working from the table | 9 of 17 | 5 of 17 |
| Going back and correcting | 7 of 11 | 3 of 11 |
| Two or three questions at once | 2 of 16 | 1 of 16 |
| OpenAI cost | $0.68 | $0.90 |

- A run varies by a few messages, so this is close to a tie. Both were right on 25; on 57 at least one was.
- The package cannot do sums on the table on screen, answer two questions at once, or show an earlier answer again. It reads "pichle saal" as the year before the one on screen.
- With the stand-in it gets far fewer than ours, partly because ours was corrected against those sets: fifth 57 of 111, fourth 68 of 108.

Results: `eval/conversations/results/fifth_llamaindex.json`.

## What changes in Ask

| Piece | Today | Change |
|---|---|---|
| Deciding what a message means | Inside one long function (`query_endpoint` in `Ask/main.py`) | Moves to a new orchestrator file |
| Follow-up prompt (`followup_classifier.py`) | One large prompt, still describing Andhra Pradesh | Replaced by prompts 1, 2 and 3 |
| Memory (`context_store.py`) | Held in the running program, one current answer | Saved table, several parts per message |
| Replies to a waiting question (`pending_resolver.py`) | Works, but the question is dropped after one other message | Kept. A short reply answers it only if it comes straight after. Later, the officer has to name it |
| Place-or-year shortcut (`fragment_reroute.py`) | Misses "2023-24?" and Hindi or Odia joining words | Not used when the switch is on. The model reads these messages too |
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

**Ruled on 24 December:**

16. Code should not make decisions. The model decides what the officer means; code looks up, calculates, checks facts, carries out and saves.
