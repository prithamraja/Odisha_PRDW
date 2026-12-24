"""The three calls with a stand-in model: repair, retry, fallback, names."""
import json
import re

import pytest
import yaml

from DiscoverChat.picker import bench, prompts, replies
from . import made_up


@pytest.fixture(scope="module")
def p():
    return made_up.picker()


def model(**by_call):
    """A stand-in: each call answers from its own list, the last one repeating."""
    seen = []

    def ask(call, prompt, schema):
        seen.append(call)
        got = by_call.get(call, ["{}"])
        k = min(seen.count(call), len(got)) - 1
        return got[k] if isinstance(got[k], str) else json.dumps(got[k])
    ask.seen = seen
    return ask


FULL = dict(first=list(range(1, 9)), support=list(range(9, 26)))


@pytest.fixture(scope="module")
def small():
    """The same table with a shorter pick, so that Call 2 has a choice."""
    conf = yaml.safe_load(made_up.PICKER)
    conf["counts"] = dict(n_first=2, n_support=2)
    return made_up.picker(conf=conf)


def said(words, topics, kind="", name=""):
    """A reply of the reading step with one name, or none."""
    return dict(names=[dict(words=words, kind=kind or "not said", name=name)] if words else [],
                topics=topics)


def test_a_good_run(small):
    ask = model(read=[said("East", [3])],
                call2=[dict(first=[5, 1], support=[2, 4])], call3=[dict(open=[1])])
    r = small.run("Is East division paying on time?", ask)
    assert r.names == [("division", "East")] and not r.stopped
    assert r.first == [5, 1] and set(r.support) >= {2, 4}
    assert ask.seen[:2] == ["read", "call2"] and len(r.opened) <= 2


def test_call_2_falls_back_to_list_order(small):
    ask = model(read=[said("East", [3])], call2=["no"], call3=["no"])
    r = small.run("Is East division paying on time?", ask)
    assert r.first == [1, 2] and ask.seen.count("call2") == 2 and not r.opened


def test_a_topics_main_line_goes_to_support(small):
    ask = model(call2=[dict(first=[1, 2], support=[3, 4])], call3=[dict(open=[])])
    r = small.run("x", ask, dict(names=[("division", "East")], topics=[8]))
    i = next(i for i, ln in enumerate(r.lines, 1) if ln.subject == "stay" and ln.main)
    assert i in r.first + r.support and (i in r.added) == (i > 4)
    r = small.run("x", model(call2=[dict(first=[7, 6], support=[5, 4])], call3=[dict(open=[])]),
                  dict(names=[("division", "East")], topics=[1]))
    assert set(r.added) <= set(r.support) and not set(r.added) & set(r.first)


def test_none_of_these_stops_before_the_list(p):
    ask = model(read=[said("", [0])])
    r = p.run("What is the price of tea?", ask)
    assert r.stopped and not r.lines and ask.seen == ["read"]


def test_unreadable_reply_is_asked_once_more_then_code_takes_over(p):
    ask = model(read=["sorry", "sorry"])
    r = p.run("How is East doing?", ask)
    assert ask.seen.count("read") == 2
    assert not r.stopped and r.topics == [p.topics.general]
    assert r.first == list(range(1, len(r.first) + 1))


def test_second_try_is_used(p):
    ask = model(read=["oops", said("West", [1])])
    assert p.run("How is West doing?", ask).names == [("division", "West")]


def test_repair_of_the_reading_step():
    d = dict(names=[dict(words="East", kind="not said", name=""), "Mars", dict(words="")],
             topics=[0, 2, 2, 99, "3", 4, 5])
    names, topics, notes = replies.repair_read(d, 9, 3)
    assert names == [dict(words="East", kind="", name="")]
    assert topics == [2, 3, 4] and len(notes) == 4
    assert replies.repair_read(dict(names=[]), 9, 3) is None


def test_two_calls_ask_for_names_and_topics_side_by_side():
    p = made_up.picker()
    p.st.model = dict(read_calls=2)
    ask = model(read_names=[dict(names=said("Wset", [1], "division", "West")["names"])],
                read_topics=[dict(topics=[3])])
    r = p.run("Is Wset paid on time?", ask)
    assert r.names == [("division", "West")] and r.topics == [3]
    assert sorted(ask.seen[:2]) == ["read_names", "read_topics"]
    # one of the two fails: the other still counts
    r = p.run("Is West paid on time?", model(read_names=["no"], read_topics=[dict(topics=[3])]))
    assert r.names == [] and r.topics == [3]


