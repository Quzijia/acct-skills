#!/usr/bin/env python3
"""Build a clean plugin folder for a local Codex or Claude Code marketplace.

    python tools/stage_plugin.py                # writes dist/plugin-stage/
    python tools/stage_plugin.py --out <folder>

A local marketplace install copies the whole marketplace folder into the
agent's plugin cache. A .gitignore rule does not stop that copy, so the
private folders of a working copy (field profile, monitor memory and
reports, exemplar inbox, work/) would travel with it. This script copies only
files tracked by git (`git ls-files -z`), drops the private and generated
paths even if they are tracked, refuses any tracked path that is a link or
passes through a linked folder or junction, and then checks the result: no excluded path
is present, the five manifests and every skill's SKILL.md are, and each
staged skill script runs `--help` (so its sibling modules were staged). A
tracked file missing from the working tree is an error.

Install from the staged folder, never from the working copy:

    claude plugin marketplace add <folder>   then  claude plugin install acct-skills@acct-skills
    codex plugin marketplace add <folder>    then  codex plugin add acct-skills@acct-skills

Files are copied as they are in the working tree. Standard library only.
"""
import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO / "dist" / "plugin-stage"
MARKER = ".acct-plugin-stage"
MANIFESTS = (
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "plugin.json",
    ".agents/plugins/marketplace.json",
    "gemini-extension.json",
)
# Excluded folders (prefixes) and single files, relative to the repository root.
EXCLUDED_DIRS = (
    "skills/profile/",
    "skills/monitor/reports/",
    "skills/exemplars/inbox/",
    "work/",
    "dist/",
    "papers_for_skills/",
)
EXCLUDED_FILES = ("skills/monitor/seen.md",)
# Never staged wherever they appear.
FORBIDDEN_NAMES = (".env", ".mcp.json", ".acct-install.json")
FORBIDDEN_SUFFIXES = (".pdf", ".key", ".pem", ".zip")


def excluded(path):
    p = path.replace("\\", "/")
    name = p.rsplit("/", 1)[-1].lower()
    return (any(p.startswith(d) or p == d.rstrip("/") for d in EXCLUDED_DIRS)
            or p in EXCLUDED_FILES
            or name in FORBIDDEN_NAMES
            or name.endswith(FORBIDDEN_SUFFIXES))


def is_link(path):
    """A symbolic link, or on Windows any reparse point such as a junction."""
    try:
        st = os.lstat(str(path))
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    return bool(getattr(st, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))


def unsafe_source(root, name):
    """Why a tracked path must not be copied, or None.

    Every component below the repository root is checked, so a link to a
    folder (or a junction) is caught as well as a linked file, and the fully
    resolved path must stay inside the repository.
    """
    cur = root
    for part in name.replace("\\", "/").split("/"):
        cur = cur / part
        if is_link(cur):
            shown = cur.relative_to(root).as_posix()
            if shown == name:
                return "%s is a symbolic link or junction" % name
            return "%s passes through the linked folder %s" % (name, shown)
    real = Path(os.path.realpath(str(root / name)))
    if real != root and root not in real.parents:
        return "%s resolves outside the repository" % name
    return None


