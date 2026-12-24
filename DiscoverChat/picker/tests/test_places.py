"""Places looked up by spelling, versions of the settings, and the topic step
in the settings' own words (WP-D28). No model is called."""
import pytest
import yaml

from DiscoverChat.picker import bench, prompts, settings
from . import made_up
from .conftest import ROOT

NAMES = dict(division={"East": "Eastmarch", "West": "Westmarch"},
             district={"E1": "Eastmarch", "E2": "Oakhurst", "W1": "Stonebridge", "W2": "Stonefridge"},
             specialty={"Ortho": "Oakhurts care"})


def places(cutoff=0.80, **more):
    """The made-up table with longer names, two of them a letter apart. One
    name is both a division and a zone, and a specialty is spelt like a zone."""
    df = made_up.frame()
    for col, new in NAMES.items():
        df[col] = df[col].replace(new)
    return made_up.picker(df, dict(yaml.safe_load(made_up.PICKER), place_cutoff=cutoff, **more))


def read(p, words, kind="", name="", question=None):
    return p.names.read([dict(words=words, kind=kind, name=name)], question or f"How is {words} doing?")


def test_a_place_over_and_under_the_cutoff():
    # "Oakhirsd" is 0.75 like Oakhurst, "Oakhirst" 0.875
    for kind in ("zone", "division", ""):                    # whatever kind of place the model says, or none
        assert read(places(), "Oakhirst", kind)["names"] == [("district", "Oakhurst")]
        got = read(places(), "Oakhirsd", kind)
        assert got["names"] == [] and got["missed"] == ["Oakhirsd"] and got["how"][0]["how"] == "not in our records"
        assert read(places(0.75), "Oakhirsd", kind)["names"] == [("district", "Oakhurst")]
        assert read(places(0.90), "Oakhirst", kind)["names"] == []


def test_the_models_name_is_tried_before_the_words():
    p = places()
    got = read(p, "Okhrst", "zone", "Oakhurst")
    assert got["names"] == [("district", "Oakhurst")] and got["how"][0]["how"] == "the model's name"
    got = read(p, "Westmarhc", "zone", "Oakhirst")
    assert got["names"] == [("district", "Oakhurst")] and got["how"][0]["how"] == "close to the model's name"
    got = read(p, "Oakhirst", "zone", "Nowhere")
    assert got["names"] == [("district", "Oakhurst")] and got["how"][0]["how"] == "close to the words"


def test_a_word_such_as_zone_does_not_make_two_names_alike():
    p = places()
    for words in ("Oakhirsd zone", "zone Oakhirsd", "Oakhirsd zones"):
        assert read(p, words, "zone", words)["names"] == []
        assert read(p, words.replace("irsd", "irst"), "zone")["names"] == [("district", "Oakhurst")]


def test_however_loose_the_cutoff_only_places_are_reached():
    others = {n for ns in places().names.index.values() for n in ns if n[0] not in ("division", "district")}
    assert others and ("specialty", "Oakhurts care") in others
    for cutoff in (0.80, 0.50, 0.01):
        p = places(cutoff)
        for words in ("Oakhurts caer", "Cardoi", "2o21", "Payd", "hart care"):
            for kind in ("zone", "division", ""):
                assert not others & set(read(p, words, kind)["names"])
    # and the other kinds keep their own, stricter one
    p = places(0.01)
    assert read(p, "Cardoi", "specialty")["names"] == []
    assert read(p, "Oakhurts caer", "specialty")["names"] == [("specialty", "Oakhurts care")]


def test_an_exact_name_of_another_kind_is_still_read_when_no_kind_is_said():
    p = places()
    assert read(p, "Cardoi", "", "Cardio")["names"] == [("specialty", "Cardio")]
    assert read(p, "heart care", "zone")["names"] == [("specialty", "Cardio")]           # typed as we know it


def test_the_question_says_which_of_two_places_of_one_name():
    p = places()
    ask = lambda kind, name, q: read(p, "Eastmarhc", kind, name, q)["names"]
    for name in ("Eastmarch", "Eastmarhc", ""):
        assert ask("division", name, "How is Eastmarhc zone doing?") == [("district", "Eastmarch")]
        assert ask("zone", name, "How is Eastmarhc division doing?") == [("division", "Eastmarch")]
    assert ask("", "", "How is Eastmarhc doing?") == [("division", "Eastmarch")]         # the first of the order
    assert ask("zone", "Eastmarch", "How is Eastmarhc doing?") == [("district", "Eastmarch")]


