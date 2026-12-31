"""Offline tests for skills/acct-literature-searcher/scripts/open_version.py.

The HTTP layer is replaced by a fake transport, so no request leaves the
machine. Run from the repository root:

    python -m unittest discover -s tests
"""
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import urllib.parse
import urllib.request
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "acct-literature-searcher" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import open_version as ov  # noqa: E402
import open_version_core as core  # noqa: E402
import open_version_net as net  # noqa: E402

JAE_DOI = "10.1016/j.jacceco.2026.101970"
AUTHORS = [{"given": "Ann", "family": "Lee"}, {"given": "Bo", "family": "Chen"},
           {"given": "Cy", "family": "Diaz"}]


def jraw(obj, status=200, headers=None):
    h = {"Content-Type": "application/json"}
    h.update(headers or {})
    return net.Raw(status, h, json.dumps(obj).encode("utf-8"))


def status(code, headers=None, body=b""):
    return net.Raw(code, headers or {}, body)


class FakeHTTP(object):
    """Ordered (substring, response) routes; a list response is consumed in turn."""

    def __init__(self, routes, default=None):
        self.routes = routes
        self.default = default or status(404)
        self.calls = []

    def __call__(self, url, accept):
        self.calls.append(url)
        for key, resp in self.routes:
            if key in url:
                if isinstance(resp, list):
                    return resp.pop(0) if len(resp) > 1 else resp[0]
                return resp
        return self.default

    def hosts(self):
        return set(urllib.parse.urlsplit(u).hostname for u in self.calls)


def run(args, fake):
    out, err = io.StringIO(), io.StringIO()
    code = ov.main(args, transport=fake, stdout=out, stderr=err, sleep=lambda s: None)
    return code, out.getvalue(), err.getvalue()


def run_json(args, fake):
    code, out, err = run(list(args) + ["--json"], fake)
    return code, json.loads(out), err


def cr_work(**kw):
    msg = {"DOI": JAE_DOI, "type": "journal-article", "title": ["Generative AI for Analysts"],
           "author": AUTHORS, "container-title": ["Journal of Accounting and Economics"],
           "published": {"date-parts": [[2026, 6]]}, "created": {"date-parts": [[2026, 5, 2]]}}
    msg.update(kw)
    return {"status": "ok", "message-type": "work", "message": msg}


def cr_list(items):
    return {"status": "ok", "message": {"items": items}}


SSRN_ITEM = {"DOI": "10.2139/ssrn.7772058", "title": ["Generative AI for Analysts&amp;nbsp;"],
             "author": AUTHORS, "type": "posted-content", "created": {"date-parts": [[2025, 7, 10]]}}

ATOM = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/2512.19705v2</id>
    <updated>2026-02-01T00:00:00Z</updated>
    <published>2025-12-20T00:00:00Z</published>
    <title>Generative AI for Analysts</title>
    <summary>An abstract.</summary>
    <author><name>Ann Lee</name></author>
    <link href="http://arxiv.org/abs/2512.19705v2" rel="alternate" type="text/html"/>
    <link title="pdf" href="http://arxiv.org/pdf/2512.19705v2" rel="related" type="application/pdf"/>
  </entry>