def tracked(root):
    try:
        res = subprocess.run(["git", "-C", str(root), "ls-files", "-z"],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError as e:
        sys.exit("FAILED: git ls-files could not run (%s)" % e)
    if res.returncode != 0:
        sys.exit("FAILED: git ls-files returned %d: %s"
                 % (res.returncode, res.stderr.decode("utf-8", "replace").strip()))
    names = [n for n in res.stdout.decode("utf-8", "surrogateescape").split("\0") if n]
    if not names:
        sys.exit("FAILED: git ls-files listed no files")
    return names


def _rmtree(path):
    def retry(func, p, _):
        os.chmod(p, 0o700)  # read-only files on Windows
        func(p)
    if sys.version_info >= (3, 12):
        shutil.rmtree(str(path), onexc=retry)
    else:
        shutil.rmtree(str(path), onerror=retry)


def prepare(out):
    """Empty the output folder, refusing any folder this script did not make."""
    out = out.resolve()
    if out == REPO or out in REPO.parents:
        sys.exit("FAILED: --out must not be the repository or a folder that contains it")
    if REPO in out.parents and not (REPO / "dist") in (out, *out.parents):
        sys.exit("FAILED: inside the repository, --out must be under dist/")
    if out.exists():
        if not out.is_dir():
            sys.exit("FAILED: %s exists and is not a folder" % out)
        if any(out.iterdir()) and not (out / MARKER).is_file():
            sys.exit("FAILED: %s is not empty and was not made by this script; "
                     "choose an empty or new folder" % out)
        _rmtree(out)
    out.mkdir(parents=True)
    return out


def verify(out, skills):
    problems = []
    for dirpath, dirnames, filenames in os.walk(str(out)):
        for n in dirnames + filenames:
            r = (Path(dirpath) / n).relative_to(out).as_posix()
            if n in dirnames:
                r += "/"
            if r == MARKER:
                continue
            if excluded(r) or n == ".git":
                problems.append("excluded path present: %s" % r)
            if is_link(Path(dirpath) / n):
                problems.append("link present: %s" % r)
    for m in MANIFESTS:
        if not (out / m).is_file():
            problems.append("manifest missing: %s" % m)
    for s in skills:
        if not (out / "skills" / s / "SKILL.md").is_file():
            problems.append("skill missing: skills/%s/SKILL.md" % s)
    return problems


def run_scripts(out):
    """Run each staged command-line script with --help from the staged tree.

    Catches a script whose sibling modules were not staged (untracked or
    deleted). -I keeps the working copy and user site-packages off sys.path.
    """
    problems = []
    for script in sorted(out.rglob("*.py")):
        try:
            text = script.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if "__main__" not in text or "skills" not in script.relative_to(out).parts[:1]:
            continue  # a module, or a repository tool rather than a skill script
        try:
            res = subprocess.run([sys.executable, "-I", str(script), "--help"], cwd=str(out),
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
        except subprocess.TimeoutExpired:
            problems.append("%s --help did not finish" % script.relative_to(out).as_posix())
            continue
        if res.returncode != 0:
            lines = res.stderr.decode("utf-8", "replace").strip().splitlines() or ["no output"]
            problems.append("%s --help failed: %s" % (script.relative_to(out).as_posix(), lines[-1]))
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description="Stage a clean plugin folder from git-tracked files.")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="output folder (default dist/plugin-stage)")
    args = ap.parse_args(argv)
    names = tracked(REPO)
    try:
        manifest = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        skills = sorted(s.rstrip("/").split("/")[-1] for s in manifest.get("skills", []))
    except (OSError, ValueError) as e:
        sys.exit("FAILED: cannot read .claude-plugin/plugin.json (%s)" % e)
    on_disk = sorted(p.parent.name for p in REPO.glob("skills/acct-*/SKILL.md"))
    if not skills or skills != on_disk:
        sys.exit("FAILED: .claude-plugin/plugin.json lists %s; skill folders are %s" % (skills, on_disk))
    to_copy = [n for n in names if not excluded(n)]
    missing = [n for n in to_copy if not os.path.lexists(str(REPO / n))]
    if missing:
        print("FAILED: %d tracked file(s) are missing from the working tree; restore or remove "
              "them from git before staging:" % len(missing))
        for n in missing:
            print("  " + n)
        return 1
    unsafe = [u for u in (unsafe_source(REPO, n) for n in to_copy) if u]
    if unsafe:
        print("FAILED: %d tracked path(s) are links; a link can carry a private or outside file "
              "into the plugin under an allowed name. Replace them with plain files." % len(unsafe))
        for u in unsafe:
            print("  " + u)
        return 1
    not_files = [n for n in to_copy if not os.path.isfile(str(REPO / n))]
    if not_files:
        print("FAILED: tracked path(s) that are not regular files: %s" % ", ".join(not_files))
        return 1
    out = prepare(Path(args.out))
    for name in to_copy:
        dst = out / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(str(REPO / name), str(dst), follow_symlinks=False)
    copied, skipped = len(to_copy), len(names) - len(to_copy)
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    with open(str(out / MARKER), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("Staged by tools/stage_plugin.py from version %s; safe to delete.\n" % version)
    problems = verify(out, skills) + run_scripts(out)
    if problems:
        print("FAILED: %d problem(s) in %s" % (len(problems), out))
        for p in problems:
            print("  " + p)
        return 1
    print("OK: staged %d tracked files (%d excluded), %d manifests, %d skills, version %s"
          % (copied, skipped, len(MANIFESTS), len(skills), version))
    print("  folder: %s" % out)
    print("  Claude Code: claude plugin marketplace add \"%s\"  then  claude plugin install acct-skills@acct-skills" % out)
    print("  Codex:       codex plugin marketplace add \"%s\"  then  codex plugin add acct-skills@acct-skills" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
