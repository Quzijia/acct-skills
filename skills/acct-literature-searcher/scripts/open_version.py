#!/usr/bin/env python3
"""Find open, readable versions of a paper (SSRN, arXiv, repositories).

Publisher sites refuse automated access, so a published article is matched
to its open versions through public metadata indexes:

  python scripts/open_version.py --doi 10.1111/1475-679x.70044
  python scripts/open_version.py --title "Beyond Old Boys' Clubs"
  python scripts/open_version.py --doi 10.1016/j.jacceco.2026.101970 --json
  python scripts/open_version.py --probe

Sources: Crossref (the DOI record, SSRN records under prefix 10.2139),
OpenAlex (all known locations of a work), OpenAIRE (DOI pid filter) and,
when linked, arXiv and DataCite. Each is asked independently, so one failing
index does not stop the others. Only HTTPS requests to those public APIs are
made; no account, key, e-mail or other identity is sent. Pass public titles
and DOIs only, never an unpublished idea: only the --title you give, or a
title an index holds for the DOI or a linked version of it, is ever searched.

Grouping: records join one work through a shared or explicitly linked
identifier, or an equal normalized title plus a matching author surname.
A similar or same-title record without that confirmation is a separate lead.
Nothing is downloaded or read; links are leads, not reading credit.

Identity: a work's `work_id` and `canonical_title` are the same whichever
version the lookup began from (the published DOI when one is linked, else
the lowest-sorting identifier), and `ids` lists every identifier found
(journal DOI, SSRN DOI, arXiv id, OpenAlex id). `query` shows what was asked.
open_version_core.same_work(ids_a, ids_b) tells whether two saved
identifier sets intersect.

Exit codes: 0 usable result (including partial success) or a completed
search with no match; 2 invalid arguments; 3 all lookups failed, or some
failed and nothing usable was found. A failed lookup is never evidence that
no open version exists, nor that an idea is new.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import open_version_core as core  # noqa: E402
import open_version_net as net  # noqa: E402


def _write(stream, text):
    """UTF-8 on a real console or pipe, whatever the locale; text for StringIO."""
    buf = getattr(stream, "buffer", None)
    if buf is None:
        stream.write(text)
        return
    stream.flush()
    buf.write(text.encode("utf-8"))
    buf.flush()


def _status(a):
    return str(a["http_status"]) if a["http_status"] is not None else "-"


def render_text(res, want_abstract=False):
    q = res["query"]
    out = []
    if q.get("probe"):
        out.append("open_version: provider reachability probe")
    else:
        out.append("open_version: " + "  ".join("%s %s" % (k, v) for k, v in q.items() if v))
    out.append("== Lookups")
    for a in res["attempts"]:
        extra = []
        if a.get("records") is not None:
            extra.append("%d record(s)" % a["records"])
        if a.get("rejected_records"):
            extra.append("%d malformed record(s) skipped" % a["rejected_records"])
        if a.get("retry"):
            extra.append("retry")
        if a.get("note"):
            extra.append(a["note"])
        out.append("  %-13s %-38s %-4s %s%s" % (a["provider"], a["purpose"][:38], _status(a), a["state"],
                                                 "  (" + "; ".join(extra) + ")" if extra else ""))
    labels = {"doi": "matched by DOI", "title": "matched by title",
              "same_title_unlinked": "LEAD: same title, not linked", "similar_title": "LEAD: similar title"}
    for n, w in enumerate(res["works"], 1):
        out.append("== Work %d [%s%s]: %s (%s)" % (n, labels.get(w["match"], w["match"]),
                                                   ", ambiguous" if w["ambiguous"] else "",
                                                   w["title"] or "untitled", w["year"] or "year unknown"))
        out.append("  id: %s" % w["work_id"])
        out.append("  ids: %s" % ", ".join(w["ids"]))
        out.append("  authors: %s" % (", ".join(w["authors"][:8]) or "not listed"))
        if w["match_basis"]:
            out.append("  match: %s" % "; ".join(w["match_basis"]))
        for wa in w.get("work_abstracts", []):
            out.append("  work-level abstract from %s (%s)%s" % (
                wa["provider"], wa["scope"], ": " + wa["text"] if want_abstract and wa.get("text") else ""))
        for v in w["versions"]:
            out.append("  version: %s | %s | %s%s" % (
                v["version_id"], v["kind"] or "kind unknown", v["source"] or "source not named",
                " | " + v["version_label"] if v["version_label"] else ""))
            out.append("    landing: %s" % (v["landing_url"] or "none listed"))
            out.append("    pdf:     %s" % (v["pdf_url"] or "none listed"))
            for u in v["other_urls"]:
                out.append("    also:    %s" % u)
            out.append("    access (as asserted, not checked): %s  [%s]" % (v["access"], ", ".join(
                "%s=%s" % kv for kv in sorted(v["access_by_provider"].items()))))
            dates = []
            for prov, d in sorted(v["dates"].items()):
                parts = ["%s %s" % (k.replace("_", " "), val) for k, val in d.items() if val]
                if parts:
                    dates.append("%s: %s" % (prov, ", ".join(parts)))
            if dates:
                out.append("    dates: %s" % "; ".join(dates))
            out.append("    reported by: %s" % ", ".join(v["providers"]))
            out.append("    abstract available from: %s" % (", ".join(v["abstract_available_from"]) or "none"))
            if want_abstract:
                for prov, text in sorted(v.get("abstracts", {}).items()):
                    out.append("    abstract (%s): %s" % (prov, text))
    if not res["works"] and not q.get("probe"):
        out.append("== No matching record")
    if res.get("rejected_candidates"):
        out.append("(%d unrelated candidate record(s) not shown)" % res["rejected_candidates"])
    out.append("outcome: %s (exit %d)" % (res["outcome"], res["exit_code"]))
    out.extend(res["notes"])
    return "\n".join(out) + "\n"


def main(argv=None, transport=None, stdout=None, stderr=None, sleep=None):
    stdout = stdout if stdout is not None else sys.stdout
    stderr = stderr if stderr is not None else sys.stderr
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--doi", help="DOI, with or without https://doi.org/ or doi:")
    ap.add_argument("--title", help="public title of a paper (never an unpublished idea)")
    ap.add_argument("--abstract", action="store_true", help="include abstracts found")
    ap.add_argument("--json", action="store_true", help="one JSON object (acct.paper-access/1) on stdout")
    ap.add_argument("--probe", action="store_true", help="check which providers answer; no paper lookup")
    a = ap.parse_args(argv)

    def fail(msg):
        _write(stderr, "open_version: error: %s\n" % msg)
        return 2

    if a.probe and (a.doi or a.title):
        return fail("--probe takes no --doi or --title")
    if not (a.probe or a.doi or a.title):
        return fail("give --doi or --title (or --probe)")
    doi = None
    if a.doi:
        doi = core.clean_doi(a.doi)
        if not doi:
            return fail("not a DOI: %r (expected 10.<registrant>/<suffix>)" % a.doi)
    title = core.clean_text(a.title) if a.title else None
    if a.title and not core.norm_title(title):
        return fail("--title has no letters or digits to match on")

    kw = {"transport": transport, "log": lambda m: _write(stderr, m + "\n")}
    if sleep is not None:
        kw["sleep"] = sleep
    client = net.Client(**kw)
    if a.probe:
        res = core.probe(client)
    else:
        res = core.resolve(client, doi=doi, title=title, want_abstract=a.abstract)
        if a.doi and a.doi.strip() != doi:
            res["query"]["doi_input"] = a.doi
    if a.json:
        _write(stdout, json.dumps(res, ensure_ascii=False, indent=2) + "\n")
    else:
        _write(stdout, render_text(res, a.abstract))
    return res["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
