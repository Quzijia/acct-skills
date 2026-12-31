#!/usr/bin/env python3
"""Build single-file and zip bundles of the skills for web chat apps.

    python tools/build_bundle.py

Writes into dist/ (git-ignored):
  acct-<skill>.md       the skill, the shared rules and every file they need
  acct-all-skills.md    every skill plus the exemplar synthesis (no cards)
  acct-<skill>.zip      a self-contained skill folder for apps that accept one

Dependencies are the paths a file names in backticks. Each one is
  required  a file under skills/ (cards excepted): bundled, and its own
            references are followed in turn (recursively, each file once);
  optional  an exemplar card or a file outside skills/ (docs/, evaluation/):
            not bundled, marked "(not included)";
  private   the profile, the monitor's memory and reports, the exemplar
            inbox, work/ and dist/: never bundled, even when named, and
            marked "(private, not included)".

In the Markdown bundles each source file becomes a section headed by its path
under skills/, and every reference is rewritten to that heading. In a zip the
skill's own files keep their place, other files go under <skill>/_shared/ at
their path under skills/, and every reference is rewritten relative to the
file's final location. After building, every bundle is checked: each named
file has its section, and each zip, extracted into an empty folder, resolves
every reference and runs each script with --help. A script brings the sibling
modules it imports. Exits 1 if a check fails. Standard library only.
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
LABELLED = re.compile(r" ?\((?:private, )?not included\)")
HEADING = re.compile(r"^## File: `([^`]+)`$", re.M)


def norm(p):
    return Path(os.path.normpath(str(p)))


def read(p):
    return p.read_text(encoding="utf-8")


def write_text(p, text):
    # The newline argument of Path.write_text needs Python 3.10; open() works on 3.8.
    with open(str(p), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def files_of(skill):
    d = SRC / skill
    return [d / "SKILL.md"] + sorted((d / "references").glob("*.md")) + sorted((d / "scripts").glob("*.py"))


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


def rewrite(text, base_dir, included, target_for):
    """Point each reference at its bundled copy, or label it as not included."""
    def fix(m):
        kind, p = resolve(m.group(1), base_dir)
        if kind == "private":
            return "`%s`%s" % (shown(p), PRIVATE_LABEL)
        if p is not None and p in included:
            return "`%s`" % target_for(p)
        if kind in ("required", "optional"):
            return "`%s`%s" % (shown(p), OPTIONAL_LABEL)
        return m.group(0)
    return REF.sub(fix, text)


def section(path, included):
    text = read(path)
    if path.name == "SKILL.md":
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    if path.suffix == ".py":
        text = "```python\n%s\n```\n" % text.rstrip()
    else:
        text = rewrite(text, path.parent, included, rel)
        text = re.sub(r"^(#+ )", r"##\1", text, flags=re.M)  # nest under the file heading
    return "\n\n---\n\n## File: `%s`\n\n%s" % (rel(path), text.strip())


HEAD = """# {title}

Bundle of the ACCT skills (version {version}) for a chat without skill folders.
How to use: upload this file, then state your request. Each source file is a
section headed "File: `path`"; when the text names a path, read the section
with that heading. A path marked "(not included)" is not in this bundle (an
exemplar card or a repository document); one marked "(private, not included)"
is the user's own local file (field profile, monitor memory, saved work).
Ask the user for either when a step needs it; otherwise go on without it.
Expect access level A or B (see `acct-common/references/paper-access.md`):
search with the chat's own web tool, read full text from uploaded PDFs, and
never fill a gap from memory.
"""


def md_bundle(title, roots, problems):
    paths = closure(roots, problems)
    included = set(paths)
    version = read(REPO / "VERSION").strip()
    return HEAD.format(title=title, version=version) + "".join(section(p, included) for p in paths) + "\n"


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
    for s in sections:
        if s.endswith(".py") and (SRC / s).is_file():
            for dep in local_imports(SRC / s, probs):
                if rel(dep) not in have:
                    probs.append("%s: %s imports %s, which has no section" % (path.name, s, rel(dep)))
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
        roots = files_of(skill) + ([] if skill == "acct-common" else common)
        out = DIST / ("%s.md" % skill)
        write_text(out, md_bundle(skill, roots, problems))
        made += [out, zip_skill(skill, problems)]
    everything = [f for s in SKILLS for f in files_of(s)] + [SYNTHESIS]
    out = DIST / "acct-all-skills.md"
    write_text(out, md_bundle("ACCT skills: all", everything, problems))
    made.append(out)
    for p in made:
        print("%8.0f KB  %s" % (p.stat().st_size / 1024, rel(p)))
    for p in made:
        problems += validate_zip(p) if p.suffix == ".zip" else validate_md(p)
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
