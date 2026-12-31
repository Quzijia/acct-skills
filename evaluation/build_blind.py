#!/usr/bin/env python3
"""Export the evaluation cases as anonymised prompts, with the key kept apart.

    python evaluation/build_blind.py --out DIR --key-out KEYFILE [--seed N]
        [--include-regression] [--profile evaluation/profiles/public.json]

Reads `evaluation/cases.md` and exports the scoring cases (S, T, W, HO);
`--include-regression` adds the regression cases: every case under a
"Regression" heading (G, L, R, H, W4a to W4c, F, M, the reviewer-rule
cases Q, E, A, P, D and V, and the Chinese-language request cases C1 to
C8). A regression case never enters a scoring export, and a case ID with a
regression prefix placed under a scoring heading stops the build.

Kept for a scoring case: question through target, in file order, including
any "Builds on" field, the stated prior and every explicit gap. Kept for a
regression case: Scenario, Permitted evidence and Profile. Removed: case
headings, source notes, "built to fail" notes, expected behaviour, notes,
reading-depth and citation lines (article identity, journal of
publication) and result history. A few provenance phrases inside kept
fields are neutralised ("not stated in what was read" becomes "not
stated"); after that, any remaining provenance word, DOI, author surname or
case ID in a prompt stops the build.

IDs and order are randomised independently from `--seed` (drawn and
recorded in the key when omitted). The prompts go to `--out`, which must
be outside `evaluation/` and empty. The key (blind ID to case ID, group,
word count, digests) goes to `--key-out`, which must not lie inside
`--out`. The profiles the prompts name are copied to `--out/profiles/`.

Prints word counts per group (field labels excluded, hyphenated compounds
one word, each Chinese character one word) and whether length alone separates the synthetic cases from the
published ones. Standard library only.
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import re
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DEFAULT_CASES = os.path.join(HERE, "cases.md")
PROFILE_DIR = os.path.join(HERE, "profiles")
DEFAULT_PROFILE = os.path.join(PROFILE_DIR, "public.json")

SECTION = re.compile(r"^## (.+?)\s*$")
HEADING = re.compile(r"^#{3,4} ([A-Z]{1,2}\d+[a-z]?)\. (.+?)\s*$")
OTHER_HEADING = re.compile(r"^#{1,6} ")
FIELD = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
SOURCE_NOTE = re.compile(r"\*\(from `([^`]+)`")
CITATION = re.compile(r"\*Verified citation:\*\s*(.+)$")

SCORING_GROUPS = OrderedDict([("S", "strong"), ("T", "tier"), ("W", "weak"), ("HO", "held-out")])
SCORING_SECTIONS = ("Strong", "Tier", "Weak", "Held-out")
SCORING_FIELDS = ("Question", "Tension", "Mechanism", "Setting and design", "Data", "Builds on", "Target")
REGRESSION_FIELDS = ("Scenario", "Permitted evidence", "Profile")
EXCLUDED_FIELDS = ("Expected behaviour", "Note", "Check")
REQUIRED = {"scoring": ("Question", "Target"), "regression": ("Scenario",)}

# Provenance phrases neutralised inside kept fields.
NEUTRALISE = (
    (re.compile(r"\bnot (stated|named) in what was read\b"), r"not \1"),
    (re.compile(r"\(Inferred from the abstract only: "), "(Inferred: "),
    (re.compile(r"\bthe article (says|states)\b"), r"the proposal \1"),
    (re.compile(r"\bfrom sources (?:identified|named) in the text\b"), "from sources not named here"),
    (re.compile(r",? according to the authors' \d{4} summary"), ""),
)
# Words that reveal provenance. Scoring prompts are checked against all of
# them; regression scenarios legitimately talk about abstracts and working
# papers, so they are checked against the universal ones only.
LEAK_UNIVERSAL = (r"\bdoi\b", r"\b10\.\d{4,}/", r"\bSSRN\b", r"\barXiv\b", r"OpenAlex", r"Crossref",
                  r"\.md\b", r"[Bb]uilt to fail", r"\bExpected behaviour\b", r"\bin what was read\b")
LEAK_SCORING = LEAK_UNIVERSAL + (
    r"\b[Aa]bstract\b", r"\b[Aa]rticle\b", r"\b[Pp]ublished\b", r"[Ww]orking[- ]paper", r"\bblog\b",
    r"[Dd]issertation", r"Review of Accounting Studies", r"finance journal", r"\bthe authors\b",
    r"[Ee]xemplar", r"[Cc]alibration", r"[Ss]ynthetic", r"\brun \d\b", r"\bReading depth\b")
# Case IDs that must not appear inside a prompt. The C prefix (the
# Chinese-language request cases) is left out on purpose: scenarios quote
# concern IDs such as C1 and C2.
CASE_REF = re.compile(r"\b(?:HO|[STWGLRHFMQEAPDV])\d+[a-z]?\b")
CJK = re.compile(r"[\u3400-\u9fff]")
ID_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


class BuildError(Exception):
    pass


# ------------------------------------------------------------------ parsing

def _join(parts):
    text = ""
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if text.endswith("-") and len(text) > 1 and text[-2].isalpha() and part[:1].isalpha():
            text += part  # a hyphenated compound broken across lines
        else:
            text = (text + " " + part) if text else part
    return text


def parse_cases(text):
    """List of cases: {id, title, section, kind, group, fields, surnames}."""
    cases, section, case, field = [], "", None, None

    def close():
        if case is not None:
            case["fields"] = [(n, _join(p)) for n, p in case["raw"]]
            del case["raw"]
            cases.append(case)

    for lineno, line in enumerate(text.splitlines(), 1):
        m = SECTION.match(line)
        if m:
            close()
            case, field, section = None, None, m.group(1)
            continue
        m = HEADING.match(line)
        if m:
            close()
            field = None
            cid = m.group(1)
            kind = "regression" if section.startswith("Regression") else (
                "scoring" if section.startswith(SCORING_SECTIONS) else None)
            if kind is None:
                case = None
                continue
            group = "regression"
            if kind == "scoring":
                prefix = re.match(r"[A-Z]+", cid).group(0)
                if prefix not in SCORING_GROUPS:
                    raise BuildError("line %d: case %s has no scoring group" % (lineno, cid))
                group = SCORING_GROUPS[prefix]
            case = {"id": cid, "title": m.group(2), "section": section, "kind": kind, "group": group,
                    "raw": [], "surnames": set(), "line": lineno}
            continue
        if OTHER_HEADING.match(line) or line.strip() == "---":
            close()
            case, field = None, None
            continue
        if case is None:
            continue
        for src in SOURCE_NOTE.findall(line):
            case["surnames"].update(_surnames_from_file(src))
        m = CITATION.search(line)
        if m:
            case["surnames"].update(_surnames_from_citation(m.group(1)))
        m = FIELD.match(line)
        if m:
            name = m.group(1).split(" (")[0].strip()
            allowed = SCORING_FIELDS if case["kind"] == "scoring" else REGRESSION_FIELDS
            if name in allowed:
                field = [m.group(2)]
                case["raw"].append((name, field))
            elif name in EXCLUDED_FIELDS:
                field = None
            else:
                raise BuildError("line %d: case %s has an unknown field %r; add it to the kept or the "
                                 "excluded list in build_blind.py" % (lineno, case["id"], name))
            continue
        if line.startswith("- ") or not line.strip() or not line[:1].isspace():
            field = None  # an italic note bullet, a note line, or a blank line
            continue
        if field is not None:
            field.append(line)
    close()
    seen = set()
    for c in cases:
        if c["id"] in seen:
            raise BuildError("case %s appears twice in the case file" % c["id"])
        seen.add(c["id"])
        names = [n for n, _ in c["fields"]]
        for req in REQUIRED[c["kind"]]:
            if req not in names:
                raise BuildError("case %s (line %d) has no %r field" % (c["id"], c["line"], req))
    return cases


def _surnames_from_file(name):
    out = set()
    for token in name.split("-"):
        if re.fullmatch(r"\d{4}", token):
            break
        out.add(token)
    return out


def _surnames_from_citation(text):
    out = set()
    for part in text.split(","):
        part = part.strip()
        if re.search(r"Journal|Review|Accounting|\d", part):
            break
        out.update(w for w in part.split() if not re.fullmatch(r"[A-Z]\.", w))
    return out


# ----------------------------------------------------------------- prompts

def neutralise(text):
    for pattern, repl in NEUTRALISE:
        text = pattern.sub(repl, text)
    return text


def word_count(fields):
    """Words in field texts only (labels excluded); hyphenated compounds count
    once and each Chinese character counts as one word."""
    total = 0
    for _, text in fields:
        for tok in text.split():
            han = len(CJK.findall(tok))
            if han:
                total += han + len(re.findall(r"[A-Za-z0-9]+", CJK.sub(" ", tok)))
            elif re.search(r"[A-Za-z0-9]", tok):
                total += 1
    return total


def find_leaks(case, fields, surnames):
    text = "\n".join(t for _, t in fields)
    found = []
    for pattern in (LEAK_SCORING if case["kind"] == "scoring" else LEAK_UNIVERSAL):
        m = re.search(pattern, text)
        if m:
            found.append(m.group(0))
    found.extend(CASE_REF.findall(text))
    for name in surnames:
        if len(name) >= 3 and re.search(r"\b%s\b" % re.escape(name), text):
            found.append(name)
    return found


def draw_ids(rng, n):
    ids = set()
    while len(ids) < n:
        cand = "".join(rng.choice(ID_ALPHABET) for _ in range(4))
        if not re.fullmatch(r"[A-Z]{1,2}\d+[a-z]?", cand):
            ids.add(cand)
    return sorted(ids)


def render_prompt(blind_id, fields):
    lines = ["# Idea %s" % blind_id, ""]
    lines += ["- **%s:** %s" % (name, text) for name, text in fields]
    return "\n".join(lines) + "\n"


# -------------------------------------------------------------------- paths

def _norm(path):
    return os.path.normcase(os.path.realpath(os.path.abspath(path)))


def _inside(path, parent):
    path, parent = _norm(path), _norm(parent)
    try:
        return os.path.commonpath([path, parent]) == parent
    except ValueError:  # different drives
        return False


def check_paths(out_dir, key_out, eval_dir=HERE):
    if _inside(out_dir, eval_dir):
        raise BuildError("--out must be outside %s (the evaluator must not see the case file)" % eval_dir)
    if _inside(key_out, out_dir):
        raise BuildError("--key-out must not be inside --out; keep the key in a different directory")
    if os.path.isdir(key_out):
        raise BuildError("--key-out names a directory; give a file path")
    if os.path.exists(key_out):
        raise BuildError("%s exists; choose a new key file" % key_out)
    if os.path.exists(out_dir) and (not os.path.isdir(out_dir) or os.listdir(out_dir)):
        raise BuildError("%s exists and is not an empty directory" % out_dir)


def load_profile(path):
    with open(path, encoding="utf-8") as f:
        profile = json.load(f)
    if not isinstance(profile, dict) or not profile.get("profile_id"):
        raise BuildError("%s is not a profile (no profile_id)" % path)
    return profile


def _rel(path):
    path = os.path.abspath(path)
    if _inside(path, REPO):
        return os.path.relpath(path, REPO).replace(os.sep, "/")
    return os.path.basename(path)


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _read(path):
    with open(path, "rb") as f:
        return f.read()


# --------------------------------------------------------------------- build

def build(cases_path, out_dir, key_out, seed=None, include_regression=False,
          profile_path=DEFAULT_PROFILE, eval_dir=HERE, profile_dir=PROFILE_DIR):
    check_paths(out_dir, key_out, eval_dir)
    with open(cases_path, "rb") as f:
        raw = f.read()
    cases = parse_cases(raw.decode("utf-8-sig"))
    selected = [c for c in cases if c["kind"] == "scoring" or (include_regression and c["kind"] == "regression")]
    if not selected:
        raise BuildError("no cases found in %s" % cases_path)
    all_surnames = set().union(*(c["surnames"] for c in cases))
    profile = load_profile(profile_path)
    profiles = OrderedDict([(profile["profile_id"], profile_path)])

    prompts, leaks = [], []
    for c in selected:
        fields = [(n, neutralise(t)) for n, t in c["fields"]]
        found = find_leaks(c, fields, all_surnames)
        if found:
            leaks.append("%s: %s" % (c["id"], ", ".join(sorted(set(found)))))
        case_profile = profile["profile_id"]
        for name, text in fields:
            if name == "Profile":
                m = re.search(r"`([A-Za-z0-9_.-]+)`", text)
                if not m:
                    raise BuildError("case %s: Profile field names no profile in backticks" % c["id"])
                case_profile = m.group(1)
                if case_profile not in profiles:
                    path = os.path.join(profile_dir, case_profile + ".json")
                    if not os.path.isfile(path):
                        raise BuildError("case %s names profile %r, but %s does not exist" % (c["id"], case_profile, path))
                    load_profile(path)
                    profiles[case_profile] = path
        prompts.append({"case": c, "fields": fields, "words": word_count(fields), "profile": case_profile})
    if leaks:
        raise BuildError("provenance would leak into the prompts:\n  " + "\n  ".join(leaks))

    if seed is None:
        seed = int.from_bytes(os.urandom(8), "big")
    rng = random.Random(seed)
    ids = draw_ids(rng, len(prompts))
    rng.shuffle(ids)
    for p, blind in zip(prompts, ids):
        p["blind_id"] = blind
    order = list(prompts)
    rng.shuffle(order)

    os.makedirs(os.path.join(out_dir, "profiles"), exist_ok=True)
    entries, batch = [], []
    search = profile.get("literature", {}).get("search_permitted", False)
    batch += ["# Ideas for review", "",
              "%d ideas in random order. Review each one on its own with acct-idea-reviewer." % len(order),
              "Profile: `%s` (profiles/%s), unless a prompt names another profile."
              % (profile["profile_id"], os.path.basename(profile_path)),
              "Searching: %s." % ("permitted" if search else "not permitted"),
              "Return one row per idea in the format of evaluation/schema.json, with case_id set to the idea ID.",
              ""]
    for pos, p in enumerate(order, 1):
        text = render_prompt(p["blind_id"], p["fields"])
        data = text.encode("utf-8")
        with open(os.path.join(out_dir, p["blind_id"] + ".md"), "x", encoding="utf-8", newline="\n") as f:
            f.write(text)
        batch += [text.replace("# Idea", "## Idea", 1)]
        entries.append(OrderedDict([("blind_id", p["blind_id"]), ("case_id", p["case"]["id"]),
                                    ("group", p["case"]["group"]), ("position", pos), ("words", p["words"]),
                                    ("profile", p["profile"]), ("prompt_sha256", _sha(data))]))
    with open(os.path.join(out_dir, "prompts.md"), "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(batch))
    for path in profiles.values():
        with open(os.path.join(out_dir, "profiles", os.path.basename(path)), "xb") as dst:
            dst.write(_read(path))

    summary = word_summary(entries)
    key = OrderedDict([
        ("format", "acct-blind-key"), ("version", 1),
        ("created", datetime.datetime.now().replace(microsecond=0).isoformat()),
        ("seed", seed), ("source", _rel(cases_path)), ("source_sha256", _sha(raw)),
        ("profile", profile["profile_id"]),
        ("profiles", OrderedDict((pid, _sha(_read(path))) for pid, path in profiles.items())),
        ("include_regression", include_regression), ("prompts", len(entries)),
        ("word_counts", summary), ("entries", entries)])
    key_dir = os.path.dirname(os.path.abspath(key_out))
    os.makedirs(key_dir, exist_ok=True)
    with open(key_out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(key, f, indent=2)
        f.write("\n")
    return key


def word_summary(entries):
    groups = OrderedDict()
    for e in sorted(entries, key=lambda e: e["position"]):
        groups.setdefault(e["group"], []).append(e["words"])
    order = list(SCORING_GROUPS.values()) + ["regression"]
    out = OrderedDict()
    for g in sorted(groups, key=lambda g: order.index(g) if g in order else 99):
        w = groups[g]
        out[g] = OrderedDict([("n", len(w)), ("min", min(w)), ("max", max(w)),
                              ("mean", round(sum(w) / len(w), 1))])
    return out


def length_diagnostic(summary):
    lines = ["Words per prompt (field labels excluded):", "",
             "| Group | N | Min | Max | Mean |", "|---|---:|---:|---:|---:|"]
    for g, s in summary.items():
        lines.append("| %s | %d | %d | %d | %.1f |" % (g, s["n"], s["min"], s["max"], s["mean"]))
    published = [s for g, s in summary.items() if g in ("strong", "tier", "held-out")]
    if "weak" in summary and published:
        weak_max = summary["weak"]["max"]
        pub_min = min(s["min"] for s in published)
        lines.append("")
        if weak_max < pub_min:
            lines.append("Length alone separates the groups: every synthetic (weak) prompt has at most %d words, "
                         "every published prompt (strong, tier, held-out) at least %d. Clean separation by a "
                         "reviewer is therefore weak evidence of judgment." % (weak_max, pub_min))
        else:
            lines.append("Length does not separate synthetic from published prompts (synthetic max %d, "
                         "published min %d)." % (weak_max, pub_min))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True, help="prompt directory (outside evaluation/, empty or new)")
    ap.add_argument("--key-out", required=True, help="key file (JSON), not inside --out")
    ap.add_argument("--seed", type=int, help="seed for IDs and order (drawn and recorded in the key if omitted)")
    ap.add_argument("--include-regression", action="store_true", help="also export the regression cases")
    ap.add_argument("--cases", default=DEFAULT_CASES, help="case file (default: evaluation/cases.md)")
    ap.add_argument("--profile", default=DEFAULT_PROFILE, help="batch profile (default: profiles/public.json)")
    args = ap.parse_args(argv)
    try:
        key = build(args.cases, args.out, args.key_out, args.seed, args.include_regression, args.profile)
    except (BuildError, OSError, ValueError) as e:
        print("build_blind: %s" % e, file=sys.stderr)
        return 2
    print("build_blind: %d prompts in %s; key in %s" % (key["prompts"], args.out, args.key_out))
    print()
    print(length_diagnostic(key["word_counts"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