def test_repair_of_call_2_is_always_full_and_never_repeats():
    f, s, notes = replies.repair2(dict(first=[5, 5, 70, "x", 2], support=[2, 9]), 30, 8, 17)
    assert f[:2] == [5, 2] and len(f) == 8 and len(s) == 17
    assert len(set(f + s)) == 25 and s[0] == 9
    assert replies.repair2(dict(first=[], support=[1]), 30, 8, 17) is None
    f, s, _ = replies.repair2(FULL, 40, 8, 17)
    assert (f, s) == (FULL["first"], FULL["support"])


def test_repair_of_call_3():
    assert replies.repair3(dict(open=[9, 1, 1, 2, 3]), 4, 2)[0] == [1, 2]
    assert replies.repair3(dict(open=[]), 4, 2)[0] == []
    assert replies.repair3({}, 4, 2) is None


@pytest.mark.parametrize("copied,question,want", [
    (["East"], "How is East?", [("division", "East")]),
    (["East division"], "How is East division?", [("division", "East")]),
    (["heart care"], "How is heart care going?", [("specialty", "Cardio")]),
    (["Cardoi"], "How is Cardoi going?", []),               # too far to guess
    (["zones"], "Which zones lag?", []),                    # a kind word is not a name
    (["E1", "W2"], "Compare zones E1 and W2", [("district", "E1"), ("district", "W2")]),
])
def test_code_decides_what_a_name_means(p, copied, question, want):
    assert p.names.match(copied, question)["names"] == want


@pytest.mark.parametrize("words,kind,name,question,want,how", [
    # a name typed exactly is never changed, whatever the model says
    ("Cardio", "specialty", "Ortho", "How is Cardio going?", ("specialty", "Cardio"), "typed"),
    ("heart care", "specialty", "Ortho", "How is heart care?", ("specialty", "Cardio"), "typed"),
    # an everyday word, or a misspelling, takes the model's name
    ("bones", "specialty", "Ortho", "How are bones doing?", ("specialty", "Ortho"), "the model's name"),
    ("Cardoi", "specialty", "Cardio", "How is Cardoi?", ("specialty", "Cardio"), "the model's name"),
    # no kind said: close matching on the model's name
    ("Cardoi", "", "Cardio", "How is Cardoi?", ("specialty", "Cardio"), "close to the model's name"),
    # a name that is not in the records is never accepted
    ("teeth", "specialty", "Dental", "How are teeth?", None, "not in our records"),
    # words the question does not hold
    ("West", "division", "West", "How is East?", None, "words not in the question"),
])
def test_the_model_may_correct_but_code_decides(p, words, kind, name, question, want, how):
    got = p.names.read([dict(words=words, kind=kind, name=name)], question)
    assert got["names"] == ([want] if want else [])
    assert [h["how"] for h in got["how"]] == [how]


def test_in_a_close_match_the_question_says_the_kind_not_the_model():
    df = made_up.frame()
    df["district"] = df["district"].replace({"W1": "Eastern", "W2": "Westend"})
    df["division"] = df["division"].replace({"East": "Eastern"})
    p = made_up.picker(df)
    ask = lambda words, q: p.names.read([dict(words=words, kind="zone", name="Easterm")], q)["names"]
    assert ask("Easterm", "How is Easterm doing?") == [("division", "Eastern")]
    assert ask("Easterm", "How is Easterm zone doing?") == [("district", "Eastern")]
    assert ask("Easterm zone", "How is Easterm zone doing?") == [("district", "Eastern")]


def test_the_same_words_read_twice_take_the_preferred_kind():
    conf = dict(yaml.safe_load(made_up.PICKER), match_order=["specialty", "division"])
    p = made_up.picker(conf=conf)
    assert p.st.match_order[:3] == ["specialty", "division", "district"]
    got = p.names.read([dict(words="hearts", kind="division", name="East"),
                        dict(words="hearts", kind="specialty", name="Cardio")], "How are hearts?")
    assert got["names"] == [("specialty", "Cardio")] and len(got["how"]) == 2


