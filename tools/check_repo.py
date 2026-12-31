#!/usr/bin/env python3
"""Checks run before publishing. Exits 1 if any check fails.

    python tools/check_repo.py                 # a git working copy
    python tools/check_repo.py --archive-only  # an extracted archive, no git

1. Every SKILL.md is at most 120 lines.
2. SKILL.md frontmatter has only `name` and `description`.
3. Every file a skill names by relative path exists (private, generated and
   placeholder paths excepted).
4. No PDF, key file, .env or .mcp.json is tracked by git.
5. The five plugin and marketplace manifests exist and parse; the plugin and
   extension manifests carry the version in VERSION and list every skill
   folder.
6. No personal-detail pattern in tracked text files: an email address outside
   the allowed domains, a local user folder path, or a named account in a
   repository address. A finding names the file and line, never the match.

The tracked-file inventory comes from `git ls-files -z`. A git failure or an
empty inventory fails the check. With --archive-only the git checks are
reported as skipped and every file under the folder is checked instead.
Standard library only.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REF = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.(?:md|py|json))`")
# Private, generated or local paths a skill may name but the repository never holds.
SKIP_REF = ("profile/", "work/", "dist/", "monitor/reports", "monitor/seen.md", "exemplars/inbox", ".mcp.json")
# An address ends in a letters-only top-level domain; "pkg@1.2.3" does not.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})\b")
EMAIL_OK_ADDRESSES = ("noreply@anthropic.com",)
# A domain is allowed exactly or as a subdomain (at a dot boundary).
EMAIL_OK_DOMAINS = ("users.noreply.github.com", "example.com", "example.org")
LOCAL = re.compile(r"(?i)\b[a-z]:[\\/](?:users|myfiles)[\\/]|(?<![\w.-])/(?:Users|home)/[a-z0-9_.-]+/")
# The repository's own public address is allowed (owner decision, 2026-12-31);
# any other named account in a repository address is reported.
ACCOUNT = re.compile(r"github\.com/(?!<owner>|Quzijia/)([A-Za-z0-9_-]+)/acct-skills")
TEXT = {".md", ".py", ".yaml", ".yml", ".json", ".txt", ".toml", ""}
MANIFESTS = (
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "plugin.json",
    ".agents/plugins/marketplace.json",
    "gemini-extension.json",
)
VERSIONED = (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json")
# Folders never walked in --archive-only mode.
ARCHIVE_SKIP_DIRS = {".git"}


def email_allowed(address):
    address = address.lower()
    if address in EMAIL_OK_ADDRESSES:
        return True
    domain = address.rsplit("@", 1)[-1]
    return any(domain == d or domain.endswith("." + d) for d in EMAIL_OK_DOMAINS)


def git_tracked(root):
    """(files, error). files are tracked paths that exist on disk."""
    try:
        res = subprocess.run(["git", "-C", str(root), "ls-files", "-z"],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError as e:
        return [], ["git ls-files could not run (%s); tracked files were not checked" % e]
    if res.returncode != 0:
        err = ["git ls-files returned %d; tracked files were not checked" % res.returncode]
        err += ["  git: " + line for line in res.stderr.decode("utf-8", "replace").strip().splitlines()]
        return [], err
    names = [n for n in res.stdout.decode("utf-8", "surrogateescape").split("\0") if n]
    if not names:
        return [], ["git ls-files listed no files; tracked files were not checked"]
    return [root / n for n in names if (root / n).is_file()], []


def archive_files(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(str(root)):
        dirnames[:] = sorted(d for d in dirnames if d not in ARCHIVE_SKIP_DIRS)
        out += [Path(dirpath) / f for f in sorted(filenames)]
    return out


def check_skills(problems):
    skills = sorted(REPO.glob("skills/acct-*/SKILL.md"))
    if not skills:
        problems.append("skills/: no acct-*/SKILL.md found")
    for skill in skills:
        text = skill.read_text(encoding="utf-8")
        n = len(text.splitlines())
        if n > 120:
            problems.append("%s: %d lines (limit 120)" % (skill.relative_to(REPO).as_posix(), n))
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        keys = re.findall(r"^([A-Za-z_-]+):", m.group(1), re.M) if m else []
        if sorted(keys) != ["description", "name"]:
            problems.append("%s: frontmatter keys %s (need name, description)" % (skill.relative_to(REPO).as_posix(), keys))
    return skills


def check_references(problems):
    docs = (list(REPO.glob("skills/acct-*/SKILL.md")) + list(REPO.glob("skills/acct-*/references/*.md"))
            + list(REPO.glob("skills/exemplars/*.md")))
    for f in sorted(docs):
        for ref in sorted(set(REF.findall(f.read_text(encoding="utf-8")))):
            local = Path(os.path.normpath(str(f.parent / ref)))
            if "/" not in ref and not local.exists():
                continue  # a bare file name mentioned in prose
            try:
                r = local.relative_to(REPO).as_posix()
            except ValueError:
                r = ref
            if any(s in r for s in SKIP_REF) or "{" in ref:
                continue
            if not local.exists() and not (REPO / ref).exists() and not (REPO / "skills" / ref).exists():
                problems.append("%s: names missing file %s" % (f.relative_to(REPO).as_posix(), ref))


def check_manifests(problems):
    version_file = REPO / "VERSION"
    if not version_file.is_file():
        problems.append("VERSION: missing")
        version = None
    else:
        version = version_file.read_text(encoding="utf-8").strip()
    have = sorted(p.parent.name for p in REPO.glob("skills/acct-*/SKILL.md"))
    for manifest in MANIFESTS:
        m = REPO / manifest
        if not m.is_file():
            problems.append("%s: required manifest is missing" % manifest)
            continue
        try:
            data = json.loads(m.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError) as e:
            problems.append("%s: not valid JSON (%s)" % (manifest, e))
            continue
        if not isinstance(data, dict) or not data.get("name"):
            problems.append("%s: no plugin name" % manifest)
            continue
        if manifest.endswith("marketplace.json"):
            if not data.get("plugins"):
                problems.append("%s: lists no plugin" % manifest)
            continue
        if manifest in VERSIONED and version is not None and data.get("version") != version:
            problems.append("%s: version %s differs from VERSION %s" % (manifest, data.get("version"), version))
        listed = sorted(s.split("/")[-1] for s in data.get("skills", []))
        if "skills" in data and listed != have:
            problems.append("%s: skills list does not match the skill folders" % manifest)


def check_files(files, problems):
    for f in files:
        rel = f.relative_to(REPO).as_posix()
        name = f.name.lower()
        if f.suffix.lower() in (".pdf", ".key", ".pem") or name in (".env", ".mcp.json"):
            problems.append("%s: this kind of file must not be tracked or published" % rel)
        if f.suffix.lower() not in TEXT or f.name == "check_repo.py":
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(text.splitlines(), 1):
            where = "%s:%d" % (rel, i)
            if any(not email_allowed(m.group(0)) for m in EMAIL.finditer(line)):
                problems.append("%s: email address" % where)
            if LOCAL.search(line):
                problems.append("%s: local folder path" % where)
            if ACCOUNT.search(line):
                problems.append("%s: named account in a repository address" % where)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    unknown = [a for a in args if a != "--archive-only"]
    if unknown:
        print("usage: python tools/check_repo.py [--archive-only]")
        return 2
    archive_only = "--archive-only" in args
    problems = []
    skills = check_skills(problems)
    check_references(problems)
    check_manifests(problems)
    if archive_only:
        files = archive_files(REPO)
        if not files:
            problems.append("no files found under the folder")
        note = "git checks skipped (--archive-only); all files in the folder checked"
    else:
        files, errors = git_tracked(REPO)
        problems += errors
        note = "tracked files checked"
    check_files(files, problems)
    if problems:
        print("FAILED: %d problem(s)" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    if archive_only:
        print("SKIPPED: git checks (--archive-only)")
    print("OK: %d %s, %d skills" % (len(files), note, len(skills)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
