"""Pattern lines on a made-up store: how each kind is said, and what is dropped."""
import pytest

from DiscoverChat.picker.fetch import Group
from DiscoverChat.picker.patterns import Patterns, WHOLE, build_store
from . import made_up


def finding(fid, b, m, ext, lead, exceptions=(), base=(), pattern="OUTSTANDING_FIRST"):
    return dict(fid=fid, breakdown=b, measure=m, ext=ext, base=list(base), rows=300, lead=lead,
                n=2, m=3, pattern=pattern, exceptions=[
                    dict(member=x, instead=i, category="HIGHLIGHT_CHANGE") for x, i in exceptions])


def line(kind, b, ext, lead, fids, instead=(), cat=None, d="top"):
    return dict(kind=kind, breakdown=b, ext=ext, direction=d, lead=lead, instead=list(instead),
                category=cat, fids=fids, line_id=f"{kind}{fids}")


@pytest.fixture(scope="module")
def got():
    fs = [finding(1, "specialty", "amount_paid", "division", ["Cardio"], [("West", ["Ortho"])]),
          finding(2, "specialty", "(varies)", "measure", ["Cardio"], [("stay_days", ["Ortho"])]),
          finding(3, "year", "amount_paid", "specialty", ["2021"], base=[("division", "West")]),
          finding(4, "specialty", "amount_paid", "division", ["Kardio"], [("West", ["Ortho"])])]
    ls = {("division", "West"): [
              line("differs", "specialty", "division", ["Cardio"], [1], ["Ortho"], "HIGHLIGHT_CHANGE"),
              line("inside", "year", "specialty", ["2021"], [3]),
              line("differs", "specialty", "division", ["Cardio"], [1], [], "TYPE_CHANGE"),
              line("differs", "specialty", "division", ["Kardio"], [4], ["Ortho"], "HIGHLIGHT_CHANGE")],
          ("measure", "stay_days"): [
              line("differs", "specialty", "measure", ["Cardio"], [2], ["Ortho"], "HIGHLIGHT_CHANGE")]}
    p = made_up.picker()
    store = build_store(fs, ls, {1: .9, 2: .8, 3: .7, 4: .6}, {}, dirty=[("specialty", "Kardio")])
    p.patterns = Patterns(store, p.st, p.t)
    P = p.patterns
    say = lambda names: [ln.text for ln in P.lines([(Group([]), [P.merged(names)], False, None)],
                                                   set(), set(), False, p.facts)]
    return say([("division", "West")]), say([WHOLE, ("measure", "stay_days")])


def test_a_name_that_differs_and_a_pattern_inside_it(got):
    assert sorted(got[0]) == [
        "Paid money by specialty: in most divisions Cardio is largest; in West division, Ortho instead.",
        "Paid money by year, in West division: in most specialties 2021 is largest."]


def test_with_no_name_the_exception_is_a_measure(got):
    assert got[1] == ["Specialty: on most measures Cardio is largest; "
                      "for average stay in days, Ortho instead."]
