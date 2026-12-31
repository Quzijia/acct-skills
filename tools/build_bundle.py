#!/usr/bin/env python3
"""Build single-file and zip bundles of the skills for web chat apps.

    python tools/build_bundle.py

Writes into dist/ (git-ignored):
  acct-<skill>.md       the skill, the shared rules and the files the skill
                        names itself; no scripts
  acct-all-skills.md    every Markdown file of every skill plus the exemplar
                        synthesis and one worked example card; no scripts
  acct-<skill>.zip      a self-contained skill folder for apps that accept one

Dependencies are the paths a file names in backticks. Each one is
  required  a file under skills/ (cards excepted);
  optional  an exemplar card or a file outside skills/ (docs/, evaluation/):
            not bundled, marked "(not included)";
  private   the profile, the monitor's memory and reports, the exemplar
            inbox, work/ and dist/: never bundled, even when named, and
            marked "(private, not included)".

A single-skill Markdown bundle holds the skill's own SKILL.md and references,
acct-common's SKILL.md and references, and the required files the skill's own
files name directly. Files named only by acct-common or by those other files
are left out and marked "(not in this bundle; see acct-all-skills.md)". A chat
cannot run Python, so a script is never bundled in Markdown: its section holds
one line saying so. acct-paper-to-card and acct-all-skills carry one worked
example card. acct-all-skills.md follows required files recursively.

In the Markdown bundles each source file becomes a section headed by its path
under skills/, and every reference is rewritten to that heading. A zip holds
the full recursive closure, with scripts and the sibling modules they import:
the skill's own files keep their place, other files go under <skill>/_shared/
at their path under skills/, and every reference is rewritten relative to the
file's final location. After building, every bundle is checked: each named
file has its section or a label, no Markdown bundle holds script code, each
single-skill Markdown bundle is smaller than acct-all-skills.md, and each zip,
extracted into an empty folder, resolves every reference and runs each script
with --help. Exits 1 if a check fails. Standard library only.
"""
import ast
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DIST = REPO / "dist"
SRC = REPO / "skills"
SKILLS = sorted(p.name for p in SRC.glob("acct-*") if (p / "SKILL.md").exists())
SYNTHESIS = SRC / "exemplars" / "Exemplar-Synthesis.md"
REF = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.(?:md|py|json))`")
# Private paths, relative to skills/ and to the repository root.
PRIVATE_SKILLS = ("profile/", "monitor/seen.md", "monitor/reports/", "exemplars/inbox/")
PRIVATE_REPO = ("work/", "dist/", "papers_for_skills/", ".mcp.json", ".env", ".acct-install.json")
OPTIONAL_SKILLS = ("exemplars/cards/",)
PRIVATE_LABEL = " (private, not included)"
OPTIONAL_LABEL = " (not included)"
ABSENT_LABEL = " (not in this bundle; see acct-all-skills.md)"
LABELLED = re.compile(r" ?\((?:(?:private, )?not included|not in this bundle; see acct-all-skills\.md)\)")
SCRIPT_STUB = "Script not included in the web bundle; use the calls listed in the text."
EXAMPLE_NOTE = "Worked example card: the model for the length and tone of a card."
CARD_FORMAT = SRC / "acct-paper-to-card" / "references" / "card-format.md"
CARDS = SRC / "exemplars" / "cards"
EXAMPLE_FALLBACK = "Banker-Byzalov-Chen-2013-*.md"
EXAMPLE_BUNDLES = ("acct-paper-to-card",)
ALL_NAME = "acct-all-skills.md"
HEADING = re.compile(r"^## File: `([^`]+)`$", re.M)


def norm(p):
    return Path(os.path.normpath(str(p)))


def read(p):
    return p.read_text(encoding="utf-8")


def write_text(p, text):
    # The newline argument of Path.write_text needs Python 3.10; open() works on 3.8.
    with open(str(p), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def texts_of(skill):
    d = SRC / skill
    return [d / "SKILL.md"] + sorted((d / "references").glob("*.md"))


def scripts_of(skill):
    return sorted((SRC / skill / "scripts").glob("*.py"))


def files_of(skill):
    return texts_of(skill) + scripts_of(skill)


def rel(p):
    return p.relative_to(SRC).as_posix() if SRC in p.parents else p.relative_to(REPO).as_posix()


def _matches(key, prefixes):
    return any(key == s.rstrip("/") or key.startswith(s) for s in prefixes)


def area_key(p):
    """('skills', path under skills/), ('repo', path under the root) or None."""
    try:
        return "skills", p.relative_to(SRC).as_posix()
    except ValueError:
        pass
    try:
        return "repo", p.relative_to(REPO).as_posix()
    except ValueError:
        return None


def is_private(area, key):
    if area == "skills":
        return _matches(key, PRIVATE_SKILLS)
    return _matches(key, PRIVATE_REPO)


def resolve(ref, base_dir):
    """Classify a path named in a file under base_dir.

    Returns (kind, path): kind is required, optional, private, prose (a bare
    file name that names nothing) or missing (a path that names nothing).
    """
    if "/" in ref:
        candidates = (base_dir / ref, REPO / ref, SRC / ref)
    else:
        candidates = (base_dir / ref,)
    for cand in candidates:
        p = norm(cand)
        ak = area_key(p)
        if ak is None:
            continue
        area, key = ak
        if is_private(area, key):
            return "private", p
        if p.is_file():
            if area == "skills" and not _matches(key, OPTIONAL_SKILLS):
                return "required", p
            return "optional", p
    return ("prose" if "/" not in ref else "missing"), None


def shown(p):
    return area_key(p)[1]


def is_link(path):
    """A symbolic link, or on Windows any reparse point such as a junction."""
    try:
        st = os.lstat(str(path))
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    return bool(getattr(st, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))


def unsafe_source(p):
    """Why a file must not be bundled, or None: a link anywhere below the
    repository root (file, linked folder or junction), or a resolved path
    outside the repository. A link could carry a private file under an
    allowed name."""
    try:
        parts = p.relative_to(REPO).parts
    except ValueError:
        return "%s is outside the repository" % p
    cur = REPO
    for part in parts:
        cur = cur / part
        if is_link(cur):
            return "%s: %s is a symbolic link or junction; not bundled" % (
                p.relative_to(REPO).as_posix(), cur.relative_to(REPO).as_posix())
    real = Path(os.path.realpath(str(p)))
    if REPO not in real.parents:
        return "%s resolves outside the repository; not bundled" % p.relative_to(REPO).as_posix()
    return None


def local_imports(script, problems):
    """Sibling .py modules a script imports (import x, from x import y, from . import x)."""
    try:
        tree = ast.parse(read(script), filename=str(script))
    except SyntaxError as e:
        problems.append("%s: cannot parse (%s)" % (rel(script), e))
        return []
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            if n.level == 0 and n.module:
                names.add(n.module.split(".")[0])
            elif n.level == 1:
                names.update([n.module.split(".")[0]] if n.module else [a.name for a in n.names])
    found = [norm(script.parent / (name + ".py")) for name in sorted(names)]
    return [p for p in found if p.is_file() and p != script and not is_private(*area_key(p))]


def closure(roots, problems):
    """Roots plus every required file they name, recursively, each once."""
    order, seen = [], set()
    queue = [norm(r) for r in roots]
    while queue:
        f = queue.pop(0)
        if f in seen:
            continue
        seen.add(f)
        why = unsafe_source(f)
        if why:
            problems.append(why)
            continue
        order.append(f)
        if f.suffix == ".py":
            queue += [m for m in local_imports(f, problems) if m not in seen]
            continue
        if f.suffix != ".md":
            continue
        for m in REF.finditer(read(f)):
            kind, p = resolve(m.group(1), f.parent)
            if kind == "required" and p not in seen:
                queue.append(p)
            elif kind == "missing":
                problems.append("%s: names missing file %s" % (rel(f), m.group(1)))
    return order


def rewrite(text, base_dir, included, target_for, absent=OPTIONAL_LABEL, example=None):
    """Point each reference at its bundled copy, or label it as not included.

    absent labels a required file that this bundle leaves out; example is the
    bundled worked example card, which the text may name by file name alone."""
    def fix(m):
        kind, p = resolve(m.group(1), base_dir)
        if kind == "private":
            return "`%s`%s" % (shown(p), PRIVATE_LABEL)
        if p is not None and p in included:
            return "`%s`" % target_for(p)
        if kind == "required":
            return "`%s`%s" % (shown(p), absent)
        if kind == "optional":
            return "`%s`%s" % (shown(p), OPTIONAL_LABEL)
        if example is not None and m.group(1) == example.name:
            return "`%s`" % target_for(example)
        return m.group(0)
    return REF.sub(fix, text)


def example_card():
    """The card a Markdown bundle carries as its worked example, or None: the
    card that card-format.md names as its model, else a fixed fallback."""
    if CARD_FORMAT.is_file() and not unsafe_source(CARD_FORMAT):
        for m in re.finditer(r"`([^`\n]+\.md)`", read(CARD_FORMAT)):
            cand = norm(CARDS / posixpath.basename(m.group(1)))
            if cand.parent == norm(CARDS) and cand.is_file():
                return cand
    for cand in sorted(CARDS.glob(EXAMPLE_FALLBACK)):
        if cand.is_file():
            return norm(cand)
    return None


def md_plan(own, shared, problems, recursive):
    """Files of a Markdown bundle, in order, each once.

    own files are followed one step: the required files they name directly
    are bundled. shared files (acct-common) and the files reached that way are
    bundled but not followed, unless recursive. A script named by any bundled
    file is listed (its section is one line, never its code) and its imports
    are not followed."""
    order, seen = [], set()
    queue = [(norm(p), True) for p in own] + [(norm(p), recursive) for p in shared]
    while queue:
        f, follow = queue.pop(0)
        if f in seen:
            continue
        seen.add(f)
        why = unsafe_source(f)
        if why:
            problems.append(why)
            continue
        order.append(f)
        if f.suffix != ".md":
            continue
        for m in REF.finditer(read(f)):
            kind, p = resolve(m.group(1), f.parent)
            if kind == "missing":
                problems.append("%s: names missing file %s" % (rel(f), m.group(1)))
            elif kind == "required" and p not in seen and (follow or p.suffix == ".py"):
                queue.append((p, recursive))
    return order


def section(path, included, absent, example):
    note = ""
    if path.suffix == ".py":
        text = SCRIPT_STUB
    else:
        text = read(path)
        if path.name == "SKILL.md":
            text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
        text = rewrite(text, path.parent, included, rel, absent, example)
        text = re.sub(r"^(#+ )", r"##\1", text, flags=re.M)  # nest under the file heading
        if path == example:
            note = EXAMPLE_NOTE + "\n\n"
    return "\n\n---\n\n## File: `%s`\n\n%s%s" % (rel(path), note, text.strip())


HEAD = """# {title}

Bundle of the ACCT skills (version {version}) for a chat without skill folders.
How to use: upload this file, then state your request. Each source file is a
section headed "File: `path`"; when the text names a path, read the section
with that heading. A path marked "(not in this bundle; see acct-all-skills.md)"
is a skill file left out to keep this file small: go on without it, or ask the
user to upload acct-all-skills.md when a step cannot be done without it. A
path marked "(not included)" is in no bundle (an exemplar card or a repository
document); one marked "(private, not included)" is the user's own local file
(field profile, personal cards, monitor memory, saved work). Ask the user for
either when a step needs it; otherwise go on without it. Scripts are not
included: a chat cannot run them, so do the same work with the chat's own
tools. Nothing can be saved here: return cards, profiles and reports as
Markdown for the user to keep.
Expect access level A or B (see `acct-common/references/paper-access.md`):
search with the chat's own web tool, read full text from uploaded PDFs, and
never fill a gap from memory.
"""


def md_bundle(title, own, shared, problems, recursive=False, with_example=False):
    paths = md_plan(own, shared, problems, recursive)
    example = example_card() if with_example else None
    if with_example:
        if example is None:
            problems.append("%s: no worked example card found in %s" % (title, rel(CARDS)))
        elif unsafe_source(example):
            problems.append(unsafe_source(example))
            example = None
        elif example not in paths:
            paths.append(example)
    included = set(paths)
    version = read(REPO / "VERSION").strip()
    head = HEAD.format(title=title, version=version)
    if example is not None:
        head += "The worked example card is the section `%s`.\n" % rel(example)
    return head + "".join(section(p, included, ABSENT_LABEL, example) for p in paths) + "\n"


def zip_location(skill, p):
    key = p.relative_to(SRC).as_posix()
    return key if key.startswith(skill + "/") else "%s/_shared/%s" % (skill, key)


def zip_skill(skill, problems):
    """Skill folder with every other file it needs copied under _shared/."""
    out = DIST / ("%s.zip" % skill)
    paths = closure(files_of(skill), problems)
    included = set(paths)
    with zipfile.ZipFile(str(out), "w", zipfile.ZIP_DEFLATED) as z:
        for p in paths:
            loc = zip_location(skill, p)
            if p.suffix == ".md":
                here = posixpath.dirname(loc)
                text = rewrite(read(p), p.parent, included,
                               lambda t: posixpath.relpath(zip_location(skill, t), here))
                z.writestr(loc, text)
            else:
                z.write(str(p), loc)
    return out


def _bundled_key(name):
    """Path under skills/ that a bundled section or zip entry came from."""
    return name.split("/_shared/", 1)[1] if "/_shared/" in name else name


def validate_md(path):
    text = read(path)
    sections = HEADING.findall(text)
    have = set(sections)
    probs = []
    if len(have) != len(sections):
        probs.append("%s: a file appears in more than one section" % path.name)
    for s in sections:
        if is_private("skills", s):
            probs.append("%s: private file %s is bundled" % (path.name, s))
    for m in REF.finditer(text):
        ref = m.group(1)
        if ref in have or LABELLED.match(text, m.end()) or "/" not in ref:
            continue  # bundled, labelled as not included, or a bare name in prose
        probs.append("%s: names %s but has no section for it" % (path.name, ref))
    parts = HEADING.split(text)  # [head, path, body, path, body, ...]
    for s, body in zip(parts[1::2], parts[2::2]):
        if s.endswith(".py") and body.split("\n---\n")[0].strip() != SCRIPT_STUB:
            probs.append("%s: the section for script %s holds more than the one-line note" % (path.name, s))
    if "```python" in text:
        probs.append("%s: holds Python code; scripts belong in the zip bundles only" % path.name)
    cards = [s for s in sections if s.startswith("exemplars/cards/")]
    wanted = 1 if path.name == ALL_NAME or path.name[:-3] in EXAMPLE_BUNDLES else 0
    if len(cards) != wanted:
        probs.append("%s: holds %d exemplar card(s), expected %d" % (path.name, len(cards), wanted))
    return probs


def _rmtree(path):
    def retry(func, p, _):
        os.chmod(p, 0o700)  # read-only files on Windows
        func(p)
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=retry)
    else:
        shutil.rmtree(path, onerror=retry)


def validate_zip(path):
    skill = path.name[:-4]
    probs = []
    tmp = tempfile.mkdtemp(prefix="acct-zip-check-")
    try:
        root = Path(tmp)
        if any(root.iterdir()):
            return ["%s: extraction folder is not empty" % path.name]
        with zipfile.ZipFile(str(path)) as z:
            names = z.namelist()
            for n in names:
                if n.startswith("/") or ".." in n.split("/") or not n.startswith(skill + "/"):
                    return ["%s: unsafe or foreign entry %s" % (path.name, n)]
            z.extractall(tmp)
        if not (root / skill / "SKILL.md").is_file():
            probs.append("%s: no %s/SKILL.md" % (path.name, skill))
        for n in names:
            key = _bundled_key(n)
            if is_private("skills", key):
                probs.append("%s: private file %s is included" % (path.name, key))
        for md in sorted(root.rglob("*.md")):
            text = read(md)
            for m in REF.finditer(text):
                ref = m.group(1)
                if LABELLED.match(text, m.end()):
                    continue
                target = norm(md.parent / ref)
                if target.is_file() and root in target.parents:
                    continue
                if "/" not in ref:
                    continue  # a bare name in prose
                probs.append("%s: %s names %s, which is not in the zip"
                             % (path.name, md.relative_to(root).as_posix(), ref))
        for script in sorted(root.rglob("*.py")):
            if "__main__" not in read(script):
                continue  # a module, run through the script that imports it
            res = subprocess.run([sys.executable, "-I", str(script), "--help"], cwd=tmp,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
            if res.returncode != 0:
                last = (res.stderr.decode("utf-8", "replace").strip().splitlines() or ["no output"])[-1]
                probs.append("%s: %s --help failed when extracted: %s"
                             % (path.name, script.relative_to(root).as_posix(), last))
    finally:
        _rmtree(tmp)
    return probs


def main():
    DIST.mkdir(exist_ok=True)
    problems = []
    common = files_of("acct-common")
    made = []
    for skill in SKILLS:
        out = DIST / ("%s.md" % skill)
        write_text(out, md_bundle(skill, files_of(skill), [] if skill == "acct-common" else common,
                                  problems, with_example=skill in EXAMPLE_BUNDLES))
        made += [out, zip_skill(skill, problems)]
    everything = [f for s in SKILLS for f in files_of(s)] + [SYNTHESIS]
    whole = DIST / ALL_NAME
    write_text(whole, md_bundle("ACCT skills: all", everything, [], problems, recursive=True, with_example=True))
    made.append(whole)
    for p in made:
        print("%8.1f KB  %s" % (p.stat().st_size / 1024, rel(p)))
    for kind, group in (("Markdown", [p for p in made if p.suffix == ".md"]),
                        ("zip", [p for p in made if p.suffix == ".zip"])):
        print("%8.1f KB  total, %d %s bundles" % (sum(p.stat().st_size for p in group) / 1024, len(group), kind))
    for p in made:
        problems += validate_zip(p) if p.suffix == ".zip" else validate_md(p)
        if p.suffix == ".md" and p != whole and p.stat().st_size >= whole.stat().st_size:
            problems.append("%s is not smaller than %s" % (p.name, ALL_NAME))
    problems = sorted(set(problems))
    if problems:
        print("FAILED: %d problem(s)" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    print("OK: %d bundles built; every named file is bundled or marked as not included" % len(made))
    return 0


if __name__ == "__main__":
    sys.exit(main())