def test_a_name_we_do_not_have_is_logged_and_the_answer_goes_on(p):
    r = p.run("How is Mars doing?", model(read=[said("Mars", [p.topics.general], "division")]))
    assert not r.stopped and r.names == [] and r.missed == ["Mars"] and r.lines


BACKGROUND = "You help a claims officer.\n\nA row is one claim:\n- Who and when"
NOTE = 'We count claims, not patients. "How many beds?" is 0.'
TEXTS = dict(background=BACKGROUND + "\n", counting_note=NOTE)


def shown(*texts, meanings=False, template="read_question") -> str:
    """The reading prompt of a deployment that has only these texts."""
    conf = made_up.with_topics()
    conf.update({k: TEXTS[k] for k in texts})
    if meanings:
        conf["topics"][1]["meaning"] = "how far each claim has got"
    p = made_up.picker(conf=conf)
    return prompts.read(p.st, p.topics, p.names, "How is East?", template=template)


def test_the_settings_texts_stand_where_they_belong():
    text = shown("background", "counting_note", meanings=True)
    assert text.startswith(BACKGROUND + "\n\nQuestion: How is East?\n")
    assert "\n1. Unpaid and paid\n2. Where claims are: how far each claim has got\n3. Overall\n" in text
    assert f'place or thing in our records. {NOTE} "Overall" is only for' in text


def test_a_deployment_without_the_texts_gets_a_sound_prompt():
    bare = shown()
    assert bare.startswith("Question: How is East?\n\nNames in our records:\n")
    assert "\n1. Unpaid and paid\n2. Where claims are\n3. Overall\n0. None of these\n" in bare
    assert 'place or thing in our records. "Overall" is only for' in bare
    # each text can be left out on its own, and takes nothing else with it
    assert shown("background") == f"{BACKGROUND}\n\n{bare}"
    assert shown("counting_note").replace(f"{NOTE} ", "") == bare
    assert shown(meanings=True).replace(": how far each claim has got", "") == bare
    for text in (bare, shown("background"), shown("counting_note"), shown(meanings=True)):
        assert "\0" not in text and "\n\n\n" not in text and "  " not in text.replace("\n   ", "\n")
        assert not re.search(r"\{[a-z_]+\}", text) and text == text.strip()


def test_the_name_of_a_topic_stays_as_it_is():
    conf = made_up.with_topics()
    conf["topics"][1]["meaning"] = "how far each claim has got"
    p = made_up.picker(conf=conf)
    assert p.topics.items[1] == ("steps", "Where claims are")
    # the two-call set-up keeps its own prompts, without the three texts
    for t in ("read_topics", "read_names"):
        assert shown("background", "counting_note", meanings=True, template=t) == shown(template=t)


def test_leaving_a_text_out_for_a_test_is_the_same_as_not_having_it():
    conf = dict(made_up.with_topics(), **TEXTS)
    conf["topics"][1]["meaning"] = "how far each claim has got"
    conf["kinds"]["specialty"]["hints"] = HINTS
    p = made_up.picker(conf=conf)
    bench.leave_out(p.st, "background,meanings,counting_note,hints")
    assert prompts.read(p.st, p.topics, p.names, "How is East?") == shown()
    with pytest.raises(SystemExit):
        bench.leave_out(p.st, "lists")


HINTS = {"Cardio": "heart, stents, by-pass", "Gone": "not in the table"}
SENTENCE = ("The words after a specialty are examples of what is filed under it. Use them to place everyday words, "
            "and words in other languages, even if the exact word is not there. Give only the specialty's name.\n")


def hinted(hints=HINTS, **changes):
    """The made-up deployment, with hints for its specialties."""
    conf = made_up.with_topics()
    conf["kinds"]["specialty"].update(hints=hints)
    for col, v in changes.items():
        conf["kinds"][col].update(v)
    return made_up.picker(conf=conf)


