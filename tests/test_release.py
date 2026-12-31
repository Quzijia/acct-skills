"""Release checks, web bundles and plugin staging, in disposable folders.

    python -m unittest discover -s tests -v

Each test copies the tracked and not-ignored new files into a new
temporary folder, so the working copy and its private folders are never
touched or read. No network. Standard library only.
"""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PY = sys.executable
TOOLS = ("check_repo.py", "build_bundle.py", "stage_plugin.py", "build_release.py", "acct_skills.py")
MANIFESTS = (
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "plugin.json",
    ".agents/plugins/marketplace.json",
    "gemini-extension.json",
)
SKILLS = sorted(p.parent.name for p in REPO.glob("skills/acct-*/SKILL.md"))
REF = re.compile(r"`((?:\.\./)*[A-Za-z0-9_./-]+\.(?:md|py|json))`")
LABEL = re.compile(r" ?\((?:(?:private, )?not included|not in this bundle; see acct-all-skills\.md)\)")
STUB = "Script not included in the web bundle; use the calls listed in the text."
AT = "@"  # addresses are assembled at run time so this file holds none


def rmtree(path):
    def retry(func, p, _):
        os.chmod(p, 0o700)  # git objects are read-only on Windows
        func(p)
    if sys.version_info >= (3, 12):
        shutil.rmtree(str(path), onexc=retry)
    else:
        shutil.rmtree(str(path), onerror=retry)


def tracked_names():
    # Tracked files plus new files not yet added (but never ignored ones).
    res = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    return [n for n in res.stdout.decode("utf-8").split("\0") if n]


def load_tool(name):
    spec = importlib.util.spec_from_file_location(name[:-3], str(REPO / "tools" / name))
    mod = importlib.util.module_from_spec(spec)
    saved, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # no __pycache__ in tools/
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = saved
    return mod


