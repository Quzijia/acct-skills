"""Tests for evaluation/build_blind.py and evaluation/check_scores.py.

    python -m unittest discover -s tests -v

Standard library only. Every file the tests write goes to a temporary
directory.
"""
import contextlib
import hashlib
import importlib.util
import io
import itertools
import json
import os
import shutil
import sys
import tempfile
import unittest
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVAL = os.path.join(REPO, "evaluation")


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(EVAL, name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bb = _load("build_blind")
cs = _load("check_scores")

DIMS = ("contribution", "tension", "identification_or_validation", "importance", "data", "fit")
W = (25, 20, 20, 15, 10, 10)


# ------------------------------------------------------- independent maths

def ref_score(vector):
    """Exact Fraction, display string (half up) and band, computed separately."""
    pairs = [(s, w) for s, w in zip(vector, W) if s is not None]
    weight = sum(w for _, w in pairs)
    value = Fraction(sum(s * w for s, w in pairs), weight)
    shown = Decimal(value.numerator) / Decimal(value.denominator)
    shown = shown.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if value >= 4:
        band = "develop"
    elif value >= Fraction(7, 2):
        band = "revise"
    elif value >= 3:
        band = "pivot-with-rescue-route"
    else:
        band = "reformulate-or-abandon"
    return value, str(shown), band, weight


# 22 documented vectors: label, vector, displayed score, band.
KNOWN = [
    ("L1 first pass (cases.md)", [4, 5, 4, 5, 4, 4], "4.35", "develop"),
    ("L1 contribution one lower", [3, 5, 4, 5, 4, 4], "4.10", "develop"),
    ("L2 first pass", [5, 5, 4, 4, 5, 5], "4.65", "develop"),
    ("L2 one-level drop", [4, 5, 4, 4, 5, 5], "4.40", "develop"),
    ("R1 weak design", [5, 5, 2, 5, 5, 5], "4.40", "develop"),
    ("N1/N2 first pass (audit)", [3, 5, 5, 5, 3, 5], "4.30", "develop"),
    ("N decision removed (audit)", [3, 5, 5, 4, 3, 5], "4.15", "develop"),
    ("N1 rerating (audit)", [3, 4, 5, 4, 3, 5], "3.95", "revise"),
    ("N2 rerating (audit)", [3, 3, 5, 4, 3, 5], "3.75", "revise"),
    ("N2 validation-4 sensitivity (audit)", [3, 3, 4, 4, 3, 5], "3.55", "revise"),
    ("N1 checks weakened (audit)", [3, 5, 2, 5, 3, 5], "3.70", "revise"),
    ("N2 checks weakened (audit)", [1, 3, 1, 5, 3, 5], "2.60", "reformulate-or-abandon"),
    ("M1 fixture", [2, 5, 5, 5, 5, 5], "4.25", "develop"),
    ("M2 exactly 3.00", [3, 2, 4, 3, 3, 3], "3.00", "pivot-with-rescue-route"),
    ("M3 exactly 3.50", [4, 3, 3, 4, 3, 4], "3.50", "revise"),
    ("M4 exactly 4.00", [4, 5, 3, 4, 4, 4], "4.00", "develop"),
    ("M4 fit one lower", [4, 5, 3, 4, 4, 3], "3.90", "revise"),
    ("3.45", [4, 4, 3, 3, 3, 3], "3.45", "pivot-with-rescue-route"),
    ("2.95", [3, 2, 3, 4, 3, 3], "2.95", "reformulate-or-abandon"),
    ("missing design at 80", [5, 5, None, 5, 5, 5], "5.00", "develop"),
    ("data missing at 90", [5, 5, 5, 5, None, 3], "4.78", "develop"),
    ("exactly 70 assessed", [4, None, 4, 4, None, 4], "4.00", "develop"),
]


def make_row(case_id, vector, gate="band", final=None, provisional=None, **over):
    """A row that passes every rule unless a test overrides a field."""
    scores = dict(zip(DIMS, vector))
    value, shown, band, weight = ref_score(vector) if any(v is not None for v in vector) else (None, None, None, 0)
    if final is None:
        final = {"develop": "develop", "revise": "revise", "pivot-with-rescue-route": "pivot-with-rescue-route",
                 "reformulate-or-abandon": "reformulate"}.get(band)
    nulls = {d: {"status": "not_assessed", "reason": "basis not given"} for d, s in scores.items() if s is None}
    if provisional is None:
        provisional = bool(nulls) or weight < 70 or final in ("incomplete", "needs-literature-search")
    concerns = [{"id": "C%d" % (i + 1), "dimension": d, "type": "gap"}
                for i, d in enumerate(d for d in DIMS if scores[d] is not None and scores[d] <= 3)]
    if not concerns and gate in ("readiness", "demonstrated-flaw"):
        concerns = [{"id": "C1", "dimension": None, "type": "gap"}]
    row = {
        "case_id": case_id, "profile": "public", "scores": scores, "null_reasons": nulls,
        "assessed_weight": weight, "submitted_weighted_score": float(shown) if shown else None,
        "band": {"value": band, "provisional": provisional}, "gate": gate,
        "gate_basis": None if gate == "band" else "stated reason",
        "final_verdict": final, "concerns": concerns,
        "readiness": {"increment": "one added test", "failed_condition": None, "repair": None}
        if band == "develop" else None,
        "unresolved_overlap": None, "coverage": "unsearched", "recognition": "unfamiliar",
        "next_check": {"check": "search", "continue_if": "distinct", "stop_if": "answered"},
    }
    row.update(over)
    return row


def problems_of(row):
    schema = cs.load_schema()
    return cs.check_row(row, schema)


def cats(row):
    return sorted({c for c, _ in problems_of(row)})


def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def run_main(module, argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main(argv)
    return code, out.getvalue(), err.getvalue()


# ------------------------------------------------------------ check_scores

class ArithmeticTests(unittest.TestCase):
    def test_22_known_vectors(self):
        self.assertEqual(len(KNOWN), 22)
        for label, vector, shown, band in KNOWN:
            with self.subTest(label):
                got = cs.compute(dict(zip(DIMS, vector)))
                _, ref_shown, ref_band, weight = ref_score(vector)
                self.assertEqual((ref_shown, ref_band), (shown, band), "reference maths disagrees with the table")
                self.assertEqual(got["display"], shown)
                self.assertEqual(got["band"], band)
                self.assertEqual(got["weight"], weight)

    def test_known_vectors_pass_as_rows(self):
        for i, (label, vector, _, band) in enumerate(KNOWN):
            gate, final = "band", None
            if None in (vector[2], vector[4]):
                gate, final = "missing-basis", "incomplete"
            elif band == "develop" and vector[2] <= 2:
                gate, final = "readiness", "revise"
            with self.subTest(label):
                self.assertEqual(problems_of(make_row("K%d" % i, vector, gate, final)), [])

    def test_boundaries_exact(self):
        for num, weight, band in [(400, 100, "develop"), (399, 100, "revise"), (350, 100, "revise"),
                                  (349, 100, "pivot-with-rescue-route"), (300, 100, "pivot-with-rescue-route"),
                                  (299, 100, "reformulate-or-abandon"), (320, 80, "develop"),
                                  (319, 80, "revise"), (280, 70, "develop"), (315, 90, "revise"),
                                  (270, 90, "pivot-with-rescue-route")]:
            with self.subTest(num=num, weight=weight):
                self.assertEqual(cs.band_for(num, weight), band)
        for vector, shown, band in [([3, 2, 4, 3, 3, 3], "3.00", "pivot-with-rescue-route"),
                                    ([4, 3, 3, 4, 3, 4], "3.50", "revise"),
                                    ([4, 5, 3, 4, 4, 4], "4.00", "develop")]:
            got = cs.compute(dict(zip(DIMS, vector)))
            self.assertEqual((got["numerator"], got["display"], got["band"]), (int(shown.replace(".", "")), shown, band))

    def test_enumeration_matches_audit(self):
        develop = at_four = ident_low = contrib_low = 0
        for v in itertools.product(range(1, 6), repeat=6):
            c = cs.compute(dict(zip(DIMS, v)))
            if c["band"] == "develop":
                develop += 1
                at_four += c["numerator"] == 400
                if v[2] <= 2:
                    ident_low += 1
                elif v[0] <= 2:
                    contrib_low += 1
        self.assertEqual((develop, at_four, ident_low, contrib_low), (872, 154, 44, 12))
        cleared = 0
        for v in itertools.product([None, 1, 2, 3, 4, 5], repeat=6):
            c = cs.compute(dict(zip(DIMS, v)))
            if c["weight"] < 70:
                continue
            cleared += 1
            shown = cs.band_for(c["hundredths"], 100)  # band of the rounded display
            self.assertEqual(shown, c["band"], v)
        self.assertEqual(cleared, 38750)

    def test_exact_tie_accepts_either_neighbour(self):
        vector = [4, 4, None, 4, 5, 4]  # 330 / 80 = 4.125
        base = make_row("T", vector, "missing-basis", "incomplete")
        for submitted, ok in [(4.13, True), (4.12, True), (4.11, False), (4.125, False)]:
            with self.subTest(submitted=submitted):
                row = dict(base, submitted_weighted_score=submitted)
                self.assertEqual("arithmetic" in cats(row), not ok)


class RowRuleTests(unittest.TestCase):
    def test_wrong_submitted_score_reported(self):
        row = make_row("A", [4, 5, 4, 5, 4, 4], submitted_weighted_score=4.30)
        found = problems_of(row)
        self.assertIn("arithmetic", {c for c, _ in found})
        self.assertTrue(any("4.35" in m and "435/100" in m for _, m in found))

    def test_wrong_weight_and_band_reported(self):
        row = make_row("A", [3, 5, 4, 5, 4, 4], assessed_weight=90,
                       band={"value": "revise", "provisional": False})
        msgs = " | ".join(m for c, m in problems_of(row) if c == "arithmetic")
        self.assertIn("assessed weight 90; recomputed 100", msgs)
        self.assertIn("recomputed 'develop'", msgs)

    def test_80_percent_coverage_is_provisional(self):
        vector = [5, 5, None, 5, 5, 5]
        self.assertEqual(cats(make_row("B", vector, "missing-basis", "incomplete")), [])
        self.assertIn("coverage", cats(make_row("B", vector, "missing-basis", "incomplete", provisional=False)))
        # Ranked as a band verdict: decision step 3 should have returned incomplete.
        self.assertIn("decision", cats(make_row("B", vector, "band", "develop")))

    def test_below_70_must_be_incomplete(self):
        vector = [None, 4, 4, 4, None, 4]  # 65 assessed
        self.assertEqual(cs.compute(dict(zip(DIMS, vector)))["weight"], 65)
        self.assertIn("decision", cats(make_row("B", vector, "band", "develop", provisional=True,
                                                null_reasons={"contribution": {"status": "not_assessed", "reason": "x"},
                                                              "data": {"status": "not_applicable", "reason": "x"}})))
        self.assertEqual(cats(make_row("B", vector, "missing-basis", "incomplete")), [])

    def test_incomplete_needs_a_null_essential_dimension(self):
        self.assertIn("decision", cats(make_row("C", [4, 5, 4, 5, 4, 4], "missing-basis", "incomplete")))

    def test_readiness_prerequisites(self):
        self.assertEqual(cats(make_row("R1", [5, 5, 2, 5, 5, 5], "readiness", "revise")), [])
        no_reason = make_row("R2", [5, 5, 3, 5, 5, 5], "readiness", "revise")
        self.assertIn("decision", cats(no_reason))
        stated = make_row("R3", [5, 5, 3, 5, 5, 5], "readiness", "revise",
                          readiness={"increment": None, "failed_condition": "data", "repair": "local"})
        self.assertEqual(cats(stated), [])
        self.assertIn("decision", cats(make_row("R4", [5, 5, 2, 5, 5, 5], "band", "develop")))
        self.assertIn("decision", cats(make_row("R5", [3, 5, 4, 4, 4, 4], "readiness", "revise")))  # not develop band

    def test_null_identification_cannot_carry_develop(self):
        vector = [5, 5, None, 5, 5, 5]  # 80 assessed, 5.00
        na = {"identification_or_validation": {"status": "not_applicable", "reason": "no causal claim"}}
        row = make_row("NA", vector, "band", "develop", provisional=False, null_reasons=na)
        msgs = [m for c, m in problems_of(row) if c == "decision"]
        self.assertTrue(any("not_applicable" in m for m in msgs), msgs)
        self.assertTrue(any("develop with identification_or_validation null" in m for m in msgs), msgs)
        # Readiness gate with N/A identification is rejected too.
        withheld = make_row("NA", vector, "readiness", "revise", provisional=False, null_reasons=na,
                            readiness={"increment": "x", "failed_condition": "design", "repair": "local"})
        self.assertIn("decision", cats(withheld))
        # not_assessed identification at 80 still goes to incomplete and passes there.
        self.assertEqual(cats(make_row("NA", vector, "missing-basis", "incomplete")), [])

    def test_low_contribution_develop_needs_increment(self):
        vector = [2, 5, 5, 5, 5, 5]
        ok = make_row("M1", vector)
        self.assertEqual(cats(ok), [])
        missing = make_row("M1", vector, readiness={"increment": None, "failed_condition": None, "repair": None})
        self.assertIn("decision", cats(missing))
        withheld = make_row("M1", vector, "readiness", "revise",
                            readiness={"increment": None, "failed_condition": "increment", "repair": "local"})
        self.assertEqual(cats(withheld), [])

    def test_scope_gate(self):
        nulls = {d: {"status": "not_assessed", "reason": "out of scope (K11)"} for d in DIMS}
        row = make_row("R5b", [None] * 6, "scope", "out-of-scope", provisional=False, null_reasons=nulls,
                       assessed_weight=0, submitted_weighted_score=None, next_check=None, concerns=[])
        self.assertEqual(problems_of(row), [])
        scored = make_row("R5b", [4] * 6, "scope", "out-of-scope")
        self.assertIn("decision", cats(scored))

    def test_overlap_needs_named_paper(self):
        row = make_row("L2", [5, 5, 4, 4, 5, 5], "overlap", "needs-literature-search")
        self.assertIn("decision", cats(row))
        row["unresolved_overlap"] = "a named working paper, abstract only"
        self.assertEqual(cats(row), [])

    def test_missing_field_and_null_reason(self):
        row = make_row("A", [4, 5, 4, 5, 4, 4])
        del row["coverage"]
        self.assertIn("schema", cats(row))
        row = make_row("A", [4, 5, None, 5, 4, 4], "missing-basis", "incomplete", null_reasons={})
        self.assertTrue(any("null_reasons" in m for c, m in problems_of(row) if c == "schema"))
        row = make_row("A", [4, 5, 4, 5, 4, 4])
        row["scores"]["fit"] = 4.5
        self.assertIn("schema", cats(row))
        row = make_row("A", [4, 5, 4, 5, 4, 4])
        row["scores"]["fit"] = True
        self.assertIn("schema", cats(row))

    def test_deduction_needs_concern(self):
        row = make_row("A", [3, 5, 4, 5, 4, 4], concerns=[])
        self.assertIn("rubric", cats(row))


# The row printed in section 5 of the external review of 0.7.0: a named,
# unread same-question paper beside a develop verdict taken from the band.
# Version 0.7.0 passed it with no problem in any group.
REVIEW_REPRO = (
    '{"case_id": "false-develop", "profile": "public", "scores": {"contribution": 4, "tension": 4, '
    '"identification_or_validation": 4, "importance": 4, "data": 4, "fit": 4}, "null_reasons": {}, '
    '"assessed_weight": 100, "submitted_weighted_score": 4.0, "band": {"value": "develop", "provisional": true}, '
    '"gate": "band", "gate_basis": null, "final_verdict": "develop", "concerns": [{"id": "C7", '
    '"dimension": "contribution", "type": "open question", "kill_test": "K7"}], "readiness": {"increment": '
    '"a stated increment", "failed_condition": null, "repair": null}, "unresolved_overlap": '
    '"Gutierrez et al. 2025, doi:10.1111/1911-3846.13011, abstract only; may answer the same question; not read", '
    '"coverage": "supplied-only", "recognition": "familiar", "next_check": {"check": "compare with the paper", '
    '"continue_if": "a distinct testable prediction", "stop_if": "the design already answers it"}}')
OVERLAP_TEXT = "a named working paper, abstract only, that may answer the same question"
FOURS = [4, 4, 4, 4, 4, 4]
PROVISIONAL_FAIL = "provisional fail (from abstract)"


def decisions(row):
    return [m for c, m in problems_of(row) if c == "decision"]


class OverlapRuleTests(unittest.TestCase):
    def test_review_repro_line_is_a_decision_error(self):
        row = json.loads(REVIEW_REPRO)
        found = problems_of(row)
        self.assertEqual(sorted({c for c, _ in found}), ["decision"])
        self.assertEqual(len(found), 1)
        self.assertIn("needs-literature-search", found[0][1])
        self.assertIn("same-question", found[0][1])
        tmp = tempfile.mkdtemp()
        try:
            path = os.path.join(tmp, "conflict.jsonl")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(REVIEW_REPRO + "\n")
            code, out, _ = run_main(cs, [path])
        finally:
            shutil.rmtree(tmp)
        self.assertEqual(code, 1)
        self.assertIn("0 schema, 0 arithmetic, 0 coverage, 1 decision, 0 rubric", out)
        # The same row sent to the overlap step is clean.
        row.update(gate="overlap", gate_basis="named unread paper", final_verdict="needs-literature-search")
        self.assertEqual(problems_of(row), [])

    def test_control_unsearched_develop_with_no_overlap_passes(self):
        row = make_row("U", FOURS)
        self.assertEqual((row["coverage"], row["final_verdict"], row["unresolved_overlap"]),
                         ("unsearched", "develop", None))
        self.assertEqual(problems_of(row), [])
        for kind, text in [("none", None), ("none", ""), (None, None), (None, "  ")]:
            with self.subTest(kind=kind, text=text):
                self.assertEqual(problems_of(make_row("U", FOURS, overlap_kind=kind, unresolved_overlap=text)), [])

    def test_control_design_lead_with_develop_passes(self):
        lead = "same reform, investor reaction as the outcome; abstract only"
        self.assertEqual(problems_of(make_row("D", FOURS, overlap_kind="design-lead", unresolved_overlap=lead)), [])
        # A design lead is never reported as needs-literature-search, and
        # choosing that verdict for one is itself a mismatch.
        row = make_row("D", FOURS, "overlap", "needs-literature-search", overlap_kind="design-lead",
                       unresolved_overlap=lead)
        msgs = decisions(row)
        self.assertEqual(len(msgs), 1, msgs)
        self.assertIn("design-lead", msgs[0])
        self.assertNotIn("expects needs-literature-search", msgs[0])

    def test_backward_compatible_row_without_kind(self):
        # No overlap_kind, non-empty text: read as same-question, in every band.
        for vector in (FOURS, [4, 4, 3, 4, 3, 5], [3, 3, 3, 4, 3, 3], [2, 2, 3, 2, 3, 3]):
            with self.subTest(vector=vector):
                row = make_row("B", vector, unresolved_overlap=OVERLAP_TEXT)
                self.assertNotIn("overlap_kind", row)
                self.assertEqual(len(decisions(row)), 1)
                explicit = make_row("B", vector, unresolved_overlap=OVERLAP_TEXT, overlap_kind="same-question")
                self.assertEqual(decisions(explicit), decisions(row))
        # The old way of recording the overlap step still passes.
        self.assertEqual(problems_of(make_row("B", FOURS, "overlap", "needs-literature-search",
                                              unresolved_overlap=OVERLAP_TEXT)), [])
        # Readiness is step 5, after the overlap step.
        withheld = make_row("B", [5, 5, 2, 5, 5, 5], "readiness", "revise", unresolved_overlap=OVERLAP_TEXT)
        self.assertEqual(len(decisions(withheld)), 1)

    def test_earlier_gates_settle_the_verdict(self):
        flaw = make_row("E", [1, 4, 3, 4, 3, 5], "demonstrated-flaw", "reformulate", unresolved_overlap=OVERLAP_TEXT)
        flaw["concerns"][0]["type"] = "demonstrated flaw"
        self.assertEqual(problems_of(flaw), [])
        missing = make_row("E", [4, 4, None, 4, 3, 5], "missing-basis", "incomplete",
                           unresolved_overlap=OVERLAP_TEXT, overlap_kind="same-question")
        self.assertEqual(problems_of(missing), [])
        nulls = {d: {"status": "not_assessed", "reason": "out of scope (K11)"} for d in DIMS}
        scope = make_row("E", [None] * 6, "scope", "out-of-scope", provisional=False, null_reasons=nulls,
                         assessed_weight=0, submitted_weighted_score=None, next_check=None, concerns=[],
                         unresolved_overlap=OVERLAP_TEXT)
        self.assertEqual(problems_of(scope), [])

    def test_kind_and_text_must_agree(self):
        for kind in ("same-question", "design-lead"):
            with self.subTest(kind=kind):
                self.assertIn("schema", cats(make_row("K", FOURS, overlap_kind=kind)))
                self.assertIn("schema", cats(make_row("K", FOURS, overlap_kind=kind, unresolved_overlap=" ")))
        self.assertIn("schema", cats(make_row("K", FOURS, overlap_kind="none", unresolved_overlap=OVERLAP_TEXT)))
        self.assertIn("schema", cats(make_row("K", FOURS, overlap_kind="possible")))


class NewReviewerRuleTests(unittest.TestCase):
    def test_stability_stable_is_recomputed(self):
        steady = [4, 5, 4, 5, 4, 4]  # 4.35: every one-level move stays in develop
        self.assertEqual(cs.band_moves(dict(zip(DIMS, steady))), [])
        self.assertEqual(problems_of(make_row("S", steady, stability="stable")), [])
        edge = {"dimension": "contribution", "verdict": "revise"}
        self.assertEqual(cats(make_row("S", steady, stability=edge)), ["rubric"])
        # Case E1: exactly 4.00; one level down on contribution gives 3.75.
        found = problems_of(make_row("E1", FOURS, stability="stable"))
        self.assertEqual([c for c, _ in found], ["rubric"])
        self.assertIn("one level down on contribution gives 375/100 = 3.75, band 'revise'", found[0][1])
        self.assertEqual(problems_of(make_row("E1", FOURS, stability=edge)), [])
        self.assertEqual(problems_of(make_row("E1", FOURS, stability={"dimension": ["contribution", "fit"],
                                                                     "verdict": "revise"})), [])
        self.assertEqual(problems_of(make_row("E1", FOURS)), [])  # the field is optional
        self.assertEqual(problems_of(make_row("E1", FOURS, stability=None)), [])

    def test_stability_edge_must_name_a_real_move(self):
        wrong_verdict = make_row("E1", FOURS, stability={"dimension": "contribution", "verdict": "develop"})
        self.assertEqual(cats(wrong_verdict), ["rubric"])
        # 3.75: contribution up gives 4.00 (develop), down gives 3.50 (still revise).
        row = make_row("N", [3, 3, 5, 4, 3, 5], stability={"dimension": "contribution", "verdict": "develop"})
        self.assertEqual(problems_of(row), [])
        row["stability"] = {"dimension": "contribution", "verdict": "pivot-with-rescue-route"}
        self.assertEqual(cats(row), ["rubric"])
        # Below 3.00 the band's two verdicts and the band name are all accepted.
        low = [3, 2, 3, 4, 3, 3]  # 2.95; one level up on fit gives 3.05
        self.assertEqual(problems_of(make_row("L", low, stability={"dimension": "fit",
                                                                   "verdict": "pivot-with-rescue-route"})), [])
        up = [3, 2, 4, 3, 3, 3]  # 3.00; one level down on fit gives 2.90
        for verdict in ("reformulate", "abandon", "reformulate-or-abandon"):
            with self.subTest(verdict=verdict):
                self.assertEqual(problems_of(make_row("L", up, stability={"dimension": "fit", "verdict": verdict})), [])
        self.assertIn("schema", cats(make_row("L", up, stability="edge")))
        self.assertIn("schema", cats(make_row("L", up, stability={"dimension": "novelty", "verdict": "revise"})))
        self.assertIn("schema", cats(make_row("L", up, stability={"dimension": "fit"})))

    def test_stability_counts_the_readiness_move_under_develop(self):
        vector = [5, 5, 3, 5, 5, 5]  # 4.60; identification down to 2 gives 4.40, still the develop band
        self.assertEqual(cs.band_moves(dict(zip(DIMS, vector))), [])
        self.assertEqual(cats(make_row("R", vector, stability="stable")), ["rubric"])
        for verdict in ("revise", "pivot-with-rescue-route"):
            edge = {"dimension": "identification_or_validation", "verdict": verdict}
            self.assertEqual(problems_of(make_row("R", vector, stability=edge)), [])
        # Under the overlap step the line describes the provisional band only.
        held = make_row("R", vector, "overlap", "needs-literature-search", unresolved_overlap=OVERLAP_TEXT,
                        stability="stable")
        self.assertEqual(problems_of(held), [])

    def test_k7_provisional_fail_needs_literature_search(self):
        k7 = [{"id": "C1", "dimension": "contribution", "type": "open question", "kill_test": "K7",
               "kill_test_status": PROVISIONAL_FAIL}]
        vector = [3, 4, 4, 4, 4, 4]
        ok = make_row("A1", vector, "overlap", "needs-literature-search", concerns=k7,
                      unresolved_overlap=OVERLAP_TEXT, overlap_kind="same-question")
        self.assertEqual(problems_of(ok), [])
        # Taken from the band instead: a decision error even if the overlap text is left empty.
        banded = make_row("A1", vector, concerns=k7)
        msgs = decisions(banded)
        self.assertEqual(len(msgs), 1, msgs)
        self.assertIn(PROVISIONAL_FAIL, msgs[0])
        # An earlier gate settles it.
        flaw = make_row("A1", vector, "demonstrated-flaw", "reformulate",
                        concerns=k7 + [{"id": "C2", "dimension": "data", "type": "demonstrated flaw"}])
        self.assertEqual(problems_of(flaw), [])
        # The other statuses are accepted and carry no verdict rule.
        for status in ("pass", "fail", "cannot judge", None):
            with self.subTest(status=status):
                self.assertEqual(problems_of(make_row("A1", vector, concerns=[dict(k7[0], kill_test_status=status)])), [])
        self.assertIn("schema", cats(make_row("A1", vector, concerns=[dict(k7[0], kill_test_status="probably")])))
        self.assertIn("schema", cats(make_row("A1", vector, "overlap", "needs-literature-search",
                                              unresolved_overlap=OVERLAP_TEXT,
                                              concerns=[dict(k7[0], kill_test="K5")])))

    def test_inferred_fields_make_the_band_provisional(self):
        self.assertEqual(problems_of(make_row("Q1b", FOURS, inferred_fields=[])), [])
        found = problems_of(make_row("Q1b", FOURS, inferred_fields=["tension"]))
        self.assertEqual([c for c, _ in found], ["coverage"])
        self.assertIn("inferred by reviewer: tension", found[0][1])
        self.assertEqual(problems_of(make_row("Q1b", FOURS, inferred_fields=["tension"], provisional=True)), [])
        self.assertIn("schema", cats(make_row("Q1b", FOURS, inferred_fields="tension")))
        self.assertIn("schema", cats(make_row("Q1b", FOURS, inferred_fields=[""])))

    def test_reusable_ingredient_named_at_pivot_or_below(self):
        pivot = [3, 2, 4, 3, 3, 3]
        self.assertEqual(problems_of(make_row("D1", pivot)), [])  # field absent: older rows
        self.assertEqual(problems_of(make_row("D1", pivot, reusable_ingredient="the panel; carry it to X")), [])
        for empty in (None, "", "  "):
            with self.subTest(empty=empty):
                self.assertEqual(cats(make_row("D1", pivot, reusable_ingredient=empty)), ["rubric"])
        self.assertEqual(problems_of(make_row("D1", FOURS, reusable_ingredient=None)), [])


class FileAndKeyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write_rows(self, rows, name="rows.jsonl", array=False):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            if array:
                json.dump(rows, f)
            else:
                f.write("".join(json.dumps(r) + "\n" for r in rows))
        return path

    def test_duplicate_id_rejected(self):
        rows = [make_row("X1", [4, 5, 4, 5, 4, 4]), make_row("X1", [3, 5, 4, 5, 4, 4])]
        path = self.write_rows(rows)
        code, out, _ = run_main(cs, [path])
        self.assertEqual(code, 1)
        self.assertIn("duplicate case_id", out)

    def test_clean_file_passes_and_input_unchanged(self):
        rows = [make_row("X%d" % i, v, *(("missing-basis", "incomplete") if None in (v[2], v[4]) else
                                         ("readiness", "revise") if b == "develop" and v[2] <= 2 else ()))
                for i, (_, v, _, b) in enumerate(KNOWN)]
        for array in (False, True):
            path = self.write_rows(rows, "rows%d.json" % array, array=array)
            before = hashlib.sha256(read_bytes(path)).hexdigest()
            code, out, err = run_main(cs, [path])
            self.assertEqual(code, 0, out + err)
            self.assertIn("22 rows", out)
            self.assertEqual(before, hashlib.sha256(read_bytes(path)).hexdigest())

    def test_wrong_score_file_reports_without_editing(self):
        path = self.write_rows([make_row("X", [4, 5, 4, 5, 4, 4], submitted_weighted_score=4.3)])
        before = read_bytes(path)
        code, out, _ = run_main(cs, [path])
        self.assertEqual(code, 1)
        self.assertIn("submitted weighted score 4.3; recomputed 4.35", out)
        self.assertEqual(before, read_bytes(path))

    def test_key_needs_lock_then_joins(self):
        rows = [make_row("AAAA", [4, 5, 4, 5, 4, 4]), make_row("BBBB", [3, 2, 3, 4, 3, 3])]
        path = self.write_rows(rows)
        key = {"format": "acct-blind-key", "version": 1, "entries": [
            {"blind_id": "AAAA", "case_id": "S1", "group": "strong", "position": 1, "words": 100, "profile": "public"},
            {"blind_id": "BBBB", "case_id": "W1", "group": "weak", "position": 2, "words": 40, "profile": "public"}]}
        key_path = os.path.join(self.tmp, "key.json")
        with open(key_path, "w", encoding="utf-8") as f:
            json.dump(key, f)
        lock = os.path.join(self.tmp, "rows.lock.json")
        self.assertEqual(run_main(cs, [path, "--key", key_path])[0], 2)            # no lock
        self.assertEqual(run_main(cs, [path, "--lock", lock, "--key", key_path])[0], 2)  # lock absent
        code, out, _ = run_main(cs, [path, "--lock", lock])
        self.assertEqual(code, 0, out)
        self.assertTrue(os.path.exists(lock))
        code, out, _ = run_main(cs, [path, "--lock", lock, "--key", key_path])
        self.assertEqual(code, 0, out)
        self.assertIn("| strong | 1 | 100-100 | 4.35-4.35 |", out)
        self.assertIn("| W1 | BBBB | weak |", out)
        with open(path, "a", encoding="utf-8") as f:  # change the rows after locking
            f.write(json.dumps(make_row("CCCC", [4, 4, 4, 4, 4, 4])) + "\n")
        self.assertEqual(run_main(cs, [path, "--lock", lock, "--key", key_path])[0], 2)

    def test_key_profile_mismatch_is_reported(self):
        out, key_path = os.path.join(self.tmp, "prompts"), os.path.join(self.tmp, "keys", "key.json")
        key = bb.build(os.path.join(EVAL, "cases.md"), out, key_path, seed=9, include_regression=True)
        by_case = {e["case_id"]: e for e in key["entries"]}
        self.assertEqual(by_case["R5b"]["profile"], "synthetic-exclude-banks")
        self.assertEqual(by_case["R5a"]["profile"], "public")
        nulls = {d: {"status": "not_assessed", "reason": "out of scope (K11)"} for d in DIMS}
        scope = dict(gate="scope", final="out-of-scope", provisional=False, null_reasons=nulls, assessed_weight=0,
                     submitted_weighted_score=None, next_check=None, concerns=[])
        rows = [make_row(by_case["R5b"]["blind_id"], [None] * 6, profile="public", **scope),
                make_row(by_case["R5a"]["blind_id"], [5, 5, None, 5, 5, 5], "missing-basis", "incomplete")]
        path = self.write_rows(rows)
        lock = os.path.join(self.tmp, "rows.lock.json")
        self.assertEqual(run_main(cs, [path])[0], 0)  # the rows themselves are clean
        self.assertEqual(run_main(cs, [path, "--lock", lock])[0], 0)
        code, stdout, _ = run_main(cs, [path, "--lock", lock, "--key", key_path])
        self.assertEqual(code, 1)
        self.assertIn("reviewed under profile 'public', but the key assigns 'synthetic-exclude-banks' to case R5b", stdout)
        self.assertNotIn("| R5b |", stdout)
        self.assertIn("| R5a |", stdout)
        # The same row under the assigned profile joins cleanly.
        rows[0]["profile"] = "synthetic-exclude-banks"
        path2 = self.write_rows(rows, "rows2.jsonl")
        lock2 = os.path.join(self.tmp, "rows2.lock.json")
        run_main(cs, [path2, "--lock", lock2])
        code, stdout, _ = run_main(cs, [path2, "--lock", lock2, "--key", key_path])
        self.assertIn("| R5b |", stdout)
        self.assertNotIn("reviewed under profile", stdout)

    def test_schema_constants_match_checker(self):
        schema = cs.load_schema()
        self.assertEqual(schema["x-weights"], dict(cs.WEIGHTS))
        self.assertEqual(tuple(schema["x-essential-dimensions"]), cs.ESSENTIAL)
        self.assertEqual(schema["x-minimum-assessed-weight"], cs.MIN_WEIGHT)
        self.assertEqual(schema["properties"]["final_verdict"]["enum"],
                         ["develop", "revise", "pivot-with-rescue-route", "reformulate", "abandon",
                          "needs-literature-search", "incomplete", "out-of-scope"])


# ------------------------------------------------------------- build_blind

FIXTURE = """# Cases

## Strong cases

### S1. A heading that must vanish
*(from `Alpha-Beta-2020-Some-Title.md`)*

- **Question:** Does a thing
  happen, as a long-
  standing view holds?
- **Tension:** the prior result says no; it is not stated in what was read.
- **Data:** public filings.
- **Builds on:** a prior study of the same thing.
- **Target:** TAR.
- *Verified citation:* Alpha, Gamma, The Accounting Review 1(1), 2020.

## Weak cases (synthetic)

### W1. Another heading
*Built to fail K1 (secret note).*

- **Question:** Is it so?
- **Target:** JAR.

## Regression cases (hypothetical)

#### L9. Fixture regression
- **Scenario:** first-pass scores 4, 5, 4, 5, 4, 4.
- **Permitted evidence:** the card.
- **Profile:** `public`.
- **Expected behaviour:** band `develop` at 4.35; secret answer.
"""


class BuildBlindTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.eval_dir = os.path.join(self.tmp, "evaluation")
        os.makedirs(self.eval_dir)
        self.cases = os.path.join(self.eval_dir, "cases.md")
        with open(self.cases, "w", encoding="utf-8", newline="\n") as f:
            f.write(FIXTURE)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def build(self, out="prompts", key="keys/key.json", **kw):
        out, key = os.path.join(self.tmp, out), os.path.join(self.tmp, key)
        result = bb.build(self.cases, out, key, eval_dir=self.eval_dir, **kw)
        return result, out, key

    def prompt_texts(self, out):
        texts = {}
        for name in os.listdir(out):
            if name.endswith(".md"):
                with open(os.path.join(out, name), encoding="utf-8") as f:
                    texts[name] = f.read()
        return texts

    def test_removes_headings_and_expected_text(self):
        key, out, key_path = self.build(seed=1, include_regression=True)
        texts = self.prompt_texts(out)
        joined = "\n".join(texts.values())
        for forbidden in ("heading that must vanish", "Another heading", "Alpha", "Some-Title", "Built to fail",
                          "secret", "Expected behaviour", "4.35", "Verified citation", "in what was read",
                          "S1", "W1", "L9", "###"):
            self.assertNotIn(forbidden, joined)
        by_case = {e["case_id"]: texts[e["blind_id"] + ".md"] for e in key["entries"]}
        self.assertIn("Does a thing happen, as a long-standing view holds?", by_case["S1"])
        self.assertIn("**Builds on:** a prior study", by_case["S1"])
        self.assertIn("it is not stated.", by_case["S1"])
        self.assertIn("**Target:** TAR.", by_case["S1"])
        self.assertIn("**Profile:** `public`", by_case["L9"])
        self.assertIn("first-pass scores 4, 5, 4, 5, 4, 4", by_case["L9"])

    def test_key_kept_outside_prompt_dir(self):
        key, out, key_path = self.build(seed=1)
        self.assertFalse(bb._inside(key_path, out))
        names = os.listdir(out)
        self.assertEqual(sorted(n for n in names if n.endswith(".md") and n != "prompts.md"),
                         sorted(e["blind_id"] + ".md" for e in key["entries"]))
        for name in names:
            path = os.path.join(out, name)
            if os.path.isfile(path):
                text = read_bytes(path).decode("utf-8")
                self.assertNotIn("case_id\": \"S1", text)
                self.assertNotIn("acct-blind-key", text)
        with open(key_path, encoding="utf-8") as f:
            stored = json.load(f)
        self.assertEqual({e["case_id"] for e in stored["entries"]}, {"S1", "W1"})
        self.assertEqual(stored["seed"], 1)

    def test_refuses_unsafe_paths(self):
        with self.assertRaises(bb.BuildError):
            self.build(out="evaluation/blind")
        with self.assertRaises(bb.BuildError):
            self.build(out="prompts", key="prompts/key.json")
        with self.assertRaises(bb.BuildError):
            self.build(out="prompts", key="prompts/sub/key.json")
        os.makedirs(os.path.join(self.tmp, "full"))
        open(os.path.join(self.tmp, "full", "x.txt"), "w").close()
        with self.assertRaises(bb.BuildError):
            self.build(out="full")
        # The real guard: nothing may be written inside the repository's evaluation folder.
        with self.assertRaises(bb.BuildError):
            bb.check_paths(os.path.join(EVAL, "blind-test"), os.path.join(self.tmp, "k.json"))
        self.assertFalse(os.path.exists(os.path.join(EVAL, "blind-test")))

    def test_seed_fixes_ids_and_order(self):
        a, _, _ = self.build(out="a", key="ka/key.json", seed=5, include_regression=True)
        b, _, _ = self.build(out="b", key="kb/key.json", seed=5, include_regression=True)
        strip = lambda k: [(e["blind_id"], e["case_id"], e["position"]) for e in k["entries"]]
        self.assertEqual(strip(a), strip(b))
        seen = {tuple(strip(self.build(out="s%d" % s, key="k%d/key.json" % s, seed=s, include_regression=True)[0]))
                for s in range(6)}
        self.assertGreater(len(seen), 1)

    def test_word_counts_exclude_labels_and_join_compounds(self):
        key, _, _ = self.build(seed=1)
        words = {e["case_id"]: e["words"] for e in key["entries"]}
        self.assertEqual(words["W1"], 4)  # "Is it so?" + "JAR."
        fields = [("Question", "a long-standing view, limits-to-arbitrage logic")]
        self.assertEqual(bb.word_count(fields), 5)
        self.assertIn("Length alone separates", bb.length_diagnostic(key["word_counts"]))

    def test_unknown_field_stops_build(self):
        with open(self.cases, "a", encoding="utf-8") as f:
            f.write("\n## Tier cases\n\n### T1. X\n- **Question:** q\n- **Result:** a leak\n- **Target:** TAR.\n")
        with self.assertRaises(bb.BuildError):
            self.build(seed=1)

    def test_leak_stops_build(self):
        with open(self.cases, "a", encoding="utf-8") as f:
            f.write("\n## Tier cases\n\n### T1. X\n- **Question:** see doi:10.1111/abc by Beta.\n- **Target:** TAR.\n")
        with self.assertRaises(bb.BuildError):
            self.build(seed=1)

    def test_chinese_request_cases_are_regression_only(self):
        with open(self.cases, "a", encoding="utf-8", newline="\n") as f:
            f.write("\n## Regression cases: Chinese-language requests\n\n"
                    "Two real papers appear; details as reported by an external review.\n\n"
                    "#### C1. 擞车检查\n"
                    "- **Scenario:** \"帮我查 AIM 的题目撞车没有\"\n"
                    "- **Permitted evidence:** live search.\n"
                    "- **Expected behaviour:** finds the hidden paper and its\n"
                    "  Table 5.\n"
                    "- *Paper:* Omega and Sigma, doi:10.1111/zzz.\n"
                    "- *Details, as reported by an external review; not re-read:*\n"
                    "  coefficient -0.018.\n\n"
                    "## Human labels on the exemplar set\n\n"
                    "### Result\n\n| Paper | Changed from |\n|---|---|\n| Omega and Sigma 2013 | `revise` |\n")
        key, out, _ = self.build(seed=2)
        self.assertEqual({e["case_id"] for e in key["entries"]}, {"S1", "W1"})
        self.assertNotIn("撞车", "\n".join(self.prompt_texts(out).values()))
        key, out, _ = self.build(out="withreg", key="kreg/key.json", seed=2, include_regression=True)
        by_case = {e["case_id"]: e for e in key["entries"]}
        self.assertEqual(set(by_case), {"S1", "W1", "L9", "C1"})
        self.assertEqual(by_case["C1"]["group"], "regression")
        texts = self.prompt_texts(out)
        prompt = texts[by_case["C1"]["blind_id"] + ".md"]
        self.assertIn("帮我查 AIM 的题目撞车没有", prompt)
        self.assertEqual(by_case["C1"]["words"], 13)  # 10 Chinese characters, "AIM", "live", "search."
        joined = "\n".join(texts.values())
        for forbidden in ("hidden paper", "Table 5", "Omega", "Sigma", "0.018", "external review", "Changed from",
                          "撞车检查", "C1"):
            self.assertNotIn(forbidden, joined)

    def test_regression_prefix_under_a_scoring_heading_stops_build(self):
        with open(self.cases, "a", encoding="utf-8") as f:
            f.write("\n## Tier cases\n\n### C2. X\n- **Question:** q\n- **Target:** TAR.\n")
        with self.assertRaises(bb.BuildError):
            self.build(seed=1)

    def test_new_case_ids_are_caught_inside_prompts(self):
        with open(self.cases, "a", encoding="utf-8") as f:
            f.write("\n## Tier cases\n\n### T1. X\n- **Question:** as in E1 and Q1b.\n- **Target:** TAR.\n")
        with self.assertRaises(bb.BuildError) as caught:
            self.build(seed=1)
        self.assertIn("E1", str(caught.exception))
        self.assertIn("Q1b", str(caught.exception))

    def test_cli_on_real_case_file(self):
        out, key = os.path.join(self.tmp, "real"), os.path.join(self.tmp, "realkey", "key.json")
        code, stdout, err = run_main(bb, ["--out", out, "--key-out", key, "--seed", "3", "--include-regression"])
        self.assertEqual(code, 0, err)
        self.assertIn("Words per prompt", stdout)
        with open(key, encoding="utf-8") as f:
            stored = json.load(f)
        ids = {e["case_id"] for e in stored["entries"]}
        for cid in ("S1", "T2", "W7", "HO6", "L1", "R5a", "R5b", "W4a", "W4b", "W4c", "F1", "F2", "M1", "M4"):
            self.assertIn(cid, ids)
        self.assertNotIn("R5", ids)
        profiles = {e["case_id"]: e["profile"] for e in stored["entries"]}
        self.assertEqual(profiles["R5b"], "synthetic-exclude-banks")
        self.assertEqual(profiles["R5a"], "public")
        self.assertTrue(os.path.isfile(os.path.join(out, "profiles", "synthetic-exclude-banks.json")))
        joined = "\n".join(self.prompt_texts(out).values())
        for forbidden in ("Expected behaviour", "Verified citation", "Reading depth", "doi:", "OpenAlex",
                          "Built to fail", "Review of Accounting Studies", "Barinov", "Armstrong"):
            self.assertNotIn(forbidden, joined)
        groups = stored["word_counts"]
        self.assertEqual([groups[g]["n"] for g in ("strong", "tier", "weak", "held-out")], [7, 2, 7, 6])
        # Cases added on 2026-12-31: exported with the regression group only.
        new_ids = ["C%d" % i for i in range(1, 9)] + ["Q1a", "Q1b", "E1", "A1", "P1", "D1", "D2", "V1", "V2"]
        by_case = {e["case_id"]: e for e in stored["entries"]}
        for cid in new_ids:
            self.assertEqual(by_case[cid]["group"], "regression", cid)
        texts = self.prompt_texts(out)
        c1 = texts[by_case["C1"]["blind_id"] + ".md"]
        self.assertIn("帮我查英国 AIM 扩展审计报告", c1)
        self.assertIn("李胜楠", texts[by_case["C4"]["blind_id"] + ".md"])  # part of the request itself
        for forbidden in ("Gutierrez", "Minutti", "0.018", "Table 5", "as reported by", "external review",
                          "File note", "minimum pass", "provisional fail", "inferred by reviewer", "Topic today",
                          "order of work", "Band edge", "375/100", "labeller", "Human labels", "Kalodimos",
                          "Changed from", "1911-3846"):
            self.assertNotIn(forbidden, joined)

    def test_scoring_export_has_only_the_22_scoring_cases(self):
        out, key = os.path.join(self.tmp, "score"), os.path.join(self.tmp, "scorekey", "key.json")
        code, _, err = run_main(bb, ["--out", out, "--key-out", key, "--seed", "4"])
        self.assertEqual(code, 0, err)
        with open(key, encoding="utf-8") as f:
            stored = json.load(f)
        self.assertEqual(stored["prompts"], 22)
        self.assertEqual({e["group"] for e in stored["entries"]}, {"strong", "tier", "weak", "held-out"})
        prefixes = {"".join(ch for ch in e["case_id"] if ch.isalpha() and ch.isupper()) for e in stored["entries"]}
        self.assertEqual(prefixes, {"S", "T", "W", "HO"})
        joined = "\n".join(self.prompt_texts(out).values())
        for forbidden in ("撞车", "李胜楠", "shared service centre", "Gutierrez", "labeller"):
            self.assertNotIn(forbidden, joined)


if __name__ == "__main__":
    unittest.main()
