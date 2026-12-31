"""HTTP layer for open_version.py: vetted hosts, limits, retries and pauses.

Every request goes over HTTPS to a fixed list of public metadata hosts. No
account, key, e-mail or other identity is sent; the User-Agent names only
the project. Nothing here downloads a paper. Standard library only.
"""
import email.utils
import http.client
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "acct-skills-open-version/1 (+https://github.com/<owner>/acct-skills)"
VETTED_HOSTS = frozenset([
    "api.crossref.org",
    "api.openalex.org",
    "api.openaire.eu",
    "export.arxiv.org",
    "api.datacite.org",
    "api.opencitations.net",
])
TIMEOUT = 25                      # seconds, per socket operation
MAX_BYTES = 25 * 1024 * 1024      # response cap
MAX_REDIRECTS = 3
MAX_WAIT = 3.0                    # longest Retry-After we sleep through
RETRY_DELAY = 1.0                 # pause before the single retry
DEFAULT_PAUSE = 60                # provider pause after 429 without Retry-After

ACCEPT = {"json": "application/json", "xml": "application/atom+xml, application/xml"}
ANSWERED = frozenset(["ok", "metadata", "no_match", "missing"])
RETRYABLE = frozenset(["timeout", "server_error", "network_error"])
CHALLENGE = re.compile(rb"captcha|challenge|cf-chl|are you a robot|just a moment|access denied", re.I)


def is_vetted(url):
    """True only for https://<vetted host>[:443]/... without credentials."""
    try:
        p = urllib.parse.urlsplit(url)
        port = p.port
    except (ValueError, TypeError, AttributeError):
        return False
    if p.scheme != "https" or p.username or p.password or port not in (None, 443):
        return False
    return (p.hostname or "").lower() in VETTED_HOSTS


class Raw(object):
    """What the transport saw: status, headers, body bytes, or an error kind."""

    def __init__(self, status=None, headers=None, body=b"", url=None, error=None, detail=None):
        self.status = status
        self.headers = {str(k).lower(): str(v) for k, v in (headers or {}).items()}
        self.body = body or b""
        self.url = url
        self.error = error      # None, refused, timeout, network, tls, too_large, redirects
        self.detail = detail


class RefusedRedirect(Exception):
    pass