def test_hints_stand_after_their_names_and_are_explained_once():
    p = hinted()
    text = prompts.read(p.st, p.topics, p.names, "How is East?")
    # same place and order; a name with no hint shows its name only
    assert "\nspecialty:\n- Cardio: heart, stents, by-pass\n- Ortho\nyear: 2021; 2022; 2023\n" in text
    assert "claim step: Submitted; Paid\n" + SENTENCE in text.replace("Paid; Submitted", "Submitted; Paid")
    assert "Gone" not in text and "not in the table" not in text
    # nothing else has changed
    assert text.replace(SENTENCE, "").replace("specialty:\n- Cardio: heart, stents, by-pass\n- Ortho\n",
                                              "specialty: Cardio; Ortho\n") == shown()
    # with a list that is not shown after it, the sentence still follows the names
    p = hinted(district=dict(listed=False))
    assert SENTENCE + "The names of zones are not listed.\n" in prompts.read(p.st, p.topics, p.names, "x")


def test_a_deployment_without_hints_gets_a_prompt_without_them():
    for hints in (None, {}, {"Gone": "not in the table"}, {"Cardio": ""}):
        p = hinted(hints)
        assert prompts.read(p.st, p.topics, p.names, "How is East?") == shown()
    p = hinted(specialty=dict(listed=False))                   # names that are not shown have no hints
    assert "filed under" not in prompts.read(p.st, p.topics, p.names, "x")


def test_the_two_call_prompts_stay_without_hints():
    p = hinted()
    for t in ("read_topics", "read_names"):
        assert prompts.read(p.st, p.topics, p.names, "How is East?", template=t) == shown(template=t)


@pytest.mark.parametrize("name", ["Cardio", "Cardio: heart, stents, by-pass", "Cardio: heart", "Cardio (stents)",
                                  "- Cardio: heart, stents"])
def test_a_name_that_comes_back_with_its_hint_is_the_name(name):
    got = hinted().names.read([dict(words="stent work", kind="specialty", name=name)], "How is stent work?")
    assert got["names"] == [("specialty", "Cardio")] and got["how"][0]["how"] == "the model's name"


def test_code_never_matches_a_question_to_a_hint():
    p = hinted()
    for name, kind in (("", "specialty"), ("heart", "specialty"), ("stents", "")):
        got = p.names.read([dict(words="heart", kind=kind, name=name)], "How is heart?")
        assert got["names"] == [] and got["missed"] == ["heart"]
    # words that are no hint of that name are not taken off
    got = p.names.read([dict(words="x", kind="specialty", name="Cardio nurses in training")], "x")
    assert got["names"] == []


ASK = 'What kind of claim is it? If it is about all claims, give "".'
MENTIONED = ("The subject always counts as mentioned, even if it is not a name in the lists: "
             "give the specialty it is filed under. ")


def asking(hints=HINTS, ask=ASK):
    """The made-up deployment, asked what a question is about before its names."""
    p = hinted(hints)
    p.st.subject_ask = ask
    return p


def reading(p, question="How is East?", **kw) -> str:
    return prompts.read(p.st, p.topics, p.names, question, **kw)


def test_the_subject_is_asked_for_first():
    text = reading(asking())
    assert f'\n\n1. "subject": {ASK}\n\n2. List every division, zone, specialty, year, ' in text
    assert f"that the question mentions. {MENTIONED}For each one give:\n" in text
    assert "describes a topic in step 3.\n\n3. Choose up to 3 topics" in text
    assert text.endswith('{"subject": "...", "names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}')
    # nothing else has changed
    for a, b in ((f'1. "subject": {ASK}\n\n2. List', "1. List"), (MENTIONED, ""), ("in step 3.", "in step 2."),
                 ("\n3. Choose", "\n2. Choose"), ('"subject": "...", ', "")):
        assert text.count(a) == 1
        text = text.replace(a, b)
    assert text == reading(hinted())


def test_without_the_setting_or_the_hints_the_subject_is_not_asked_for():
    as_before = reading(hinted())
    assert "\n\n1. List every division, " in as_before and "that the question mentions. For each one give:\n" in as_before
    assert "describes a topic in step 2.\n\n2. Choose up to 3 topics" in as_before
    assert as_before.endswith('Reply with JSON only: {"names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}')
    for p, want in ((asking(ask=""), as_before), (asking(hints=None), shown()), (asking(hints={"Gone": "x"}), shown())):
        assert reading(p) == want and "subject" not in want and "<<" not in want and ">>" not in want
        ask, shapes = keeping_shapes(said("East", [3]))
        r = p.run("How is East?", ask)
        assert shapes[0] == replies.schema_read([p.st.kinds[c].one for c in p.st.match_order], 3, 3)
        assert list(shapes[0]["properties"]) == ["names", "topics"]
        assert r.subject == "" and r.placed is None and not any("subject" in x for x in r.log)
    p = asking()                                                 # and a test may leave it out
    bench.leave_out(p.st, "subject_ask")
    assert reading(p) == as_before


