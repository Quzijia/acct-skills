#!/usr/bin/env python3
"""Build the release package: one zip to download, unzip and install from.

    python tools/build_release.py                # writes dist/acct-skills-<version>.zip
    python tools/build_release.py --out <folder>

The zip holds one folder, acct-skills-<version>/, with what an install needs
and nothing else: skills/ (the seven skills, the exemplars and the monitor
templates), tools/acct_skills.py, the manifests, the READMEs, AGENTS.md,
GEMINI.md, CLAUDE.md, LICENSE, NOTICE.md, VERSION, CHANGELOG.md and docs/.

Only files tracked by git are packed, through the same listing, exclusions
and link refusal as tools/stage_plugin.py: the profile, the monitor's memory
and reports, the exemplar inbox, work/, dist/ and every PDF, key or zip stay
out even if tracked, and a tracked path that is a link is refused. One file is
generated instead of copied: tools/acct_skills_history.json, the git blob ids
each package path has had (hashes and paths of tracked package files only), so
that the installer recognises an unchanged copy from an earlier release
without a .git folder.

After writing, the zip is extracted into an empty temporary folder and the
installer is run there with `python -I`: install --mode copy into a temporary
target, then status. The build fails unless seven entry files and three
shared folders resolve. Standard library only.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
saved_flag, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # no __pycache__ in tools/
try:
    import acct_skills  # noqa: E402
    import stage_plugin  # noqa: E402
finally:
    sys.dont_write_bytecode = saved_flag

REPO = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO / "dist"
HISTORY_NAME = "tools/acct_skills_history.json"
ROOT_FILES = ("AGENTS.md", "GEMINI.md", "CLAUDE.md", "LICENSE", "NOTICE.md", "VERSION", "CHANGELOG.md",
              "mcp.example.json")
REQUIRED = ("tools/acct_skills.py", "VERSION", "README.md") + tuple(stage_plugin.MANIFESTS)
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
QUICK_START = (
    "1. Download acct-skills-{version}.zip from the Releases page and unzip it.",
    "2. cd acct-skills-{version}",
    "3. python tools/acct_skills.py install --agent claude --mode copy    "
    "(or --agent codex, --agent gemini, --target <skills folder>)",
)


def wanted(name):
    """Whether a tracked path belongs in the release package."""
    if stage_plugin.excluded(name):
        return False
    if name.startswith(("skills/", "docs/")) or name == "tools/acct_skills.py":
        return True
    if name in stage_plugin.MANIFESTS or name in ROOT_FILES:
        return True
    return "/" not in name and re.match(r"README[^/]*\.md$", name) is not None


def select(names):
    """(paths to pack, problems) from the tracked file list."""
    chosen = sorted(n.replace("\\", "/") for n in names if wanted(n.replace("\\", "/")))
    problems = []
    for n in chosen:
        if not os.path.lexists(str(REPO / n)):
            problems.append("%s is tracked but missing from the working tree" % n)
            continue
        why = stage_plugin.unsafe_source(REPO, n)
        if why:
            problems.append("%s; a link can carry a private or outside file under an allowed name" % why)
        elif not os.path.isfile(str(REPO / n)):
            problems.append("%s is not a regular file" % n)
    for n in REQUIRED:
        if n not in chosen:
            problems.append("%s is not tracked, so the package would lack it" % n)
    have = sorted({n.split("/")[1] for n in chosen if re.match(r"skills/acct-[^/]+/SKILL\.md$", n)})
    if have != sorted(acct_skills.SKILLS):
        problems.append("tracked skills are %s; the installer expects %s" % (have, sorted(acct_skills.SKILLS)))
    return chosen, problems


def history_text(version):
    paths = {p: ids for p, ids in acct_skills.package_history(acct_skills.git_history()).items()
             if not stage_plugin.excluded(p)}
    return json.dumps({"format": 1, "version": version, "paths": paths}, indent=0, sort_keys=True) + "\n"


def write_zip(out, top, chosen, version):
    with zipfile.ZipFile(str(out), "w", zipfile.ZIP_DEFLATED) as z:
        for n in chosen:
            z.write(str(REPO / n), "%s/%s" % (top, n))
        info = zipfile.ZipInfo("%s/%s" % (top, HISTORY_NAME), FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, history_text(version))


def _last(text):
    return (text.strip().splitlines() or ["no output"])[-1]


def verify(out, top, chosen):
    """Extract into an empty folder, then install and check from there."""
    problems = []
    tmp = Path(tempfile.mkdtemp(prefix="acct-release-check-"))
    try:
        box = tmp / "extracted"
        box.mkdir()
        with zipfile.ZipFile(str(out)) as z:
            names = z.namelist()
            for n in names:
                if n.startswith("/") or ".." in n.split("/") or not n.startswith(top + "/"):
                    return ["unsafe or foreign entry %s" % n]
            z.extractall(str(box))
        root = box / top
        expected = set(chosen) | {HISTORY_NAME}
        packed = {n[len(top) + 1:] for n in names if not n.endswith("/")}
        if packed != expected:
            problems.append("entries differ from the selection: %s"
                            % ", ".join(sorted(packed ^ expected)[:5]))
        for n in sorted(packed):
            if n != HISTORY_NAME and stage_plugin.excluded(n):
                problems.append("excluded path present: %s" % n)
            if n.split("/")[0] in (".git", "work", "dist", "evaluation", "tests"):
                problems.append("path that does not belong in the package: %s" % n)
        if (root / ".git").exists():
            problems.append(".git is present")
        if problems:
            return problems
        target = tmp / "target skills"
        env = dict(os.environ, PYTHONIOENCODING="utf-8", GIT_CEILING_DIRECTORIES=str(tmp))
        tool = str(root / "tools" / "acct_skills.py")
        runs = (("install", ["install", "--target", str(target), "--mode", "copy"]),
                ("status", ["status", "--target", str(target)]),
                ("update", ["update"]))
        seen = {}
        for label, args in runs:
            try:
                res = subprocess.run([sys.executable, "-I", "-X", "utf8", tool] + args, cwd=str(root), env=env,
                                     stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, timeout=300)
            except subprocess.TimeoutExpired:
                return ["%s from the extracted package did not finish" % label]
            seen[label] = res.stdout.decode("utf-8", "replace")
            if res.returncode != 0:
                return ["%s from the extracted package exited %d: %s"
                        % (label, res.returncode, _last(seen[label]))]
        entries = "%d of %d entry files and %d of %d shared folders resolve" % (
            (len(acct_skills.SKILLS),) * 2 + (len(acct_skills.SHARED),) * 2)
        if entries not in seen["status"] or "(copy) OK" not in seen["status"]:
            problems.append("status after install does not show a clean install with %s" % entries)
        if acct_skills.NOT_GIT not in seen["update"]:
            problems.append("update from the extracted package does not say: %s" % acct_skills.NOT_GIT)
        for name in acct_skills.SKILLS:
            if acct_skills.skill_name(target / name / "SKILL.md") != name:
                problems.append("%s/SKILL.md does not resolve in the test install" % name)
        for name in acct_skills.SHARED:
            if not (target / name).is_dir():
                problems.append("shared folder %s is missing in the test install" % name)
    finally:
        stage_plugin._rmtree(tmp)
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build dist/acct-skills-<version>.zip from git-tracked files.")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="folder to write the zip into (default dist/)")
    args = ap.parse_args(argv)
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    if not re.match(r"^[0-9A-Za-z][0-9A-Za-z.+-]*$", version):
        sys.exit("FAILED: VERSION does not hold a usable version string")
    chosen, problems = select(stage_plugin.tracked(REPO))
    if problems:
        print("FAILED: %d problem(s); nothing was written" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    top = "acct-skills-%s" % version
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / (top + ".zip")
    write_zip(out, top, chosen, version)
    problems = verify(out, top, chosen)
    if problems:
        out.unlink()
        print("FAILED: %d problem(s); the zip was removed" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    print("OK: %s (%.1f KB, %d files, version %s)" % (out, out.stat().st_size / 1024, len(chosen) + 1, version))
    print("  Extracted into an empty folder and installed from there: %d entry files and %d shared "
          "folders resolve; status is clean; update says it is %s."
          % (len(acct_skills.SKILLS), len(acct_skills.SHARED), acct_skills.NOT_GIT.split(":")[0]))
    print("Quick start for the README:")
    for line in QUICK_START:
        print("  " + line.format(version=version))
    return 0


if __name__ == "__main__":
    sys.exit(main())
