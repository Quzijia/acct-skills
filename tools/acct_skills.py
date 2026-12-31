#!/usr/bin/env python3
"""Install, update and check the ACCT skills for any agent that reads SKILL.md folders.

    python tools/acct_skills.py install --agent claude
    python tools/acct_skills.py install --agent codex     (~/.agents/skills)
    python tools/acct_skills.py install --agent gemini    (~/.gemini/skills)
    python tools/acct_skills.py install --target /path/to/agent/skills
    python tools/acct_skills.py update
    python tools/acct_skills.py status [--agent NAME | --target DIR]
    python tools/acct_skills.py doctor [--agent NAME | --target DIR]  (same check; exit 1
                                       when skills are there but shared folders are not)
    python tools/acct_skills.py cards [--query TEXT] [--export DIR]   (built-in and personal
                                       cards; read-only except --export)
    python tools/acct_skills.py schedule --enable     (weekly auto-update)
    python tools/acct_skills.py schedule --disable
    python tools/acct_skills.py connectors            (prints only; installs nothing)
    python tools/acct_skills.py profile status|reset  (the private field profile)

Copies are refreshed file by file: only package files are replaced, and only
when they are unchanged since they were installed. Your own files are never
touched: anything in exemplars/inbox/, cards you added, profile/, monitor/
memory and reports, PDFs and other folders in the skills directory.
--force only lets a package file you edited be replaced by the released one.

Works from a git checkout or from an extracted release package (no .git
folder): there, update cannot pull; download the new release and run install
again from its folder.

Standard library only. Works on Windows, macOS and Linux.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "skills"  # skills and the shared folders they read
SKILLS = [
    "acct-common",
    "acct-idea-optimizer",
    "acct-idea-reviewer",
    "acct-literature-searcher",
    "acct-literature-monitor",
    "acct-paper-to-card",
    "acct-field-adapter",
]
# Folders the skills read through relative paths. monitor/ is also written to.
# profile/ is private (git-ignored) and is created on install if missing.
SHARED = ["exemplars", "monitor", "profile"]
ENTRIES = SKILLS + SHARED
PROFILE = SRC / "profile"
# Writable folders that must exist in every copy.
USER_DIRS = {"exemplars": ["inbox"], "monitor": ["reports"]}
# Optional connectors documented in docs/mcp-setup.md: fragments of the server name,
# or of its command and arguments, that identify each one. Only names are printed.
CONNECTORS = {
    "browser the owner drives": {"names": ["playwright", "chrome-devtools", "claude-in-chrome"]},
    "research-data connector for WRDS": {"names": ["wrds"]},
    "public page reader (mcp-server-fetch)": {"names": ["acct-public-fetch"],
                                              "commands": ["mcp_server_fetch", "mcp-server-fetch"]},
}
RECEIPT = REPO / ".acct-install.json"
# In a release package only (written by tools/build_release.py, never tracked): the
# git blob ids every package path has had, so that an unchanged copy from an earlier
# release is recognised without a .git folder.
HISTORY_FILE = REPO / "tools" / "acct_skills_history.json"
NOT_GIT = "not a git checkout: download the new release and run install again"
SKILLS_ONLY = "installed by a tool that copies only skills"
RECEIPT_FORMAT = 2
STAGE_PREFIX = ".acct-staging-"
BACKUP_PREFIX = ".acct-backup-"
TASK_NAME = "ACCT Skills Update"
RECOVERY = """\
If an earlier updater stopped, or said it succeeded while the skills were missing:
  1. In the repository run:  git pull --ff-only
  2. Then run:               python tools/acct_skills.py update --no-pull
     (or run install again with the same --agent/--target and --mode)
  3. Check the result:       python tools/acct_skills.py status
