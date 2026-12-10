"""Polite, verified downloading.

* one shared ``requests`` session with retries only where retrying helps
  (timeouts, 429, 5xx) and ``Retry-After`` honoured; 403/404 fail fast
* robots.txt fetched with the bot's own User-Agent; per-host request spacing
* conditional GET (ETag / Last-Modified) so unchanged documents cost one 304
* a "PDF" URL that now returns an HTML landing page is followed to its PDF
* every result is checked against the manifest's ``expected_title``
"""

from __future__ import annotations

import re
import hashlib
import threading
import time
import urllib.robotparser
from dataclasses import dataclass, field
from urllib.parse import urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from . import verify
from .manifest import Document

# Retrieval statuses (also used in indexes and front-matter)
OK = "OK"
NOT_MODIFIED = "NOT_MODIFIED"
MANUAL = "MANUAL"
RESTRICTED = "RESTRICTED"
BLOCKED = "BLOCKED"                    # 401/403/WAF challenge
NOT_FOUND = "NOT_FOUND"                # 404/410
HTTP_ERROR = "HTTP_ERROR"
NETWORK_ERROR = "NETWORK_ERROR"
ROBOTS = "ROBOTS_DISALLOWED"
TITLE_MISMATCH = "TITLE_MISMATCH"
WRONG_TYPE = "EXPECTED_PDF_GOT_HTML"

# Bot-protection pages returned with HTTP 200 (web application firewalls, CDN challenges).
_BLOCK_PAGE = re.compile(
    rb"request rejected|the requested url was rejected|access denied|attention required! \| cloudflare|"
    rb"just a moment\.\.\.|/TSPD/|bobcmn|_Incapsula_Resource|enable javascript and cookies to continue|captcha|bot protection",
    re.I)


def looks_like_block_page(body: bytes) -> bool:
    """True for a short HTML page whose text is a firewall / bot-challenge notice."""
    return len(body) < 100_000 and bool(_BLOCK_PAGE.search(body[:100_000]))
TOO_LARGE = "TOO_LARGE"
EMPTY = "EMPTY"

GOOD = {OK, NOT_MODIFIED, MANUAL}


@dataclass
class FetchResult:
    status: str
    url: str = ""
    final_url: str = ""
    kind: str = ""                   # pdf | html
    content: bytes = b""
    etag: str = ""
    last_modified: str = ""
    http_status: int | None = None
    error: str = ""
    title_score: float | None = None
    attempts: list = field(default_factory=list)

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.content).hexdigest() if self.content else ""


