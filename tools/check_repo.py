#!/usr/bin/env python3
"""Checks run before publishing. Exits 1 if any check fails.

    python tools/check_repo.py

1. Every SKILL.md is at most 120 lines.
2. SKILL.md frontmatter has only `name` and `description`.
3. Every file a skill names by relative path exists (private, generated and
   placeholder paths excepted).
4. No PDF, key file, .env or .mcp.json is tracked by git.
5. Plugin and extension manifests carry the version in VERSION and list
   every skill folder.
6. No personal-detail pattern in tracked text files: an email address, a
   local user folder path, or a named account in a repository address.
Standard library only.
"""
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REF = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.(?:md|py|json))`")
SKIP_REF = ("profile/", "work/", "dist/", "monitor/reports", "monitor/seen.md", ".mcp.json")
# An address ends in a letters-only top-level domain; "pkg@1.2.3" does not.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
EMAIL_OK = ("noreply@anthropic.com", "users.noreply.github.com", "example.com", "example.org")
LOCAL = re.compile(r"(?i)\b[a-z]:[\\/](?:users|myfiles)[\\/]|(?<![\w.-])/(?:Users|home)/[a-z0-9_.-]+/")
ACCOUNT = re.compile(r"github\.com/(?!<owner>)([A-Za-z0-9_-]+)/acct-skills")
TEXT = {".md", ".py", ".yaml", ".yml", ".json", ".txt", ".toml", ""}


def tracked():
    """Tracked files that exist on disk. Exits 1 if git fails or lists nothing."""
    try:
        res = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True)
    except OSError as e:
        print("FAILED: could not run git ls-files: %s" % e)
        sys.exit(1)
    if res.returncode != 0:
        print("FAILED: git ls-files returned %d; tracked files were not checked." % res.returncode)
        for line in res.stderr.strip().splitlines():
            print("  " + line)
        sys.exit(1)
    names = res.stdout.splitlines()
    if not names:
        print("FAILED: git ls-files listed no files; tracked files were not checked.")
        sys.exit(1)
    return [REPO / p for p in names if (REPO / p).is_file()]


def main():
    problems = []
    for skill in sorted(REPO.glob("skills/acct-*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        n = len(text.splitlines())
        if n > 120:
            problems.append("%s: %d lines (limit 120)" % (skill.relative_to(REPO), n))
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        keys = re.findall(r"^([A-Za-z_-]+):", m.group(1), re.M) if m else []
        if sorted(keys) != ["description", "name"]:
            problems.append("%s: frontmatter keys %s (need name, description)" % (skill.relative_to(REPO), keys))
    for f in sorted(list(REPO.glob("skills/acct-*/SKILL.md")) + list(REPO.glob("skills/acct-*/references/*.md"))):
        for ref in sorted(set(REF.findall(f.read_text(encoding="utf-8")))):
            if "/" not in ref and not (f.parent / ref).exists():
                continue  # a bare file name mentioned in prose
            target = (f.parent / ref).resolve()
            try:
                r = target.relative_to(REPO).as_posix()
            except ValueError:
                r = ref
            if any(s in r for s in SKIP_REF) or "{" in ref:
                continue
            if not target.exists() and not (REPO / ref).exists() and not (REPO / "skills" / ref).exists():
                problems.append("%s: names missing file %s" % (f.relative_to(REPO), ref))
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    for manifest in (".claude-plugin/plugin.json", "gemini-extension.json", "plugin.json"):
        m = REPO / manifest
        if m.exists():
            import json
            data = json.loads(m.read_text(encoding="utf-8"))
            if data.get("version") != version:
                problems.append("%s: version %s differs from VERSION %s" % (manifest, data.get("version"), version))
            listed = sorted(s.split("/")[-1] for s in data.get("skills", []))
            have = sorted(p.parent.name for p in REPO.glob("skills/acct-*/SKILL.md"))
            if "skills" in data and listed != have:
                problems.append("%s: skills list does not match the skill folders" % manifest)
    files = tracked()
    for f in files:
        name = f.name.lower()
        if f.suffix.lower() in (".pdf", ".key", ".pem") or name in (".env", ".mcp.json"):
            problems.append("%s: this kind of file must not be tracked" % f.relative_to(REPO))
        if f.suffix.lower() not in TEXT or f.name == "check_repo.py":
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            where = "%s:%d" % (f.relative_to(REPO), i)
            for e in EMAIL.findall(line):
                if not any(ok in e for ok in EMAIL_OK):
                    problems.append("%s: email address" % where)
            if LOCAL.search(line):
                problems.append("%s: local folder path" % where)
            if ACCOUNT.search(line):
                problems.append("%s: named account in a repository address" % where)
    if problems:
        print("FAILED: %d problem(s)" % len(problems))
        for p in problems:
            print("  " + p)
        sys.exit(1)
    print("OK: %d tracked files checked, %d skills" % (len(files), len(list(REPO.glob("skills/acct-*/SKILL.md")))))


if __name__ == "__main__":
    main()