Your profile, monitor memory, inbox files and own cards are not deleted by these steps."""


class Conflict(Exception):
    """Preflight found something that must not be overwritten. Nothing was changed."""

    def __init__(self, items, hint=""):
        Exception.__init__(self, "%d conflict(s)" % len(items))
        self.items = items
        self.hint = hint


class InstallError(Exception):
    pass


# ---------------------------------------------------------------- paths, links

def agent_dir(agent):
    home = Path.home()
    if agent == "claude":
        return home / ".claude" / "skills"
    if agent in ("codex", "agents"):
        # Codex reads $HOME/.agents/skills (its documentation, checked 2026-12-30);
        # several other agents read the same shared folder.
        return home / ".agents" / "skills"
    if agent == "codex-legacy":
        return Path(os.environ.get("CODEX_HOME", home / ".codex")) / "skills"
    if agent == "gemini":
        return home / ".gemini" / "skills"
    raise SystemExit("Unknown agent '%s'. Use --target <skills folder> instead." % agent)


def norm(path):
    """Comparable form of a path: links resolved, case folded where the OS ignores case."""
    return os.path.normcase(os.path.realpath(str(path)))


def within(child, parent):
    c, p = norm(child), norm(parent)
    try:
        return os.path.commonpath([c, p]) == p
    except ValueError:  # different drives
        return False


def is_link(path):
    if os.path.islink(str(path)):
        return True
    try:  # Windows junction
        return bool(os.readlink(str(path)))
    except (OSError, ValueError, AttributeError):
        return False


def link_dest(path):
    """Where a link or junction points, as an absolute path string, or None."""
    try:
        d = os.readlink(str(path))
    except (OSError, ValueError):
        return None
    for prefix in ("\\\\?\\", "\\??\\"):
        if d.startswith(prefix):
            d = d[len(prefix):]
    if not os.path.isabs(d):
        d = os.path.join(os.path.dirname(str(path)), d)
    return os.path.normpath(d)


def remove_link(path):
    if os.name == "nt":
        os.rmdir(str(path))  # removes the junction or directory link, never its target
    else:
        os.unlink(str(path))


def link(src, dst):
    if os.name == "nt":
        try:
            import _winapi
            _winapi.CreateJunction(str(src), str(dst))
            return
        except (ImportError, AttributeError):
            pass
        subprocess.run(["cmd", "/c", "mklink", "/J", str(dst), str(src)],
                       check=True, stdout=subprocess.DEVNULL)
    else:
        os.symlink(str(src), str(dst), target_is_directory=True)


def _move(src, dst):
    """Every rename goes through here (tests replace it to simulate a crash)."""
    os.replace(str(src), str(dst))


# ---------------------------------------------------------------- package files

def scan(root):
    """(files, links, folders) under root as relative POSIX paths; root itself may be a link.

    Links inside root (symbolic links to files or folders, and Windows junctions)
    are listed in links and never followed: they belong to the user."""
    files, links, folders = [], [], []
    root = str(root)
    for d, dirs, names in os.walk(root):
        keep = []
        for x in sorted(dirs):
            full = os.path.join(d, x)
            rel = Path(os.path.relpath(full, root)).as_posix()
            if is_link(full):
                links.append(rel)
            else:
                keep.append(x)
                folders.append(rel)
        dirs[:] = keep  # never descend into a link or junction
        for f in names:
            full = os.path.join(d, f)
            rel = Path(os.path.relpath(full, root)).as_posix()
            (links if is_link(full) else files).append(rel)
    return sorted(files), sorted(links), sorted(folders)


def walk(root):
    """Relative POSIX paths of the plain files under root, not following inner links."""
    return scan(root)[0]


def safe_rmtree(path):
    """Delete a folder tree, removing inner links as links so their targets are never touched."""
    path = str(path)
    if not os.path.isdir(path) or is_link(path):
        return
    _, links, _ = scan(path)
    for rel in sorted(links, key=len, reverse=True):
        full = os.path.join(path, *rel.split("/"))
        try:
            if os.path.isdir(full):
                remove_link(full)
            else:
                os.unlink(full)
        except OSError:
            pass
    shutil.rmtree(path, ignore_errors=True)


def is_junk(rel):
    return "__pycache__" in rel.split("/") or rel.endswith(".pyc")


def is_user_path(name, rel):
    """Files that belong to the user and are never copied over or removed."""
    if name == "profile" or is_junk(rel) or rel.lower().endswith(".pdf"):
        return True
    first = rel.split("/")[0]
    if name == "exemplars" and first == "inbox":
        return True
    if name == "monitor" and (rel == "seen.md" or (first == "reports" and rel != "reports/.gitkeep")):
        return True
    return False


def file_hash(path):
    h = hashlib.sha256()
    with open(str(path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def blob_ids(path):
    """Git blob ids of a file as stored and with CRLF line ends normalised."""
    data = Path(path).read_bytes()
    ids = {_blob(data)}
    if b"\r\n" in data:
        ids.add(_blob(data.replace(b"\r\n", b"\n")))
    return ids


_PACKAGE = {}
_HISTORY = None


def package_files(name):
    """{relative path: sha256} of the package files of one entry in the source."""
    if name not in _PACKAGE:
        root = SRC / name
        _PACKAGE[name] = {rel: file_hash(root / rel) for rel in walk(root)
                          if not is_user_path(name, rel)} if root.is_dir() else {}
    return _PACKAGE[name]


def is_git_checkout():
    """Whether this folder is itself a git working copy. An extracted release is not,
    and git must then not be asked: it would answer for a repository further up."""
    return os.path.lexists(str(REPO / ".git"))


def git_history():
    """{repository path: blob ids} for every version of every file Git has seen."""
    found = {}
    if not is_git_checkout():
        return found
    try:
        r = subprocess.run(["git", "-C", str(REPO), "log", "--all", "--root", "--raw", "-z",
                            "--no-renames", "--no-abbrev", "--format="], capture_output=True)
    except OSError:
        return found
    if r.returncode != 0:
        return found
    toks = r.stdout.split(b"\0")
    i = 0
    while i < len(toks):
        t = toks[i].strip(b"\r\n")
        if t.startswith(b":") and i + 1 < len(toks):
            ids = found.setdefault(toks[i + 1].decode("utf-8", "replace"), set())
            for b in t.split()[2:4]:
                b = b.decode("ascii", "replace")
                if b.strip("0"):
                    ids.add(b)
            i += 2
        else:
            i += 1
    return found


def package_history(found):
    """The part of a history that concerns package files, as JSON-ready lists: paths
    under skills/ or, in the layout before 0.5.0, under an entry at the root."""
    return {path: sorted(ids) for path, ids in sorted(found.items())
            if path.split("/")[0] in ["skills"] + ENTRIES and ids}


def history():
    """{repository path: blob ids} for every released version of every package file.

    Lets an unrecorded or legacy copy be recognised: a file identical to any
    released version is a package file, not something the user wrote. Read from
    Git in a checkout, and from the list shipped in a release package otherwise."""
    global _HISTORY
    if _HISTORY is None:
        if is_git_checkout():
            _HISTORY = git_history()
        else:
            _HISTORY = {}
            try:
                data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
                for path, ids in (data.get("paths") or {}).items():
                    _HISTORY[str(path)] = {str(i) for i in ids}
            except (OSError, ValueError, AttributeError, TypeError):
                _HISTORY = {}
    return _HISTORY


def known_ids(name, rel):
    """Blob ids this path has had in any release, in the current or the old root layout."""
    h = history()
    return h.get("skills/%s/%s" % (name, rel), set()) | h.get("%s/%s" % (name, rel), set())


def skill_name(path):
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    m = re.match(r"﻿?---\r?\n(.*?)\r?\n---", text, re.S)
    n = re.search(r"^name:\s*(\S+)", m.group(1), re.M) if m else None
    return n.group(1).strip("'\"") if n else None


def source_missing():
    """A message if this checkout does not hold the skills under skills/, else ''."""
    gone = [n for n in SKILLS if not (SRC / n / "SKILL.md").is_file()]
    if not gone:
        return ""
    return ("The source %s lacks %s. If this checkout still has the layout from before 0.5.0, "
            "run git pull --ff-only first." % (SRC, ", ".join(gone)))


def version():
    f = REPO / "VERSION"
    return f.read_text(encoding="utf-8").strip() if f.exists() else "unknown"


# ---------------------------------------------------------------- receipt

def load_receipt():
    if not RECEIPT.exists():
        return {"format": RECEIPT_FORMAT, "installs": []}
    try:
        data = json.loads(RECEIPT.read_text(encoding="utf-8"))
    except ValueError:
        raise SystemExit("The install record %s is not valid JSON. Fix or delete it, then run "
                         "install again." % RECEIPT)
    data.setdefault("installs", [])
    return data


def save_receipt(data):
    """Atomic write: a crash leaves either the old or the new record."""
    data["format"] = RECEIPT_FORMAT
    tmp = RECEIPT.with_name(RECEIPT.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp), str(RECEIPT))


def is_legacy(rec):
    return rec is not None and rec.get("format") != RECEIPT_FORMAT


def find_record(target):
    for inst in load_receipt()["installs"]:
        if norm(inst.get("target", "")) == norm(target):
            return inst
    return None


def put_record(rec):
    data = load_receipt()
    data["installs"] = [i for i in data["installs"] if norm(i.get("target", "")) != norm(rec["target"])]
    data["installs"].append(rec)
    save_receipt(data)


def check_target(target):
    """Refuse destinations that would overwrite the source or sit inside an installed entry."""
    if norm(target) in (norm(SRC), norm(REPO)) or within(target, SRC):
        raise SystemExit("Refusing to install into %s: it is the source checkout or inside it. "
                         "Choose an agent's skills folder outside %s." % (target, REPO))
    for inst in load_receipt()["installs"]:
        for name in ENTRIES:
            entry = Path(inst.get("target", "")) / name
            if os.path.exists(str(entry)) and within(target, entry):
                raise SystemExit("Refusing to install into %s: it is inside the installed folder %s."
                                 % (target, entry))


# ---------------------------------------------------------------- inventory

def _ours_link(dest, name, rec):
    """A link this tool made: to the current source, this repository's old root layout,
    or the destination the install record gives for this entry as a link.

    A dangling link is never assumed to be ours: a user's link to a folder that is
    unavailable for the moment must be reported, not replaced."""
    cands = [SRC / name, REPO / name]
    if rec and not is_legacy(rec):
        e = (rec.get("entries") or {}).get(name) or {}
        if e.get("mode") == "link" and e.get("dest"):
            cands.append(Path(e["dest"]))
    d = os.path.normcase(os.path.abspath(dest))
    for c in cands:
        if d in (os.path.normcase(os.path.abspath(str(c))), norm(c)):
            return True
    return False


_CASE = {}


def case_insensitive(folder):
    """Whether names in this existing folder are matched without regard to letter case.

    Decided by looking at the folder itself (Windows can set this per folder): an
    existing name is looked up with its case swapped; an empty folder gets a short
    probe file that is removed at once."""
    folder = str(folder)
    key = os.path.abspath(folder)
    if key in _CASE:
        return _CASE[key]
    result = None
    try:
        for name in sorted(os.listdir(folder)):
            other = name.swapcase()
            if other == name:
                continue
            a, b = os.path.join(folder, name), os.path.join(folder, other)
            result = os.path.lexists(b) and os.path.samestat(os.lstat(a), os.lstat(b))
            break
    except OSError:
        pass
    if result is None:
        probe = os.path.join(folder, ".acct-case-probe-%d" % os.getpid())
        try:
            with open(probe, "x"):
                pass
            try:
                result = os.path.lexists(os.path.join(folder, os.path.basename(probe).upper()))
            finally:
                os.remove(probe)
        except OSError:
            result = os.name == "nt" or sys.platform == "darwin"
    _CASE[key] = bool(result)
    return _CASE[key]


def inspect(target, name, rec):
    """Classify one target entry: absent, link (managed), stale-link, copy (managed) or foreign.

    For a copy every file is classed as same (equal to the source), clean (an
    unchanged package file, possibly an older release), modified (a package
    file changed locally), collide (a file of unknown origin at a package path)
    or user (the user's own file, never touched)."""
    dst = Path(target) / name
    e = {"name": name, "path": dst, "files": {}, "reason": ""}
    rentry = (rec.get("entries") or {}).get(name) if rec and not is_legacy(rec) else None
    if is_link(dst):
        dest = link_dest(dst) or ""
        e["dest"] = dest
        if dest and norm(dest) == norm(SRC / name):
            e["state"] = "link"
        elif dest and _ours_link(dest, name, rec):
            e["state"] = "stale-link"
        else:
            e["state"] = "foreign"
            e["reason"] = "is a link to %s, which this tool did not create" % (dest or "an unknown place")
        return e
    if not os.path.lexists(str(dst)):
        e["state"] = "absent"
        return e
    if not dst.is_dir():
        e["state"] = "foreign"
        e["reason"] = "is a file, not a folder installed by this tool"
        return e
    pkg = package_files(name)
    recorded = rentry.get("files") if rentry and rentry.get("mode") == "copy" else None
    files, e["links"], _ = scan(dst)  # inner links and junctions: the user's, never followed
    for rel in files:
        if is_user_path(name, rel):
            cls = "user"
        else:
            p = dst / rel
            h = file_hash(p)
            if pkg.get(rel) == h:
                cls = "same"
            elif recorded is not None and rel in recorded:
                cls = "clean" if h == recorded[rel] or blob_ids(p) & known_ids(name, rel) else "modified"
            elif blob_ids(p) & known_ids(name, rel):
                cls = "clean"
            elif rel in pkg:
                cls = "collide" if recorded is not None else "modified"
            else:
                cls = "user"
        e["files"][rel] = cls
    # On a case-insensitive folder "Example.md" and "example.md" are one file: index the
    # actual names by their folded form so plan() can see case-only collisions.
    fold = case_insensitive(dst)
    e["fold"] = fold
    e["bykey"] = {(rel.casefold() if fold else rel): rel for rel in list(e["files"]) + e["links"]}
    e["state"] = "copy"
    if recorded is None and name != "profile" and (e["files"] or e["links"]):
        recognised = any(c in ("same", "clean") for c in e["files"].values())
        if not recognised and is_legacy(rec):
            # An entry from an older installer that recorded this target.
            recognised = (skill_name(dst / "SKILL.md") == name) if name in SKILLS else \
                any(c != "user" for c in e["files"].values())
        if not recognised:
            e["state"] = "foreign"
            e["reason"] = "exists but was not installed by this tool (no released file found in it)"
    return e


def user_files(e):
    """The user's own items in a copy: files, and links or junctions (never followed)."""
    return [r for r, c in e["files"].items() if c in ("user", "collide") and not is_junk(r)] + \
        ["%s (a link)" % r for r in e.get("links", [])]


# ---------------------------------------------------------------- transaction

class Txn:
    """Stage new files, move old ones aside, roll back on any failure."""

    def __init__(self, target):
        tag = "%d-%d" % (os.getpid(), int(time.time() * 1000))
        self.stage = Path(target) / (STAGE_PREFIX + tag)
        self.backup = Path(target) / (BACKUP_PREFIX + tag)
        self.undo = []
        self.n = 0

    def _slot(self, base):
        base.mkdir(parents=True, exist_ok=True)
        self.n += 1
        return base / str(self.n)

    def mkdirs(self, d):
        missing = []
        d = Path(d)
        while not os.path.lexists(str(d)):
            missing.append(d)
            d = d.parent
        for m in reversed(missing):
            m.mkdir()
            self.undo.append(("rmdir", m))

    def stage_file(self, src):
        s = self._slot(self.stage)
        shutil.copy2(str(src), str(s))
        return s

    @staticmethod
    def _only_files(dst):
        """The transaction replaces or removes plain files only, never a folder or link."""
        if is_link(dst) or os.path.isdir(str(dst)):
            raise InstallError("%s is a folder or link, not a package file; it was left alone" % dst)

    def put(self, staged, dst):
        self.mkdirs(dst.parent)
        if os.path.lexists(str(dst)):
            self._only_files(dst)
            b = self._slot(self.backup)
            _move(dst, b)
            self.undo.append(("move", b, dst))
        _move(staged, dst)
        self.undo.append(("unput", dst))

    def delete(self, dst):
        self._only_files(dst)
        b = self._slot(self.backup)
        _move(dst, b)
        self.undo.append(("move", b, dst))

    def set_aside(self, dst):
        if is_link(dst):
            dest = link_dest(dst)
            remove_link(dst)
            self.undo.append(("relink", dest, dst))
        else:
            # Only package-only copies are set aside (plan() checks); refuse anything else.
            files, links, _ = scan(dst)
            if links:
                raise InstallError("%s holds a link or junction of yours (%s); it was left alone"
                                   % (dst, links[0]))
            b = self._slot(self.backup)
            _move(dst, b)
            self.undo.append(("move", b, dst))

    def make_link(self, src, dst):
        self.mkdirs(dst.parent)
        link(src, dst)
        self.undo.append(("unlink", dst))

    def rollback(self):
        errors = []
        for op in reversed(self.undo):
            try:
                if op[0] == "rmdir":
                    if op[1].is_dir() and not any(op[1].iterdir()):
                        op[1].rmdir()
                elif op[0] == "move":
                    os.replace(str(op[1]), str(op[2]))
                elif op[0] == "unput":
                    os.remove(str(op[1]))
                elif op[0] == "relink":
                    if op[1]:
                        link(op[1], op[2])
                elif op[0] == "unlink":
                    remove_link(op[1])
            except OSError as ex:
                errors.append("%s: %s" % (op[-1], ex))
        safe_rmtree(self.stage)
        if not errors:
            safe_rmtree(self.backup)
        return errors

    def commit(self):
        safe_rmtree(self.stage)
        safe_rmtree(self.backup)


# ---------------------------------------------------------------- install / refresh

SHAPE_HINT = ("Rename or move that file or folder (nothing in it was changed), then run the command "
              "again. --force never replaces a folder or link of yours.")


def shape_conflict(root, rel):
    """Why the package file root/rel cannot be written without replacing something that is
    not a package file: a folder where the file goes, a file where one of its folders goes,
    or a link on the way. None when the path is free or holds a plain file."""
    p = Path(root)
    parts = rel.split("/")
    for i, part in enumerate(parts):
        p = p / part
        if is_link(p):
            return "%s is a link, where the package has %s" % (
                p, "a file" if i == len(parts) - 1 else "a folder")
        if not os.path.lexists(str(p)):
            return None
        if i == len(parts) - 1:
            if os.path.isdir(str(p)):
                return "%s is a folder of yours, where the package now has a file" % p
        elif not os.path.isdir(str(p)):
            return "%s is a file of yours, where the package now has a folder" % p
    return None


def plan(target, mode, force, rec):
    """Inventory every entry and decide what to do. Raises Conflict before any change."""
    steps, conflicts = [], []
    hint = set()
    for name in ENTRIES:
        e = inspect(target, name, rec)
        st, dst = e["state"], e["path"]
        step = {"e": e, "do": "none", "puts": [], "removes": [], "kept": [], "seed": False}
        if st == "foreign":
            conflicts.append("%s %s" % (dst, e["reason"]))
            hint.add("Move or rename it (nothing in it was changed), then run the command again. "
                     "--force never replaces a folder this tool did not install.")
        elif mode == "copy":
            pkg = package_files(name)
            if st == "absent" or st in ("link", "stale-link"):
                step["do"] = "fresh" if st == "absent" else "unlink-fresh"
                step["puts"] = sorted(pkg)
                step["seed"] = True
            else:
                step["do"] = "sync"
                for sub in USER_DIRS.get(name, []):
                    p = dst / sub
                    if os.path.lexists(str(p)) and not os.path.isdir(str(p)):
                        conflicts.append("%s is a file, but it must be a folder" % p)
                        hint.add(SHAPE_HINT)
                renamed = set()
                for rel in sorted(pkg):
                    actual = e["bykey"].get(rel.casefold() if e["fold"] else rel)
                    if actual is not None and actual != rel:
                        # Case-insensitive folder: the package file would land on this one.
                        if e["files"].get(actual) in ("clean", "same"):
                            step["puts"].append(rel)  # our own file, renamed in a release
                            renamed.add(actual)
                        else:
                            conflicts.append("%s differs only in letter case from %s, which this "
                                             "folder treats as the same name" % (dst / actual, rel))
                            hint.add("Rename your file (for example add a suffix), then run the "
                                     "command again. --force never replaces it.")
                        continue
                    shape = shape_conflict(dst, rel)
                    if shape:
                        conflicts.append(shape)
                        hint.add(SHAPE_HINT)
                        continue
                    cls = e["files"].get(rel)
                    if cls is None or cls == "clean":
                        step["puts"].append(rel)
                    elif cls == "modified":
                        if force:
                            step["puts"].append(rel)
                        else:
                            conflicts.append("%s was changed after it was installed" % (dst / rel))
                            hint.add("Keep a copy of your changes, then run install with --force to "
                                     "take the released file (your own files stay untouched).")
                    elif cls == "collide":
                        conflicts.append("%s is not a file this tool installed, but the package now "
                                         "has a file of that name" % (dst / rel))
                        hint.add("Rename your file, then run the command again.")
                for rel, cls in sorted(e["files"].items()):
                    if rel in pkg or rel in renamed:
                        continue
                    if cls == "clean":
                        step["removes"].append(rel)
                    elif cls == "modified":
                        step["kept"].append(rel)
        else:  # link
            if st == "absent":
                step["do"] = "link"
            elif st == "stale-link":
                step["do"] = "relink"
            elif st == "copy":
                mine = user_files(e)
                if mine:
                    conflicts.append("%s is a copy holding %d item(s) of your own (for example %s); "
                                     "a link cannot replace it without losing them"
                                     % (dst, len(mine), mine[0]))
                    hint.add("Move your files and links into %s, delete the copy, then run install "
                             "again; or keep copy mode (install --mode copy)." % SRC)
                elif not [r for r in e["files"] if not is_junk(r)]:
                    step["do"] = "replace"  # empty folder (no files, no links): nothing to lose
                elif not force:
                    conflicts.append("%s is a copy, not a link" % dst)
                    hint.add("Run install --mode link --force to replace package-only copies with links, "
                             "or keep copy mode with --mode copy.")
                else:
                    step["do"] = "replace"
        steps.append(step)
    if conflicts:
        raise Conflict(conflicts, " ".join(sorted(hint)))
    return steps


def verify_target(target, mode):
    """Problems with the actual entries: wrong mode, wrong destination, unresolved entry files."""
    problems = []
    for name in ENTRIES:
        dst = Path(target) / name
        if mode == "link":
            if not is_link(dst):
                problems.append("%s is not a link" % dst)
            elif norm(dst) != norm(SRC / name):
                problems.append("%s points to %s, not to %s" % (dst, link_dest(dst), SRC / name))
        else:
            if is_link(dst) or not dst.is_dir():
                problems.append("%s is not a copied folder" % dst)
            else:
                for rel, h in package_files(name).items():
                    p = dst / rel
                    if not p.is_file() or file_hash(p) != h:
                        problems.append("%s does not match the package" % p)
                for sub in USER_DIRS.get(name, []):
                    if not (dst / sub).is_dir():
                        problems.append("%s is missing" % (dst / sub))
        if name in SKILLS:
            if skill_name(dst / "SKILL.md") != name:
                problems.append("%s does not resolve to the %s entry file" % (dst / "SKILL.md", name))
        elif not os.path.isdir(str(dst)):
            problems.append("%s does not resolve to a folder" % dst)
    return problems


def actual_mode(target):
    modes = {("link" if is_link(Path(target) / n) else "copy") for n in ENTRIES}
    return modes.pop() if len(modes) == 1 else "mixed"


def make_record(target, mode):
    entries = {}
    for name in ENTRIES:
        if mode == "link":
            entries[name] = {"mode": "link", "dest": str(SRC / name)}
        else:
            entries[name] = {"mode": "copy", "files": dict(package_files(name))}
    return {"format": RECEIPT_FORMAT, "target": str(target), "source": str(SRC), "mode": mode,
            "version": version(), "installed": time.strftime("%Y-%m-%d %H:%M:%S"),
            "verified": True, "entries": entries}


def sync_target(target, mode, force, rec):
    """Bring one target to the current source in the given mode. Returns the new record."""
    target = Path(target)
    check_target(target)
    missing = source_missing()
    if missing:
        raise InstallError(missing)
    steps = plan(target, mode, force, rec) if target.is_dir() else plan_absent(target, mode)
    # Preflight passed: from here on changes are staged and can be rolled back.
    target.mkdir(parents=True, exist_ok=True)
    for old in target.glob(STAGE_PREFIX + "*"):
        safe_rmtree(old)  # staged package copies from an interrupted run
    for old in target.glob(BACKUP_PREFIX + "*"):
        print("  note    %s is left from an interrupted refresh; it holds earlier package files "
              "only and can be deleted." % old)
    if mode == "link":
        PROFILE.mkdir(parents=True, exist_ok=True)
    txn = Txn(target)
    lines = []
    try:
        staged = {}
        for s in steps:  # phase 1: stage every new file before touching the target
            name = s["e"]["name"]
            for rel in s["puts"]:
                staged[(name, rel)] = txn.stage_file(SRC / name / rel)
            if s["seed"] and name in ("profile", "monitor") and (SRC / name).is_dir():
                for rel in walk(SRC / name):
                    if is_user_path(name, rel) and not is_junk(rel):
                        staged[(name, "seed:" + rel)] = txn.stage_file(SRC / name / rel)
        for s in steps:  # phase 2: apply
            e, name, dst = s["e"], s["e"]["name"], s["e"]["path"]
            if s["do"] in ("relink", "replace", "unlink-fresh"):
                txn.set_aside(dst)
            if s["do"] in ("link", "relink", "replace"):
                txn.make_link(SRC / name, dst)
            if s["do"] in ("fresh", "unlink-fresh", "sync"):
                txn.mkdirs(dst)
                for (n, rel), path in staged.items():
                    if n == name:
                        txn.put(path, dst / (rel[5:] if rel.startswith("seed:") else rel))
                for rel in s["removes"]:
                    txn.delete(dst / rel)
                for sub in USER_DIRS.get(name, []):
                    txn.mkdirs(dst / sub)
            lines.append(describe_step(s, mode))
        problems = verify_target(target, mode)
        if actual_mode(target) != mode:
            problems.append("entries in %s are not all in %s mode" % (target, mode))
        if problems:
            raise InstallError("; ".join(problems))
    except (OSError, InstallError, subprocess.CalledProcessError) as ex:
        errors = txn.rollback()
        msg = "Could not complete the change in %s (%s). " % (target, ex)
        if errors:
            msg += "Rollback was incomplete: %s. Earlier files are kept in %s." % ("; ".join(errors), txn.backup)
        else:
            msg += "Everything was rolled back."
        raise InstallError(msg)
    txn.commit()
    for line in lines:
        print(line)
    print("Verified %d entry files and %d shared folders in %s (%s, version %s)."
          % (len(SKILLS), len(SHARED), target, mode, version()))
    return make_record(target, mode)


def plan_absent(target, mode):
    """A target folder that does not exist yet: every entry is new."""
    steps = []
    for name in ENTRIES:
        e = {"name": name, "path": Path(target) / name, "files": {}, "state": "absent"}
        if mode == "copy":
            steps.append({"e": e, "do": "fresh", "puts": sorted(package_files(name)),
                          "removes": [], "kept": [], "seed": True})
        else:
            steps.append({"e": e, "do": "link", "puts": [], "removes": [], "kept": [], "seed": False})
    return steps


def describe_step(s, mode):
    e, dst = s["e"], s["e"]["path"]
    if mode == "link":
        what = {"none": "already linked", "link": "linked",
                "relink": "repaired; it pointed to %s" % e.get("dest"),
                "replace": "copy replaced by a link"}[s["do"]]
        return "  %-7s %s (%s)" % ("link", dst, what)
    kept = len(user_files(e))
    if s["do"] in ("fresh", "unlink-fresh"):
        what = "new copy" if s["do"] == "fresh" else "link replaced by a copy"
    else:
        changed = [c for c in (("%d updated" % len([r for r in s["puts"] if r in e["files"]])),
                               ("%d added" % len([r for r in s["puts"] if r not in e["files"]])),
                               ("%d removed" % len(s["removes"]))) if not c.startswith("0 ")]
        what = ", ".join(changed) if changed else "up to date"
    if kept:
        what += "; %d item(s) of yours kept" % kept
    line = "  %-7s %s (%s)" % ("copy", dst, what)
    for rel in s["kept"]:
        line += "\n          kept %s: you changed it and it is no longer in the package" % (dst / rel)
    return line


def report_conflict(c, target):
    print("Conflict in %s; nothing was changed there:" % target)
    for item in c.items:
        print("  - %s" % item)
    if c.hint:
        print(c.hint)


# ---------------------------------------------------------------- old layout (before 0.5.0)

def old_layout_leftovers():
    """Folders at the repository root left by the layout used before 0.5.0."""
    if not SRC.is_dir():
        return []
    found = [REPO / n for n in ENTRIES if (REPO / n).is_dir() and not is_link(REPO / n)]
    if found and is_git_checkout():
        try:
            r = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z", "--"] + [p.name for p in found],
                               capture_output=True)
            tracked = {t.decode("utf-8", "replace").split("/")[0] for t in r.stdout.split(b"\0") if t}
            if r.returncode == 0:
                found = [p for p in found if p.name not in tracked]
        except OSError:
            pass
    return found