def test_two_names_equally_near_are_a_clash():
    p = places()
    r = p.run("How is Stonebfridge doing?", None, dict(names=[], topics=[p.topics.general]))
    p.set_names(r, [dict(words="Stonebfridge", kind="zone", name="")])
    assert r.names == [("district", "Stonebridge")] and any("could be" in x and "Stonefridge" in x for x in r.log)
    assert not read(p, "Stonebridg", "zone")["clashes"]                                  # one is nearer


@pytest.mark.parametrize("words,question", [
    ("ଓକହର୍ଷ୍ଟ", "ଓକହର୍ଷ୍ଟରେ କାମ କେମିତି ଚାଲିଛି?"),              # Odia: the ending is joined to the name
    ("ଓକହର୍ଷ୍ଟ", "କାମ ଓକହର୍ଷ୍ଟ ରେ କେମିତି ଚାଲିଛି?"),
    ("ओकहर्स्ट", "ओकहर्स्टमध्ये काम कसे चालू आहे?"),                 # Marathi, the same
    ("ग\u095d", "गढ\u093cमें काम कैसा है?"),                             # one letter written in two ways
])
def test_a_word_in_another_script_may_have_an_ending(words, question):
    p = places()
    assert read(p, words, "zone", "Oakhurst", question)["names"] == [("district", "Oakhurst")]
    # with no name from the model, or a word that is not there, nothing is read
    assert read(p, words, "zone", "", question)["names"] == []
    assert read(p, "ଗଙ୍ଗା", "zone", "Oakhurst", question)["how"][0]["how"] == "words not in the question"


def test_in_latin_script_a_part_of_a_word_is_not_enough():
    got = read(places(), "Oak", "zone", "Oakhurst", "How is Oakhurst doing?")
    assert got["names"] == [] and got["how"][0]["how"] == "words not in the question"


def test_without_the_cutoff_places_are_read_as_before():
    p = places(None)
    assert p.st.place_cutoff == 0
    assert read(p, "Oakhirst", "zone")["names"] == [("district", "Oakhurst")]            # 0.875: over the usual 0.85
    assert read(p, "Oakhurt care", "zone")["names"] == [("specialty", "Oakhurts care")]  # any kind of name
    q = "ଓକହର୍ଷ୍ଟରେ କାମ କେମିତି ଚାଲିଛି?"
    assert read(p, "ଓକହର୍ଷ୍ଟ", "zone", "Oakhurst", q)["how"][0]["how"] == "words not in the question"


# ---- versions, and the topic step ---------------------------------------------
ASK = "Which topics help? Up to {max_topics}, the fewest, by number:"
NOTE = 'An open question is not 0, and not only "{general_name}".'
NEW = dict(topic_ask=ASK, topic_note=NOTE, meanings=dict(steps="how far they got", overall="all of it"))


def text(conf, question="How is East?") -> str:
    p = made_up.picker(conf=conf)
    return prompts.read(p.st, p.topics, p.names, question)


def versions():
    conf = made_up.with_topics()
    conf["topics"][1]["meaning"] = "where each one is"
    unlisted = dict(place_cutoff=0.8, kinds=dict(district=dict(listed=False)))
    return dict(conf, versions=dict(one=unlisted, two=dict(unlisted, **NEW)))


def test_the_topic_step_in_the_settings_words():
    conf = versions()
    old, new = text(conf), text(dict(conf, **NEW))
    assert "\n2. Choose up to 3 topics that the question is about, by number:\n1. Unpaid and paid\n" \
           "2. Where claims are: where each one is\n3. Overall\n0. None of these\n" in old
    assert "\n2. Which topics help? Up to 3, the fewest, by number:\n1. Unpaid and paid\n" \
           "2. Where claims are: how far they got\n3. Overall: all of it\n0. None of these\n" in new
    assert old.count('"Overall" is only for a question about how a place or thing is doing overall, '
                     "or what was found about it.\n") == 1
    assert new.count('place or thing in our records. An open question is not 0, and not only "Overall".\n') == 1
    assert "is only for" not in new and "Choose" not in new
    # nothing else has changed
    cut = lambda t: t.split("\n2. ", 1)[0] + t.split("0. None of these", 1)[1].split("in our records.")[0]
    assert cut(old) == cut(new)