class _Redirects(urllib.request.HTTPRedirectHandler):
    max_redirections = MAX_REDIRECTS

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not is_vetted(newurl):
            raise RefusedRedirect(newurl)
        return urllib.request.HTTPRedirectHandler.redirect_request(
            self, req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(_Redirects)


def fetch(url, accept="application/json", timeout=TIMEOUT, max_bytes=MAX_BYTES):
    """One GET. Never raises; refuses any host outside VETTED_HOSTS."""
    if not is_vetted(url):
        return Raw(url=url, error="refused", detail="host not on the vetted list")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    try:
        with OPENER.open(req, timeout=timeout) as r:
            body = r.read(max_bytes + 1)
            if len(body) > max_bytes:
                return Raw(r.status, dict(r.headers), b"", r.geturl(), "too_large",
                           "response exceeded %d bytes" % max_bytes)
            return Raw(r.status, dict(r.headers), body, r.geturl())
    except RefusedRedirect as e:
        return Raw(url=url, error="refused", detail="redirect to a host not on the vetted list: %s" % e)
    except urllib.error.HTTPError as e:
        if 300 <= e.code < 400:
            return Raw(e.code, dict(e.headers or {}), b"", url, "redirects", "more than %d redirects" % MAX_REDIRECTS)
        try:
            body = e.read(65536)
        except Exception:
            body = b""
        return Raw(e.code, dict(e.headers or {}), body, url)
    except socket.timeout:
        return Raw(url=url, error="timeout", detail="no answer within %d s" % timeout)
    except urllib.error.URLError as e:
        if isinstance(e.reason, socket.timeout):
            return Raw(url=url, error="timeout", detail="no answer within %d s" % timeout)
        if isinstance(e.reason, ssl.SSLError):  # certificate or TLS failure: retrying will not help
            return Raw(url=url, error="tls", detail=str(e.reason)[:200])
        return Raw(url=url, error="network", detail=str(e.reason)[:200])
    except ssl.SSLError as e:
        return Raw(url=url, error="tls", detail=str(e)[:200])
    except (http.client.HTTPException, OSError, ValueError) as e:
        return Raw(url=url, error="network", detail=("%s: %s" % (type(e).__name__, e))[:200])


def parse_retry_after(value, wall=time.time):
    """Seconds from a Retry-After header (delta or HTTP date), or None."""
    if not value:
        return None
    v = str(value).strip()
    if v.isdigit():
        return int(v)
    try:
        dt = email.utils.parsedate_to_datetime(v)
        return max(0, int(dt.timestamp() - wall()))
    except (TypeError, ValueError, IndexError, OverflowError):
        return None


class Client(object):
    """Classifies responses, retries once, pauses a host after HTTP 429.

    Every request (including retries and skipped calls) is appended to
    self.attempts. transport(url, accept) -> Raw can be replaced in tests.
    """

    def __init__(self, transport=None, sleep=time.sleep, now=time.monotonic,
                 log=None, max_wait=MAX_WAIT, retry_delay=RETRY_DELAY):
        self.transport = transport or fetch
        self.sleep = sleep
        self.now = now
        self.log = log or (lambda msg: None)
        self.max_wait = max_wait
        self.retry_delay = retry_delay
        self.paused = {}
        self.attempts = []

    def _record(self, att):
        self.attempts.append(att)
        if att["state"] not in ANSWERED:
            self.log("open_version: %s (%s): %s %s%s" % (
                att["provider"], att["purpose"],
                "HTTP %s" % att["http_status"] if att["http_status"] is not None else "no HTTP status",
                att["state"], " - " + att["note"] if att.get("note") else ""))

    def get(self, provider, purpose, url, expect="json"):
        """Returns (attempt dict, payload). payload is parsed JSON, XML bytes or None."""
        base = {"provider": provider, "purpose": purpose, "url": url, "http_status": None, "state": None}
        if not is_vetted(url):
            att = dict(base, state="refused", note="host not on the vetted list; no request sent")
            self._record(att)
            return att, None
        host = urllib.parse.urlsplit(url).hostname.lower()
        until = self.paused.get(host)
        if until is not None and self.now() < until:
            att = dict(base, state="rate_limited",
                       note="skipped: provider paused after HTTP 429 (%d s left)" % max(0, until - self.now()))
            self._record(att)
            return att, None
        tries = 0
        while True:
            tries += 1
            raw = self.transport(url, ACCEPT.get(expect, "*/*"))
            att, payload = classify(dict(base), raw, expect)
            if tries > 1:
                att["retry"] = True
            if att["state"] == "rate_limited":
                ra = parse_retry_after(raw.headers.get("retry-after"))
                att["retry_after_s"] = ra
                if tries == 1 and ra is not None and ra <= self.max_wait:
                    att["note"] = "Retry-After %d s; one retry" % ra
                    att["retried"] = True
                    self._record(att)
                    self.sleep(ra)
                    continue
                pause = ra if ra is not None else DEFAULT_PAUSE
                self.paused[host] = self.now() + pause
                att["note"] = "provider paused for %d s; independent providers continue" % pause
            if att["state"] in RETRYABLE and tries == 1:
                att["retried"] = True  # kept as the first failure; the retry carries the outcome
                self._record(att)
                self.sleep(self.retry_delay)
                continue
            self._record(att)
            return att, payload


def classify(att, raw, expect):
    """Fills http_status, state and note; returns (att, payload)."""
    att["http_status"] = raw.status
    payload = None
    err = raw.error
    if err:
        state = {"refused": "refused", "timeout": "timeout", "network": "network_error",
                 "tls": "tls_error"}.get(err, "invalid_response")
        att["state"] = state
        if raw.detail:
            att["note"] = raw.detail
        return att, None
    s = raw.status or 0
    if s in (401, 407):
        att["state"] = "auth_required"
    elif s == 403:
        att["state"] = "blocked"
    elif s in (404, 410):
        att["state"] = "missing"
    elif s == 429:
        att["state"] = "rate_limited"
    elif s >= 500:
        att["state"] = "server_error"
    elif 400 <= s < 500:
        att["state"] = "http_error"
    elif 200 <= s < 300:
        body = raw.body
        ctype = raw.headers.get("content-type", "").lower()
        head = body.lstrip()[:200].lower()
        is_html = "html" in ctype or head.startswith(b"<!doctype html") or head.startswith(b"<html")
        if expect == "json" and (is_html or head.startswith(b"<")):
            is_html = True
        if is_html:
            if CHALLENGE.search(body[:50000]):
                att["state"], att["note"] = "blocked", "challenge page instead of data"
            else:
                att["state"], att["note"] = "invalid_response", "HTML where %s was expected" % expect.upper()
        elif expect == "json":
            try:
                payload = json.loads(body.decode("utf-8-sig"))
                att["state"] = "ok"
            except (ValueError, UnicodeDecodeError) as e:
                att["state"], att["note"] = "invalid_response", "not JSON: %s" % str(e)[:120]
        else:
            payload = body
            att["state"] = "ok"
    else:
        att["state"] = "invalid_response"
    return att, payload
