#!/usr/bin/env python3
"""Check review rows from an evaluation run. Never edits its input.

    python evaluation/check_scores.py ROWS                      # check only
    python evaluation/check_scores.py ROWS --lock LOCK          # check, then lock
    python evaluation/check_scores.py ROWS --lock LOCK --key KEY  # join the key

ROWS holds one review row per case (`evaluation/schema.json`), as JSON lines
or as one JSON array. The checker:

1. validates every row against the schema (a hand-written validator for the
   subset of JSON Schema the file uses) and rejects duplicate case IDs;
2. recomputes assessed weight, weighted score and band with exact integer
   arithmetic: weights 25, 20, 20, 15, 10, 10; the numerator is compared with
   threshold x assessed weight (4.00 develop, 3.50 revise, 3.00
   pivot-with-rescue-route, below that reformulate or abandon); assessed
   weight below 70 is incomplete; only the displayed score is rounded;
3. checks the claimed decision step (gate) against its prerequisites in
   `skills/acct-idea-reviewer/references/calibration.md`, including the two
   records that contradict themselves: a named unresolved same-question
   overlap (or a K7 "provisional fail (from abstract)") beside a verdict
   taken from the band, and a design lead reported as
   needs-literature-search;
4. recomputes the stability line: whether moving one scored dimension one
   level, up or down, changes the band;
5. reports problems in separate groups: schema, arithmetic, coverage,
   decision and rubric. Arithmetic regressions and research disagreements
   stay apart.

Locking: `--lock LOCK` writes the SHA-256 of ROWS to LOCK (once; an existing
lock is verified instead). `--key KEY` is refused unless LOCK exists and
matches ROWS, so the hidden key from `build_blind.py` is joined only after
the outputs are locked. With the key it prints per-group and per-case
tables built from the recomputed numbers.

Exit status: 0 no problems, 1 problems found, 2 unreadable input, lock or
key failure. Standard library only.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from collections import Counter, OrderedDict
from decimal import Decimal, InvalidOperation

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SCHEMA = os.path.join(HERE, "schema.json")

WEIGHTS = OrderedDict([
    ("contribution", 25),
    ("tension", 20),
    ("identification_or_validation", 20),
    ("importance", 15),
    ("data", 10),
    ("fit", 10),
])
DIMS = tuple(WEIGHTS)
# Thresholds in hundredths; each band includes its lower bound.
THRESHOLDS = (("develop", 400), ("revise", 350), ("pivot-with-rescue-route", 300))
BELOW = "reformulate-or-abandon"
MIN_WEIGHT = 70
ESSENTIAL = ("identification_or_validation", "data")
ID_DIM = "identification_or_validation"

GATE_VERDICTS = {
    "scope": ("out-of-scope",),
    "demonstrated-flaw": ("reformulate", "abandon"),
    "missing-basis": ("incomplete",),
    "overlap": ("needs-literature-search",),
    "readiness": ("revise", "pivot-with-rescue-route"),
}
BAND_VERDICTS = {
    "develop": ("develop",),
    "revise": ("revise",),
    "pivot-with-rescue-route": ("pivot-with-rescue-route",),
    BELOW: ("reformulate", "abandon"),
}
CATEGORIES = ("schema", "arithmetic", "coverage", "decision", "rubric")
# Decision steps that come before the overlap step (calibration.md).
READINESS_MOVE = "develop, withheld by readiness"
MOVE_VERDICTS = dict(BAND_VERDICTS, **{READINESS_MOVE: GATE_VERDICTS["readiness"]})
EARLIER_GATES = ("scope", "demonstrated-flaw", "missing-basis")
PROVISIONAL_FAIL = "provisional fail (from abstract)"
# Verdicts at which a report names a reusable ingredient.
INGREDIENT_VERDICTS = ("pivot-with-rescue-route", "reformulate", "abandon")


# ---------------------------------------------------------------- arithmetic

def band_for(numerator, weight):
    """Band from the exact integer comparison, or None when nothing is scored."""
    if weight == 0:
        return None
    for band, hundredths in THRESHOLDS:
        if numerator * 100 >= hundredths * weight:
            return band
    return BELOW


def display_hundredths(numerator, weight):
    """(rounded half up, set of accepted values). On an exact tie at the third
    decimal both neighbours are accepted."""
    twice = 200 * numerator
    up = (twice + weight) // (2 * weight)
    if twice % (2 * weight) == weight:
        return up, {up, up - 1}
    return up, {up}


def fmt(hundredths):
    return "%d.%02d" % divmod(hundredths, 100)


def compute(scores):
    """Recompute from a {dimension: score or None} mapping."""
    numerator = sum(WEIGHTS[d] * scores[d] for d in DIMS if scores.get(d) is not None)
    weight = sum(WEIGHTS[d] for d in DIMS if scores.get(d) is not None)
    result = {"numerator": numerator, "weight": weight, "band": band_for(numerator, weight),
              "hundredths": None, "accepted": set(), "display": None}
    if weight:
        h, accepted = display_hundredths(numerator, weight)
        result.update(hundredths=h, accepted=accepted, display=fmt(h))
    return result


def band_moves(scores, readiness=False):
    """Every one-level move of one scored dimension that changes the band:
    list of (dimension, +1 or -1, numerator, weight, new band). With
    `readiness`, a downward move that leaves the band at develop but takes
    identification to 2 also counts, with READINESS_MOVE as its band."""
    base = compute(scores)
    moves = []
    if base["band"] is None:
        return moves
    for d in DIMS:
        if scores.get(d) is None:
            continue
        for step in (-1, 1):
            if not 1 <= scores[d] + step <= 5:
                continue
            c = compute(dict(scores, **{d: scores[d] + step}))
            if c["band"] != base["band"]:
                moves.append((d, step, c["numerator"], c["weight"], c["band"]))
            elif readiness and d == ID_DIM and c["band"] == "develop" and scores[d] + step == 2:
                moves.append((d, step, c["numerator"], c["weight"], READINESS_MOVE))
    return moves


def overlap_state(row):
    """(kind, text). A row without overlap_kind is read as same-question when
    it names an unresolved overlap, and as none otherwise."""
    text = (row.get("unresolved_overlap") or "").strip()
    kind = row.get("overlap_kind")
    if kind is None:
        kind = "same-question" if text else "none"
    return kind, text


# ------------------------------------------------------------ schema subset

def _type_ok(value, name):
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "string":
        return isinstance(value, str)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "null":
        return value is None
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    raise ValueError("schema uses unsupported type %r" % name)


def _resolve(ref, root):
    if not ref.startswith("#/"):
        raise ValueError("only local $ref is supported: %r" % ref)
    node = root
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def validate(value, schema, root=None, path="$"):
    """Errors for `value` against the subset of JSON Schema used in schema.json."""
    root = schema if root is None else root
    if "$ref" in schema:
        return validate(value, _resolve(schema["$ref"], root), root, path)
    errors = []
    if "type" in schema:
        names = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_type_ok(value, n) for n in names):
            return ["%s: expected %s, got %s" % (path, " or ".join(names), _describe(value))]
    if "const" in schema and value != schema["const"]:
        errors.append("%s: must be %r" % (path, schema["const"]))
    if "enum" in schema and not any(value == e and type(value) is type(e) for e in schema["enum"]):
        errors.append("%s: %r is not one of %s" % (path, value, ", ".join(repr(e) for e in schema["enum"])))
    if isinstance(value, str):
        if len(value.strip()) < schema.get("minLength", 0):
            errors.append("%s: must not be empty" % path)
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append("%s: %r does not match %s" % (path, value, schema["pattern"]))
    if _type_ok(value, "number"):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append("%s: %r is below %r" % (path, value, schema["minimum"]))
        if "maximum" in schema and value > schema["maximum"]:
            errors.append("%s: %r is above %r" % (path, value, schema["maximum"]))
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append("%s: missing field %r" % (path, key))
        props = schema.get("properties", {})
        for key, item in value.items():
            if key in props:
                errors.extend(validate(item, props[key], root, "%s.%s" % (path, key)))
            elif schema.get("additionalProperties", True) is False:
                errors.append("%s: unknown field %r" % (path, key))
    if isinstance(value, list):
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(validate(item, schema["items"], root, "%s[%d]" % (path, i)))
        if schema.get("uniqueItems"):
            seen = [json.dumps(v, sort_keys=True) for v in value]
            if len(seen) != len(set(seen)):
                errors.append("%s: items are not unique" % path)
    if "anyOf" in schema and all(validate(value, sub, root, path) for sub in schema["anyOf"]):
        errors.append("%s: %s matches none of the allowed forms" % (path, json.dumps(value, ensure_ascii=False)))
    for sub in schema.get("allOf", []):
        if "if" in sub:
            if not validate(value, sub["if"], root, path):
                errors.extend(validate(value, sub.get("then", {}), root, path))
        else:
            errors.extend(validate(value, sub, root, path))
    return errors


def _describe(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    return type(value).__name__


def load_schema(path=DEFAULT_SCHEMA):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- row rules

def check_row(row, schema):
    """List of (category, message) for one parsed row."""
    problems = [("schema", m) for m in validate(row, schema)]
    if problems or not isinstance(row, dict):
        return problems  # rules below assume a structurally valid row
    scores = row["scores"]
    reasons = row["null_reasons"]
    for d in reasons:
        if scores[d] is not None:
            problems.append(("schema", "null_reasons.%s given, but %s is scored %d" % (d, d, scores[d])))
    not_assessed = [d for d in DIMS if scores[d] is None and reasons.get(d, {}).get("status") == "not_assessed"]
    c = compute(scores)
    gate, verdict = row["gate"], row["final_verdict"]
    band_claim = row["band"]["value"]
    overlap_kind, overlap_text = overlap_state(row)
    if overlap_kind == "none" and overlap_text:
        problems.append(("schema", "overlap_kind 'none', but unresolved_overlap names something: "
                         "clear the text or set overlap_kind to same-question or design-lead"))
    for x in row["concerns"]:
        if x.get("kill_test_status") == PROVISIONAL_FAIL and x.get("kill_test") != "K7":
            problems.append(("schema", "concern %s: status %r belongs to K7 only" % (x["id"], PROVISIONAL_FAIL)))

    # arithmetic
    if row["assessed_weight"] != c["weight"]:
        problems.append(("arithmetic", "assessed weight %d; recomputed %d" % (row["assessed_weight"], c["weight"])))
    submitted = row["submitted_weighted_score"]
    if c["weight"] == 0:
        if submitted is not None:
            problems.append(("arithmetic", "weighted score %s submitted, but no dimension is scored" % submitted))
    elif submitted is None:
        problems.append(("arithmetic", "no weighted score submitted; recomputed %s (%d/%d)"
                         % (c["display"], c["numerator"], c["weight"])))
    else:
        try:
            got = Decimal(str(submitted)) * 100
        except InvalidOperation:
            got = None
        if got is None or got != got.to_integral_value() or int(got) not in c["accepted"]:
            alt = "" if len(c["accepted"]) == 1 else " (exact tie; %s also accepted)" % fmt(min(c["accepted"]))
            problems.append(("arithmetic", "submitted weighted score %s; recomputed %s%s (%d/%d)"
                             % (submitted, c["display"], alt, c["numerator"], c["weight"])))
    if band_claim != c["band"]:
        if c["band"] is None:
            problems.append(("arithmetic", "band %r claimed, but no dimension is scored" % band_claim))
        else:
            problems.append(("arithmetic", "band %r; recomputed %r (numerator %d against threshold x weight)"
                             % (band_claim, c["band"], c["numerator"])))

    # coverage
    need_provisional = []
    if not_assessed:
        need_provisional.append("%s not assessed" % ", ".join(not_assessed))
    if 0 < c["weight"] < MIN_WEIGHT:
        need_provisional.append("assessed weight %d below %d" % (c["weight"], MIN_WEIGHT))
    if verdict in ("incomplete", "needs-literature-search"):
        need_provisional.append("final verdict %s" % verdict)
    inferred = row.get("inferred_fields") or []
    if inferred:
        need_provisional.append("inferred by reviewer: %s" % ", ".join(inferred))
    if need_provisional and c["weight"] and not row["band"]["provisional"]:
        problems.append(("coverage", "band must be provisional (%s)" % "; ".join(need_provisional)))

    # decision
    def dec(msg):
        problems.append(("decision", msg))

    if gate != "band" and not (row["gate_basis"] or "").strip():
        dec("gate %r needs a gate_basis" % gate)
    if row["next_check"] is None and gate != "scope":
        dec("next_check is required unless the idea is out of scope")
    if gate in GATE_VERDICTS:
        if verdict not in GATE_VERDICTS[gate]:
            dec("gate %r cannot give final verdict %r (allowed: %s)" % (gate, verdict, ", ".join(GATE_VERDICTS[gate])))
    elif c["band"] is None:
        dec("gate 'band' with no scored dimension")
    elif verdict not in BAND_VERDICTS[c["band"]]:
        dec("gate 'band' but final verdict %r differs from the recomputed band %r" % (verdict, c["band"]))
    if 0 < c["weight"] < MIN_WEIGHT and gate not in ("scope", "demonstrated-flaw", "missing-basis"):
        dec("assessed weight %d is below %d: decision step 3 returns incomplete" % (c["weight"], MIN_WEIGHT))
    essential_missing = [d for d in ESSENTIAL if d in not_assessed]
    if essential_missing and gate in ("overlap", "readiness", "band"):
        dec("%s not assessed: decision step 3 returns incomplete before step %s"
            % (", ".join(essential_missing), {"overlap": 4, "readiness": 5, "band": 5}[gate]))

    ready = row["readiness"]
    ident = scores[ID_DIM]
    if gate != "scope" and reasons.get(ID_DIM, {}).get("status") == "not_applicable":
        dec("identification_or_validation cannot be not_applicable: a measurement idea scores validation "
            "credibility and an analytical idea scores the model (rubric.md); use not_assessed if the basis is missing")
    if gate == "scope":
        scored = [d for d in DIMS if scores[d] is not None]
        if scored:
            dec("out of scope (K11) but %s scored; K11 ends the review before scoring" % ", ".join(scored))
    elif gate == "demonstrated-flaw":
        if not any(x["type"] == "demonstrated flaw" for x in row["concerns"]):
            dec("gate 'demonstrated-flaw' without a concern of type 'demonstrated flaw'")
    elif gate == "missing-basis":
        if not essential_missing and c["weight"] >= MIN_WEIGHT:
            dec("incomplete, but assessed weight is %d and no essential dimension (%s) is not_assessed; "
                "record the missing basis as not_assessed" % (c["weight"], ", ".join(ESSENTIAL)))
    elif gate == "overlap":
        if not overlap_text:
            dec("needs-literature-search without a named unresolved_overlap")
        elif overlap_kind == "design-lead":
            dec("overlap_kind 'design-lead' cannot give needs-literature-search: a design lead (same shock or "
                "method, another question) is recorded and the decision order continues")
    elif gate == "readiness":
        if c["band"] != "develop":
            dec("readiness applies only to the develop band; recomputed band is %r" % c["band"])
        failed = ready.get("failed_condition") if ready else None
        if not (ident is not None and ident <= 2) and not failed:
            dec("readiness withheld develop, but identification_or_validation is %s and no failed condition is stated" % ident)
        if not row["concerns"]:
            dec("readiness withheld develop without naming a concern ID")
        repair = ready.get("repair") if ready else None
        if repair == "local" and verdict != "revise":
            dec("a local readiness repair gives revise, not %r" % verdict)
        if repair == "substantive" and verdict != "pivot-with-rescue-route":
            dec("a substantive readiness repair gives pivot-with-rescue-route, not %r" % verdict)
    elif gate == "band" and verdict == "develop":
        if ident is None:
            dec("develop with identification_or_validation null: develop needs a score of 3 or more")
        elif ident <= 2:
            dec("develop with identification_or_validation %d: readiness fails at 2 or below" % ident)
        if ready and ready.get("failed_condition"):
            dec("develop although readiness condition %r is recorded as failed" % ready["failed_condition"])
        if scores["contribution"] is not None and scores["contribution"] <= 2 and not (ready and (ready.get("increment") or "").strip()):
            dec("develop with contribution %d: readiness needs the concrete incremental observation (readiness.increment)"
                % scores["contribution"])
    if c["band"] == "develop" and gate != "scope" and ready is None:
        dec("band develop needs a readiness record")
    # Step 4 comes before readiness and the band: an open same-question
    # overlap cannot sit beside a verdict taken from either.
    if gate in ("readiness", "band") and overlap_kind == "same-question" and overlap_text:
        dec("unresolved same-question overlap is named, but gate %r gives final verdict %r: decision step 4 "
            "expects needs-literature-search (gate 'overlap') unless scope, a demonstrated flaw or a missing "
            "basis settled the verdict first" % (gate, verdict))
    k7_provisional = [x["id"] for x in row["concerns"]
                      if x.get("kill_test") == "K7" and x.get("kill_test_status") == PROVISIONAL_FAIL]
    if k7_provisional and gate not in EARLIER_GATES and verdict != "needs-literature-search":
        dec("K7 %r (%s) with final verdict %r: expected needs-literature-search until the paper is read, "
            "unless an earlier gate applies" % (PROVISIONAL_FAIL, ", ".join(k7_provisional), verdict))

    # rubric
    ids = [x["id"] for x in row["concerns"]]
    dup = sorted(i for i, n in Counter(ids).items() if n > 1)
    if dup:
        problems.append(("rubric", "concern IDs repeated: %s" % ", ".join(dup)))
    covered = {x["dimension"] for x in row["concerns"]}
    for d in DIMS:
        if scores[d] is not None and scores[d] <= 3 and d not in covered:
            problems.append(("rubric", "%s scored %d without a concern on that dimension" % (d, scores[d])))
    stability = row.get("stability")
    if stability is not None and c["band"] is not None:
        # The readiness move changes a verdict, so it counts only when the
        # line describes a develop verdict, not a provisional band.
        moves = band_moves(scores, readiness=(gate == "band" and verdict == "develop"))

        def show(move):
            d, step, num, weight, band = move
            return "one level %s on %s gives %d/%d = %s, band %r" % (
                "down" if step < 0 else "up", d, num, weight, fmt(display_hundredths(num, weight)[0]), band)

        if stability == "stable":
            if moves:
                problems.append(("rubric", "stability 'stable', but %s" % "; ".join(show(m) for m in moves)))
        else:
            named, other = stability["dimension"], stability["verdict"]
            named = [named] if isinstance(named, str) else named
            mine = [m for m in moves if m[0] in named]
            idle = [d for d in named if d not in {m[0] for m in moves}]
            label = ", ".join(named)
            if not moves:
                problems.append(("rubric", "stability names a band edge on %s, but no one-level move of one "
                                 "dimension changes the band %r: the line should say stable" % (label, c["band"])))
            elif idle:
                problems.append(("rubric", "stability names %s, but one level on %s does not change the band; %s"
                                 % (label, ", ".join(idle), "; ".join(show(m) for m in moves))))
            elif not any(other == m[4] or other in MOVE_VERDICTS[m[4]] for m in mine):
                problems.append(("rubric", "stability says one level on %s gives %r; recomputed: %s"
                                 % (label, other, "; ".join(show(m) for m in mine))))
    if "reusable_ingredient" in row and verdict in INGREDIENT_VERDICTS \
            and not (row["reusable_ingredient"] or "").strip():
        problems.append(("rubric", "final verdict %r without a reusable ingredient: name one, or write "
                         "'none identified'" % verdict))
    return problems


# ------------------------------------------------------------------ loading

def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def parse_rows(data):
    """(rows, errors). rows: list of (label, value). Accepts a JSON array or JSON lines."""
    text = data.decode("utf-8-sig")
    if text.lstrip().startswith("["):
        try:
            values = json.loads(text)
        except ValueError as e:
            return [], ["not valid JSON: %s" % e]
        return [("item %d" % (i + 1), v) for i, v in enumerate(values)], []
    rows, errors = [], []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(("line %d" % n, json.loads(line)))
        except ValueError as e:
            errors.append("line %d: not valid JSON: %s" % (n, e))
    return rows, errors


def check_rows(rows, schema):
    """Report for parsed rows: {'results': [...], 'problems': [(where, category, msg)]}."""
    results, problems = [], []
    seen = {}
    for label, row in rows:
        cid = row.get("case_id") if isinstance(row, dict) else None
        where = cid if isinstance(cid, str) and cid else label
        if isinstance(cid, str) and cid:
            if cid in seen:
                problems.append((where, "schema", "duplicate case_id (also %s); row rejected" % seen[cid]))
                results.append({"where": where, "row": row, "valid": False, "duplicate": True})
                continue
            seen[cid] = label
        found = check_row(row, schema) if isinstance(row, dict) else [("schema", "row is not a JSON object")]
        problems.extend((where, cat, msg) for cat, msg in found)
        valid = not any(cat == "schema" for cat, _ in found)
        results.append({"where": where, "row": row, "valid": valid, "duplicate": False,
                        "computed": compute(row["scores"]) if valid else None,
                        "categories": sorted({cat for cat, _ in found})})
    return {"results": results, "problems": problems}


# ------------------------------------------------------------- lock and key

def sha256(data):
    return hashlib.sha256(data).hexdigest()


def handle_lock(lock_path, rows_path, data, n_rows, need_existing):
    """(ok, message)."""
    digest = sha256(data)
    if os.path.exists(lock_path):
        try:
            with open(lock_path, encoding="utf-8") as f:
                lock = json.load(f)
        except (OSError, ValueError) as e:
            return False, "lock %s is unreadable (%s)" % (lock_path, e)
        if lock.get("rows_sha256") != digest:
            return False, "ROWS changed after it was locked (lock %s)" % lock_path
        return True, "lock verified: %s" % digest[:16]
    if need_existing:
        return False, "--key needs an existing lock; run once with --lock first, then join the key"
    lock = {"format": "acct-review-lock", "version": 1, "rows_file": os.path.basename(rows_path),
            "rows_sha256": digest, "rows": n_rows,
            "locked_at": datetime.datetime.now().replace(microsecond=0).isoformat()}
    with open(lock_path, "x", encoding="utf-8", newline="\n") as f:
        json.dump(lock, f, indent=2)
        f.write("\n")
    return True, "locked: %s -> %s" % (digest[:16], lock_path)


def load_key(path):
    with open(path, encoding="utf-8") as f:
        key = json.load(f)
    if key.get("format") != "acct-blind-key" or not isinstance(key.get("entries"), list):
        raise ValueError("not a key written by build_blind.py")
    return key


def join_key(report, key):
    """(tables text, problems)."""
    problems = []
    by_blind = {e["blind_id"]: e for e in key["entries"]}
    rows = {r["where"]: r for r in report["results"] if r["valid"] and not r["duplicate"]}
    for where in sorted(set(rows) - set(by_blind)):
        problems.append((where, "schema", "case_id is not in the key"))
    for blind in sorted(set(by_blind) - set(rows)):
        problems.append((blind, "schema", "no valid row for this prompt (case %s)" % by_blind[blind]["case_id"]))
    issue_cats = {}
    for where, cat, _ in report["problems"]:
        issue_cats.setdefault(where, set()).add(cat)

    joined = []
    for blind, entry in by_blind.items():
        if blind not in rows:
            continue
        r = rows[blind]
        assigned = entry.get("profile") or key.get("profile")
        if not assigned:
            problems.append((blind, "schema", "the key records no profile for case %s; row not joined" % entry["case_id"]))
            continue
        if r["row"]["profile"] != assigned:
            problems.append((blind, "schema", "reviewed under profile %r, but the key assigns %r to case %s; "
                             "row not joined" % (r["row"]["profile"], assigned, entry["case_id"])))
            continue
        joined.append((entry, r["row"], r["computed"], issue_cats.get(blind, set())))
    order = {"strong": 0, "tier": 1, "weak": 2, "held-out": 3, "regression": 4}
    joined.sort(key=lambda j: (order.get(j[0]["group"], 9), _natural(j[0]["case_id"])))

    out = ["", "Per group (recomputed scores):", "",
           "| Group | N | Words | Score range | Bands | Final verdicts | Gates | Provisional | Recognised | Rows with arithmetic / decision problems |",
           "|---|---:|---|---|---|---|---|---:|---:|---|"]
    groups = OrderedDict()
    for j in joined:
        groups.setdefault(j[0]["group"], []).append(j)
    for group, items in groups.items():
        scored = [c["hundredths"] for _, _, c, _ in items if c["hundredths"] is not None]
        rng = "%s-%s" % (fmt(min(scored)), fmt(max(scored))) if scored else "-"
        words = [e.get("words") for e, _, _, _ in items if isinstance(e.get("words"), int)]
        wrng = "%d-%d" % (min(words), max(words)) if words else "-"
        out.append("| %s | %d | %s | %s | %s | %s | %s | %d | %d | %d / %d |" % (
            group, len(items), wrng, rng,
            _counts(c["band"] or "none" for _, _, c, _ in items),
            _counts(r["final_verdict"] for _, r, _, _ in items),
            _counts(r["gate"] for _, r, _, _ in items),
            sum(1 for _, r, _, _ in items if r["band"]["provisional"]),
            sum(1 for _, r, _, _ in items if r["recognition"] != "unfamiliar"),
            sum(1 for *_, cats in items if "arithmetic" in cats or "coverage" in cats),
            sum(1 for *_, cats in items if "decision" in cats)))
    out += ["", "Per case:", "",
            "| Case | Blind ID | Group | Vector | Weight | Score | Band | Gate | Final verdict | Coverage | Recognition | Problems |",
            "|---|---|---|---|---:|---:|---|---|---|---|---|---|"]
    for entry, r, c, cats in joined:
        vec = ",".join("-" if r["scores"][d] is None else str(r["scores"][d]) for d in DIMS)
        out.append("| %s | %s | %s | %s | %d | %s | %s%s | %s | %s | %s | %s | %s |" % (
            entry["case_id"], entry["blind_id"], entry["group"], vec, c["weight"], c["display"] or "-",
            c["band"] or "-", " (prov.)" if r["band"]["provisional"] else "", r["gate"], r["final_verdict"],
            r["coverage"], r["recognition"], ", ".join(sorted(cats)) or "none"))
    return "\n".join(out), problems


def _counts(values):
    c = Counter(values)
    return ", ".join("%s %d" % (k, n) for k, n in sorted(c.items())) or "-"


def _natural(case_id):
    m = re.match(r"([A-Za-z]+)(\d+)(.*)", case_id)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (case_id, 0, "")


# --------------------------------------------------------------------- main

def print_problems(problems, out=None):
    out = out or sys.stdout
    for cat in CATEGORIES:
        items = [(w, m) for w, c, m in problems if c == cat]
        if not items:
            continue
        print("\n%s (%d):" % (cat, len(items)), file=out)
        for where, msg in items:
            print("  %s: %s" % (where, msg), file=out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("rows", help="review rows: JSON lines or a JSON array")
    ap.add_argument("--schema", default=DEFAULT_SCHEMA, help="schema file (default: evaluation/schema.json)")
    ap.add_argument("--lock", help="lock file: written if absent, verified if present")
    ap.add_argument("--key", help="hidden key from build_blind.py; needs a verified --lock")
    args = ap.parse_args(argv)

    try:
        data = read_bytes(args.rows)
        schema = load_schema(args.schema)
    except (OSError, ValueError) as e:
        print("check_scores: %s" % e, file=sys.stderr)
        return 2
    rows, parse_errors = parse_rows(data)
    if parse_errors:
        for e in parse_errors:
            print("check_scores: %s: %s" % (args.rows, e), file=sys.stderr)
        return 2
    report = check_rows(rows, schema)
    problems = list(report["problems"])
    print("check_scores: %s: %d rows" % (args.rows, len(rows)))

    tables = None
    if args.key and not args.lock:
        print("check_scores: --key needs --lock: lock the outputs before joining the key", file=sys.stderr)
        return 2
    if args.lock:
        ok, msg = handle_lock(args.lock, args.rows, data, len(rows), need_existing=bool(args.key))
        print("check_scores: %s" % msg)
        if not ok:
            return 2
    if args.key:
        try:
            key = load_key(args.key)
        except (OSError, ValueError, KeyError) as e:
            print("check_scores: key %s: %s" % (args.key, e), file=sys.stderr)
            return 2
        tables, key_problems = join_key(report, key)
        problems.extend(key_problems)

    print_problems(problems)
    counts = Counter(c for _, c, _ in problems)
    print("\nSummary: %d rows; %s." % (len(rows), ", ".join("%d %s" % (counts.get(c, 0), c) for c in CATEGORIES)))
    if tables:
        print(tables)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