class TempRepo(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="acct-release-test-"))
        self.root = self.tmp / "repo"
        self.root.mkdir()
        self.env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(self.tmp), PYTHONIOENCODING="utf-8")

    def tearDown(self):
        rmtree(self.tmp)

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), "-c", "core.autocrlf=false"] + list(args),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=self.env, check=True)

    def copy_repo(self, git_init=True):
        for name in tracked_names():
            src = REPO / name
            if src.is_file():
                dst = self.root / name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(str(src), str(dst))
        for t in TOOLS:  # the working versions, including any not yet tracked
            (self.root / "tools").mkdir(exist_ok=True)
            shutil.copy2(str(REPO / "tools" / t), str(self.root / "tools" / t))
        if git_init:
            self.git("init", "-q")
            self.git("add", "-A")

    def write(self, rel, text, add=False, force=False):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(str(p), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        if add:
            self.git("add", "-f", rel) if force else self.git("add", rel)
        return p

    def run_tool(self, tool, *args):
        res = subprocess.run([PY, str(self.root / "tools" / tool)] + list(args), cwd=str(self.root),
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=self.env)
        return res.returncode, res.stdout.decode("utf-8", "replace")

    def plant_private(self, token):
        """Ignored private fixtures, as a working copy would hold them."""
        paths = (
            "skills/profile/field-profile.md",
            "skills/profile/cards/My-Card.md",
            "skills/exemplars/inbox/draft-notes.md",
            "skills/monitor/seen.md",
            "skills/monitor/reports/2026-12-01-watch.md",
            "work/idea-card.md",
            "papers_for_skills/notes.md",
        )
        for p in paths:
            self.write(p, "# Private\n\n%s\n" % token)
        return paths


class CheckRepoTests(TempRepo):
    def check(self, *args):
        return self.run_tool("check_repo.py", *args)

    def test_valid_tree_passes(self):
        self.copy_repo()
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("OK:", out)

    def test_synthetic_email_fails_without_echo(self):
        self.copy_repo()
        address = "jane.doe" + AT + "mailbox-sample.net"
        self.write("docs/contact.md", "# Contact\n\nWrite to %s for access.\n" % address, add=True)
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn("docs/contact.md:3: email address", out)
        self.assertNotIn(address, out)
        self.assertNotIn("jane.doe", out)
        self.assertNotIn("OK:", out)

    def test_lookalike_domains_fail(self):
        self.copy_repo()
        lines = ["x" + AT + "example.com.evil.net", "y" + AT + "notexample.com", "z" + AT + "example.company"]
        self.write("docs/lookalike.md", "\n".join(lines) + "\n", add=True)
        code, out = self.check()
        self.assertEqual(code, 1, out)
        for i in (1, 2, 3):
            self.assertIn("docs/lookalike.md:%d: email address" % i, out)

    def test_allowed_and_subdomain_pass(self):
        self.copy_repo()
        lines = ["a" + AT + "example.com", "b" + AT + "mail.example.org",
                 "12345+someone" + AT + "users.noreply.github.com", "noreply" + AT + "anthropic.com",
                 "pkg" + AT + "1.2.3"]
        self.write("docs/allowed.md", "\n".join(lines) + "\n", add=True)
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_email_domain_boundary(self):
        mod = load_tool("check_repo.py")
        self.assertTrue(mod.email_allowed("a" + AT + "example.com"))
        self.assertTrue(mod.email_allowed("a" + AT + "Sub.Example.com"))
        self.assertTrue(mod.email_allowed("noreply" + AT + "anthropic.com"))
        self.assertFalse(mod.email_allowed("other" + AT + "anthropic.com"))
        self.assertFalse(mod.email_allowed("a" + AT + "example.com.evil.net"))
        self.assertFalse(mod.email_allowed("a" + AT + "notexample.com"))
        self.assertFalse(mod.email_allowed("a" + AT + "users.noreply.github.com.evil.net"))

    def test_missing_manifest_fails(self):
        self.copy_repo()
        for m in MANIFESTS:
            with self.subTest(manifest=m):
                p = self.root / m
                saved = p.read_bytes()
                p.unlink()
                try:
                    code, out = self.check()
                finally:
                    p.write_bytes(saved)
                self.assertEqual(code, 1, out)
                self.assertIn("%s: required manifest is missing" % m, out)

    def test_forbidden_files_fail(self):
        self.copy_repo()
        self.write(".env", "TOKEN=placeholder\n", add=True, force=True)
        self.write("docs/paper.pdf", "%PDF-1.4\n", add=True, force=True)
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn(".env: this kind of file must not be tracked", out)
        self.assertIn("docs/paper.pdf: this kind of file must not be tracked", out)

    def test_missing_reference_fails(self):
        self.copy_repo()
        p = self.root / "skills/acct-common/references/research-scope.md"
        with open(str(p), "a", encoding="utf-8", newline="\n") as fh:
            fh.write("\nSee `../../acct-idea-reviewer/references/no-such-file.md`.\n")
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn("names missing file ../../acct-idea-reviewer/references/no-such-file.md", out)

    def test_git_failure_prints_no_ok(self):
        self.copy_repo(git_init=False)
        code, out = self.check()
        self.assertNotEqual(code, 0, out)
        self.assertNotIn("OK", out)
        self.assertIn("git ls-files returned", out)

    def test_empty_repo_fails(self):
        (self.root / "tools").mkdir()
        shutil.copy2(str(REPO / "tools" / "check_repo.py"), str(self.root / "tools" / "check_repo.py"))
        self.git("init", "-q")
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertNotIn("OK", out)
        self.assertIn("git ls-files listed no files", out)

    def test_archive_only_skips_git(self):
        self.copy_repo(git_init=False)
        code, out = self.check("--archive-only")
        self.assertEqual(code, 0, out)
        self.assertIn("SKIPPED: git checks", out)
        self.write("docs/contact.md", "mail " + "someone" + AT + "mailbox-sample.net\n")
        code, out = self.check("--archive-only")
        self.assertEqual(code, 1, out)
        self.assertIn("docs/contact.md:1: email address", out)


class BundleTests(TempRepo):
    def test_bundles_build_and_resolve(self):
        self.copy_repo(git_init=False)
        token = "PRIVATE-FIXTURE-" + uuid.uuid4().hex
        self.plant_private(token)
        code, out = self.run_tool("build_bundle.py")
        self.assertEqual(code, 0, out)
        dist = self.root / "dist"
        expected = (["%s.md" % s for s in SKILLS] + ["%s.zip" % s for s in SKILLS] + ["acct-all-skills.md"])
        self.assertEqual(len(expected), 15)
        for name in expected:
            self.assertTrue((dist / name).is_file(), name)
        headings = {}
        for name in expected:
            if name.endswith(".md"):
                text = (dist / name).read_text(encoding="utf-8")
                self.assertNotIn(token, text, name)
                have = set(re.findall(r"^## File: `([^`]+)`$", text, re.M))
                headings[name] = have
                for h in have:
                    self.assertFalse(h.startswith(("profile/", "monitor/seen.md", "monitor/reports/",
                                                   "exemplars/inbox/")), (name, h))
                cards = sorted(h for h in have if h.startswith("exemplars/cards/"))
                carries = name in ("acct-paper-to-card.md", "acct-all-skills.md")
                self.assertEqual(len(cards), 1 if carries else 0, (name, cards))
                if carries:  # one worked example card, labelled, and a real card
                    self.assertTrue((REPO / "skills" / cards[0]).is_file(), cards[0])
                    self.assertIn("## File: `%s`\n\nWorked example card" % cards[0], text)
                    self.assertIn("The worked example card is the section `%s`." % cards[0], text)
                # No script code in a Markdown bundle: a one-line note stands in for each script.
                self.assertNotIn("```python", text, name)
                self.assertIsNone(re.search(r"^\s*def \w+\(", text, re.M), name)
                for h in have:
                    if h.endswith(".py"):
                        self.assertIn("## File: `%s`\n\n%s" % (h, STUB), text)
                for m in REF.finditer(text):
                    ref = m.group(1)
                    if "/" in ref and ref not in have:
                        self.assertTrue(LABEL.match(text, m.end()), "%s: %s has no section" % (name, ref))
            else:
                self.check_zip(dist / name, token)
        # Leaner web bundles: every single-skill bundle is smaller than the full one, holds
        # its own files and the shared rules, and no file reached only through another skill.
        sizes = {n: (dist / n).stat().st_size for n in expected if n.endswith(".md")}
        py_defs = set()
        for script in REPO.glob("skills/*/scripts/*.py"):
            py_defs.update(re.findall(r"^def \w+\(", script.read_text(encoding="utf-8"), re.M))
        self.assertTrue(py_defs)
        for skill in SKILLS:
            name = "%s.md" % skill
            self.assertLess(sizes[name], sizes["acct-all-skills.md"], name)
            text = (dist / name).read_text(encoding="utf-8")
            for d in py_defs:
                self.assertNotIn(d, text, name)
            own = {"%s/%s" % (skill, f.relative_to(REPO / "skills" / skill).as_posix())
                   for f in [REPO / "skills" / skill / "SKILL.md"]
                   + sorted((REPO / "skills" / skill / "references").glob("*.md"))}
            common = {"acct-common/%s" % f.relative_to(REPO / "skills/acct-common").as_posix()
                      for f in [REPO / "skills/acct-common/SKILL.md"]
                      + sorted((REPO / "skills/acct-common/references").glob("*.md"))}
            self.assertLessEqual(own | common, headings[name], name)
            self.assertLessEqual(headings[name], headings["acct-all-skills.md"], name)
        self.assertIn("(not in this bundle; see acct-all-skills.md)",
                      (dist / "acct-paper-to-card.md").read_text(encoding="utf-8"))
        self.assertNotIn("not in this bundle", (dist / "acct-all-skills.md").read_text(encoding="utf-8")
                         .split("\n---\n", 1)[1])
        self.assertRegex(out, r"KB  total, 8 Markdown bundles")
        # The gaps the audit found.
        self.assertIn("acct-idea-reviewer/references/kill-tests.md", headings["acct-idea-optimizer.md"])
        self.assertIn("acct-idea-optimizer/references/idea-card.md", headings["acct-idea-reviewer.md"])
        self.assertIn("exemplars/README.md", headings["acct-all-skills.md"])
        self.assertIn("exemplars/Reading-Shortlist-Labor-Cluster.md", headings["acct-all-skills.md"])
        with zipfile.ZipFile(str(dist / "acct-field-adapter.zip")) as z:
            self.assertIn("acct-field-adapter/_shared/acct-paper-to-card/references/card-format.md", z.namelist())

    def test_scripts_bring_sibling_modules_and_run_extracted(self):
        self.copy_repo(git_init=False)
        scripts = self.root / "skills/acct-common/scripts"
        self.write("skills/acct-common/scripts/helper_tool.py",
                   "import os\nimport sys\nsys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
                   "import helper_lib  # noqa: E402\n\nif __name__ == \"__main__\":\n    print(helper_lib.VALUE)\n")
        self.write("skills/acct-common/scripts/helper_lib.py", "from helper_deep import VALUE  # noqa: F401\n")
        self.write("skills/acct-common/scripts/helper_deep.py", "VALUE = 1\n")
        code, out = self.run_tool("build_bundle.py")
        self.assertEqual(code, 0, out)
        dist = self.root / "dist"
        searcher = "acct-literature-searcher/scripts/"
        real = sorted(p.name for p in (REPO / "skills" / searcher).glob("*.py"))
        for skill in SKILLS:
            text = (dist / ("%s.md" % skill)).read_text(encoding="utf-8")
            self.assertNotIn("helper_lib.VALUE", text, skill)  # scripts stay out of Markdown
            self.assertNotIn("```python", text, skill)
            with zipfile.ZipFile(str(dist / ("%s.zip" % skill))) as z:
                names = set(z.namelist())
            common = "acct-common/scripts/" if skill == "acct-common" else "%s/_shared/acct-common/scripts/" % skill
            if skill == "acct-common" or common + "helper_tool.py" in names:
                for mod in ("helper_tool.py", "helper_lib.py", "helper_deep.py"):
                    self.assertIn(common + mod, names, skill)
            prefix = "" if skill == "acct-literature-searcher" else "%s/_shared/" % skill
            if prefix + searcher + "open_version.py" in names or skill == "acct-literature-searcher":
                for name in real:
                    self.assertIn(prefix + searcher + name, names, skill)
        # The extracted helper runs from an empty folder, without network.
        dest = Path(tempfile.mkdtemp(prefix="acct-run-", dir=str(self.tmp)))
        with zipfile.ZipFile(str(dist / "acct-common.zip")) as z:
            z.extractall(str(dest))
        script = dest / "acct-common/_shared" / searcher / "open_version.py"
        res = subprocess.run([PY, "-I", str(script), "--help"], cwd=str(dest),
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr.decode("utf-8", "replace"))
        # A script whose import cannot be satisfied fails the build's validation.
        (scripts / "helper_deep.py").unlink()
        code, out = self.run_tool("build_bundle.py")
        self.assertEqual(code, 1, out)
        self.assertIn("helper_tool.py --help failed when extracted", out)

    def check_zip(self, path, token):
        skill = path.name[:-4]
        dest = Path(tempfile.mkdtemp(prefix="acct-zip-", dir=str(self.tmp)))
        self.assertEqual(list(dest.iterdir()), [])
        with zipfile.ZipFile(str(path)) as z:
            names = z.namelist()
            z.extractall(str(dest))
        self.assertTrue((dest / skill / "SKILL.md").is_file(), path.name)
        for n in names:
            self.assertTrue(n.startswith(skill + "/"), n)
            for private in ("/profile/", "/monitor/seen.md", "/monitor/reports/", "/exemplars/inbox/"):
                self.assertNotIn(private, n)
        for f in dest.rglob("*"):
            if f.is_file():
                self.assertNotIn(token, f.read_text(encoding="utf-8", errors="replace"), f)
        for md in dest.rglob("*.md"):
            text = md.read_text(encoding="utf-8")
            for m in REF.finditer(text):
                ref = m.group(1)
                if LABEL.match(text, m.end()):
                    continue
                target = Path(os.path.normpath(str(md.parent / ref)))
                inside = dest in target.parents
                if "/" in ref or (md.parent / ref).exists():
                    self.assertTrue(inside and target.is_file(),
                                    "%s: %s names %s" % (path.name, md.relative_to(dest).as_posix(), ref))


class ReleasePackageTests(TempRepo):
    def extract(self, path):
        dest = Path(tempfile.mkdtemp(prefix="acct-unzip-", dir=str(self.tmp)))
        with zipfile.ZipFile(str(path)) as z:
            names = z.namelist()
            z.extractall(str(dest))
        return dest, names

    def run_installer(self, root, *args):
        res = subprocess.run([PY, "-I", "-X", "utf8", str(root / "tools" / "acct_skills.py")] + list(args), cwd=str(root),
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             env=self.env)
        return res.returncode, res.stdout.decode("utf-8", "replace")

    def test_release_zip_installs_without_git(self):
        self.copy_repo()
        token = "PRIVATE-FIXTURE-" + uuid.uuid4().hex
        self.plant_private(token)
        for rel in ("skills/profile/tracked-by-mistake.md", "skills/exemplars/inbox/forced.md",
                    "skills/monitor/reports/forced.md", "work/forced.md"):
            self.write(rel, token + "\n", add=True, force=True)
        self.write("untracked-notes.md", token + "\n")
        out_dir = self.tmp / "out"
        code, out = self.run_tool("build_release.py", "--out", str(out_dir))
        self.assertEqual(code, 0, out)
        version = (self.root / "VERSION").read_text(encoding="utf-8").strip()
        top = "acct-skills-%s" % version
        for line in ("Quick start for the README:", "1. Download %s.zip" % top, "2. cd %s" % top,
                     "3. python tools/acct_skills.py install --agent claude"):
            self.assertIn(line, out)
        self.assertIn("7 entry files and 3 shared folders resolve", out)
        dest, names = self.extract(out_dir / (top + ".zip"))
        root = dest / top
        for n in names:
            self.assertTrue(n.startswith(top + "/"), n)
            rel = n[len(top) + 1:]
            self.assertFalse(rel.startswith(("skills/profile/", "skills/exemplars/inbox/", "skills/monitor/reports/",
                                             "work/", "dist/", "papers_for_skills/", "evaluation/", "tests/",
                                             ".git/", ".github/")), n)
            self.assertNotIn(rel, ("skills/monitor/seen.md", "untracked-notes.md", ".acct-install.json",
                                   "tools/build_release.py", "tools/stage_plugin.py"))
        for f in root.rglob("*"):
            if f.is_file():
                self.assertNotIn(token, f.read_text(encoding="utf-8", errors="replace"), f)
        for rel in MANIFESTS + ("tools/acct_skills.py", "README.md", "AGENTS.md", "GEMINI.md", "CLAUDE.md",
                                "LICENSE", "NOTICE.md", "VERSION", "CHANGELOG.md", "docs/mcp-setup.md",
                                "skills/exemplars/README.md", "skills/exemplars/Exemplar-Synthesis.md",
                                "skills/monitor/seen.template.md", "tools/acct_skills_history.json"):
            self.assertTrue((root / rel).is_file(), rel)
        self.assertEqual(sorted(p.name for p in root.glob("README*.md")),
                         sorted(p.name for p in REPO.glob("README*.md")))
        self.assertEqual(sorted(p.parent.name for p in root.glob("skills/acct-*/SKILL.md")), SKILLS)
        self.assertTrue(list(root.glob("skills/exemplars/cards/*.md")))
        self.assertFalse((root / ".git").exists())
        # From the extracted folder, with no git: install, status, doctor, cards and update work.
        target = self.tmp / "agent skills"
        code, text = self.run_installer(root, "install", "--target", str(target), "--mode", "copy")
        self.assertEqual(code, 0, text)
        self.assertIn("Verified 7 entry files and 3 shared folders", text)
        code, text = self.run_installer(root, "status", "--target", str(target))
        self.assertEqual(code, 0, text)
        self.assertIn("(copy) OK", text)
        self.assertIn("7 of 7 entry files and 3 of 3 shared folders resolve", text)
        self.assertIn("release package", text)
        code, text = self.run_installer(root, "doctor", "--target", str(target))
        self.assertEqual(code, 0, text)
        code, text = self.run_installer(root, "cards", "--target", str(target))
        self.assertEqual(code, 0, text)
        self.assertIn("built-in", text)
        for args in (["update"], ["update", "--no-pull"]):
            code, text = self.run_installer(root, *args)
            self.assertEqual(code, 0, text)
            self.assertIn("Verified 7 entry files", text)
        code, text = self.run_installer(root, "update")
        self.assertIn("not a git checkout: download the new release and run install again", text)
        self.assertNotIn("fatal", text)
        self.assertNotIn("Traceback", text)

    def test_release_fails_when_a_manifest_is_not_tracked(self):
        self.copy_repo()
        self.git("rm", "-q", "--cached", "plugin.json")
        out_dir = self.tmp / "out"
        code, out = self.run_tool("build_release.py", "--out", str(out_dir))
        self.assertEqual(code, 1, out)
        self.assertIn("plugin.json is not tracked", out)
        self.assertNotIn("OK:", out)
        self.assertFalse(list(out_dir.glob("*.zip")) if out_dir.exists() else [])

    def test_release_refuses_a_tracked_link(self):
        self.copy_repo()
        self.plant_private("PRIVATE-FIXTURE-" + uuid.uuid4().hex)
        link = self.root / "skills/acct-common/references/linked-notes.md"
        try:
            os.symlink(str(Path("..") / ".." / "profile" / "field-profile.md"), str(link))
        except (OSError, NotImplementedError, AttributeError) as e:
            self.skipTest("this system cannot create symbolic links (%s)" % e)
        self.git("-c", "core.symlinks=true", "add", "skills/acct-common/references/linked-notes.md")
        out_dir = self.tmp / "out"
        code, out = self.run_tool("build_release.py", "--out", str(out_dir))
        self.assertEqual(code, 1, out)
        self.assertIn("skills/acct-common/references/linked-notes.md is a symbolic link or junction", out)
        self.assertFalse(list(out_dir.glob("*.zip")) if out_dir.exists() else [])

    def test_release_fails_without_git(self):
        self.copy_repo(git_init=False)
        code, out = self.run_tool("build_release.py", "--out", str(self.tmp / "out"))
        self.assertNotEqual(code, 0, out)
        self.assertNotIn("OK", out)
        self.assertFalse((self.tmp / "out").exists())


class PythonMinimumTests(unittest.TestCase):
    """The README promises Python 3.8+: no 3.9+ only API in the tools or scripts."""

    NEW_ATTRS = {"removeprefix", "removesuffix", "is_relative_to", "with_stem", "hardlink_to",
                 "is_junction", "waitstatus_to_exitcode", "randbytes", "to_thread", "bit_count"}

    def test_no_39_only_api(self):
        import ast
        files = sorted(REPO.glob("tools/*.py")) + sorted(REPO.glob("skills/*/scripts/*.py"))
        found = []
        for f in files:
            src = f.read_text(encoding="utf-8")
            where = f.relative_to(REPO).as_posix()
            try:
                tree = ast.parse(src, feature_version=(3, 8))
            except SyntaxError as e:
                found.append("%s: not Python 3.8 syntax (%s)" % (where, e))
                continue
            lazy = "from __future__ import annotations" in src
            for n in ast.walk(tree):
                if isinstance(n, ast.Attribute) and n.attr in self.NEW_ATTRS:
                    found.append("%s:%d .%s" % (where, n.lineno, n.attr))
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "write_text"
                        and any(k.arg == "newline" for k in n.keywords)):
                    found.append("%s:%d write_text(newline=) needs 3.10" % (where, n.lineno))
                if isinstance(n, ast.BinOp) and isinstance(n.op, ast.BitOr) and isinstance(n.left, ast.Dict):
                    found.append("%s:%d dict | dict needs 3.9" % (where, n.lineno))
                anns = []
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not lazy:
                    anns = [a.annotation for a in n.args.args + n.args.kwonlyargs if a.annotation]
                    anns += [n.returns] if n.returns else []
                for a in anns:
                    for s in ast.walk(a):
                        if (isinstance(s, ast.Subscript) and isinstance(s.value, ast.Name)
                                and s.value.id in ("list", "dict", "tuple", "set", "frozenset", "type")):
                            found.append("%s:%d %s[...] annotation needs 3.9" % (where, s.lineno, s.value.id))
        self.assertEqual(found, [])