</feed>"""


class Normalization(unittest.TestCase):
    def test_double_encoded_nbsp(self):
        self.assertEqual(core.norm_title("Generative AI for Analysts&amp;nbsp;"), "generative ai for analysts")
        self.assertTrue(core.titles_match("Generative AI&amp;nbsp;for Analysts", "generative ai for  analysts"))

    def test_markup_nfkc_casefold(self):
        self.assertEqual(core.norm_title("<i>Straße</i> ＡＢ"), "strasse ab")

    def test_chinese_titles_keep_letters_and_do_not_match(self):
        a, b = "公司治理与盈余管理", "机器学习在审计中的应用"
        self.assertTrue(core.norm_title(a))
        self.assertFalse(core.titles_match(a, b))
        self.assertTrue(core.titles_match(a, a))

    def test_empty_titles_never_match(self):
        self.assertFalse(core.titles_match("", ""))
        self.assertFalse(core.titles_match("!!!", "???"))
        self.assertFalse(core.titles_match(None, None))

    def test_doi_wrappers(self):
        self.assertEqual(core.clean_doi("https://doi.org/10.1016/J.JACCECO.2026.101970"),
                         "10.1016/J.JACCECO.2026.101970")
        self.assertEqual(core.clean_doi("doi:10.2139/ssrn.123"), "10.2139/ssrn.123")
        self.assertEqual(core.clean_doi("http://dx.doi.org/10.1111/1475-679x.70044"), "10.1111/1475-679x.70044")
        self.assertIsNone(core.clean_doi("not a doi"))
        self.assertEqual(core.canonical_doi_id("10.1016/J.X"), "doi:10.1016/j.x")
        self.assertEqual(core.canonical_doi_id("10.48550/arXiv.2512.19705"), "arxiv:2512.19705")

    def test_ids_from_urls(self):
        self.assertEqual(core.id_from_url("https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7772058"),
                         "doi:10.2139/ssrn.7772058")
        self.assertEqual(core.id_from_url("https://arxiv.org/pdf/2512.19705v2"), "arxiv:2512.19705")
        self.assertEqual(core.id_from_url("https://doi.org/10.2139/SSRN.5"), "doi:10.2139/ssrn.5")


class ProviderFailures(unittest.TestCase):
    def test_openalex_429_crossref_success(self):
        fake = FakeHTTP([
            ("api.openalex.org", status(429, {"Retry-After": "30"})),
            ("api.crossref.org/prefixes/10.2139", jraw(cr_list([SSRN_ITEM]))),
            ("api.crossref.org/works/", jraw(cr_work())),
            ("api.openaire.eu", jraw({"results": []})),
        ])
        code, res, err = run_json(["--doi", "https://doi.org/" + JAE_DOI], fake)
        self.assertEqual(code, 0)
        self.assertEqual(res["outcome"], "partial")
        states = {(a["provider"], a["purpose"]): (a["http_status"], a["state"]) for a in res["attempts"]}
        self.assertEqual(states[("openalex", "work by DOI")], (429, "rate_limited"))
        self.assertEqual(states[("crossref", "work by DOI")], (200, "metadata"))
        work = res["works"][0]
        self.assertEqual(work["match"], "doi")
        self.assertEqual(work["work_id"], "doi:" + JAE_DOI)
        ssrn = [v for v in work["versions"] if v["version_id"] == "doi:10.2139/ssrn.7772058"]
        self.assertEqual(len(ssrn), 1, "the &amp;nbsp; SSRN title must join the work")
        self.assertIn("normalized title + 3 matching author surnames", ssrn[0]["match_basis"])
        self.assertEqual(ssrn[0]["landing_url"],
                         "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7772058")
        self.assertIn("rate_limited", err)
        self.assertTrue(any("NOT evidence" in n for n in res["notes"]))

    def test_both_503_exit_3(self):
        fake = FakeHTTP([], default=status(503))
        code, out, err = run(["--doi", JAE_DOI], fake)
        self.assertEqual(code, 3)
        self.assertIn("outcome: failed", out)
        self.assertIn("NOT evidence", out)
        # one bounded retry each for Crossref and OpenAlex
        self.assertEqual(sum("api.crossref.org/works/" in u for u in fake.calls), 2)
        self.assertEqual(sum("api.openalex.org" in u for u in fake.calls), 2)

    def test_crossref_503_openalex_success(self):
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI,
              "title": "Generative AI for Analysts", "authorships": [], "locations": []}
        fake = FakeHTTP([("api.openalex.org", jraw(oa))], default=status(503))
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        self.assertEqual(code, 0)
        self.assertEqual(res["outcome"], "partial")
        self.assertEqual(res["works"][0]["work_id"], "doi:" + JAE_DOI)

    def test_timeout_then_success_is_one_retry(self):
        fake = FakeHTTP([("api.crossref.org/works/", [net.Raw(error="timeout"), jraw(cr_work())]),
                         ("api.crossref.org/prefixes", jraw(cr_list([]))),
                         ("api.openalex.org", status(404))],
                        default=jraw({"results": []}))
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        cr = [a for a in res["attempts"] if a["purpose"] == "work by DOI" and a["provider"] == "crossref"]
        self.assertEqual([a["state"] for a in cr], ["timeout", "metadata"])
        self.assertTrue(cr[0].get("retried"))
        self.assertTrue(cr[1].get("retry"))
        self.assertEqual((code, res["outcome"]), (0, "complete"), "a recovered retry is not a failure")

    def test_states_for_status_codes(self):
        for code_, state in ((401, "auth_required"), (403, "blocked"), (404, "missing"), (410, "missing"),
                             (429, "rate_limited"), (500, "server_error"), (400, "http_error")):
            att, _ = net.classify({}, status(code_), "json")
            self.assertEqual(att["state"], state, code_)
        att, _ = net.classify({}, net.Raw(202, {"Content-Type": "text/html"}, b"<html>captcha</html>"), "json")
        self.assertEqual(att["state"], "blocked")
        att, _ = net.classify({}, net.Raw(200, {"Content-Type": "text/html"}, b"<html>hi</html>"), "json")
        self.assertEqual(att["state"], "invalid_response")
        att, _ = net.classify({}, net.Raw(200, {}, b"{not json"), "json")
        self.assertEqual(att["state"], "invalid_response")

    def test_429_pauses_provider_without_long_sleep(self):
        fake = FakeHTTP([("api.crossref.org", status(429, {"Retry-After": "120"}))])
        slept = []
        c = net.Client(transport=fake, sleep=slept.append, now=lambda: 0.0)
        c.get("crossref", "a", "https://api.crossref.org/works/10.1/a")
        att, _ = c.get("crossref_ssrn", "b", "https://api.crossref.org/prefixes/10.2139/works?x")
        self.assertEqual(len(fake.calls), 1, "paused provider must not be called again")
        self.assertEqual(att["state"], "rate_limited")
        self.assertIn("paused", att["note"])
        self.assertEqual(slept, [])

    def test_tls_failure_not_retried(self):
        fake = FakeHTTP([("export.arxiv.org", net.Raw(error="tls", detail="CERTIFICATE_VERIFY_FAILED"))])
        c = net.Client(transport=fake, sleep=lambda s: None)
        att, _ = c.get("arxiv", "a", "https://export.arxiv.org/api/query?id_list=1", "xml")
        self.assertEqual((att["state"], len(fake.calls)), ("tls_error", 1))

    def test_short_retry_after_is_honoured_once(self):
        fake = FakeHTTP([("api.crossref.org", [status(429, {"Retry-After": "2"}), jraw(cr_work())])])
        slept = []
        c = net.Client(transport=fake, sleep=slept.append)
        att, payload = c.get("crossref", "a", "https://api.crossref.org/works/10.1/a")
        self.assertEqual(slept, [2])
        self.assertEqual(att["state"], "ok")
        self.assertIsNotNone(payload)


class MalformedResponses(unittest.TestCase):
    def test_null_author_and_locations_missing_created(self):
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI, "title": None,
              "display_name": "Generative AI for Analysts", "authorships": [{"author": None}, None],
              "locations": None, "open_access": None, "abstract_inverted_index": None}
        msg = cr_work(author=None)["message"]
        del msg["created"]
        fake = FakeHTTP([
            ("api.openalex.org", jraw(oa)),
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.crossref.org/works/", jraw({"status": "ok", "message": msg})),
            ("api.openaire.eu", jraw({"results": None})),
        ])
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        self.assertEqual(code, 0)
        work = res["works"][0]
        v = [v for v in work["versions"] if v["version_id"] == "doi:" + JAE_DOI][0]
        self.assertIsNone(v["dates"]["crossref"]["record_created"])
        self.assertIsNone(v["dates"]["crossref"]["posted"], "posting date is never inferred")
        self.assertEqual(v["dates"]["crossref"]["issued"], "2026-06")
        self.assertEqual(set(v["providers"]), {"crossref", "openalex"})
        openaire = [a for a in res["attempts"] if a["provider"] == "openaire"][0]
        self.assertEqual(openaire["state"], "invalid_response")

    def test_list_instead_of_work(self):
        oa_list = [{"id": "https://openalex.org/W1", "title": "Generative AI for Analysts"}]
        bad_item_list = cr_list([["not", "a", "work"], None, SSRN_ITEM])
        fake = FakeHTTP([
            ("api.openalex.org", jraw(oa_list)),
            ("api.crossref.org/prefixes", jraw(bad_item_list)),
            ("api.crossref.org/works/", jraw(cr_work())),
        ], default=jraw({"results": []}))
        code, res, err = run_json(["--doi", JAE_DOI], fake)
        self.assertEqual(code, 0)
        self.assertEqual(res["outcome"], "partial")
        oa = [a for a in res["attempts"] if a["provider"] == "openalex"][0]
        self.assertEqual(oa["state"], "invalid_response")
        ssrn = [a for a in res["attempts"] if a["provider"] == "crossref_ssrn"][0]
        self.assertEqual(ssrn["state"], "metadata")
        self.assertEqual(ssrn["rejected_records"], 2)
        ids = [v["version_id"] for v in res["works"][0]["versions"]]
        self.assertIn("doi:10.2139/ssrn.7772058", ids)
        self.assertIn("invalid_response", err)

    def test_all_malformed_list_is_invalid_not_no_match(self):
        no_doi = [{"title": ["Audit Quality"]}, {"title": ["Audit quality and fees"], "DOI": None}]
        fake = FakeHTTP([
            ("api.openalex.org", jraw({"results": []})),
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.crossref.org/works", jraw(cr_list(no_doi))),
        ])
        code, res, err = run_json(["--title", "Audit Quality"], fake)
        cr = [a for a in res["attempts"] if a["provider"] == "crossref" and a["purpose"] == "title search"][0]
        self.assertEqual(cr["state"], "invalid_response")
        self.assertEqual(cr["rejected_records"], 2)
        self.assertNotIn(res["outcome"], ("complete", "no_match"))
        self.assertEqual((code, res["outcome"]), (3, "incomplete"))
        self.assertTrue(any("NOT evidence" in n for n in res["notes"]))
        self.assertIn("malformed", err)

    def test_mixed_list_keeps_valid_records(self):
        items = [{"title": ["Audit Quality"]}, "junk",
                 {"DOI": "10.9999/a", "title": ["Audit Quality"], "author": [{"family": "Smith"}]}]
        fake = FakeHTTP([
            ("api.openalex.org", jraw({"results": []})),
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.crossref.org/works", jraw(cr_list(items))),
        ])
        code, res, _ = run_json(["--title", "Audit Quality"], fake)
        cr = [a for a in res["attempts"] if a["provider"] == "crossref" and a["purpose"] == "title search"][0]
        self.assertEqual((cr["state"], cr["records"], cr["rejected_records"]), ("metadata", 1, 2))
        self.assertEqual((code, res["outcome"]), (0, "complete"))
        self.assertEqual(res["works"][0]["work_id"], "doi:10.9999/a")

    def test_openaire_only_non_matching_pids_is_no_match(self):
        other = {"id": "x", "pids": [{"scheme": "doi", "value": "10.9999/other"}]}
        fake = FakeHTTP([("api.openaire.eu", jraw({"results": [other]})),
                         ("api.crossref.org/prefixes", jraw(cr_list([]))),
                         ("api.crossref.org/works/", jraw(cr_work())),
                         ("api.openalex.org", status(404))])
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        oa = [a for a in res["attempts"] if a["provider"] == "openaire"][0]
        self.assertEqual((oa["state"], oa["unmatched_records"]), ("no_match", 1))
        self.assertEqual((code, res["outcome"]), (0, "complete"))

    def test_crossref_message_is_list(self):
        fake = FakeHTTP([("api.crossref.org/works/", jraw({"status": "ok", "message": [1, 2]}))],
                        default=status(404))
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        cr = [a for a in res["attempts"] if a["provider"] == "crossref"][0]
        self.assertEqual(cr["state"], "invalid_response")
        self.assertEqual(code, 3)
        self.assertEqual(res["outcome"], "incomplete")

    def test_arxiv_error_entry_and_bad_xml(self):
        recs, rejected, unmatched = core.parse_arxiv(ATOM)
        self.assertEqual((len(recs), rejected, unmatched), (1, 0, 0))
        err_feed = (b'<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
                    b'<id>http://arxiv.org/api/errors#incorrect_id_format</id><title>Error</title></entry></feed>')
        self.assertEqual(core.parse_arxiv(err_feed)[1:], (0, 1), "an error entry is a non-match, not malformed")
        v = recs[0].versions[0]
        self.assertEqual(v["pdf_url"], "https://arxiv.org/pdf/2512.19705v2")
        self.assertEqual(v["version_label"], "v2")
        self.assertEqual(v["dates"]["arxiv"]["first_submitted"], "2025-12-20")
        with self.assertRaises(core.InvalidEnvelope):
            core.parse_arxiv(b"<!DOCTYPE x [<!ENTITY a 'b'>]><feed/>")
        with self.assertRaises(core.InvalidEnvelope):
            core.parse_arxiv(b"not xml")


class VersionsAndMatching(unittest.TestCase):
    def test_pdf_and_landing_both_kept(self):
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI,
              "title": "Generative AI for Analysts",
              "authorships": [{"author": {"display_name": "Ann Lee"}}],
              "locations": [{"landing_page_url": "https://repo.example.org/id/eprint/4619/",
                             "pdf_url": "https://repo.example.org/4619/1/preproof.pdf",
                             "is_oa": True, "version": "acceptedVersion",
                             "source": {"display_name": "Example repository"}}]}
        fake = FakeHTTP([("api.openalex.org", jraw(oa))], default=jraw({"results": []}))
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        repo = [v for w in res["works"] for v in w["versions"] if v["version_id"].startswith("url:")][0]
        self.assertEqual(repo["landing_url"], "https://repo.example.org/id/eprint/4619/")
        self.assertEqual(repo["pdf_url"], "https://repo.example.org/4619/1/preproof.pdf")
        self.assertEqual(repo["access"], "open")
        self.assertEqual(repo["version_label"], "acceptedVersion")
        self.assertFalse(repo["access_verified"])
        code, out, _ = run(["--doi", JAE_DOI], FakeHTTP([("api.openalex.org", jraw(oa))],
                                                       default=jraw({"results": []})))
        self.assertIn("landing: https://repo.example.org/id/eprint/4619/", out)
        self.assertIn("pdf:     https://repo.example.org/4619/1/preproof.pdf", out)

    def test_two_chinese_titles_do_not_match(self):
        query = "公司治理与盈余管理"
        other = {"DOI": "10.9999/cn.1", "title": ["机器学习在审计中的应用"],
                 "author": [{"family": "张", "given": "三"}]}
        fake = FakeHTTP([
            ("api.openalex.org", jraw({"results": []})),
            ("api.crossref.org", jraw(cr_list([other]))),
        ])
        code, res, _ = run_json(["--title", query], fake)
        self.assertEqual(code, 0)
        self.assertEqual(res["outcome"], "no_match")
        self.assertEqual(res["works"], [])
        self.assertGreaterEqual(res["rejected_candidates"], 1)

    def test_same_title_different_authors_kept_separate(self):
        a = {"DOI": "10.9999/a", "title": ["Audit Quality"], "author": [{"family": "Smith"}]}
        b = {"DOI": "10.9999/b", "title": ["Audit quality"], "author": [{"family": "Jones"}]}
        fake = FakeHTTP([("api.openalex.org", jraw({"results": []})),
                         ("api.crossref.org/prefixes", jraw(cr_list([]))),
                         ("api.crossref.org/works", jraw(cr_list([a, b])))])
        code, res, _ = run_json(["--title", "Audit Quality"], fake)
        self.assertEqual(len(res["works"]), 2)
        self.assertTrue(all(w["ambiguous"] for w in res["works"]))

    def test_follow_ssrn_relation_and_arxiv_location(self):
        work = cr_work(relation={"has-preprint": [{"id-type": "doi", "id": "10.2139/ssrn.555"}]})
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI,
              "title": "Generative AI for Analysts", "authorships": [{"author": {"display_name": "Ann Lee"}}],
              "locations": [{"landing_page_url": "https://arxiv.org/abs/2512.19705", "is_oa": True,
                             "source": {"display_name": "arXiv"}},
                            {"landing_page_url": "https://www.sec.gov/Archives/x.htm", "is_oa": True}]}
        ssrn = {"status": "ok", "message": {"DOI": "10.2139/ssrn.555", "title": ["An earlier title"],
                                            "author": AUTHORS}}
        fake = FakeHTTP([
            ("api.crossref.org/works/10.2139/ssrn.555", jraw(ssrn)),
            ("api.crossref.org/works/", jraw(work)),
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.openalex.org", jraw(oa)),
            ("export.arxiv.org", net.Raw(200, {"Content-Type": "application/atom+xml"}, ATOM)),
        ], default=jraw({"results": []}))
        code, res, _ = run_json(["--doi", JAE_DOI], fake)
        self.assertEqual(code, 0)
        self.assertTrue(any("works/10.2139/ssrn.555" in u for u in fake.calls))
        self.assertTrue(any("export.arxiv.org/api/query?id_list=2512.19705" in u for u in fake.calls))
        vids = {v["version_id"]: v for v in res["works"][0]["versions"]}
        self.assertIn("doi:10.2139/ssrn.555", vids)
        self.assertEqual(vids["arxiv:2512.19705v2"]["pdf_url"], "https://arxiv.org/pdf/2512.19705v2")
        self.assertEqual(vids["arxiv:2512.19705v2"]["providers"], ["arxiv"])
        # OpenAlex's revision-less location stays its own "revision unspecified" version
        self.assertEqual(vids["arxiv:2512.19705"]["providers"], ["openalex"])
        self.assertEqual(vids["arxiv:2512.19705"]["kind"], "arXiv preprint (revision unspecified)")
        self.assertEqual(len(res["works"]), 1)
        self.assertTrue(fake.hosts() <= net.VETTED_HOSTS, fake.hosts())

    def test_product_level_abstract_not_given_to_a_version(self):
        product = {"id": "oa1", "mainTitle": "Generative AI for Analysts",
                   "pids": [{"scheme": "doi", "value": JAE_DOI}],
                   "descriptions": ["Product-level abstract."],
                   "instances": [
                       {"urls": ["https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7772058"],
                        "type": "Preprint", "accessRight": {"label": "OPEN"}},
                       {"urls": ["https://doi.org/" + JAE_DOI], "type": "Article",
                        "pids": [{"scheme": "doi", "value": JAE_DOI}], "accessRight": {"label": "CLOSED"}}]}
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI,
              "title": "Generative AI for Analysts", "abstract_inverted_index": {"Merged": [0], "abstract": [1]},
              "locations": [{"landing_page_url": "https://ssrn.com/abstract=7772058", "is_oa": True}]}
        fake = FakeHTTP([
            ("api.openaire.eu", jraw({"results": [product]})),
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.crossref.org/works/", jraw(cr_work())),
            ("api.openalex.org", jraw(oa)),
        ], default=status(404))
        code, res, _ = run_json(["--doi", JAE_DOI, "--abstract"], fake)
        self.assertEqual(code, 0)
        work = res["works"][0]
        vids = [v["version_id"] for v in work["versions"]]
        self.assertIn("doi:" + JAE_DOI, vids)
        self.assertIn("doi:10.2139/ssrn.7772058", vids)
        for v in work["versions"]:
            self.assertNotIn("openaire", v["abstract_available_from"], v["version_id"])
            self.assertNotIn("openalex", v["abstract_available_from"], v["version_id"])
            self.assertNotIn("openaire", v.get("abstracts", {}))
        wa = {a["provider"]: a for a in work["work_abstracts"]}
        self.assertEqual(wa["openaire"]["scope"], "product level, version not identified")
        self.assertEqual(wa["openaire"]["text"], "Product-level abstract.")
        self.assertEqual(wa["openalex"]["scope"], "work level, version not identified")
        code, out, _ = run(["--doi", JAE_DOI], FakeHTTP([("api.openaire.eu", jraw({"results": [product]}))],
                                                        default=status(404)))
        self.assertIn("work-level abstract from openaire (product level, version not identified)", out)
        self.assertNotIn("Product-level abstract.", out, "text only with --abstract")

    def test_arxiv_revisions_stay_separate_versions(self):
        self.assertEqual(core.version_key_from_url("https://arxiv.org/pdf/2512.19705v1.pdf"), "arxiv:2512.19705v1")
        self.assertEqual(core.version_key_from_url("https://arxiv.org/abs/2512.19705"), "arxiv:2512.19705")
        self.assertEqual(core.work_key("arxiv:2512.19705v2"), "arxiv:2512.19705")
        oa = {"id": "https://openalex.org/W1", "doi": "https://doi.org/" + JAE_DOI,
              "title": "Generative AI for Analysts", "authorships": [{"author": {"display_name": "Ann Lee"}}],
              "locations": [
                  {"landing_page_url": "https://arxiv.org/abs/2512.19705v1",
                   "pdf_url": "https://arxiv.org/pdf/2512.19705v1", "is_oa": True},
                  {"landing_page_url": "https://arxiv.org/abs/2512.19705", "is_oa": True},
                  {"landing_page_url": "https://arxiv.org/abs/2512.19705",
                   "pdf_url": "https://arxiv.org/pdf/2512.19705v3", "is_oa": True}]}
        fake = FakeHTTP([
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.crossref.org/works/", jraw(cr_work())),
            ("api.openalex.org", jraw(oa)),
            ("export.arxiv.org", net.Raw(200, {"Content-Type": "application/atom+xml"}, ATOM)),
        ], default=jraw({"results": []}))
        code, res, _ = run_json(["--doi", JAE_DOI, "--abstract"], fake)
        self.assertEqual(code, 0)
        self.assertEqual(len(res["works"]), 1, "all revisions belong to one work")
        vids = {v["version_id"]: v for v in res["works"][0]["versions"]}
        v1, v2, v3 = vids["arxiv:2512.19705v1"], vids["arxiv:2512.19705v2"], vids["arxiv:2512.19705v3"]
        unspecified = vids["arxiv:2512.19705"]
        self.assertEqual(v1["pdf_url"], "https://arxiv.org/pdf/2512.19705v1")
        self.assertEqual(v1["providers"], ["openalex"])
        self.assertEqual(v1["dates"], {}, "v1 must not take the v2 dates")
        self.assertNotIn("arxiv", v1.get("abstracts", {}), "v1 must not take the v2 abstract")
        self.assertEqual(v2["pdf_url"], "https://arxiv.org/pdf/2512.19705v2")
        self.assertEqual((v2["providers"], v2["version_label"]), (["arxiv"], "v2"))
        self.assertIn("arxiv", v2["abstracts"])
        self.assertEqual(v3["pdf_url"], "https://arxiv.org/pdf/2512.19705v3")
        self.assertIsNone(v3["landing_url"])
        self.assertEqual(unspecified["landing_url"], "https://arxiv.org/abs/2512.19705")
        self.assertIsNone(unspecified["pdf_url"])
        self.assertEqual(unspecified["kind"], "arXiv preprint (revision unspecified)")

    def test_openaire_pid_must_match(self):
        good = {"id": "oa1", "mainTitle": "T", "pids": [{"scheme": "doi", "value": JAE_DOI.upper()}],
                "instances": [{"urls": ["https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7"],
                               "accessRight": {"label": "OPEN"}}]}
        wrong = {"id": "oa2", "mainTitle": "T", "pids": [{"scheme": "handle", "value": JAE_DOI}]}
        recs, rejected, unmatched = core.parse_openaire({"results": [good, wrong, None]}, "doi:" + JAE_DOI)
        self.assertEqual((len(recs), rejected, unmatched), (1, 1, 1))
        self.assertEqual(recs[0].versions[0]["version_id"], "doi:10.2139/ssrn.7")
        self.assertEqual(recs[0].versions[0]["access"], "open")


CAR_DOI = "10.1111/1911-3846.99001"      # invented identifiers for an invented two-version work
WP_DOI = "10.2139/ssrn.4440001"
CAR_TITLE = "Do Expanded Audit Reports Raise Fees?"
WP_TITLE = "Expanded Audit Reports and Audit Fees: Early Evidence"


def two_version_routes(relation=True):
    """One work held as a journal article and an SSRN paper under another title.
    OpenAlex files both under the journal DOI, as it does for merged works."""
    journal = {"DOI": CAR_DOI, "type": "journal-article", "title": [CAR_TITLE], "author": AUTHORS,
               "container-title": ["Contemporary Accounting Research"],
               "published": {"date-parts": [[2025, 1]]}}
    wp = {"DOI": WP_DOI, "type": "posted-content", "title": [WP_TITLE], "author": AUTHORS,
          "created": {"date-parts": [[2021, 3, 20]]}}
    if relation:
        journal["relation"] = {"has-preprint": [{"id-type": "doi", "id": WP_DOI}]}
        wp["relation"] = {"is-preprint-of": [{"id-type": "doi", "id": CAR_DOI}]}
    oa = {"id": "https://openalex.org/W4400000001", "doi": "https://doi.org/" + CAR_DOI,
          "title": CAR_TITLE.upper(), "publication_year": 2025,
          "authorships": [{"author": {"display_name": "Ann Lee"}}],
          "locations": [{"landing_page_url": "https://doi.org/" + CAR_DOI, "is_oa": False,
                         "version": "publishedVersion"},
                        {"landing_page_url": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4440001",
                         "is_oa": True, "version": "submittedVersion"}]}
    return [
        ("api.crossref.org/prefixes", jraw(cr_list([]))),
        ("api.crossref.org/works/" + CAR_DOI, jraw({"status": "ok", "message": journal})),
        ("api.crossref.org/works/" + WP_DOI, jraw({"status": "ok", "message": wp})),
        ("api.openalex.org", jraw(oa)),
        ("api.openaire.eu", jraw({"results": []})),
    ]


class StableWorkIdentity(unittest.TestCase):
    def resolve(self, doi, relation=True):
        fake = FakeHTTP(two_version_routes(relation))
        code, res, _ = run_json(["--doi", doi], fake)
        self.assertEqual((code, res["outcome"]), (0, "complete"), res["attempts"])
        self.assertEqual(len(res["works"]), 1)
        self.assertTrue(fake.hosts() <= net.VETTED_HOSTS, fake.hosts())
        return res, fake

    def test_same_identity_from_either_doi(self):
        for relation in (True, False):  # with and without Crossref's own version links
            a, _ = self.resolve(CAR_DOI, relation)
            b, fake = self.resolve(WP_DOI, relation)
            wa, wb = a["works"][0], b["works"][0]
            expected = ["doi:" + CAR_DOI, "doi:" + WP_DOI, "openalex:W4400000001"]
            self.assertEqual(wa["ids"], expected)
            self.assertEqual(wb["ids"], expected)
            self.assertEqual(wa["work_id"], "doi:" + CAR_DOI, "the published DOI is the work id")
            self.assertEqual(wb["work_id"], wa["work_id"])
            self.assertEqual(wa["canonical_title"], CAR_TITLE)
            self.assertEqual(wb["canonical_title"], wa["canonical_title"])
            self.assertEqual((wb["title"], wb["year"]), (wa["title"], wa["year"]))
            self.assertEqual(a["query"]["doi"], CAR_DOI)
            self.assertEqual(b["query"]["doi"], WP_DOI, "query keeps what was asked")
            self.assertTrue(core.same_work(wa["ids"], wb["ids"]))
            self.assertTrue(any("works/" + CAR_DOI in u for u in fake.calls),
                            "the linked published DOI is fetched when the lookup starts from SSRN")

    def test_text_output_lists_all_identifiers_on_one_line(self):
        code, out, _ = run(["--doi", WP_DOI], FakeHTTP(two_version_routes()))
        self.assertEqual(code, 0)
        self.assertIn("  id: doi:" + CAR_DOI + "\n", out)
        self.assertIn("  ids: doi:%s, doi:%s, openalex:W4400000001\n" % (CAR_DOI, WP_DOI), out)
        self.assertIn("open_version: doi " + WP_DOI, out)

    def test_arxiv_doi_query_still_asks_the_arxiv_api(self):
        dc = {"data": {"id": "10.48550/arxiv.2512.19705", "attributes": {
            "doi": "10.48550/arXiv.2512.19705", "titles": [{"title": "Generative AI for Analysts"}],
            "creators": [{"name": "Lee, Ann", "familyName": "Lee"}], "publicationYear": 2025}}}
        fake = FakeHTTP([
            ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ("api.datacite.org", jraw(dc)),
            ("export.arxiv.org", net.Raw(200, {"Content-Type": "application/atom+xml"}, ATOM)),
            ("api.openaire.eu", jraw({"results": []})),
        ], default=status(404))
        code, res, _ = run_json(["--doi", "10.48550/arXiv.2512.19705", "--abstract"], fake)
        self.assertEqual(code, 0)
        self.assertEqual(sum("export.arxiv.org/api/query?id_list=2512.19705" in u for u in fake.calls), 1)
        self.assertEqual(len(res["works"]), 1)
        v2 = {v["version_id"]: v for v in res["works"][0]["versions"]}["arxiv:2512.19705v2"]
        self.assertEqual(v2["pdf_url"], "https://arxiv.org/pdf/2512.19705v2")
        self.assertEqual(v2["dates"]["arxiv"]["first_submitted"], "2025-12-20")
        self.assertIn("arxiv", v2["abstracts"])

    def test_arxiv_doi_known_only_to_arxiv(self):
        for query in ("10.48550/arXiv.2512.19705", "https://doi.org/10.48550/arXiv.2512.19705"):
            fake = FakeHTTP([
                ("export.arxiv.org", net.Raw(200, {"Content-Type": "application/atom+xml"}, ATOM)),
                ("api.openaire.eu", jraw({"results": []})),
                ("api.crossref.org/prefixes", jraw(cr_list([]))),
            ], default=status(404))  # Crossref, OpenAlex and DataCite do not hold the DOI
            code, res, _ = run_json(["--doi", query], fake)
            self.assertEqual((code, res["outcome"]), (0, "complete"), res["attempts"])
            self.assertEqual(sum("export.arxiv.org" in u for u in fake.calls), 1)
            work = res["works"][0]
            self.assertEqual((work["match"], work["work_id"]), ("doi", "arxiv:2512.19705"))
            self.assertEqual(work["canonical_title"], "Generative AI for Analysts")
            self.assertIn("arxiv:2512.19705v2", [v["version_id"] for v in work["versions"]])

    def test_preprint_type_from_a_later_provider_still_counts(self):
        # A preprint DOI outside the built-in prefix list, sorting before the journal DOI.
        # OpenAlex lists it as a generic location; only Crossref says 'posted-content'.
        pre = "10.1000/preprint.1"
        journal = {"DOI": CAR_DOI, "type": "journal-article", "title": [CAR_TITLE], "author": AUTHORS,
                   "published": {"date-parts": [[2025, 1]]}}
        posted = {"DOI": pre, "type": "posted-content", "title": [WP_TITLE], "author": AUTHORS}
        oa = {"id": "https://openalex.org/W4400000001", "doi": "https://doi.org/" + CAR_DOI,
              "title": CAR_TITLE, "authorships": [{"author": {"display_name": "Ann Lee"}}],
              "locations": [{"landing_page_url": "https://doi.org/" + pre, "is_oa": True}]}
        results = []
        for start in (CAR_DOI, pre):
            fake = FakeHTTP([
                ("api.crossref.org/prefixes", jraw(cr_list([]))),
                ("api.crossref.org/works/" + CAR_DOI, jraw({"status": "ok", "message": journal})),
                ("api.crossref.org/works/" + pre, jraw({"status": "ok", "message": posted})),
                ("api.openalex.org", jraw(oa)),
                ("api.openaire.eu", jraw({"results": []})),
            ])
            code, res, _ = run_json(["--doi", start], fake)
            self.assertEqual((code, len(res["works"])), (0, 1), res["attempts"])
            results.append(res["works"][0])
        a, b = results
        self.assertEqual(a["work_id"], "doi:" + CAR_DOI, "the posted-content DOI must not outrank the journal")
        self.assertEqual(b["work_id"], a["work_id"])
        self.assertEqual((b["canonical_title"], b["ids"]), (a["canonical_title"], a["ids"]))
        self.assertEqual(a["canonical_title"], CAR_TITLE)

    def test_canonical_id_rule(self):
        ssrn, arx, pub = "doi:10.2139/ssrn.5", "arxiv:2512.19705", "doi:10.1111/1911-3846.99001"
        self.assertEqual(core.canonical_id([ssrn, "openalex:W1", pub, arx]), pub)
        self.assertEqual(core.canonical_id([ssrn, "openalex:W1", arx]), arx, "no published DOI: lowest-sorting")
        self.assertEqual(core.canonical_id(["openalex:W1", ssrn]), ssrn)
        self.assertEqual(core.canonical_id(["doi:10.9999/z", "doi:10.9999/a"]), "doi:10.9999/a")
        self.assertEqual(core.canonical_id(["doi:10.9999/pre", "doi:10.9999/z"],
                                           {"doi:10.9999/pre": ["posted content"]}), "doi:10.9999/z")
        self.assertFalse(core.is_published_doi("doi:10.3386/w31234"))
        self.assertIsNone(core.canonical_id([]))

    def test_same_work(self):
        journal = ["doi:" + CAR_DOI, "openalex:W4400000001"]
        self.assertTrue(core.same_work(journal, ["doi:" + WP_DOI, "openalex:W4400000001"]))
        self.assertFalse(core.same_work(journal, ["doi:" + WP_DOI, "arxiv:2512.19705"]))
        # the forms a ledger may hold are normalized before comparing
        self.assertTrue(core.same_work(["https://doi.org/" + CAR_DOI.upper()], journal))
        self.assertTrue(core.same_work("https://openalex.org/W4400000001", journal))
        self.assertTrue(core.same_work(["ssrn:4440001"], ["https://ssrn.com/abstract=4440001"]))
        self.assertTrue(core.same_work(["arXiv:2512.19705v2"], ["https://arxiv.org/abs/2512.19705"]))
        self.assertTrue(core.same_work(["10.48550/arXiv.2512.19705"], ["2512.19705v1"]))
        self.assertFalse(core.same_work([], journal))
        self.assertFalse(core.same_work([None, ""], [None, ""]))
        self.assertFalse(core.same_work(["Do Expanded Audit Reports Raise Fees?"], ["doi:" + CAR_DOI]))


class OutputAndSafety(unittest.TestCase):
    def test_json_schema_fields(self):
        fake = FakeHTTP([
            ("api.openalex.org", status(429)),
            ("api.crossref.org/prefixes", jraw(cr_list([SSRN_ITEM]))),
            ("api.crossref.org/works/", jraw(cr_work())),
        ], default=jraw({"results": []}))
        out, err = io.StringIO(), io.StringIO()
        code = ov.main(["--doi", JAE_DOI, "--json", "--abstract"], transport=fake, stdout=out, stderr=err,
                       sleep=lambda s: None)
        res = json.loads(out.getvalue())  # a single JSON object, nothing else on stdout
        self.assertEqual(res["schema"], "acct.paper-access/1")
        self.assertIn(res["outcome"], ("complete", "partial", "no_match", "incomplete", "failed"))
        self.assertEqual(res["exit_code"], code)
        for a in res["attempts"]:
            for k in ("provider", "http_status", "state"):
                self.assertIn(k, a)
        self.assertTrue(res["works"])
        for w in res["works"]:
            self.assertIn("work_id", w)
            for v in w["versions"]:
                for k in ("version_id", "match_basis", "landing_url", "pdf_url", "access", "providers"):
                    self.assertIn(k, v)
                self.assertIn("abstracts", v)
                self.assertNotIn("_basis", v)
        self.assertNotIn("verdict", json.dumps(res))
        self.assertTrue(err)  # diagnostics went to stderr

    def test_no_request_to_non_vetted_hosts(self):
        c = net.Client(transport=FakeHTTP([]))
        for url in ("https://www.sec.gov/cgi-bin/browse-edgar", "http://api.crossref.org/works/10.1/x",
                    "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1", "https://127.0.0.1/",
                    "https://user" + "@" + "api.crossref.org/works",  # userinfo; split for check_repo
                    "https://api.crossref.org:8443/works"):
            att, _ = c.get("x", "y", url)
            self.assertEqual(att["state"], "refused", url)
        self.assertEqual(c.transport.calls, [])
        with mock.patch.object(net.OPENER, "open", side_effect=AssertionError("network used")):
            self.assertEqual(net.fetch("https://www.sec.gov/").error, "refused")
            self.assertEqual(net.fetch("http://api.openalex.org/works").error, "refused")

    def test_redirect_to_unvetted_host_refused(self):
        h = net._Redirects()
        req = urllib.request.Request("https://api.crossref.org/works/10.1/x")
        with self.assertRaises(net.RefusedRedirect):
            h.redirect_request(req, None, 302, "Found", {}, "https://evil.example.com/x")
        self.assertEqual(net._Redirects.max_redirections, 3)

    def test_identity_free_user_agent(self):
        self.assertNotIn("@", net.USER_AGENT)
        self.assertTrue(net.USER_AGENT.startswith("acct-skills-open-version/1"))

    def test_invalid_arguments_exit_2(self):
        fake = FakeHTTP([])
        self.assertEqual(run(["--doi", "hello"], fake)[0], 2)
        self.assertEqual(run([], fake)[0], 2)
        self.assertEqual(run(["--title", "!!!"], fake)[0], 2)
        self.assertEqual(run(["--probe", "--doi", JAE_DOI], fake)[0], 2)
        self.assertEqual(fake.calls, [])

    def test_probe(self):
        fake = FakeHTTP([("export.arxiv.org", net.Raw(200, {}, ATOM))], default=jraw({"ok": 1}))
        code, res, _ = run_json(["--probe"], fake)
        self.assertEqual(code, 0)
        self.assertEqual({a["state"] for a in res["attempts"]}, {"reachable"})
        self.assertTrue(fake.hosts() <= net.VETTED_HOSTS)
        code, res, _ = run_json(["--probe"], FakeHTTP([], default=status(503)))
        self.assertEqual(code, 3)

    def test_runs_from_another_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = subprocess.run([sys.executable, str(SCRIPTS / "open_version.py"), "--doi", "not-a-doi"],
                               cwd=tmp, capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=""))
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("not a DOI", p.stderr)


if __name__ == "__main__":
    unittest.main()
