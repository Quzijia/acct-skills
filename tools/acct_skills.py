#!/usr/bin/env python3
"""Install, update and check the ACCT skills for any agent that reads SKILL.md folders.

    python tools/acct_skills.py install --agent claude
    python tools/acct_skills.py install --agent codex
    python tools/acct_skills.py install --target /path/to/agent/skills
    python tools/acct_skills.py update
    python tools/acct_skills.py status
    python tools/acct_skills.py schedule --enable     (weekly auto-update)
    python tools/acct_skills.py schedule --disable

Standard library only. Works on Windows, macOS and Linux.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = [
    "acct-common",
    "acct-idea-optimizer",
    "acct-idea-reviewer",
    "acct-literature-searcher",
    "acct-literature-monitor",
]
# Folders the skills read through relative paths. monitor/ is also written to.
SHARED = ["exemplars", "monitor"]
RECEIPT = REPO / ".acct-install.json"
TASK_NAME = "ACCT Skills Update"


def agent_dir(agent):
    home = Path.home()
    if agent == "claude":
        return home / ".claude" / "skills"
    if agent == "codex":
        return Path(os.environ.get("CODEX_HOME", home / ".codex")) / "skills"
    raise SystemExit("Unknown agent '%s'. Use --target <skills folder> instead." % agent)


def load_receipt():
    if RECEIPT.exists():
        return json.loads(RECEIPT.read_text(encoding="utf-8"))
    return {"installs": []}


def save_receipt(data):
    RECEIPT.write_text(json.dumps(data, indent=2), encoding="utf-8")


def is_link(path):
    if path.is_symlink():
        return True
    try:  # Windows junction
        return bool(os.readlink(path))
    except (OSError, ValueError):
        return False


def remove(path):
    if is_link(path):
        if os.name == "nt":
            os.rmdir(path)  # removes the junction, never its target
        else:
            path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def link(src, dst):
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "mklink", "/J", str(dst), str(src)],
                       check=True, stdout=subprocess.DEVNULL)
    else:
        os.symlink(src, dst, target_is_directory=True)


def copy(src, dst):
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("inbox", "*.pdf", "__pycache__"))


def place(target, mode, names, replace_existing):
    target.mkdir(parents=True, exist_ok=True)
    for name in names:
        src, dst = REPO / name, target / name
        if not src.is_dir():
            raise SystemExit("Missing folder in repository: %s" % src)
        if dst.exists() or is_link(dst):
            if is_link(dst) or replace_existing:
                remove(dst)
            else:
                print("  kept    %s (exists and is not a link; use --force to replace)" % dst)
                continue
        (link if mode == "link" else copy)(src, dst)
        print("  %-7s %s" % (mode, dst))


def cmd_install(args):
    if bool(args.agent) == bool(args.target):
        raise SystemExit("Give exactly one of --agent or --target.")
    target = Path(args.target).expanduser().resolve() if args.target else agent_dir(args.agent)
    print("Installing into %s" % target)
    place(target, args.mode, SKILLS + SHARED, args.force)
    data = load_receipt()
    data["installs"] = [i for i in data["installs"] if i["target"] != str(target)]
    data["installs"].append({"target": str(target), "mode": args.mode})
    save_receipt(data)
    if args.mode == "copy":
        print("Note: in copy mode the literature monitor writes its memory to the copy "
              "(%s). Use the default link mode to keep it in the repository." % (target / "monitor"))
    print("Done. Start a new agent session to load the skills.")


def version():
    f = REPO / "VERSION"
    return f.read_text(encoding="utf-8").strip() if f.exists() else "unknown"


def cmd_update(args):
    before = version()
    r = subprocess.run(["git", "-C", str(REPO), "pull", "--ff-only"], capture_output=True, text=True)
    print((r.stdout + r.stderr).strip())
    if r.returncode != 0:
        raise SystemExit("git pull failed; nothing was changed. Resolve it and run update again.")
    print("Version: %s -> %s" % (before, version()))
    for inst in load_receipt()["installs"]:
        target = Path(inst["target"])
        if inst["mode"] == "copy":
            # Refresh skills and exemplars; leave monitor/ alone so its memory survives.
            print("Refreshing copies in %s" % target)
            place(target, "copy", SKILLS + ["exemplars"], True)
        else:
            print("Linked install at %s is already up to date." % target)


def cmd_status(args):
    print("Repository: %s" % REPO)
    print("Version:    %s" % version())
    r = subprocess.run(["git", "-C", str(REPO), "status", "-sb"], capture_output=True, text=True)
    print(r.stdout.strip())
    installs = load_receipt()["installs"]
    if not installs:
        print("No installs recorded. Run: python tools/acct_skills.py install --agent claude")
    for inst in installs:
        target = Path(inst["target"])
        missing = [n for n in SKILLS + SHARED if not (target / n / ".").exists()]
        print("Install: %s (%s) %s" % (target, inst["mode"],
                                       "OK" if not missing else "MISSING " + ", ".join(missing)))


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


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("install", help="link or copy the skills into an agent's skills folder")
    i.add_argument("--agent", choices=["claude", "codex"])
    i.add_argument("--target", help="any agent's skills folder")
    i.add_argument("--mode", choices=["link", "copy"], default="link")
    i.add_argument("--force", action="store_true", help="replace existing non-link folders")
    i.set_defaults(func=cmd_install)
    sub.add_parser("update", help="git pull, then refresh copied installs").set_defaults(func=cmd_update)
    sub.add_parser("status", help="show version and recorded installs").set_defaults(func=cmd_status)
    s = sub.add_parser("schedule", help="weekly auto-update (Windows task; prints a cron line elsewhere)")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--enable", action="store_true")
    g.add_argument("--disable", action="store_true")
    s.set_defaults(func=cmd_schedule)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