class StagePluginTests(TempRepo):
    def test_stage_excludes_ignored_and_forced_private_files(self):
        self.copy_repo()
        token = "PRIVATE-FIXTURE-" + uuid.uuid4().hex
        planted = list(self.plant_private(token))
        # Private files tracked by mistake must be dropped as well.
        for rel in ("skills/profile/tracked-by-mistake.md", "skills/exemplars/inbox/forced.md",
                    "skills/monitor/reports/forced.md"):
            self.write(rel, token + "\n", add=True, force=True)
            planted.append(rel)
        stage = self.tmp / "stage"
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 0, out)
        for rel in planted:
            self.assertFalse((stage / rel).exists(), rel)
        for d in ("skills/profile", "work", "dist", "papers_for_skills", ".git"):
            self.assertFalse((stage / d).exists(), d)
        for m in MANIFESTS:
            self.assertTrue((stage / m).is_file(), m)
        staged_skills = sorted(p.parent.name for p in stage.glob("skills/acct-*/SKILL.md"))
        self.assertEqual(staged_skills, SKILLS)
        self.assertEqual(len(staged_skills), 7)
        for f in stage.rglob("*"):
            if f.is_file():
                self.assertNotIn(token, f.read_text(encoding="utf-8", errors="replace"), f)
        # A second run replaces its own folder.
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 0, out)

    def make_file_link(self, link, target):
        link.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.symlink(str(target), str(link))
        except (OSError, NotImplementedError, AttributeError) as e:
            self.skipTest("this system cannot create symbolic links (%s)" % e)

    def make_dir_link(self, link, target):
        """A directory symlink, or a junction on Windows when symlinks need privileges."""
        try:
            os.symlink(str(target), str(link), target_is_directory=True)
            return
        except (OSError, NotImplementedError, AttributeError) as e:
            err = e
        if os.name == "nt":
            res = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if res.returncode == 0:
                return
        self.skipTest("this system cannot create directory links (%s)" % err)

    def test_stage_refuses_tracked_symlink_to_private_file(self):
        self.copy_repo()
        token = "PRIVATE-FIXTURE-" + uuid.uuid4().hex
        self.plant_private(token)
        link = self.root / "skills/acct-common/references/linked-notes.md"
        self.make_file_link(link, Path("..") / ".." / "profile" / "field-profile.md")
        self.git("-c", "core.symlinks=true", "add", "skills/acct-common/references/linked-notes.md")
        stage = self.tmp / "stage"
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 1, out)
        self.assertIn("skills/acct-common/references/linked-notes.md is a symbolic link or junction", out)
        self.assertNotIn("OK", out)
        self.assertFalse(stage.exists())

    def test_stage_refuses_path_through_linked_folder(self):
        self.copy_repo()
        token = "OUTSIDE-FIXTURE-" + uuid.uuid4().hex
        self.write("skills/acct-common/extra/notes.md", "public\n", add=True)
        outside = self.tmp / "outside"
        outside.mkdir()
        (outside / "notes.md").write_text(token + "\n", encoding="utf-8")
        rmtree(self.root / "skills/acct-common/extra")
        self.make_dir_link(self.root / "skills/acct-common/extra", outside)
        stage = self.tmp / "stage"
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 1, out)
        self.assertIn("skills/acct-common/extra/notes.md passes through the linked folder skills/acct-common/extra", out)
        self.assertFalse(stage.exists())

    def test_bundle_refuses_symlinked_source(self):
        self.copy_repo(git_init=False)
        token = "PRIVATE-FIXTURE-" + uuid.uuid4().hex
        self.plant_private(token)
        link = self.root / "skills/acct-common/references/linked-notes.md"
        self.make_file_link(link, Path("..") / ".." / "profile" / "field-profile.md")
        code, out = self.run_tool("build_bundle.py")
        self.assertEqual(code, 1, out)
        self.assertIn("acct-common/references/linked-notes.md is a symbolic link or junction", out)
        for f in (self.root / "dist").iterdir():
            if f.suffix == ".zip":
                with zipfile.ZipFile(str(f)) as z:
                    blob = b"".join(z.read(n) for n in z.namelist())
                self.assertNotIn(token.encode("utf-8"), blob, f.name)
            else:
                self.assertNotIn(token, f.read_text(encoding="utf-8"), f.name)

    def test_bundle_refuses_source_through_linked_folder(self):
        self.copy_repo(git_init=False)
        token = "OUTSIDE-FIXTURE-" + uuid.uuid4().hex
        outside = self.tmp / "outside"
        outside.mkdir()
        (outside / "leak.py").write_text("# %s\n" % token, encoding="utf-8")
        self.make_dir_link(self.root / "skills/acct-paper-to-card/scripts", outside)
        code, out = self.run_tool("build_bundle.py")
        self.assertEqual(code, 1, out)
        self.assertIn("acct-paper-to-card/scripts/leak.py: skills/acct-paper-to-card/scripts "
                      "is a symbolic link or junction", out)
        for f in (self.root / "dist").iterdir():
            if f.suffix == ".zip":
                with zipfile.ZipFile(str(f)) as z:
                    blob = b"".join(z.read(n) for n in z.namelist())
                self.assertNotIn(token.encode("utf-8"), blob, f.name)
            else:
                self.assertNotIn(token, f.read_text(encoding="utf-8"), f.name)

    def test_stage_fails_when_sibling_module_is_untracked(self):
        self.copy_repo()
        self.write("skills/acct-common/scripts/helper_tool.py",
                   "import os\nimport sys\nsys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
                   "import helper_lib  # noqa: E402\n\nif __name__ == \"__main__\":\n    print(helper_lib.VALUE)\n",
                   add=True)
        self.write("skills/acct-common/scripts/helper_lib.py", "VALUE = 1\n")  # on disk, not tracked
        stage = self.tmp / "stage"
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 1, out)
        self.assertIn("skills/acct-common/scripts/helper_tool.py --help failed: ModuleNotFoundError", out)
        self.assertNotIn("OK:", out)
        self.assertFalse((stage / "skills/acct-common/scripts/helper_lib.py").exists())
        self.git("add", "skills/acct-common/scripts/helper_lib.py")
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 0, out)

    def test_stage_fails_when_tracked_file_is_missing(self):
        self.copy_repo()
        gone = "skills/acct-common/references/journal-lenses.md"
        (self.root / gone).unlink()
        stage = self.tmp / "stage"
        code, out = self.run_tool("stage_plugin.py", "--out", str(stage))
        self.assertEqual(code, 1, out)
        self.assertIn("missing from the working tree", out)
        self.assertIn("  " + gone, out)
        self.assertFalse(stage.exists())

    def test_stage_refuses_foreign_folder(self):
        self.copy_repo()
        foreign = self.tmp / "foreign"
        foreign.mkdir()
        keep = foreign / "keep.txt"
        keep.write_text("mine\n", encoding="utf-8")
        code, out = self.run_tool("stage_plugin.py", "--out", str(foreign))
        self.assertNotEqual(code, 0, out)
        self.assertTrue(keep.is_file())
        code, out = self.run_tool("stage_plugin.py", "--out", str(self.root))
        self.assertNotEqual(code, 0, out)
        self.assertTrue((self.root / "VERSION").is_file())

    def test_stage_fails_without_git(self):
        self.copy_repo(git_init=False)
        code, out = self.run_tool("stage_plugin.py", "--out", str(self.tmp / "stage"))
        self.assertNotEqual(code, 0, out)
        self.assertNotIn("OK", out)
        self.assertFalse((self.tmp / "stage").exists())


if __name__ == "__main__":
    unittest.main()