def migrate_old_layout():
    """Copy user files left in old root folders into skills/, once. Never overwrites or deletes.

    Each imported file is recorded (per legacy folder, with its hash) in the install
    record, so a file the user later deletes or resets in skills/ is not brought back
    from the legacy folder by the next install or update. Returns True when files
    were looked at for the first time."""
    leftovers = old_layout_leftovers()
    if not leftovers:
        return False
    data = load_receipt()
    done = data.get("migrations") if isinstance(data.get("migrations"), dict) else {}
    fresh, changed = False, False
    print("Folders from the layout used before 0.5.0 are still at the repository root:")
    for p in leftovers:
        files = [rel for rel in walk(p) if not is_junk(rel)]
        if p.name not in SHARED:
            print("  %s: no longer used (%d leftover file(s)); it can be deleted." % (p, len(files)))
            continue
        rec = done.get(p.name) if isinstance(done.get(p.name), dict) else {}
        imported = dict(rec.get("files") or {}) if rec and norm(rec.get("source", "")) == norm(p) else {}
        copied, same, earlier, differ = 0, 0, 0, []
        new = dict(imported)
        for rel in files:
            s, d = p / rel, SRC / p.name / rel
            h = file_hash(s)
            if imported.get(rel) == h:
                earlier += 1  # imported before: never imported again, even if deleted since
                continue
            fresh = True
            if os.path.lexists(str(d)):
                if d.is_file() and not is_link(d) and file_hash(d) == h:
                    same += 1
                else:
                    differ.append(rel)
            else:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(str(s), str(d))
                copied += 1
            new[rel] = h
        if new != imported:
            done[p.name] = {"source": str(p), "imported": time.strftime("%Y-%m-%d %H:%M:%S"), "files": new}
            changed = True
        if earlier == len(files):
            print("  %s: imported into %s earlier (%d file(s)); nothing copied again."
                  % (p, SRC / p.name, earlier))
        else:
            print("  %s: %d file(s) copied to %s, %d already there, %d imported earlier"
                  % (p, copied, SRC / p.name, same, earlier))
        for rel in differ:
            print("    both kept because they differ: %s and %s" % (p / rel, SRC / p.name / rel))
    if changed:
        data["migrations"] = done
        save_receipt(data)
    print("  The legacy folders were left in place and are not read any more; delete them once "
          "you have checked %s." % SRC)
    return fresh