def test_a_version_holds_only_what_differs():
    conf = versions()
    base = text(conf)
    assert text(settings.version(conf)) == text(settings.version(conf, "base")) == base        # none is on
    one, two = (made_up.picker(conf=settings.version(conf, v)) for v in ("one", "two"))
    assert one.st.place_cutoff == two.st.place_cutoff == 0.8
    assert not one.st.kinds["district"].listed and one.st.kinds["district"].one == "zone"      # the rest of it stays
    assert list(one.st.kinds) == list(made_up.picker().st.kinds)
    assert one.st.topic_ask == settings.TOPIC_ASK and two.st.topic_ask == ASK
    assert one.st.topics[1].meaning == "where each one is" and two.st.topics[1].meaning == "how far they got"
    a, b = text(settings.version(conf, "one")), text(settings.version(conf, "two"))
    assert "The names of zones are not listed." in a and "\nzone: " not in a and "\nzone: " in base
    assert a != b and a.split("\n2. ")[0] == b.split("\n2. ")[0]
    assert text(settings.version(dict(conf, version="two"))) == b                              # the one that is on
    assert text(settings.version(dict(conf, version="two"), "base")) == base == text(conf)     # and a test's own choice
    with pytest.raises(ValueError, match="no version 'three'"):
        settings.version(conf, "three")


def test_in_our_own_settings_v3_is_v2_with_one_line_changed():
    """WP-D29: what grants means, and nothing else."""
    found = 0
    for f in ROOT.glob("Insights/domain_pack_*/picker.yaml"):
        for conf in yaml.safe_load(f.read_text(encoding="utf-8"))["views"].values():
            if "v3" not in conf.get("versions", {}):
                continue
            found += 1
            v2, v3 = (settings.version(conf, v) for v in ("v2", "v3"))
            old, new = v2.pop("meanings"), v3.pop("meanings")
            assert v2 == v3 and list(old) == list(new)
            assert [k for k in old if old[k] != new[k]] == ["grants"]
    if not found:
        pytest.skip("no such settings here")


LAST = dict(topic_zero="Nothing to do with claims",
            topic_last='Give the closest, or {topic:overall}. "How far?" is {topic:steps}. In doubt, not 0.')


def test_the_settings_may_say_what_0_is_for_and_what_stands_under_the_topics():
    """WP-D30: the 0 line and the paragraph under it, and nothing else."""
    conf = dict(versions(), **NEW, counting_note="We count claims.")
    old, new = text(conf), text(dict(conf, **LAST))
    start, end = old.index("0. None of these\n"), old.index("Reply with JSON only")
    assert "We count claims." in old[start:end] and NOTE.split("{")[0] in old[start:end]
    assert new == old[:start] + "0. Nothing to do with claims\n\n" \
        'Give the closest, or 3. "How far?" is 2. In doubt, not 0.\n\n' + old[end:]
    # the numbers follow the list of topics
    moved = dict(conf, **LAST, topics=conf["topics"][::-1])
    assert 'Give the closest, or 1. "How far?" is 2.' in text(moved)
    assert "closest, or 2. " in text(dict(moved, topics=[moved["topics"][1], moved["topics"][0], moved["topics"][2]]))
    # words in a question that look like a slot stay as they are
    assert "Question: What is {topic:steps} in {topic_note}?" in text(dict(conf, **LAST), "What is {topic:steps} in {topic_note}?")
    with pytest.raises(ValueError, match="number of a topic that is not there"):
        text(dict(conf, topic_last="Give {topic:teeth}."))


def test_in_our_own_settings_v4_is_v3_with_0_and_what_stands_under_it_changed():
    found = 0
    for f in ROOT.glob("Insights/domain_pack_*/picker.yaml"):
        for conf in yaml.safe_load(f.read_text(encoding="utf-8"))["views"].values():
            if "v4" not in conf.get("versions", {}):
                continue
            found += 1
            v3, v4 = (settings.version(conf, v) for v in ("v3", "v4"))
            new = {k: v4.pop(k) for k in ("topic_zero", "topic_last")}
            assert v3 == v4 and all(new.values())
            for v in (settings.BASE, "v1", "v2", "v3"):                   # the older ones keep the usual words
                assert not set(new) & set(settings.version(conf, v))
    if not found:
        pytest.skip("no such settings here")


def test_a_meaning_for_a_topic_that_is_not_there_is_refused():
    with pytest.raises(ValueError, match="not there"):
        text(dict(versions(), meanings=dict(teeth="x")))


def test_the_strict_score_allows_no_topic_beyond_the_ones_named():
    p = made_up.picker(conf=versions())
    q = dict(question="How is East?", names=[[("division", "East")]], topics=["money"], allowed=["steps"])
    for topics, strict, plain in (([1], True, True), ([1, 2], True, True), ([1, 3], False, True), ([2], False, False)):
        r = p.run(q["question"], None, dict(names=[("division", "East")], topics=topics))
        r.read = [("division", "East")]
        assert bench.judge_reading(p, q, r)["topic_ok"] is strict
        assert bench.judge_reading(p, {k: v for k, v in q.items() if k != "allowed"}, r)["topic_ok"] is plain
