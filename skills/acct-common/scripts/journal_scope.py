#!/usr/bin/env python3
"""Print a publisher's own description of a journal, for the journal lenses.

  python scripts/journal_scope.py            # JAE (default)
  python scripts/journal_scope.py --url <publisher catalogue page>

ScienceDirect, Wiley and the AAA publications site answer automated
requests with a bot check, which this script does not try to pass. For
Elsevier journals the publisher's catalogue page (shop.elsevier.com) carries
the same journal description and answers normally. Standard library only;
nothing about the owner is sent.

The output is the publisher's text: summarise it in your own words in
skills/acct-common/references/journal-lenses.md, with the page and the date.
"""
import argparse
import html
import re
import sys
import urllib.request

JAE = "https://shop.elsevier.com/journals/journal-of-accounting-and-economics/0165-4101"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--url", default=JAE)
    a = ap.parse_args()
    req = urllib.request.Request(a.url, headers={"User-Agent": "acct-skills/journal-scope"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            page = r.read().decode("utf-8", "replace")
    except Exception as e:
        sys.exit(f"Could not read {a.url}: {e}\n"
                 "Open the page in a browser and save its text to work/ instead.")
    m = re.search(r'"description"\s*:\s*"(.{80,4000}?)"', page)
    if not m:
        sys.exit("No journal description found on that page. "
                 "Open it in a browser and save its text to work/ instead.")
    text = html.unescape(m.group(1)).replace("\\n", "\n").replace(" * ", "\n  * ")
    out = f"Source: {a.url}\n\n{text}\n"
    sys.stdout.buffer.write(out.encode("utf-8"))


if __name__ == "__main__":
    main()