# ---------------------------------------------------------------- commands

def resolve_target(args):
    return Path(args.target).expanduser().resolve() if args.target else agent_dir(args.agent)


def cmd_install(args):
    if bool(args.agent) == bool(args.target):
        raise SystemExit("Give exactly one of --agent or --target.")
    target = resolve_target(args)
    check_target(target)
    print("Installing into %s" % target)
    migrated = migrate_old_layout()
    rec = find_record(target)
    try:
        new = sync_target(target, args.mode, args.force, rec)
    except Conflict as c:
        report_conflict(c, target)
        raise SystemExit("Install stopped; nothing was changed.")
    except InstallError as ex:
        raise SystemExit(str(ex))
    put_record(new)
    if migrated or is_legacy(rec):
        print(RECOVERY)
    if args.mode == "copy":
        print("Note: in copy mode the literature monitor writes its memory to the copy "
              "(%s). Use the default link mode to keep it in the repository." % (target / "monitor"))
    print("Done. Start a new agent session to load the skills.")


def git_head():
    if not is_git_checkout():
        return None
    r = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def cmd_update(args):
    if not args.no_pull and not is_git_checkout():
        print("Version %s, %s." % (version(), NOT_GIT))
        print("Nothing was pulled. Checking the recorded installs against this folder.")
    elif not args.no_pull:
        before, head = version(), git_head()
        r = subprocess.run(["git", "-C", str(REPO), "pull", "--ff-only"], capture_output=True, text=True)
        print((r.stdout + r.stderr).strip())
        if r.returncode != 0:
            raise SystemExit("git pull failed; nothing was changed. Resolve it and run update again.")
        print("Version: %s -> %s" % (before, version()))
        if git_head() != head:
            # The pull may have changed this installer and the folder layout. Let the new
            # code compute the paths; the code already running cannot know them.
            print("Refreshing installs with the updated installer.")
            sys.stdout.flush()
            r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "update", "--no-pull"])
            raise SystemExit(r.returncode)
    refresh_all()