def keeping_shapes(reply):
    """A stand-in that keeps the shapes it was asked for."""
    shapes = []

    def ask(call, prompt, schema):
        shapes.append(schema)
        return json.dumps(reply if call == "read" else {})
    return ask, shapes


def test_the_two_call_prompts_do_not_ask_for_the_subject():
    p = asking()
    for t in ("read_topics", "read_names"):
        assert reading(p, template=t) == shown(template=t)
    p.st.model = dict(read_calls=2)
    r = p.run("How is West?", model(read_names=[dict(names=said("West", [1])["names"])], read_topics=[dict(topics=[3])]))
    assert r.names == [("division", "West")] and r.placed is None and not any("subject" in x for x in r.log)


def test_the_marks_of_the_template_are_not_looked_for_in_the_question():
    for p in (asking(), hinted()):
        assert reading(p, "Is <<East>> {ok}?").startswith("Question: Is <<East>> {ok}?\n")


def about(subject, *items, question="How are stents doing in East?"):
    """The result of a question whose reply has this subject and these names."""
    names = [dict(words=words, kind=kind, name=name) for words, kind, name in items]
    ask, shapes = keeping_shapes(dict(subject=subject, names=names, topics=[3]))
    r = asking().run(question, ask)
    assert list(shapes[0]["properties"]) == shapes[0]["required"] == ["subject", "names", "topics"]
    return r


EAST = ("East", "division", "East")


def test_a_subject_that_was_matched_is_placed():
    r = about("stents", EAST, ("stents", "specialty", "Cardio"))
    assert r.subject == "stents" and r.placed and not any("subject" in x for x in r.log)
    # one word in common is enough, whatever the capitals and the commas
    r = about("Stents, new", EAST, ("stents doing", "specialty", "Cardio"))
    assert r.placed and r.narrow == [("specialty", "Cardio")]


def test_a_subject_that_was_not_matched_is_logged_and_the_answer_goes_on():
    left_out = about("stents", EAST)
    unknown = about("stents", EAST, ("stents", "specialty", "Dental"))
    not_said = about("stents", EAST, ("stent work", "specialty", "Cardio"))     # words the question does not hold
    for r in (left_out, unknown, not_said):
        assert r.subject == "stents" and r.placed is False and "subject not placed: 'stents'" in r.log
        assert r.names == [("division", "East")] and not r.narrow and r.lines and not r.stopped


def test_no_subject_is_not_logged():
    for s in ("", "  "):
        r = about(s, EAST, question="How is East?")
        assert r.subject == "" and r.placed is None and not any("subject" in x for x in r.log)


@pytest.mark.parametrize("reply", [said("East", [3]), dict(said("East", [3]), subject=None),
                                   dict(said("East", [3]), subject=["x"])])
def test_a_reply_without_a_subject_is_still_used(reply):
    ask = model(read=[reply])
    r = asking().run("How is East?", ask)
    assert ask.seen.count("read") == 1 and r.names == [("division", "East")] and r.topics == [3]
    assert r.subject == "" and r.placed is None and "read: no subject in the reply" in r.log


def test_what_the_model_is_shown():
    conf = yaml.safe_load(made_up.PICKER)
    conf["kinds"]["district"]["listed"] = False
    p = made_up.picker(conf=conf)
    text = p.read_prompt(p.run("x", None, dict(names=[], topics=[1])))
    assert "specialty: Cardio; Ortho\n" in text                  # no "not recorded" label
    assert "The names of zones are not listed." in text and "E1" not in text
    p.st.code_pattern = "^C"
    assert "Cardio" not in p.names.short_lists()                 # a bare code, not explained
    p.st.kinds["specialty"].words["Cardio"] = "heart care"
    assert "specialty: heart care; Ortho" in p.names.short_lists()
