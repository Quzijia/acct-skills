"""Tests for tools/acct_skills.py (install, update, status, profile, connectors).

    python -m unittest discover -s tests

Every test works in a disposable temporary folder: a fixture Git repository
holding a copy of the installer and a small synthetic skill tree, a local
"origin" repository for update to pull from, and a fake home folder. No
network, no real agent folder and no real home folder are touched.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / "tools" / "acct_skills.py"
SKILLS = ["acct-common", "acct-idea-optimizer", "acct-idea-reviewer", "acct-literature-searcher",
          "acct-literature-monitor", "acct-paper-to-card", "acct-field-adapter"]
SHARED = ["exemplars", "monitor", "profile"]
ENTRIES = SKILLS + SHARED

NEW_IGNORE = """skills/exemplars/inbox/*
!skills/exemplars/inbox/.gitkeep
*.pdf
work/
.acct-install.json
skills/monitor/reports/*
!skills/monitor/reports/.gitkeep
skills/monitor/seen.md
skills/profile/
__pycache__/
"""
OLD_IGNORE = """exemplars/inbox/*
!exemplars/inbox/.gitkeep
*.pdf
work/
.acct-install.json
monitor/reports/*
!monitor/reports/.gitkeep
monitor/seen.md
profile/
__pycache__/
"""


def write(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(str(path), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def skill_tree(base, body="v1", old_only=False):
    """A small stand-in for the real skills: seven skills and the shared folders."""
    for n in SKILLS:
        write(base / n / "SKILL.md", "---\nname: %s\ndescription: test skill\n---\nBody %s\n" % (n, body))
        write(base / n / "references" / "ref.md", "reference for %s\n" % n)
    write(base / "acct-common" / "scripts" / "tool.py", "print('tool')\n")
    if old_only:
        write(base / "acct-common" / "old-only.md", "removed in the new layout\n")
    write(base / "exemplars" / "README.md", "# Exemplars\n")
    write(base / "exemplars" / "Exemplar-Synthesis.md", "synthesis\n")
    write(base / "exemplars" / "cards" / ".gitkeep", "")
    write(base / "exemplars" / "cards" / "Card-A.md", "card A\n")
    write(base / "exemplars" / "cards" / "Card-B.md", "card B\n")
    write(base / "exemplars" / "inbox" / ".gitkeep", "")
    write(base / "monitor" / "seen.template.md", "| paper | status |\n")
    write(base / "monitor" / "reports" / ".gitkeep", "")


def snapshot(root):
    """{relative path: sha256} for every file under root (following entry links)."""
    out = {}
    for d, dirs, files in os.walk(str(root)):
        for f in files:
            p = Path(d, f)
            out[p.relative_to(root).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def is_link(path):
    if os.path.islink(str(path)):
        return True
    try:
        return bool(os.readlink(str(path)))
    except (OSError, ValueError):
        return False


def make_link(src, dst):
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(src), str(dst))
    else:
        os.symlink(str(src), str(dst), target_is_directory=True)


def remove_link(path):
    if os.name == "nt":
        os.rmdir(str(path))
    else:
        os.unlink(str(path))


def rmtree(path):
    """Delete a test folder without following junctions or links into other folders."""
    for d, dirs, _ in os.walk(str(path)):
        for name in list(dirs):
            full = os.path.join(d, name)
            if is_link(full):
                try:
                    remove_link(full)
                except OSError:
                    pass
                dirs.remove(name)

    def onerror(func, p, _exc):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    shutil.rmtree(str(path), onerror=onerror)


_LINKS = None


def links_work():
    global _LINKS
    if _LINKS is None:
        tmp = Path(tempfile.mkdtemp(prefix="acct-linkcheck-"))
        try:
            (tmp / "src").mkdir()
            make_link(tmp / "src", tmp / "dst")
            _LINKS = is_link(tmp / "dst")
        except (OSError, ImportError, AttributeError, NotImplementedError):
            _LINKS = False
        finally:
            rmtree(tmp)
    return _LINKS


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="acct-test-")).resolve()
        self.home = self.tmp / "home"
        self.home.mkdir()
        env = dict(os.environ)
        for k in ("CLAUDE_CONFIG_DIR", "CODEX_HOME", "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
            env.pop(k, None)
        env.update({"HOME": str(self.home), "USERPROFILE": str(self.home), "PYTHONIOENCODING": "utf-8",
                    "GIT_TERMINAL_PROMPT": "0"})
        self.env = env
        self.target = self.tmp / "agent skills \u6280\u80fd"  # a space and non-ASCII characters

    def tearDown(self):
        rmtree(self.tmp)

    # -- helpers
    def git(self, cwd, *args):
        r = subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                            "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"] + list(args),
                           cwd=str(cwd), env=self.env, capture_output=True, text=True)
        if r.returncode != 0:
            raise AssertionError("git %s failed: %s" % (" ".join(args), r.stdout + r.stderr))
        return r.stdout

    def make_origin(self, old_layout=False):
        """A local origin repository and a clone of it, which is the checkout under test."""
        self.origin = self.tmp / "origin"
        self.origin.mkdir()
        self.git(self.origin, "init", "-q")
        base = self.origin if old_layout else self.origin / "skills"
        skill_tree(base, old_only=old_layout)
        write(self.origin / ".gitignore", OLD_IGNORE if old_layout else NEW_IGNORE)
        write(self.origin / "VERSION", "0.3.2\n" if old_layout else "1.0.0\n")
        (self.origin / "tools").mkdir()
        shutil.copy2(str(INSTALLER), str(self.origin / "tools" / "acct_skills.py"))
        self.git(self.origin, "add", "-A")
        self.git(self.origin, "commit", "-q", "-m", "first")
        self.repo = self.tmp / "repo"
        self.git(self.tmp, "clone", "-q", str(self.origin), str(self.repo))
        return self.repo

    def commit_origin(self, message="change"):
        self.git(self.origin, "add", "-A")
        self.git(self.origin, "commit", "-q", "-m", message)

    def run_tool(self, *args, cwd=None, ok=True):
        r = subprocess.run([sys.executable, str(self.repo / "tools" / "acct_skills.py")] + list(args),
                           cwd=str(cwd or self.tmp), env=self.env, capture_output=True,
                           text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
        out = r.stdout + r.stderr
        if ok is True and r.returncode != 0:
            raise AssertionError("acct_skills %s exited %d:\n%s" % (" ".join(args), r.returncode, out))
        if ok is False and r.returncode == 0:
            raise AssertionError("acct_skills %s should have failed:\n%s" % (" ".join(args), out))
        return out

    def run_at(self, root, *args, ok=True):
        """Run the installer that lives in another folder (an extracted release)."""
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(Path(root) / "tools" / "acct_skills.py")] + list(args),
                           cwd=str(root), env=self.env, capture_output=True, text=True, encoding="utf-8",
                           stdin=subprocess.DEVNULL)
        out = r.stdout + r.stderr
        if ok != (r.returncode == 0):
            raise AssertionError("acct_skills %s exited %d:\n%s" % (" ".join(args), r.returncode, out))
        return out

    def make_release(self, name, history=True):
        """What tools/build_release.py ships: the checkout without .git and without the
        install record, plus the list of blob ids each package path has had."""
        root = self.tmp / name
        shutil.copytree(str(self.repo), str(root), ignore=shutil.ignore_patterns(".git", ".acct-install.json"))
        if history:
            spec = importlib.util.spec_from_file_location("acct_skills_hist_" + name.replace("-", "_"),
                                                          str(self.repo / "tools" / "acct_skills.py"))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            write(root / "tools" / "acct_skills_history.json",
                  json.dumps({"format": 1, "paths": mod.package_history(mod.git_history())}))
        return root

    def add_personal_card(self, target, source=None):
        """A personal card and its index line, as acct-paper-to-card saves them."""
        line = ""
        if source is not None:
            line = "- **Source file:** %s sha256:%s\n" % (source, hashlib.sha256(Path(source).read_bytes()).hexdigest())
        card = ("# Audit Fees After Comment Letters\n\n- **Authors:** A. Author\n"
                "- **Reading coverage:** sections 1 to 4 in full\n%s\n## Research question\n"
                "Do audit fees rise after a comment letter? \u5ba1\u8ba1\u8d39\n" % line).encode("utf-8")
        index = ("# My cards\n\n| file name | outlet and year | topic cluster | what it is useful for |\n"
                 "|---|---|---|---|\n| Author-2026-Audit-Fees.md | Working paper, 2026 | Auditing | fee design |\n"
                 ).encode("utf-8")
        cards = Path(target) / "profile" / "cards"
        cards.mkdir(parents=True, exist_ok=True)
        (cards / "Author-2026-Audit-Fees.md").write_bytes(card)
        (cards / "INDEX.md").write_bytes(index)
        return {"profile/cards/Author-2026-Audit-Fees.md": card, "profile/cards/INDEX.md": index}

    def receipt(self):
        p = self.repo / ".acct-install.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None

    def add_user_files(self, target):
        """One file in every place that holds user data, returned as {path: sha256}."""
        files = {
            "exemplars/inbox/paper.pdf": b"%PDF-1.4 fake paper\x00\xff",
            "exemplars/inbox/notes.txt": b"inbox note\r\n",
            "exemplars/cards/My-Own-Card.md": "my own card \u5361\u7247\n".encode("utf-8"),
            "monitor/seen.md": b"| seen paper | wp |\n",
            "monitor/reports/2026-12-01-scan.md": b"report\n",
            "profile/field-profile.md": b"Status: draft\nfield: auditing\n",
            "profile/cards/P1.md": b"profile card\n",
            "work/idea.md": b"unpublished idea\n",
        }
        for rel, data in files.items():
            p = Path(target) / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        return {rel: hashlib.sha256(data).hexdigest() for rel, data in files.items()}

    def assert_user_files(self, target, expected):
        now = snapshot(target)
        for rel, h in expected.items():
            self.assertEqual(now.get(rel), h, "user file changed or lost: %s" % rel)

    def assert_matches_source(self, target, names=ENTRIES):
        for name in names:
            src = snapshot(self.repo / "skills" / name)
            dst = snapshot(Path(target) / name)
            for rel, h in src.items():
                if rel.startswith("inbox/") or name == "profile" or rel in ("seen.md",) \
                        or (rel.startswith("reports/") and rel != "reports/.gitkeep"):
                    continue
                self.assertEqual(dst.get(rel), h, "%s/%s differs from the source" % (name, rel))

    def assert_seven_entry_points(self, target, linked=False):
        for name in SKILLS:
            text = (Path(target) / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name: %s" % name, text)
            if linked:
                self.assertTrue(is_link(Path(target) / name), name)
                self.assertEqual(os.path.normcase(os.path.realpath(str(Path(target) / name))),
                                 os.path.normcase(os.path.realpath(str(self.repo / "skills" / name))))
        for name in SHARED:
            self.assertTrue(os.path.isdir(str(Path(target) / name)), name)


class CopyInstallTests(Fixture):
    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()

    def test_fresh_copy_creates_inbox_and_versioned_receipt(self):
        out = self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        self.assertIn("Verified 7 entry files and 3 shared folders", out)
        inbox = self.target / "exemplars" / "inbox"
        self.assertTrue(inbox.is_dir())
        self.assertEqual(list(inbox.iterdir()), [])
        probe = inbox / "probe.txt"
        probe.write_text("x")  # writable
        probe.unlink()
        self.assertTrue((self.target / "monitor" / "reports").is_dir())
        self.assertTrue((self.target / "profile").is_dir())
        self.assert_seven_entry_points(self.target)
        self.assert_matches_source(self.target)
        data = self.receipt()
        self.assertEqual(data["format"], 2)
        inst = data["installs"][0]
        self.assertEqual(inst["mode"], "copy")
        self.assertEqual(inst["version"], "1.0.0")
        self.assertEqual(os.path.normcase(inst["source"]), os.path.normcase(str(self.repo / "skills")))
        self.assertIn("SKILL.md", inst["entries"]["acct-common"]["files"])
        self.assertFalse(list(self.target.glob(".acct-*")), "staging or backup folders left behind")
        status = self.run_tool("status")
        self.assertIn("(copy) OK", status)
        self.assertIn("7 of 7 entry files", status)

    def test_update_unchanged_remote_preserves_user_files(self):
        """Audit row 1: inbox file, local card, monitor and profile survive update."""
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        before = snapshot(self.target)
        out = self.run_tool("update")
        self.assertIn("Verified 7 entry files", out)
        self.assert_user_files(self.target, user)
        self.assertEqual(snapshot(self.target), before, "a no-op update changed files")

    def test_update_refreshes_package_files_only(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        write(self.origin / "skills" / "acct-common" / "SKILL.md",
              "---\nname: acct-common\ndescription: test skill\n---\nBody v2\n")
        (self.origin / "skills" / "exemplars" / "cards" / "Card-B.md").unlink()
        write(self.origin / "skills" / "exemplars" / "cards" / "Card-C.md", "card C\n")
        write(self.origin / "VERSION", "1.1.0\n")
        self.commit_origin()
        out = self.run_tool("update")
        self.assertIn("1.0.0 -> 1.1.0", out)
        self.assertIn("Body v2", (self.target / "acct-common" / "SKILL.md").read_text(encoding="utf-8"))
        self.assertFalse((self.target / "exemplars" / "cards" / "Card-B.md").exists())
        self.assertTrue((self.target / "exemplars" / "cards" / "Card-C.md").exists())
        self.assert_user_files(self.target, user)
        self.assert_matches_source(self.target)
        self.assertEqual(self.receipt()["installs"][0]["version"], "1.1.0")

    def test_modified_package_file_stops_update_then_force_replaces_it(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        edited = self.target / "acct-common" / "references" / "ref.md"
        edited.write_text("my local edit\n", encoding="utf-8")
        write(self.origin / "skills" / "acct-idea-reviewer" / "SKILL.md",
              "---\nname: acct-idea-reviewer\ndescription: test skill\n---\nBody v2\n")
        self.commit_origin()
        before = snapshot(self.target)
        receipt_before = self.receipt()
        out = self.run_tool("update", ok=False)
        self.assertIn("Conflict", out)
        self.assertIn("was changed after it was installed", out)
        self.assertEqual(snapshot(self.target), before, "files changed despite the conflict")
        self.assertEqual(self.receipt(), receipt_before)
        status = self.run_tool("status")
        self.assertIn("changed package file", status)
        self.run_tool("install", "--target", str(self.target), "--mode", "copy", "--force")
        self.assertEqual(edited.read_text(encoding="utf-8"), "reference for acct-common\n")
        self.assert_matches_source(self.target)
        self.assert_user_files(self.target, user)

    def test_force_keeps_profile_and_monitor(self):
        """Audit row 4: a forced reinstall replaces program files only."""
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        (self.target / "acct-paper-to-card" / "SKILL.md").write_text(
            "---\nname: acct-paper-to-card\ndescription: x\n---\nedited\n", encoding="utf-8")
        self.run_tool("install", "--target", str(self.target), "--mode", "copy", "--force")
        self.assert_user_files(self.target, user)
        self.assert_matches_source(self.target)

    def test_foreign_folder_is_a_conflict_and_untouched(self):
        """Audit row 2: an unrelated acct-common folder is never adopted or deleted."""
        foreign = self.target / "acct-common"
        foreign.mkdir(parents=True)
        (foreign / "test.txt").write_text("not ours\n", encoding="utf-8")
        for extra in ([], ["--force"]):
            out = self.run_tool("install", "--target", str(self.target), "--mode", "copy", *extra, ok=False)
            self.assertIn("Conflict", out)
            self.assertIn("not installed by this tool", out)
            self.assertEqual(sorted(p.name for p in self.target.iterdir()), ["acct-common"])
            self.assertEqual(sorted(p.name for p in foreign.iterdir()), ["test.txt"])
        self.assertIsNone(self.receipt())
        status = self.run_tool("status", "--target", str(self.target))
        self.assertIn("PROBLEMS", status)
        self.assertNotIn(") OK", status)
        self.assertIn("No installs recorded", self.run_tool("update"))
        self.assertEqual((foreign / "test.txt").read_text(encoding="utf-8"), "not ours\n")

    def test_legacy_receipt_does_not_adopt_foreign_folder(self):
        """The old installer recorded a target even when it kept a foreign folder."""
        foreign = self.target / "acct-common"
        foreign.mkdir(parents=True)
        (foreign / "test.txt").write_text("not ours\n", encoding="utf-8")
        write(self.repo / ".acct-install.json",
              json.dumps({"installs": [{"target": str(self.target), "mode": "copy"}]}))
        status = self.run_tool("status")
        self.assertIn("legacy record, unverified", status)
        self.assertIn("PROBLEMS", status)
        out = self.run_tool("update", "--no-pull", ok=False)
        self.assertIn("not installed by this tool", out)
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), ["acct-common"])
        self.assertEqual(sorted(p.name for p in foreign.iterdir()), ["test.txt"])

    def test_user_file_at_new_package_path_is_a_conflict(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        mine = self.target / "exemplars" / "cards" / "Card-C.md"
        mine.write_text("my card with the same name\n", encoding="utf-8")
        write(self.origin / "skills" / "exemplars" / "cards" / "Card-C.md", "card C\n")
        self.commit_origin()
        out = self.run_tool("update", ok=False)
        self.assertIn("Conflict", out)
        self.assertEqual(mine.read_text(encoding="utf-8"), "my card with the same name\n")
        self.run_tool("install", "--target", str(self.target), "--mode", "copy", "--force", ok=False)
        self.assertEqual(mine.read_text(encoding="utf-8"), "my card with the same name\n")

    def assert_shape_conflict(self, message, user):
        before = snapshot(self.target)
        receipt_before = self.receipt()
        for args in (["update"], ["install", "--target", str(self.target), "--mode", "copy", "--force"]):
            out = self.run_tool(*args, ok=False)
            self.assertIn("Conflict", out)
            self.assertIn(message, out)
            self.assert_user_files(self.target, user)
            self.assertEqual(snapshot(self.target), before, "files changed despite the conflict")
            self.assertEqual(self.receipt(), receipt_before)
            self.assertFalse(list(self.target.glob(".acct-*")))

    def test_user_folder_where_a_package_file_goes_is_a_conflict(self):
        """A later release adds a file where the user made a folder (Codex review P1)."""
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        folder = self.target / "exemplars" / "cards" / "Card-D.md"
        (folder / "deep").mkdir(parents=True)
        (folder / "deep" / "notes.md").write_bytes(b"user notes inside a folder\n")
        (folder / "draft.pdf").write_bytes(b"%PDF-1.4 user draft\x00")
        empty = self.target / "acct-common" / "references" / "new.md"
        empty.mkdir()
        user.update({"exemplars/cards/Card-D.md/deep/notes.md":
                     hashlib.sha256(b"user notes inside a folder\n").hexdigest(),
                     "exemplars/cards/Card-D.md/draft.pdf":
                     hashlib.sha256(b"%PDF-1.4 user draft\x00").hexdigest()})
        write(self.origin / "skills" / "exemplars" / "cards" / "Card-D.md", "card D\n")
        write(self.origin / "skills" / "acct-common" / "references" / "new.md", "new reference\n")
        self.commit_origin()
        self.assert_shape_conflict("is a folder of yours, where the package now has a file", user)
        self.assertTrue(empty.is_dir())

    def test_user_file_where_a_package_folder_goes_is_a_conflict(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        mine = self.target / "acct-common" / "extra"
        mine.write_bytes(b"a file of mine\r\n")
        user["acct-common/extra"] = hashlib.sha256(b"a file of mine\r\n").hexdigest()
        write(self.origin / "skills" / "acct-common" / "extra" / "new.md", "new\n")
        self.commit_origin()
        self.assert_shape_conflict("is a file of yours, where the package now has a folder", user)

    def folder_ignores_case(self, folder):
        probe = Path(folder) / "CaseProbe.tmp"
        probe.write_text("x")
        try:
            return os.path.exists(str(Path(folder) / "caseprobe.TMP"))
        finally:
            probe.unlink()

    def test_case_only_collision_with_a_user_file(self):
        """A new package file Example.md must not replace the user's example.md (third review, P1)."""
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        mine = self.target / "acct-common" / "references" / "example.md"
        mine.write_bytes(b"my own notes in lower case\n")
        mine_hash = hashlib.sha256(mine.read_bytes()).hexdigest()
        write(self.origin / "skills" / "acct-common" / "references" / "Example.md", "package example\n")
        self.commit_origin()
        refs = self.target / "acct-common" / "references"
        if self.folder_ignores_case(refs):  # Windows and default macOS
            before = snapshot(self.target)
            for args in (["update"], ["install", "--target", str(self.target), "--mode", "copy", "--force"]):
                out = self.run_tool(*args, ok=False)
                self.assertIn("differs only in letter case", out)
                self.assertEqual(snapshot(self.target), before)
                self.assertEqual(sorted(os.listdir(str(refs))), ["example.md", "ref.md"])
                self.assertEqual(hashlib.sha256(mine.read_bytes()).hexdigest(), mine_hash)
        else:  # a case-sensitive folder keeps both files
            self.run_tool("update")
            self.assertEqual(sorted(os.listdir(str(refs))), ["Example.md", "example.md", "ref.md"])
            self.assertEqual(hashlib.sha256(mine.read_bytes()).hexdigest(), mine_hash)

    def test_case_only_rename_of_a_package_file(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        self.git(self.origin, "mv", "skills/exemplars/cards/Card-A.md", "skills/exemplars/cards/card-a.md")
        self.commit_origin("case-only rename")
        self.run_tool("update")
        cards = sorted(os.listdir(str(self.target / "exemplars" / "cards")))
        self.assertIn("card-a.md", cards)
        self.assertNotIn("Card-A.md", cards)
        self.assertEqual((self.target / "exemplars" / "cards" / "card-a.md").read_text(encoding="utf-8")
                         .replace("\r\n", "\n"), "card A\n")
        self.assert_user_files(self.target, user)
        self.assertIn("(copy) OK", self.run_tool("status"))

    def test_transaction_never_replaces_a_folder(self):
        """Defence in depth below the preflight: Txn.put refuses a folder."""
        spec = importlib.util.spec_from_file_location("acct_skills_txn",
                                                      str(self.repo / "tools" / "acct_skills.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.target.mkdir()
        folder = self.target / "x.md"
        folder.mkdir()
        (folder / "keep.txt").write_bytes(b"keep\n")
        txn = mod.Txn(self.target)
        staged = txn.stage_file(self.repo / "VERSION")
        with self.assertRaises(mod.InstallError):
            txn.put(staged, folder)
        txn.rollback()
        self.assertEqual((folder / "keep.txt").read_bytes(), b"keep\n")
        self.assertFalse(list(self.target.glob(".acct-*")))

    def test_target_equal_to_or_inside_source_is_rejected(self):
        for bad in (self.repo / "skills", self.repo / "skills" / "nested", self.repo):
            out = self.run_tool("install", "--target", str(bad), "--mode", "copy", ok=False)
            self.assertIn("Refusing", out)
        self.assertFalse((self.repo / "skills" / "nested").exists())
        self.assertFalse((self.repo / "skills" / "acct-common" / "acct-common").exists())
        self.assertIsNone(self.receipt())

    def test_agent_install_uses_the_fake_home(self):
        self.run_tool("install", "--agent", "claude", "--mode", "copy")
        target = self.home / ".claude" / "skills"
        self.assert_seven_entry_points(target)
        inst = self.receipt()["installs"][0]
        self.assertEqual(os.path.normcase(inst["target"]), os.path.normcase(str(target)))

    def test_leftover_staging_from_interrupted_run_is_cleaned(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        stale = self.target / ".acct-staging-1-1"
        stale.mkdir()
        (stale / "1").write_text("staged\n")
        self.run_tool("update", "--no-pull")
        self.assertFalse(stale.exists())

    def test_crash_during_refresh_rolls_back(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        write(self.repo / "skills" / "acct-common" / "SKILL.md",
              "---\nname: acct-common\ndescription: test skill\n---\nBody v3\n")
        write(self.repo / "skills" / "acct-idea-reviewer" / "SKILL.md",
              "---\nname: acct-idea-reviewer\ndescription: test skill\n---\nBody v3\n")
        (self.repo / "skills" / "exemplars" / "cards" / "Card-A.md").unlink()
        before = snapshot(self.target)
        spec = importlib.util.spec_from_file_location("acct_skills_fixture",
                                                      str(self.repo / "tools" / "acct_skills.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        real_move, calls = mod._move, []

        def failing_move(src, dst):
            calls.append(src)
            if len(calls) == 3:
                raise OSError("simulated crash")
            real_move(src, dst)
        mod._move = failing_move
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(mod.InstallError) as ctx:
                mod.sync_target(self.target, "copy", False, mod.find_record(self.target))
        self.assertIn("rolled back", str(ctx.exception))
        self.assertEqual(snapshot(self.target), before)
        self.assertFalse(list(self.target.glob(".acct-*")))
        mod._move = real_move
        with contextlib.redirect_stdout(io.StringIO()):
            mod.sync_target(self.target, "copy", False, mod.find_record(self.target))
        self.assertIn("Body v3", (self.target / "acct-common" / "SKILL.md").read_text(encoding="utf-8"))
        self.assertFalse((self.target / "exemplars" / "cards" / "Card-A.md").exists())
        self.assert_user_files(self.target, user)


class PersonalCardTests(Fixture):
    """Review 0.7.0, section 5: a registered personal card must not block the next update."""

    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()

    def test_copy_mode_card_and_index_survive_update_with_no_package_change(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        package = snapshot(self.target)
        mine = self.add_personal_card(self.target)
        before = snapshot(self.target)
        out = self.run_tool("update", "--no-pull")  # exit 0, no --force
        self.assertIn("Verified 7 entry files", out)
        self.assertNotIn("Conflict", out)
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data, rel)
        after = snapshot(self.target)
        self.assertEqual(after, before, "update changed a file")
        self.assertEqual({k: v for k, v in after.items() if k not in mine}, package, "a package file changed")
        self.assert_matches_source(self.target)
        status = self.run_tool("status")
        self.assertIn("(copy) OK", status)
        self.assertNotIn("PROBLEMS", status)
        self.assertNotIn("changed package file", status)
        out = self.run_tool("cards", "--target", str(self.target), "--query", "comment letters")
        self.assertIn("Author-2026-Audit-Fees.md", out)
        # A real update that changes the package keeps them too.
        write(self.origin / "skills" / "exemplars" / "README.md", "# Exemplars\n\nrevised index\n")
        self.commit_origin()
        self.run_tool("update")
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data, rel)
        self.assertIn("(copy) OK", self.run_tool("status"))

    def test_cards_lists_filters_and_never_writes(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        paper = self.tmp / "my papers" / "audit fees.pdf"
        paper.parent.mkdir()
        paper.write_bytes(b"%PDF-1.4 version one\n")
        self.add_personal_card(self.target, source=paper)
        before = (snapshot(self.target), snapshot(self.repo), snapshot(self.home))
        out = self.run_tool("cards", "--target", str(self.target))
        self.assertRegex(out, r"built-in\s+Card-A\.md\s+card A")
        self.assertRegex(out, r"built-in\s+Card-B\.md\s+card B")
        self.assertRegex(out, r"personal\s+Author-2026-Audit-Fees\.md\s+# Audit Fees After Comment Letters")
        self.assertIn("2 built-in, 1 personal card(s).", out)
        self.assertNotRegex(out, r"personal\s+INDEX\.md")
        self.assertIn(str(self.target / "profile" / "cards" / "INDEX.md"), out)
        self.assertNotIn("source changed", out)
        # Query: a hit in the text (any letter case), a hit in the file name, a miss.
        out = self.run_tool("cards", "--target", str(self.target), "--query", "COMMENT LETTER")
        self.assertIn("Author-2026-Audit-Fees.md", out)
        self.assertNotIn("Card-A.md", out)
        self.assertIn("0 built-in, 1 personal card(s) match", out)
        out = self.run_tool("cards", "--target", str(self.target), "--query", "\u5ba1\u8ba1\u8d39")
        self.assertIn("Author-2026-Audit-Fees.md", out)
        out = self.run_tool("cards", "--target", str(self.target), "--query", "card-b")
        self.assertIn("Card-B.md", out)
        self.assertNotIn("Author-2026", out)
        out = self.run_tool("cards", "--target", str(self.target), "--query", "no such topic")
        self.assertIn('No card matches "no such topic".', out)
        self.assertNotIn("Card-A.md", out)
        # The paper file changes after the card was written.
        self.assertEqual((snapshot(self.target), snapshot(self.repo), snapshot(self.home)), before,
                         "cards wrote something")
        paper.write_bytes(b"%PDF-1.4 version two, revised\n")
        out = self.run_tool("cards", "--target", str(self.target), "--query", "audit")
        self.assertIn("note: source changed since the card was written", out)
        paper.unlink()
        out = self.run_tool("cards", "--target", str(self.target))
        self.assertIn("note: source file not found", out)
        self.assertNotIn("source changed", out)
        self.assertEqual((snapshot(self.target), snapshot(self.repo), snapshot(self.home)), before,
                         "cards wrote something")

    def test_cards_export_copies_personal_cards_and_refuses_a_used_folder(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        dest = self.tmp / "exported cards"
        out = self.run_tool("cards", "--target", str(self.target), "--export", str(dest))
        self.assertIn("nothing was exported", out)
        self.assertFalse(dest.exists())
        mine = self.add_personal_card(self.target)
        before = snapshot(self.target)
        out = self.run_tool("cards", "--target", str(self.target), "--export", str(dest))
        self.assertIn("Exported 1 personal card(s) and INDEX.md", out)
        self.assertEqual(sorted(p.name for p in dest.iterdir()), ["Author-2026-Audit-Fees.md", "INDEX.md"])
        for rel, data in mine.items():
            self.assertEqual((dest / Path(rel).name).read_bytes(), data)
        exported = snapshot(dest)
        out = self.run_tool("cards", "--target", str(self.target), "--export", str(dest), ok=False)
        self.assertIn("not empty", out)
        self.assertIn("Nothing was written", out)
        self.assertEqual(snapshot(dest), exported)
        out = self.run_tool("cards", "--target", str(self.target), "--export",
                            str(self.target / "profile" / "cards" / "copy"), ok=False)
        self.assertIn("Refusing", out)
        self.assertEqual(snapshot(self.target), before)


class SkillsOnlyInstallTests(Fixture):
    """Fix list 4: `npx skills add` and similar copy only folders that hold a SKILL.md."""

    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()

    def test_doctor_reports_missing_shared_folders_and_install_repairs_them(self):
        self.target.mkdir()
        for name in SKILLS:
            shutil.copytree(str(self.repo / "skills" / name), str(self.target / name))
        before = snapshot(self.target)
        for cmd in ("doctor", "status"):
            out = self.run_tool(cmd, "--target", str(self.target), ok=False)
            self.assertIn("Shared folders missing: exemplars, monitor, profile", out)
            self.assertIn("7 skill(s) are present without them", out)
            self.assertIn("installed by a tool that copies only skills", out)
            self.assertIn('run: python tools/acct_skills.py install --target "%s" --mode copy' % self.target, out)
            self.assertIn("7 of 7 entry files and 0 of 3 shared folders resolve", out)
        self.assertEqual(snapshot(self.target), before, "doctor changed the folder")
        self.assertIsNone(self.receipt())
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        out = self.run_tool("doctor", "--target", str(self.target))
        self.assertIn("(copy) OK", out)
        self.assertNotIn("Shared folders missing", out)
        self.assertIn("(copy) OK", self.run_tool("doctor"))

    def test_doctor_exit_codes_for_other_states(self):
        empty = self.tmp / "empty"
        empty.mkdir()
        out = self.run_tool("doctor", "--target", str(empty))  # nothing installed: not this case
        self.assertNotIn("Shared folders missing", out)
        self.assertIn("give --agent NAME or --target DIR", self.run_tool("doctor"))
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        rmtree(self.target / "monitor")
        out = self.run_tool("doctor", ok=False)  # a recorded install that lost a shared folder
        self.assertIn("Shared folders missing: monitor", out)
        self.run_tool("update", "--no-pull")
        self.run_tool("doctor")


class ReleaseFolderTests(Fixture):
    """Fix list 5: the installer run from an extracted release, with no .git folder."""

    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()

    def test_install_status_and_update_without_git(self):
        release = self.make_release("release-1.0.0")
        self.run_at(release, "install", "--target", str(self.target), "--mode", "copy")
        self.assert_seven_entry_points(self.target)
        status = self.run_at(release, "status")
        self.assertIn("(copy) OK", status)
        self.assertIn("release package", status)
        self.assertNotIn("fatal", status)
        user = self.add_user_files(self.target)
        mine = self.add_personal_card(self.target)
        before = snapshot(self.target)
        out = self.run_at(release, "update")
        self.assertIn("not a git checkout: download the new release and run install again", out)
        self.assertIn("Verified 7 entry files", out)
        self.assertNotIn("git pull failed", out)
        self.assertNotIn("fatal", out)
        self.assertEqual(snapshot(self.target), before)
        self.run_at(release, "update", "--no-pull")
        self.run_at(release, "doctor")
        self.assertIn("Author-2026-Audit-Fees.md", self.run_at(release, "cards"))
        self.assert_user_files(self.target, user)
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data)

    def test_a_newer_release_in_a_new_folder_refreshes_an_older_copy(self):
        self.run_at(self.make_release("release-1.0.0"), "install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        mine = self.add_personal_card(self.target)
        write(self.origin / "skills" / "acct-common" / "SKILL.md",
              "---\nname: acct-common\ndescription: test skill\n---\nBody v2\n")
        (self.origin / "skills" / "exemplars" / "cards" / "Card-B.md").unlink()
        write(self.origin / "VERSION", "1.1.0\n")
        self.commit_origin()
        self.git(self.repo, "pull", "-q", "--ff-only")
        newer = self.make_release("release-1.1.0")
        self.assertFalse((newer / ".acct-install.json").exists())
        out = self.run_at(newer, "install", "--target", str(self.target), "--mode", "copy")  # no --force
        self.assertIn("version 1.1.0", out)
        self.assertIn("Body v2", (self.target / "acct-common" / "SKILL.md").read_text(encoding="utf-8"))
        self.assertFalse((self.target / "exemplars" / "cards" / "Card-B.md").exists())
        self.assert_user_files(self.target, user)
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data)
        self.assertIn("(copy) OK", self.run_at(newer, "status"))
        # A package file the user edited still stops the install.
        (self.target / "acct-common" / "references" / "ref.md").write_text("my edit\n", encoding="utf-8")
        out = self.run_at(newer, "install", "--target", str(self.target), "--mode", "copy", ok=False)
        self.assertIn("was changed after it was installed", out)
        self.assertIn("changed package file", self.run_at(newer, "status"))

    def test_without_the_shipped_history_an_older_copy_is_not_overwritten(self):
        """No history list: an older package file cannot be told from an edited one, so it is kept."""
        self.run_at(self.make_release("release-1.0.0"), "install", "--target", str(self.target), "--mode", "copy")
        write(self.repo / "skills" / "acct-common" / "SKILL.md",
              "---\nname: acct-common\ndescription: test skill\n---\nBody v2\n")
        newer = self.make_release("release-next", history=False)
        before = snapshot(self.target)
        out = self.run_at(newer, "install", "--target", str(self.target), "--mode", "copy", ok=False)
        self.assertIn("Conflict", out)
        self.assertEqual(snapshot(self.target), before)


@unittest.skipUnless(links_work(), "directory links or junctions cannot be created here")
class LinkInstallTests(Fixture):
    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()

    def test_link_mode_card_and_index_survive_update_and_git_stays_clean(self):
        self.run_tool("install", "--target", str(self.target))
        package = snapshot(self.repo / "skills")
        mine = self.add_personal_card(self.target)  # through the link, into skills/profile/cards/
        self.assertTrue((self.repo / "skills" / "profile" / "cards" / "INDEX.md").is_file())
        before = snapshot(self.repo / "skills")
        out = self.run_tool("update", "--no-pull")
        self.assertIn("Verified 7 entry files", out)
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data, rel)
        after = snapshot(self.repo / "skills")
        self.assertEqual(after, before, "update changed a file")
        self.assertEqual({k: v for k, v in after.items() if k not in mine}, package, "a package file changed")
        self.assertEqual(self.git(self.repo, "status", "--porcelain").strip(), "",
                         "the checkout shows changes after a personal card was registered")
        status = self.run_tool("status")
        self.assertIn("(link) OK", status)
        self.assertNotIn("PROBLEMS", status)
        out = self.run_tool("cards", "--query", "audit fees")
        self.assertIn("personal", out)
        self.assertIn("Author-2026-Audit-Fees.md", out)
        self.run_tool("update")
        for rel, data in mine.items():
            self.assertEqual((self.target / rel).read_bytes(), data, rel)

    def test_fresh_link_install_and_update(self):
        self.run_tool("install", "--target", str(self.target))
        self.assert_seven_entry_points(self.target, linked=True)
        for name in SHARED:
            self.assertTrue(is_link(self.target / name))
        self.assertEqual(self.receipt()["installs"][0]["mode"], "link")
        self.assertIn("(link) OK", self.run_tool("status"))
        self.run_tool("update")
        self.assert_seven_entry_points(self.target, linked=True)

    def test_links_over_copies_report_the_actual_mode(self):
        """Audit row 3: installing links over copies must not record link mode."""
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        out = self.run_tool("install", "--target", str(self.target), "--mode", "link", ok=False)
        self.assertIn("is a copy, not a link", out)
        self.assertEqual(self.receipt()["installs"][0]["mode"], "copy")
        self.assertFalse(any(is_link(self.target / n) for n in ENTRIES))
        self.assertIn("(copy) OK", self.run_tool("status"))
        self.run_tool("install", "--target", str(self.target), "--mode", "link", "--force")
        self.assertTrue(all(is_link(self.target / n) for n in ENTRIES))
        self.assertEqual(self.receipt()["installs"][0]["mode"], "link")
        self.assertIn("(link) OK", self.run_tool("status"))
        self.assert_seven_entry_points(self.target, linked=True)

    def test_links_never_replace_copies_holding_user_files(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        user = self.add_user_files(self.target)
        out = self.run_tool("install", "--target", str(self.target), "--mode", "link", "--force", ok=False)
        self.assertIn("of your own", out)
        self.assert_user_files(self.target, user)
        self.assertEqual(self.receipt()["installs"][0]["mode"], "copy")
        self.assertFalse(any(is_link(self.target / n) for n in ENTRIES))

    def test_foreign_link_is_a_conflict(self):
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        self.target.mkdir()
        make_link(elsewhere, self.target / "acct-common")
        out = self.run_tool("install", "--target", str(self.target), ok=False)
        self.assertIn("did not create", out)
        self.assertEqual(os.path.normcase(os.path.realpath(str(self.target / "acct-common"))),
                         os.path.normcase(str(elsewhere)))

    # -- links and junctions the user put inside a copy (second Codex review, P1)
    def make_outside(self, name):
        d = self.tmp / name
        (d / "sub").mkdir(parents=True)
        (d / "sub" / "paper.md").write_bytes(b"outside data\n")
        (d / "SKILL.md").write_bytes(b"---\nname: acct-common\n---\nnot a package file\n")
        return d, snapshot(d)

    def test_profile_holding_only_a_link_is_not_replaced(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        outside, before = self.make_outside("my papers")
        inner = self.target / "profile" / "papers"
        make_link(outside, inner)
        receipt_before = self.receipt()
        for extra in ([], ["--force"]):
            out = self.run_tool("install", "--target", str(self.target), "--mode", "link", *extra, ok=False)
            self.assertIn("papers (a link)", out)
            self.assertTrue(is_link(inner))
            self.assertEqual(snapshot(outside), before)
            self.assertEqual(self.receipt(), receipt_before)
            self.assertFalse(any(is_link(self.target / n) for n in ENTRIES))
        self.assertIn("Files: 1", self.run_tool("profile", "status", "--target", str(self.target)))

    def test_package_copy_holding_a_link_is_not_replaced_even_with_force(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        outside, before = self.make_outside("elsewhere")
        inner = self.target / "acct-common" / "mylink"
        make_link(outside, inner)
        out = self.run_tool("install", "--target", str(self.target), "--mode", "link", "--force", ok=False)
        self.assertIn("mylink (a link)", out)
        self.assertTrue(is_link(inner))
        self.assertEqual(snapshot(outside), before)
        self.assertFalse(any(is_link(self.target / n) for n in ENTRIES))

    def test_copy_refresh_keeps_inner_links_and_never_follows_them(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        outside, before = self.make_outside("shelf")
        inner = self.target / "exemplars" / "cards" / "shelf"
        make_link(outside, inner)
        write(self.origin / "skills" / "exemplars" / "cards" / "Card-A.md", "card A, revised\n")
        (self.origin / "skills" / "exemplars" / "cards" / "Card-B.md").unlink()
        self.commit_origin()
        self.run_tool("update")
        self.run_tool("install", "--target", str(self.target), "--mode", "copy", "--force")
        self.assertTrue(is_link(inner))
        self.assertEqual(snapshot(outside), before)
        self.assertEqual((self.target / "exemplars" / "cards" / "Card-A.md").read_text(encoding="utf-8"),
                         "card A, revised\n")
        self.assertIn("links 1", self.run_tool("status"))

    def test_unrecorded_folder_holding_only_a_link_is_foreign(self):
        outside, before = self.make_outside("linked-only")
        (self.target / "acct-common").mkdir(parents=True)
        inner = self.target / "acct-common" / "lnk"
        make_link(outside, inner)
        out = self.run_tool("install", "--target", str(self.target), "--mode", "copy", "--force", ok=False)
        self.assertIn("not installed by this tool", out)
        self.assertTrue(is_link(inner))
        self.assertEqual(snapshot(outside), before)
        self.assertEqual(sorted(p.name for p in (self.target / "acct-common").iterdir()), ["lnk"])

    def test_profile_reset_keeps_links(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        outside, before = self.make_outside("profile papers")
        write(self.target / "profile" / "field-profile.md", "Status: draft\n")
        inner = self.target / "profile" / "papers"
        make_link(outside, inner)
        out = self.run_tool("profile", "reset", "--target", str(self.target), "--yes")
        self.assertIn("never followed", out)
        self.assertFalse((self.target / "profile" / "field-profile.md").exists())
        self.assertTrue(is_link(inner))
        self.assertEqual(snapshot(outside), before)

    def test_transaction_refuses_to_set_aside_a_folder_with_a_link(self):
        outside, before = self.make_outside("guarded")
        folder = self.target / "acct-common"
        folder.mkdir(parents=True)
        make_link(outside, folder / "lnk")
        spec = importlib.util.spec_from_file_location("acct_skills_aside",
                                                      str(self.repo / "tools" / "acct_skills.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        txn = mod.Txn(self.target)
        with self.assertRaises(mod.InstallError):
            txn.set_aside(folder)
        self.assertEqual(txn.rollback(), [])
        self.assertTrue(is_link(folder / "lnk"))
        self.assertEqual(snapshot(outside), before)

    # -- third Codex review
    def test_profile_reset_refuses_a_link_to_another_folder(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        other = self.tmp / "other-app" / "profile"
        other.mkdir(parents=True)
        (other / "settings.md").write_bytes(b"another application's data\n")
        before = snapshot(other)
        (self.target / "profile").rmdir()
        make_link(other, self.target / "profile")
        status = self.run_tool("profile", "status", "--target", str(self.target))
        self.assertIn("reset will refuse it", status)
        out = self.run_tool("profile", "reset", "--target", str(self.target), "--yes", ok=False)
        self.assertIn("Refusing to reset", out)
        self.assertIn("Nothing was removed", out)
        self.assertEqual(snapshot(other), before)
        self.assertTrue(is_link(self.target / "profile"))

    def test_profile_reset_through_a_link_to_the_repository_profile(self):
        self.run_tool("install", "--target", str(self.target))
        write(self.repo / "skills" / "profile" / "field-profile.md", "Status: linked\n")
        out = self.run_tool("profile", "reset", "--target", str(self.target), "--yes")
        self.assertIn("Profile removed", out)
        self.assertFalse((self.repo / "skills" / "profile" / "field-profile.md").exists())
        self.assertTrue(is_link(self.target / "profile"))

    def make_dangling_link(self, where, name):
        gone = self.tmp / name
        gone.mkdir()
        (gone / "x.md").write_text("x\n")
        make_link(gone, where)
        rmtree(gone)
        self.assertTrue(is_link(where))
        self.assertFalse(os.path.exists(str(where)))
        return os.readlink(str(where))

    def test_dangling_user_link_in_a_copy_install_is_a_conflict(self):
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        rmtree(self.target / "monitor")
        dest = self.make_dangling_link(self.target / "monitor", "usb-drive-monitor")
        receipt_before = self.receipt()
        out = self.run_tool("update", "--no-pull", ok=False)
        self.assertIn("did not create", out)
        self.assertTrue(is_link(self.target / "monitor"))
        self.assertEqual(os.readlink(str(self.target / "monitor")), dest)
        self.assertEqual(self.receipt(), receipt_before)

    def test_dangling_link_to_another_place_in_a_link_install_is_a_conflict(self):
        self.run_tool("install", "--target", str(self.target))
        remove_link(self.target / "exemplars")
        dest = self.make_dangling_link(self.target / "exemplars", "network-share-exemplars")
        out = self.run_tool("update", "--no-pull", ok=False)
        self.assertIn("did not create", out)
        self.assertEqual(os.readlink(str(self.target / "exemplars")), dest)

    def test_copy_over_links_switches_mode(self):
        self.run_tool("install", "--target", str(self.target))
        self.run_tool("install", "--target", str(self.target), "--mode", "copy")
        self.assertFalse(any(is_link(self.target / n) for n in ENTRIES))
        self.assertTrue((self.repo / "skills" / "acct-common" / "SKILL.md").exists(), "source was harmed")
        self.assert_matches_source(self.target)
        self.assertIn("(copy) OK", self.run_tool("status"))


class ProfileTests(Fixture):
    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()
        self.t1 = self.tmp / "agent-one"
        self.t2 = self.tmp / "agent-two"

    def test_profile_status_finds_the_copy_target(self):
        """Audit row 4: status run from the source must see the profile in the copy."""
        self.run_tool("install", "--target", str(self.t1), "--mode", "copy")
        write(self.t1 / "profile" / "field-profile.md", "Status: draft\n")
        out = self.run_tool("profile", "status", cwd=self.repo)
        self.assertIn(str(self.t1 / "profile"), out)
        self.assertIn("Field profile:  present", out)
        self.assertIn("Status: draft", out)

    def test_several_profiles_need_an_explicit_target_and_reset_is_scoped(self):
        self.run_tool("install", "--target", str(self.t1), "--mode", "copy")
        self.run_tool("install", "--target", str(self.t2), "--mode", "copy")
        write(self.t1 / "profile" / "field-profile.md", "Status: one\n")
        write(self.t2 / "profile" / "field-profile.md", "Status: two\n")
        write(self.repo / "skills" / "profile" / "field-profile.md", "Status: repo\n")
        out = self.run_tool("profile", "status", ok=False)
        self.assertIn("Several profiles", out)
        self.assertIn(str(self.t1 / "profile"), out)
        self.assertIn(str(self.t2 / "profile"), out)
        out = self.run_tool("profile", "reset", "--yes", ok=False)
        self.assertTrue((self.t1 / "profile" / "field-profile.md").exists())
        out = self.run_tool("profile", "status", "--target", str(self.t2))
        self.assertIn(str(self.t2 / "profile"), out)
        self.assertIn("Status: two", out)
        out = self.run_tool("profile", "reset", "--target", str(self.t1), "--yes")
        self.assertIn(str(self.t1 / "profile"), out)
        self.assertFalse((self.t1 / "profile" / "field-profile.md").exists())
        self.assertTrue((self.t1 / "profile").is_dir())
        self.assertTrue((self.t2 / "profile" / "field-profile.md").exists())
        self.assertTrue((self.repo / "skills" / "profile" / "field-profile.md").exists())
        out = self.run_tool("profile", "status", "--repo")
        self.assertIn("Status: repo", out)


class MigrationTests(Fixture):
    """Audit row 5: an install made before 0.5.0 (skills at the repository root)."""

    def setUp(self):
        Fixture.setUp(self)
        self.make_origin(old_layout=True)
        # What the old installer and the owner left behind in the checkout.
        write(self.repo / "profile" / "field-profile.md", "Status: old-layout profile\n")
        write(self.repo / "monitor" / "seen.md", "| old seen |\n")
        # An old copy install.
        self.copy_target = self.tmp / "old copy"
        self.copy_target.mkdir()
        for name in ENTRIES:
            shutil.copytree(str(self.repo / name), str(self.copy_target / name),
                            ignore=shutil.ignore_patterns("inbox", "*.pdf", "__pycache__"))
        self.copy_user = {
            "exemplars/cards/My-Card.md": "mine\n",
            "monitor/seen.md": "| copy seen |\n",
            "monitor/reports/2026-01-01-scan.md": "old report\n",
        }
        for rel, text in self.copy_user.items():
            write(self.copy_target / rel, text)
        self.copy_hashes = {rel: hashlib.sha256(text.encode("utf-8")).hexdigest()
                            for rel, text in self.copy_user.items()}
        self.copy_hashes["profile/field-profile.md"] = hashlib.sha256(
            (self.copy_target / "profile" / "field-profile.md").read_bytes()).hexdigest()
        installs = [{"target": str(self.copy_target), "mode": "copy"}]
        self.link_target = None
        if links_work():
            self.link_target = self.tmp / "old links"
            self.link_target.mkdir()
            for name in ENTRIES:
                make_link(self.repo / name, self.link_target / name)
            installs.append({"target": str(self.link_target), "mode": "link"})
        write(self.repo / ".acct-install.json", json.dumps({"installs": installs}, indent=2))
        # The release that moved everything under skills/.
        o = self.origin
        (o / "skills").mkdir()
        for name in SKILLS + ["exemplars", "monitor"]:
            self.git(o, "mv", name, "skills/" + name)
        self.git(o, "rm", "-q", "-f", "skills/acct-common/old-only.md")
        write(o / "skills" / "acct-idea-reviewer" / "SKILL.md",
              "---\nname: acct-idea-reviewer\ndescription: test skill\n---\nBody new layout\n")
        write(o / ".gitignore", NEW_IGNORE)
        write(o / "VERSION", "0.6.2\n")
        self.commit_origin("move under skills/")

    def test_update_migrates_old_layout_and_verifies_entry_points(self):
        status = self.run_tool("status")
        self.assertIn("legacy record, unverified", status)
        self.assertIn("PROBLEMS", status)  # the checkout has no skills/ folder yet
        self.assertNotIn(") OK", status)
        out = self.run_tool("update")
        self.assertLess(out.index("Refreshing installs with the updated installer"),
                        out.index("Verified 7 entry files"))
        self.assertIn("0.3.2 -> 0.6.2", out)
        self.assertEqual(out.count("Verified 7 entry files and 3 shared folders"),
                         2 if self.link_target else 1)
        # Copy: refreshed to the new release, user files kept, obsolete file removed.
        self.assert_seven_entry_points(self.copy_target)
        self.assert_matches_source(self.copy_target)
        self.assertIn("Body new layout",
                      (self.copy_target / "acct-idea-reviewer" / "SKILL.md").read_text(encoding="utf-8"))
        self.assertFalse((self.copy_target / "acct-common" / "old-only.md").exists())
        self.assertTrue((self.copy_target / "exemplars" / "inbox").is_dir())
        self.assert_user_files(self.copy_target, self.copy_hashes)
        # The old root profile and monitor memory were copied into skills/, not moved or lost.
        self.assertEqual((self.repo / "skills" / "profile" / "field-profile.md").read_text(encoding="utf-8"),
                         "Status: old-layout profile\n")
        self.assertTrue((self.repo / "skills" / "monitor" / "seen.md").exists())
        self.assertTrue((self.repo / "profile" / "field-profile.md").exists())
        if self.link_target:
            self.assert_seven_entry_points(self.link_target, linked=True)
            self.assertEqual((self.link_target / "profile" / "field-profile.md").read_text(encoding="utf-8"),
                             "Status: old-layout profile\n")
        data = self.receipt()
        self.assertEqual(data["format"], 2)
        self.assertTrue(all(i.get("format") == 2 and i.get("verified") for i in data["installs"]))
        status = self.run_tool("status")
        self.assertNotIn("PROBLEMS", status)
        self.assertNotIn("legacy record", status)

    def test_manual_recovery_after_old_updater_failed(self):
        """The old updater stopped after the pull; the user pulls and runs the new code."""
        self.git(self.repo, "pull", "-q", "--ff-only")
        out = self.run_tool("update", "--no-pull")
        self.assertIn("git pull --ff-only", out)  # the recovery note
        self.assert_seven_entry_points(self.copy_target)
        self.assert_user_files(self.copy_target, self.copy_hashes)
        if self.link_target:
            self.assert_seven_entry_points(self.link_target, linked=True)

    def test_legacy_files_are_imported_once(self):
        """A reset profile or deleted monitor memory is not restored from the legacy folders."""
        self.run_tool("update")
        imported = self.repo / "skills" / "profile" / "field-profile.md"
        seen = self.repo / "skills" / "monitor" / "seen.md"
        self.assertTrue(imported.exists() and seen.exists())
        migrations = self.receipt()["migrations"]
        self.assertIn("field-profile.md", migrations["profile"]["files"])
        self.assertIn("seen.md", migrations["monitor"]["files"])
        self.run_tool("profile", "reset", "--repo", "--yes")
        seen.unlink()
        self.assertFalse(imported.exists())
        for args in (["update", "--no-pull"], ["install", "--target", str(self.copy_target), "--mode", "copy"]):
            out = self.run_tool(*args)
            self.assertIn("imported into", out)
            self.assertIn("legacy folders were left in place", out)
            self.assertFalse(imported.exists(), "reset profile was restored from the legacy folder")
            self.assertFalse(seen.exists(), "deleted monitor memory was restored")
        # The legacy folders themselves are left alone.
        self.assertTrue((self.repo / "profile" / "field-profile.md").exists())
        self.assertTrue((self.repo / "monitor" / "seen.md").exists())
        # A new file that appears in a legacy folder later is still imported once.
        write(self.repo / "profile" / "late.md", "late\n")
        self.run_tool("update", "--no-pull")
        self.assertTrue((self.repo / "skills" / "profile" / "late.md").exists())
        self.assertFalse(imported.exists())

    def test_reinstall_over_old_copy_removes_stale_files(self):
        self.git(self.repo, "pull", "-q", "--ff-only")
        self.run_tool("install", "--target", str(self.copy_target), "--mode", "copy")
        self.assertFalse((self.copy_target / "acct-common" / "old-only.md").exists())
        self.assert_matches_source(self.copy_target)
        self.assert_user_files(self.copy_target, self.copy_hashes)


class ConnectorTests(Fixture):
    def setUp(self):
        Fixture.setUp(self)
        self.make_origin()
        self.project = self.tmp / "project"
        self.project.mkdir()
        self.other = self.tmp / "other-project"
        self.other.mkdir()

    def write_claude_config(self, project_servers):
        data = {
            "mcpServers": {},
            "projects": {
                str(self.other).replace("\\", "/"): {"mcpServers": {
                    "playwright": {"command": "npx", "env": {"TOKEN": "SECRET-TOKEN-123"}},
                    "acct-public-fetch": {"command": "python", "args": ["-m", "mcp_server_fetch"]}}},
                str(self.project).replace("\\", "/"): {"mcpServers": project_servers},
            },
        }
        write(self.home / ".claude.json", json.dumps(data))

    def test_other_projects_are_not_reported(self):
        self.write_claude_config({})
        before = snapshot(self.home)
        out = self.run_tool("connectors", cwd=self.project)
        self.assertIn("browser the owner drives: not configured", out)
        self.assertIn("public page reader (mcp-server-fetch): not configured", out)
        self.assertNotIn("playwright", out)
        self.assertNotIn("acct-public-fetch", out)
        self.assertNotIn("SECRET-TOKEN-123", out)
        self.assertIn("cannot be checked from here", out)
        self.assertEqual(snapshot(self.home), before, "connectors wrote to the home folder")

    def test_active_project_and_user_scope_are_reported(self):
        self.write_claude_config({"wrds-reader": {"command": "x", "env": {"KEY": "SECRET-TOKEN-123"}}})
        write(self.home / ".codex" / "config.toml",
              '[mcp_servers.chrome-devtools]\ncommand = "npx"\n[mcp_servers.chrome-devtools.env]\n'
              'API_KEY = "SECRET-TOKEN-123"\n')
        out = self.run_tool("connectors", "--project", str(self.project))
        self.assertIn("configured: wrds-reader (Claude Code, local scope for this project)", out)
        self.assertIn("chrome-devtools (Codex, user config)", out)
        self.assertNotIn("SECRET-TOKEN-123", out)
        self.assertNotIn("playwright", out)

    def test_public_page_reader_by_name_or_command(self):
        self.write_claude_config({
            "page-reader": {"command": "C:/envs/reader/python.exe",
                            "args": ["-m", "mcp_server_fetch", "--allowed-hosts", "ideas.repec.org"],
                            "env": {"TOKEN": "SECRET-TOKEN-123"}},
            "decoy": {"command": "node", "args": ["server.js"], "env": {"X": "mcp_server_fetch"}},
        })
        write(self.home / ".codex" / "config.toml",
              '[mcp_servers."acct-public-fetch"]\ncommand = "/envs/reader/bin/python"\n'
              'args = ["-m", "mcp_server_fetch"]\n[mcp_servers."acct-public-fetch".env]\n'
              'API_KEY = "SECRET-TOKEN-123"\n')
        write(self.project / ".gemini" / "settings.json", json.dumps(
            {"mcpServers": {"fetcher": {"command": "uvx", "args": ["mcp-server-fetch"]}}}))
        before = snapshot(self.home)
        out = self.run_tool("connectors", cwd=self.project)
        line = [l for l in out.splitlines() if l.startswith("- public page reader")][0]
        self.assertIn("page-reader (Claude Code, local scope for this project)", line)
        self.assertIn("acct-public-fetch (Codex, user config)", line)
        self.assertIn("fetcher (Gemini CLI, project settings)", line)
        self.assertNotIn("decoy", out)
        self.assertNotIn("SECRET-TOKEN-123", out)
        self.assertNotIn("allowed-hosts", out)
        self.assertNotIn("ideas.repec.org", out)
        self.assertIn("browser the owner drives: not configured", out)
        self.assertEqual(snapshot(self.home), before, "connectors wrote to the home folder")


if __name__ == "__main__":
    unittest.main()