def refresh_all():
    migrated = migrate_old_layout()
    installs = load_receipt()["installs"]
    if not installs:
        print("No installs recorded. Run: python tools/acct_skills.py install --agent claude")
        return
    failed, legacy = [], False
    for inst in list(installs):
        target, mode = Path(inst.get("target", "")), inst.get("mode")
        legacy = legacy or is_legacy(inst)
        if mode not in ("link", "copy"):
            print("Skipped %s: the record has no usable mode; run install for it again." % target)
            failed.append(str(target))
            continue
        if not target.is_dir():
            print("Skipped %s: the folder no longer exists." % target)
            continue
        print("Checking the %s install in %s%s" % (mode, target,
                                                  " (legacy record, reconciling)" if is_legacy(inst) else ""))
        try:
            new = sync_target(target, mode, False, inst)
        except Conflict as c:
            report_conflict(c, target)
            failed.append(str(target))
            continue
        except (InstallError, SystemExit) as ex:
            print(str(ex))
            failed.append(str(target))
            continue
        put_record(new)
    if failed:
        print(RECOVERY)
        raise SystemExit("Update incomplete for: %s. Folders with a conflict were not changed."
                         % ", ".join(failed))
    if migrated or legacy:
        print(RECOVERY)


def count_user_files(target):
    """User files by kind, in whatever the entries resolve to."""
    counts = {"inbox": 0, "own cards": 0, "monitor": 0, "profile": 0, "links": 0}
    for name in ENTRIES:
        root = Path(target) / name
        if not os.path.isdir(str(root)):
            continue
        pkg = package_files(name)
        files, links, _ = scan(root)
        counts["links"] += len(links)
        if name not in SHARED:
            continue
        for rel in files:
            if is_junk(rel):
                continue
            if name == "profile":
                counts["profile"] += 1
            elif name == "monitor" and is_user_path(name, rel):
                counts["monitor"] += 1
            elif name == "exemplars" and rel.startswith("inbox/") and rel != "inbox/.gitkeep":
                counts["inbox"] += 1
            elif name == "exemplars" and rel.startswith("cards/") and rel not in pkg:
                counts["own cards"] += 1
    return counts