class Fetcher:
    def __init__(self, cfg: dict):
        dl = cfg["download"]
        self.cfg = cfg
        self.ua = dl["user_agent"]
        self.timeout = dl["timeout_seconds"]
        self.max_bytes = int(dl["max_file_mb"] * 1024 * 1024)
        self.delay = float(dl["per_host_delay_seconds"])
        self.respect_robots = dl["respect_robots_txt"]
        self.follow_landing = dl["follow_pdf_from_landing_page"]
        self.min_overlap = cfg["verification"]["min_title_overlap"]

        retry = Retry(
            total=dl["retries"], connect=dl["retries"], read=dl["retries"], status=dl["retries"],
            backoff_factor=dl["backoff_factor"], status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset({"GET", "HEAD"}), respect_retry_after_header=True,
            raise_on_status=False,
        )
        self._local = threading.local()
        self._adapter_retry = retry
        self._host_locks: dict[str, threading.Lock] = {}
        self._host_last: dict[str, float] = {}
        self._robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}
        self._guard = threading.Lock()

    # -- plumbing ---------------------------------------------------------
    @property
    def session(self) -> requests.Session:
        s = getattr(self._local, "session", None)
        if s is None:
            s = requests.Session()
            adapter = HTTPAdapter(max_retries=self._adapter_retry, pool_maxsize=4)
            s.mount("https://", adapter)
            s.mount("http://", adapter)
            s.headers.update({
                "User-Agent": self.ua,
                "Accept": "application/pdf,text/html;q=0.9,*/*;q=0.5",
                "Accept-Language": "en",
            })
            self._local.session = s
        return s

    def _throttle(self, host: str) -> threading.Lock:
        with self._guard:
            lock = self._host_locks.setdefault(host, threading.Lock())
        lock.acquire()
        wait = self._host_last.get(host, 0) + self.delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        return lock

    def _release(self, host: str, lock: threading.Lock) -> None:
        self._host_last[host] = time.monotonic()
        lock.release()

    def robots_allowed(self, url: str) -> bool:
        if not self.respect_robots:
            return True
        p = urlparse(url)
        base = f"{p.scheme}://{p.netloc}"
        with self._guard:
            known = base in self._robots
        if not known:
            rp = None
            try:
                r = self.session.get(base + "/robots.txt", timeout=20)
                if r.status_code == 200 and "html" not in r.headers.get("Content-Type", ""):
                    rp = urllib.robotparser.RobotFileParser()
                    rp.parse(r.text.splitlines())
                # 4xx / HTML error page / network error → no usable rules → allowed
            except requests.RequestException:
                rp = None
            with self._guard:
                self._robots[base] = rp
        rp = self._robots.get(base)
        return True if rp is None else rp.can_fetch(self.ua, url)

    def _get(self, url: str, headers: dict | None = None) -> requests.Response:
        host = urlparse(url).netloc
        lock = self._throttle(host)
        try:
            resp = self.session.get(url, headers=headers or {}, timeout=self.timeout,
                                    allow_redirects=True, stream=True)
            body = bytearray()
            for chunk in resp.iter_content(65536):
                body += chunk
                if len(body) > self.max_bytes:
                    resp.close()
                    raise _TooLarge()
            resp._content = bytes(body)
            return resp
        finally:
            self._release(host, lock)

    # -- public -------------------------------------------------------------
    def fetch(self, doc: Document, prev_state: dict | None = None) -> FetchResult:
        if doc.licence == "restricted":
            return FetchResult(RESTRICTED, url=doc.url,
                               error="Licensed / paywalled source: metadata and link only")
        last = None
        for url in [doc.url] + list(doc.alt_urls):
            res = self._fetch_one(doc, url, prev_state)
            res.attempts = (last.attempts if last else []) + [f"{url} -> {res.status}"]
            if res.status in GOOD:
                return res
            last = res
        return last

    def _fetch_one(self, doc: Document, url: str, prev: dict | None) -> FetchResult:
        if not self.robots_allowed(url):
            return FetchResult(ROBOTS, url=url, error="Disallowed by robots.txt")

        headers = {}
        if prev and prev.get("url") == url and prev.get("has_output"):
            if prev.get("etag"):
                headers["If-None-Match"] = prev["etag"]
            if prev.get("last_modified"):
                headers["If-Modified-Since"] = prev["last_modified"]
        try:
            r = self._get(url, headers)
        except _TooLarge:
            return FetchResult(TOO_LARGE, url=url, error=f"Larger than {self.max_bytes // 2**20} MB")
        except requests.RequestException as e:
            return FetchResult(NETWORK_ERROR, url=url, error=f"{type(e).__name__}: {e}"[:300])

        res = FetchResult("", url=url, final_url=r.url, http_status=r.status_code,
                          etag=r.headers.get("ETag", ""), last_modified=r.headers.get("Last-Modified", ""))
        if r.status_code == 304:
            res.status = NOT_MODIFIED
            return res
        if r.status_code in (401, 403) or (r.status_code == 202 and not r.content[:5] == b"%PDF-"):
            res.status, res.error = BLOCKED, f"HTTP {r.status_code}: access refused (paywall / bot protection)"
            return res
        if r.status_code in (404, 410):
            res.status, res.error = NOT_FOUND, f"HTTP {r.status_code}"
            return res
        if r.status_code >= 400:
            res.status, res.error = HTTP_ERROR, f"HTTP {r.status_code}"
            return res
        if not r.content:
            res.status, res.error = EMPTY, "Empty response"
            return res

        is_pdf = r.content[:5] == b"%PDF-"
        ctype = r.headers.get("Content-Type", "").lower()
        if is_pdf:
            res.kind, res.content = "pdf", r.content
        elif "html" in ctype or r.content.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
            res.kind, res.content = "html", r.content
        else:
            res.status, res.error = HTTP_ERROR, f"Unsupported content type '{ctype}'"
            return res

        if res.kind == "html" and looks_like_block_page(r.content):
            res.status, res.error = BLOCKED, "Site returned a bot-protection page instead of the document"
            return res

        # A "PDF" document that now lands on an HTML page: follow the page's PDF link.
        if doc.type == "pdf" and res.kind == "html":
            links = []
            if self.follow_landing:
                html = r.content.decode(r.encoding or "utf-8", errors="replace")
                tried = {url, r.url} | {h.url for h in r.history}
                links = verify.rank_pdf_links(html, r.url, [doc.expected_title, doc.label], tried)[:3]
            r2 = None
            for link in links:
                try:
                    cand = self._get(link)
                except (requests.RequestException, _TooLarge):
                    continue
                if cand.status_code == 200 and cand.content[:5] == b"%PDF-":
                    r2 = cand
                    break
            if r2 is None:
                res.status = WRONG_TYPE
                res.error = ("Expected a PDF; got an HTML page" +
                             (f" and none of its PDF links worked ({len(links)} tried)" if links else " with no PDF link"))
                return res
            res.kind, res.content, res.final_url = "pdf", r2.content, r2.url
            res.etag, res.last_modified = r2.headers.get("ETag", ""), r2.headers.get("Last-Modified", "")

        # Content verification
        if doc.expected_title:
            try:
                sample = (verify.pdf_title_sample(res.content)[0] if res.kind == "pdf"
                          else verify.html_title_sample(res.content.decode("utf-8", errors="replace")))
            except Exception as e:  # corrupt PDF etc.
                res.status, res.error = HTTP_ERROR, f"Unreadable {res.kind}: {e}"[:300]
                return res
            ok, score = verify.matches(doc.expected_title, sample, self.min_overlap)
            res.title_score = round(score, 2)
            if not ok:
                res.status = TITLE_MISMATCH
                res.error = (f"Fetched content does not match expected title "
                             f"'{doc.expected_title}' (overlap {score:.0%})")
                res.content = b""
                return res
        res.status = OK
        return res


class _TooLarge(Exception):
    pass
