#!/usr/bin/env python3
"""Build single-file and zip bundles of the skills for web chat apps.

    python tools/build_bundle.py

Writes into dist/ (git-ignored):
  acct-<skill>.md       the skill, its references and the shared rules it loads
  acct-all-skills.md    every skill plus the exemplar synthesis (no cards)
  acct-<skill>.zip      a self-contained skill folder for apps that accept one

In the Markdown bundles each source file becomes a section headed by its
repository path, and relative paths in the text are rewritten to those
headings. The private profile/, work/ and monitor/ folders are never bundled.
Standard library only.
"""
import re
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DIST = REPO / "dist"
SRC = REPO / "skills"
SKILLS = sorted(p.name for p in SRC.glob("acct-*") if (p / "SKILL.md").exists())
SYNTHESIS = SRC / "exemplars" / "Exemplar-Synthesis.md"
PRIVATE = ("profile", "work", "monitor", "dist")
REF = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.(?:md|py))`")


def files_of(skill):
    d = SRC / skill
    return [d / "SKILL.md"] + sorted((d / "references").glob("*.md")) + sorted((d / "scripts").glob("*.py"))


def rel(p):
    return p.relative_to(SRC).as_posix() if SRC in p.parents else p.relative_to(REPO).as_posix()


def rewrite(text, base):
    def fix(m):
        target = (base / m.group(1)).resolve()
        try:
            r = target.relative_to(SRC).as_posix()
        except ValueError:
            return m.group(0)
        return "`%s`" % r if target.exists() or r.split("/")[0] in PRIVATE else m.group(0)
    return REF.sub(fix, text)


def section(path):
    text = path.read_text(encoding="utf-8")
    if path.name == "SKILL.md":
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    if path.suffix == ".py":
        text = "```python\n%s\n```\n" % text.rstrip()
    else:
        text = rewrite(text, path.parent)
        text = re.sub(r"^(#+ )", r"##\1", text, flags=re.M)  # nest under the file heading
    return "\n\n---\n\n## File: `%s`\n\n%s" % (rel(path), text.strip())


HEAD = """# {title}

Bundle of the ACCT skills (version {version}) for a chat without skill folders.
How to use: upload this file, then state your request. Each source file is a
section headed "File: `path`"; when the text names a path, read the section
with that heading. Paths under `exemplars/cards/`, `profile/`, `monitor/` and
`work/` are not in this bundle: ask the user for them when a step needs one.
Expect access level A or B (see `acct-common/references/paper-access.md`):
search with the chat's own web tool, read full text from uploaded PDFs, and
never fill a gap from memory.
"""


def bundle(title, paths):
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    return HEAD.format(title=title, version=version) + "".join(section(p) for p in paths) + "\n"


def zip_skill(skill):
    """Skill folder with the shared files it reads copied under _shared/."""
    out = DIST / ("%s.zip" % skill)
    wanted = {}
    for f in files_of(skill):
        text = f.read_text(encoding="utf-8")
        depth = len(f.relative_to(SRC / skill).parts) - 1
        if f.suffix == ".md":
            for m in REF.finditer(text):
                target = (f.parent / m.group(1)).resolve()
                try:
                    r = target.relative_to(SRC)
                except ValueError:
                    continue
                if r.parts[0] == skill or r.parts[0] in PRIVATE or not target.is_file():
                    continue
                if r.parts[:2] == ("exemplars", "cards"):
                    continue
                wanted[r.as_posix()] = target
            up = "../" * (depth + 1)
            text = re.sub(r"`%s(?!%s)([A-Za-z0-9_-]+/)" % (re.escape(up), "|".join(PRIVATE)),
                          lambda m: "`%s_shared/%s" % ("../" * depth, m.group(1)), text)
        wanted[None, f] = text
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for key, val in wanted.items():
            if isinstance(key, tuple):
                z.writestr("%s/%s" % (skill, key[1].relative_to(SRC / skill).as_posix()), val)
            else:
                z.write(val, "%s/_shared/%s" % (skill, key))
    return out


def main():
    DIST.mkdir(exist_ok=True)
    common = files_of("acct-common")
    made = []
    for skill in SKILLS:
        paths = files_of(skill) + ([] if skill == "acct-common" else common)
        out = DIST / ("%s.md" % skill)
        out.write_text(bundle(skill, paths), encoding="utf-8", newline="\n")
        made += [out, zip_skill(skill)]
    everything = [f for s in SKILLS for f in files_of(s)] + [SYNTHESIS]
    out = DIST / "acct-all-skills.md"
    out.write_text(bundle("ACCT skills: all", everything), encoding="utf-8", newline="\n")
    made.append(out)
    for p in made:
        print("%8.0f KB  %s" % (p.stat().st_size / 1024, rel(p)))


if __name__ == "__main__":
    main()