def skills_only(target):
    """(skills present, shared folders missing) when a tool that copies only folders
    holding a SKILL.md put the skills in target; (0, []) otherwise."""
    target = Path(target)
    present = [n for n in SKILLS if skill_name(target / n / "SKILL.md") == n]
    gone = [n for n in SHARED if not os.path.isdir(str(target / n))]
    return (len(present), gone) if present and gone else (0, [])


def describe_target(target, rec):
    """Print the state of one install. Returns True when skills are present without
    the shared folders they read."""
    target = Path(target)
    mode = rec.get("mode") if rec else None
    problems = []
    if not target.is_dir():
        print("Install: %s (%s) MISSING folder" % (target, mode or "not recorded"))
        return False
    entries = [inspect(target, n, rec) for n in ENTRIES]
    managed = 0
    if source_missing():
        problems.append(source_missing())
    for e in entries:
        st, dst = e["state"], e["path"]
        if st == "absent":
            problems.append("%s missing" % e["name"])
        elif st == "foreign":
            problems.append("%s %s" % (e["name"], e["reason"]))
        elif st == "stale-link":
            problems.append("%s is a stale link to %s (run update)" % (e["name"], e.get("dest")))
        else:
            kind = "link" if st == "link" else "copy"
            if mode in ("link", "copy") and kind != mode:
                problems.append("%s is a %s, but the record says %s" % (e["name"], kind, mode))
            if st == "copy":
                pkg = package_files(e["name"])
                managed += len([r for r in pkg if r in e["files"]])
                mod = [r for r, c in e["files"].items() if c == "modified"]
                old = [r for r in pkg if e["files"].get(r) in (None, "clean")]
                if mod:
                    problems.append("%s has %d changed package file(s)" % (e["name"], len(mod)))
                if old:
                    problems.append("%s has %d file(s) missing or out of date (run update)"
                                    % (e["name"], len(old)))
            if e["name"] in SKILLS and skill_name(dst / "SKILL.md") != e["name"]:
                problems.append("%s/SKILL.md does not resolve" % e["name"])
    kinds = sorted({("link" if e["state"] == "link" else "copy") for e in entries
                    if e["state"] in ("link", "copy")})
    shown = mode or ("/".join(kinds) if kinds else "nothing installed")
    print("Install: %s (%s) %s" % (target, shown, "OK" if not problems else "PROBLEMS"))
    if rec is None:
        print("  Record:  not recorded by this checkout")
    elif is_legacy(rec):
        print("  Record:  legacy record, unverified until the next install or update")
    else:
        print("  Record:  version %s, verified %s, source %s"
              % (rec.get("version"), rec.get("installed"), rec.get("source")))
    resolved = len([e for e in entries if e["name"] in SKILLS
                    and skill_name(e["path"] / "SKILL.md") == e["name"]])
    shared = len([e for e in entries if e["name"] in SHARED and os.path.isdir(str(e["path"]))])
    print("  Entries: %d of %d entry files and %d of %d shared folders resolve"
          % (resolved, len(SKILLS), shared, len(SHARED)))
    c = count_user_files(target)
    print("  Files:   %d package file(s) in copies; yours: %s"
          % (managed, ", ".join("%s %d" % kv for kv in c.items())))
    for p in problems:
        print("  - %s" % p)
    present, gone = skills_only(target)
    if gone:
        print("  Shared folders missing: %s. %d skill(s) are present without them: %s. The skills "
              "read these folders (exemplar cards and synthesis, monitor templates, your profile "
              "and personal cards) and stop or lose steps without them."
              % (", ".join(gone), present, SKILLS_ONLY))
        print("  run: python tools/acct_skills.py install --target \"%s\" --mode copy" % target)
    return bool(gone)


def cmd_status(args):
    print("Repository: %s" % REPO)
    print("Version:    %s" % version())
    if is_git_checkout():
        r = subprocess.run(["git", "-C", str(REPO), "status", "-sb"], capture_output=True, text=True)
        print(r.stdout.strip())
    else:
        print("Source:     release package (%s)" % NOT_GIT)
    leftovers = old_layout_leftovers()
    if leftovers:
        print("Folders from the layout used before 0.5.0 remain at the repository root (%s). "
              "update copies your files from them into skills/; delete them once you have checked."
              % ", ".join(p.name for p in leftovers))
    if args.agent and args.target:
        raise SystemExit("Give at most one of --agent or --target.")
    installs = load_receipt()["installs"]
    if args.agent or args.target:
        target = resolve_target(args)
        if describe_target(target, find_record(target)):
            raise SystemExit(1)
        return
    if not installs:
        print("No installs recorded. Run: python tools/acct_skills.py install --agent claude")
        print("To check a folder another tool installed into, give --agent NAME or --target DIR.")
    partial = [describe_target(inst.get("target", ""), inst) for inst in installs]
    if any(is_legacy(i) for i in installs):
        print(RECOVERY)
    if any(partial):
        raise SystemExit(1)


def cmd_schedule(args):
    update = '"%s" "%s" update' % (sys.executable, Path(__file__).resolve())
    if os.name == "nt":
        if args.enable:
            cmdline = ["schtasks", "/Create", "/SC", "WEEKLY", "/D", "SUN", "/ST", "09:00",
                       "/TN", TASK_NAME, "/TR", update, "/F"]
        elif args.disable:
            cmdline = ["schtasks", "/Delete", "/TN", TASK_NAME, "/F"]
        else:
            cmdline = ["schtasks", "/Query", "/TN", TASK_NAME]
        raise SystemExit(subprocess.run(cmdline).returncode)
    line = "0 9 * * 0 %s >> $HOME/.acct-skills-update.log 2>&1" % update
    print("Add this line with `crontab -e` to update every Sunday at 09:00 "
          "(remove it to disable):\n%s" % line)


# ---------------------------------------------------------------- connectors

def _json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _servers(block):
    """{server name: its command and arguments as one string}, used only for matching.

    Environment, headers and every other field are not read, and nothing here is printed
    except the server name."""
    out = {}
    if not isinstance(block, dict):
        return out
    for name, cfg in block.items():
        words = []
        if isinstance(cfg, dict):
            for key in ("command", "url"):
                if isinstance(cfg.get(key), str):
                    words.append(cfg[key])
            if isinstance(cfg.get("args"), list):
                words.extend(a for a in cfg["args"] if isinstance(a, str))
        out[str(name)] = " ".join(words)
    return out


def _toml_servers(text):
    """Server names under [mcp_servers.*] tables, with their command and args lines only."""
    out, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^\s*\[\s*mcp_servers\.(\"([^\"]+)\"|([^\]\.\"\s]+))\s*(\.[^\]]*)?\]\s*$", line)
        if m:
            name = m.group(2) or m.group(3)
            out.setdefault(name, "")
            current = None if m.group(4) else name  # sub-tables such as .env are skipped
            continue
        if re.match(r"^\s*\[", line):
            current = None
            continue
        if current and re.match(r"^\s*(command|args)\s*=", line):
            out[current] += " " + line.split("=", 1)[1]
    return out


def _same_dir(a, b):
    try:
        return os.path.normcase(os.path.normpath(str(a))) == os.path.normcase(os.path.normpath(str(b)))
    except (TypeError, ValueError):
        return False


def configured_servers(project):
    """(where, file, {server name: command text}) for the active project and the current
    client config roots. Entries that Claude Code keeps for other projects are ignored."""
    home = Path.home()
    found = []
    data = _json(project / ".mcp.json")
    if data is not None:
        found.append(("Claude Code, project .mcp.json", project / ".mcp.json", _servers(data.get("mcpServers"))))
    root = Path(os.environ["CLAUDE_CONFIG_DIR"]) if os.environ.get("CLAUDE_CONFIG_DIR") else home
    cfg = root / ".claude.json"
    data = _json(cfg)
    if data is not None:
        found.append(("Claude Code, user scope", cfg, _servers(data.get("mcpServers"))))
        projects = data.get("projects") if isinstance(data.get("projects"), dict) else {}
        for key, proj in projects.items():
            if isinstance(proj, dict) and (_same_dir(key, project) or _same_dir(key, norm(project))):
                found.append(("Claude Code, local scope for this project", cfg,
                              _servers(proj.get("mcpServers"))))
    codex = Path(os.environ["CODEX_HOME"]) if os.environ.get("CODEX_HOME") else home / ".codex"
    for where, path in (("Codex, user config", codex / "config.toml"),
                        ("Codex, project config", project / ".codex" / "config.toml")):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        found.append((where, path, _toml_servers(text)))
    for where, path in (("Gemini CLI, user settings", home / ".gemini" / "settings.json"),
                        ("Gemini CLI, project settings", project / ".gemini" / "settings.json")):
        data = _json(path)
        if data is not None:
            found.append((where, path, _servers(data.get("mcpServers"))))
    return found


def connector_hits(spec, found):
    """'name (where)' for each configured server matching a connector by name or command."""
    hits = []
    for where, _, servers in found:
        for name in sorted(servers):
            command = servers[name].lower()
            if any(k in name.lower() for k in spec["names"]) or \
                    any(k in command for k in spec.get("commands", [])):
                hits.append("%s (%s)" % (name, where))
    return hits


def cmd_connectors(args):
    project = Path(args.project).expanduser().resolve() if args.project else Path.cwd().resolve()
    print("Optional connectors. Nothing is installed or changed by this command.")
    print("Setup, checks and removal: docs/mcp-setup.md")
    print("Project checked: %s" % project)
    found = configured_servers(project)
    files = sorted({str(f) for _, f, _ in found})
    print("Configuration read (server names only): %s" % (", ".join(files) if files else "none found"))
    print()
    for what, spec in CONNECTORS.items():
        hits = connector_hits(spec, found)
        print("- %s: %s" % (what, "configured: " + ", ".join(hits) if hits
                            else "not configured for this project or user"))
    print()
    print("'Configured' only means a matching entry exists in the files above. Whether the tool "
          "is available in a session, or has been used, cannot be checked from here; ask the "
          "agent to list its tools.")
    print("To add one, run the command for it in docs/mcp-setup.md yourself, "
          "and keep its tools on 'ask each time'.")


# ---------------------------------------------------------------- profile

def _profile_files(p):
    """Files and inner links (never followed) in a profile folder."""
    if not os.path.isdir(str(p)):
        return []
    files, links, _ = scan(p)
    return [r for r in files if not is_junk(r)] + links


def choose_profile(args):
    """The one profile folder a profile command acts on, with a label saying whose it is."""
    if sum(bool(x) for x in (args.agent, args.target, args.repo)) > 1:
        raise SystemExit("Give at most one of --agent, --target or --repo.")
    if args.repo:
        return PROFILE, "the repository (used by linked installs)"
    if args.agent or args.target:
        t = resolve_target(args)
        rec = find_record(t)
        return t / "profile", "the %s install in %s" % (rec.get("mode") if rec else "unrecorded", t)
    cands, seen = [], set()
    options = [(PROFILE, "the repository (used by linked installs)")]
    for inst in load_receipt()["installs"]:
        t = Path(inst.get("target", ""))
        options.append((t / "profile", "the %s install in %s" % (inst.get("mode"), t)))
    for p, label in options:
        if norm(p) not in seen:
            seen.add(norm(p))
            cands.append((p, label))
    with_files = [c for c in cands if _profile_files(c[0])]
    if len(with_files) > 1:
        print("Several profiles exist:")
        for p, label in with_files:
            print("  %s  (%d file(s); %s)" % (p, len(_profile_files(p)), label))
        raise SystemExit("Choose one with --target <skills folder>, --agent <name> or --repo.")
    return with_files[0] if with_files else cands[0]


def cmd_profile(args):
    folder, label = choose_profile(args)
    real = Path(os.path.realpath(str(folder)))
    files = _profile_files(folder)
    where = str(folder) + (" -> %s" % real if is_link(folder) else "")
    if args.action == "status":
        main_file = folder / "field-profile.md"
        print("Profile folder: %s" % where)
        print("Belongs to:     %s" % label)
        if is_link(folder) and not _is_repo_profile(link_dest(folder)):
            print("Note: this is a link to a folder that is not this repository's profile; "
                  "profile reset will refuse it.")
        print("Field profile:  %s" % ("present" if main_file.exists() else "none (skills use the default scope)"))
        if main_file.exists():
            for line in main_file.read_text(encoding="utf-8").splitlines():
                if line.startswith("Status:"):
                    print("  " + line)
        print("Files: %d   Cards: %d   Local watchlist: %s" % (
            len(files),
            len(list((folder / "cards").glob("*.md"))) if (folder / "cards").is_dir() else 0,
            "present" if (folder / "watchlist.local.md").exists() else "none"))
        return
    base = reset_folder(folder)  # never reached through an unrecognised link
    plain, links, folders = scan(base) if base.is_dir() else ([], [], [])
    if not plain:
        print("No profile files to remove in %s." % where)
        if links:
            print("Links or junctions there are yours and were left alone: %s" % ", ".join(links))
        return
    print("This deletes %d file(s) under %s (%s). The skills there return to the default scope."
          % (len(plain), where, label))
    if links:
        print("Links or junctions inside are kept and never followed: %s" % ", ".join(links))
    if not args.yes and input("Type 'reset' to confirm: ").strip() != "reset":
        raise SystemExit("Nothing was removed.")
    for rel in plain:
        (base / rel).unlink()
    for rel in sorted(folders, key=lambda r: r.count("/"), reverse=True):
        d = base / rel
        if not any(d.iterdir()):
            d.rmdir()
    print("Profile removed from %s." % base)


# ---------------------------------------------------------------- cards

CARD_INDEX = "INDEX.md"
SOURCE_LINE = re.compile(r"^[\s>*-]*Source file:[\s*]*(.*?)[\s,;|(]*sha256:[\s*`]*([0-9A-Fa-f]{64})\b", re.M)


def _card_files(folder):
    """Plain .md files directly in a cards folder (links are the user's and are skipped)."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return [p for p in sorted(folder.glob("*.md"), key=lambda q: q.name.lower())
            if p.is_file() and not is_link(p)]


def _card_title(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for l in lines:
        if l.startswith("#"):
            return l
    return lines[0] if lines else "(empty file)"


def card_source_note(card, text, root):
    """A note when the paper file a card names with a hash is no longer that file."""
    m = SOURCE_LINE.search(text)
    if not m:
        return None
    named = m.group(1).strip().strip("`\"'").strip()
    if not named:
        return None
    raw = Path(os.path.expanduser(named))
    bases = [None] if raw.is_absolute() else [card.parent, Path(root), Path(root).parent, Path.cwd()]
    for base in bases:
        cand = raw if base is None else base / raw
        try:
            if cand.is_file():
                if file_hash(cand) != m.group(2).lower():
                    return "source changed since the card was written (%s)" % cand
                return None
        except OSError:
            continue
    return "source file not found, so the card cannot be checked against it (%s)" % named


def list_cards(root, query=None):
    """[(label, path, first heading, note)] for built-in and personal cards under a
    skills folder. Reads only."""
    root = Path(root)
    out = []
    q = query.casefold() if query else None
    for label, folder in (("built-in", root / "exemplars" / "cards"), ("personal", root / "profile" / "cards")):
        for p in _card_files(folder):
            if label == "personal" and p.name == CARD_INDEX:
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if q and q not in p.name.casefold() and q not in text.casefold():
                continue
            note = card_source_note(p, text, root) if label == "personal" else None
            out.append((label, p, _card_title(text), note))
    return out


def export_cards(root, dest):
    """Copy personal cards and their index into an empty or new folder."""
    src = Path(root) / "profile" / "cards"
    files = _card_files(src)
    if not files:
        print("No personal cards in %s; nothing was exported." % src)
        return
    dest = Path(dest).expanduser()
    if os.path.lexists(str(dest)):
        if is_link(dest) or not dest.is_dir():
            raise SystemExit("Refusing to export to %s: it is not a plain folder. Nothing was written." % dest)
        if any(dest.iterdir()):
            raise SystemExit("Refusing to export to %s: the folder is not empty. Choose an empty or "
                             "new folder. Nothing was written." % dest)
    if within(dest, src):
        raise SystemExit("Refusing to export into the cards folder itself. Nothing was written.")
    dest.mkdir(parents=True, exist_ok=True)
    for p in files:
        shutil.copy2(str(p), str(dest / p.name))
    cards = len([p for p in files if p.name != CARD_INDEX])
    print("Exported %d personal card(s)%s to %s. The originals were not changed."
          % (cards, " and %s" % CARD_INDEX if cards != len(files) else "", dest))


def cmd_cards(args):
    folder, label = choose_profile(args)
    root = folder.parent
    if args.export:
        export_cards(root, args.export)
        return
    rows = list_cards(root, args.query)
    index = folder / "cards" / CARD_INDEX
    print("Cards in %s (%s)" % (root, label))
    print("Personal index: %s" % (index if index.is_file() else "none yet (%s)" % index))
    for kind, p, title, note in rows:
        print("  %-8s  %s  %s" % (kind, p.name, title))
        if note:
            print("            note: %s" % note)
    counts = "%d built-in, %d personal" % (len([r for r in rows if r[0] == "built-in"]),
                                           len([r for r in rows if r[0] == "personal"]))
    if args.query:
        print("%s card(s) match \"%s\"." % (counts, args.query) if rows
              else "No card matches \"%s\"." % args.query)
    else:
        print("%s card(s)." % counts)
    changed = len([r for r in rows if r[3]])
    if changed:
        print("%d personal card(s) carry a note about their source file." % changed)


def _is_repo_profile(dest):
    return bool(dest) and (os.path.normcase(os.path.abspath(dest)) == os.path.normcase(os.path.abspath(str(PROFILE)))
                           or norm(dest) == norm(PROFILE))


def reset_folder(folder):
    """The real folder a profile reset may delete files in.

    A profile that is itself a link is accepted only when it points to this
    repository's own skills/profile (what a linked install creates); a link to
    anything else, or a repository profile that is itself a link, is refused."""
    folder = Path(folder)
    if is_link(folder):
        dest = link_dest(folder)
        if not _is_repo_profile(dest) or is_link(PROFILE) or not PROFILE.is_dir():
            raise SystemExit("Refusing to reset %s: it is a link to %s, which is not this repository's "
                             "profile folder %s. Nothing was removed; remove or change the link yourself."
                             % (folder, dest or "an unknown place", PROFILE))
        return PROFILE
    if folder.name != "profile":
        raise SystemExit("Refusing to reset %s: it is not a profile folder." % folder)
    return folder


def main():
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
    except (AttributeError, ValueError):
        pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    agents = ["claude", "codex", "gemini", "agents", "codex-legacy"]
    i = sub.add_parser("install", help="link or copy the skills into an agent's skills folder")
    i.add_argument("--agent", choices=agents)
    i.add_argument("--target", help="any agent's skills folder")
    i.add_argument("--mode", choices=["link", "copy"], default="link")
    i.add_argument("--force", action="store_true",
                   help="replace package files you changed, and package-only copies with links; "
                        "never removes profile, monitor, inbox, your cards or other files")
    i.set_defaults(func=cmd_install)
    u = sub.add_parser("update", help="git pull, then refresh copied installs and repair links")
    u.add_argument("--no-pull", action="store_true", help="refresh and verify installs without git pull")
    u.set_defaults(func=cmd_update)
    st = sub.add_parser("status", help="show version and the state of each install")
    st.add_argument("--agent", choices=agents)
    st.add_argument("--target", help="check this skills folder")
    st.set_defaults(func=cmd_status)
    d = sub.add_parser("doctor", help="same check as status; exit 1 when skills are present but the "
                       "shared folders are missing (installed by a tool that copies only skills)")
    d.add_argument("--agent", choices=agents)
    d.add_argument("--target", help="check this skills folder")
    d.set_defaults(func=cmd_status)
    ca = sub.add_parser("cards", help="list built-in and personal cards; writes nothing unless --export")
    ca.add_argument("--agent", choices=agents, help="the cards of this agent's install")
    ca.add_argument("--target", help="the cards in this skills folder")
    ca.add_argument("--repo", action="store_true", help="the cards in the repository")
    ca.add_argument("--query", help="show only cards whose file name or text contains this (any letter case)")
    ca.add_argument("--export", metavar="DIR", help="copy personal cards and INDEX.md into this empty or new folder")
    ca.set_defaults(func=cmd_cards)
    s = sub.add_parser("schedule", help="weekly auto-update (Windows task; prints a cron line elsewhere)")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--enable", action="store_true")
    g.add_argument("--disable", action="store_true")
    s.set_defaults(func=cmd_schedule)
    c = sub.add_parser("connectors", help="show optional connectors and whether they are configured "
                       "for this project; installs nothing")
    c.add_argument("--project", help="project folder to check (default: the current folder)")
    c.set_defaults(func=cmd_connectors)
    pr = sub.add_parser("profile", help="show or remove the private field profile")
    pr.add_argument("action", choices=["status", "reset"])
    pr.add_argument("--yes", action="store_true", help="skip the confirmation prompt for reset")
    pr.add_argument("--agent", choices=agents, help="the profile of this agent's install")
    pr.add_argument("--target", help="the profile in this skills folder")
    pr.add_argument("--repo", action="store_true", help="the profile in the repository")
    pr.set_defaults(func=cmd_profile)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
