"""Download each candidate program's pages, politely, for offline reading (step 3).

Reads the rows marked `in` in opportunities/_notes/candidates.md, fetches each
program's main page, then follows a few same-domain links whose text or address
looks like application, eligibility, dates or projects, preferring links under
the main page's own path. Everything is saved to
opportunities/_notes/sources/pages/<id>/ (git-ignored): the raw HTML or PDF, a
text copy of each page (links kept as "text <absolute url>"), manifest.json, and
reading.txt, every page of the program in one file with lines already seen on
an earlier page dropped. reading.txt is what a step 3 agent reads. Pages it
cannot get are listed in opportunities/_notes/capture-list.md for Saxon to save
by hand, and --ingest adds his saved copy to the program's folder.

No AI is involved. Politeness is enforced here, not requested of anyone
(Saxon, 2026-11-10: never flood a domain):
  * one request at a time per domain (columbia.edu, nasa.gov), at least 3
    seconds apart, longer if a robots.txt there asks for a longer Crawl-delay
  * each hostname's robots.txt is honoured, and a disallowed page goes to the
    capture list instead
  * a 403, a 429, an HTTP 202 or a bot-check page stops every further request
    to that domain for this run
  * domains that refused us before (HUMAN_ONLY) are never asked again: their
    programs go straight to the capture list
  * application portals and forms (PORTALS) are never fetched, only recorded
  * at most MAX_DOMAINS_AT_ONCE domains are worked at the same time

Run from the repo root:

    uv run python scripts/fetch_program_pages.py --dry-run
    uv run python scripts/fetch_program_pages.py --ids columbia-plasma,doe-suli
    uv run python scripts/fetch_program_pages.py            # every `in` row
    uv run python scripts/fetch_program_pages.py --wanted <batch.yml>   # pages agents asked for
    uv run python scripts/fetch_program_pages.py --ingest columbia-plasma \
        saved.html --source https://fusion.columbia.edu/reu-site --date 2026-11-11
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import html
import html.parser
import json
import os
import re
import ssl
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = ROOT / "opportunities/_notes/candidates.md"
PAGES = ROOT / "opportunities/_notes/sources/pages"
CAPTURE_LIST = ROOT / "opportunities/_notes/capture-list.md"

USER_AGENT = "Mozilla/5.0 (compatible; saxonstockton.com program list fetcher)"
MIN_GAP = 3.0
MAX_DOMAINS_AT_ONCE = 6
MAX_EXTRA_PAGES = 4
MAX_BYTES = 5_000_000
TIMEOUT = 25
MAX_PAGE_CHARS_IN_READING = 40_000  # longer pages are cut in reading.txt (the page's own .txt keeps all)

# Check certificates against certifi's current list when it is installed. The
# macOS system list Python finds (/etc/ssl/cert.pem) lacks issuers that many
# university sites use, which looked like a network error (found 2026-12-02).
try:
    import certifi
    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CONTEXT = ssl.create_default_context()
# Intermediates that some sites leave out of their chains (see the file's header).
_EXTRA = Path(__file__).parent / "certs" / "intermediates.pem"
if _EXTRA.exists():
    SSL_CONTEXT.load_verify_locations(cafile=str(_EXTRA))

# Links worth following (matched against link text and address, lowercased).
FOLLOW = re.compile(
    r"apply|application|eligib|faq|frequently|how[- ]to|deadline|key[- ]dates|"
    r"important[- ]dates|timeline|projects?\b|mentors?\b|research[- ]opportunit|"
    r"requirements|program[- ](details|information|info)|about[- ]the[- ]program|"
    r"flyer|brochure|dates\b|details\b")
# The coming summer (rolls over on August 1, as in check_programs.py). A link
# that names it ("Summer 2027 REU Details") is followed before any other.
_today = dt.date.today()
SEASON = str(_today.year + 1 if _today.month >= 8 else _today.year)
SKIP = re.compile(r"^(mailto:|tel:|javascript:)|login|signin|sign-in|facebook|twitter|"
                  r"instagram|linkedin|youtube|\.(jpg|jpeg|png|gif|svg|zip|docx?|xlsx?)$|"
                  r"/news|news-release|/events?/|degree|/people/|/directory|giving|alumni")
# Off-host links that matter for the record (apply portals, forms, flyers):
# listed in the manifest for the reading agent, never fetched here.
NOTE_OFFHOST = re.compile(r"etap\.nsf\.gov|docs\.google\.com/forms|forms\.gle|"
                          r"apply|application|\.pdf$|eligib|deadline", re.I)
# Application portals and forms: recorded, never fetched, even on the same domain.
PORTALS = re.compile(r"etap\.nsf\.gov|stemgateway|intern\.nasa\.gov|zintellect|"
                     r"docs\.google\.com/forms|forms\.gle|secure-platform|smapply|slideroom|"
                     r"qualtrics|formstack|jotform|//apply\.|/register", re.I)
# Domains or hostnames that answered 403, 429 or a bot check in step 2 (the
# "Needs a human" table in candidates.md). Never asked again: Saxon saves them.
# Domains (and their subdomains) that refused us, never asked again. Narrowed on
# 2026-12-03 after one diagnostic request per host: nevis.columbia.edu,
# in.nau.edu, gwac.wvu.edu and two umich.edu hosts answer scripts normally.
HUMAN_ONLY = {"jpl.nasa.gov", "amnh.org", "aps.org", "lacc.edu", "ucmerced.edu", "aapm.org",
              "nsf.gov", "msu.edu", "internships.fnal.gov", "jlab.org", "imod-stc.org",
              "reumolbiophysics.princeton.edu", "bannekerinstitute.fas.harvard.edu",
              "fusion.columbia.edu", "carnegiescience.edu", "mrsec.columbia.edu",
              "picasso-reu.engin.umich.edu"}
# Exact hosts only (their subdomains may differ): lsa.umich.edu sits behind a
# Cloudflare challenge, reu.physics.lsa.umich.edu does not.
HUMAN_ONLY_HOSTS = {"lsa.umich.edu", "www.lsa.umich.edu"}
# Hosts shared by many unrelated sites: there, "the same site" means the same
# path prefix, never the whole host.
SHARED_HOSTS = {"sites.google.com", "sites.psu.edu", "github.io", "wordpress.com"}
BOT_CHECK = re.compile(r"<title>[^<]*(just a moment|attention required|access denied|"
                       r"are you a (robot|human)|security check|captcha)|"
                       r"Request unsuccessful\. Incapsula", re.I)
# Not signs of a wall on their own: Cloudflare's challenge-platform script and
# Incapsula's resource script also appear on ordinary pages they serve.


# ---------------------------------------------------------------- reading --
def in_rows() -> list[tuple[str, str]]:
    """(id, main page URL) for every row marked `in` that has a URL."""
    rows = []
    for line in CANDIDATES.read_text().splitlines():
        m = re.match(r"^\|\s*in\s*\|\s*([a-z0-9-]+)\s*\|([^|]*\|){3}([^|]*)\|", line)
        if m:
            url = re.search(r"https?://[^\s)|]+", m.group(3))
            rows.append((m.group(1), url.group(0) if url else ""))
    return rows


class TextAndLinks(html.parser.HTMLParser):
    """Plain text that keeps headings, list items, table cells and links."""

    BLOCK = {"p", "div", "section", "article", "li", "tr", "br", "h1", "h2", "h3",
             "h4", "h5", "h6", "table", "dd", "dt", "summary", "details"}

    def __init__(self, base: str):
        super().__init__(convert_charrefs=True)
        self.base, self.out, self.links, self.skip = base, [], [], 0
        self._href, self._atext = None, []
        self.main_open, self.has_main = 0, False  # inside <main>, <article> or role=main

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("main", "article") or a.get("role") == "main":
            self.main_open += 1
            self.has_main = True
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        elif tag in self.BLOCK:
            self.out.append("\n" + ("#" * int(tag[1]) + " " if tag in
                            ("h1", "h2", "h3", "h4", "h5", "h6") else "- " if tag == "li" else ""))
        elif tag in ("td", "th"):
            self.out.append(" | ")
        elif tag == "a" and a.get("href"):
            self._href, self._atext = urllib.parse.urljoin(self.base, a["href"]), []
        elif tag == "img" and a.get("alt") and not self.skip:
            self.out.append(f" [image: {a['alt']}] ")
        elif tag == "iframe" and a.get("src") and not self.skip:
            src = urllib.parse.urljoin(self.base, a["src"])
            self.links.append((src, "embedded frame", self.main_open > 0))
            self.out.append(f"\n[embedded: {src}]\n")

    def handle_endtag(self, tag):
        if tag in ("main", "article"):
            self.main_open = max(0, self.main_open - 1)
        if tag in ("script", "style", "noscript", "svg"):
            self.skip = max(0, self.skip - 1)
        elif tag == "a" and self._href:
            text = " ".join("".join(self._atext).split())
            self.links.append((self._href, text, self.main_open > 0))
            self.out.append(f" <{self._href}>")
            self._href = None

    def handle_data(self, data):
        if self.skip:
            return
        self.out.append(data)
        if self._href is not None:
            self._atext.append(data)

    def text(self) -> str:
        t = "".join(self.out)
        t = re.sub(r"[ \t\r\f\v]+", " ", t)
        return re.sub(r"\n\s*\n+", "\n\n", t).strip()


# ------------------------------------------------------------- fetching --
class Domain:
    """One registrable domain (columbia.edu, nasa.gov): its pacing, plus each
    hostname's robots.txt and stop flag. Every request to any host in the
    domain goes through wait(), so two hosts of one domain never overlap."""

    def __init__(self, name: str):
        self.name = name
        self.last = 0.0
        self.gap = MIN_GAP
        self.robots: dict[str, urllib.robotparser.RobotFileParser] = {}
        self.stopped: str | None = None  # "HTTP 403" once the domain refuses us

    def wait(self):
        pause = self.last + self.gap - time.monotonic()
        if pause > 0:
            time.sleep(pause)
        self.last = time.monotonic()

    def allowed(self, url: str) -> bool:
        scheme, hostname = host_key(url)
        if hostname not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            status, _, body, _ = self.get(f"{scheme}://{hostname}/robots.txt", robots=True)
            rp.parse(body.decode("utf-8", "replace").splitlines() if status == 200 else [])
            delay = rp.crawl_delay(USER_AGENT) or rp.crawl_delay("*")
            if delay:
                self.gap = max(self.gap, float(delay))
            self.robots[hostname] = rp
        return self.robots[hostname].can_fetch(USER_AGENT, url)

    def stopped_for(self, url: str) -> str | None:
        return self.stopped

    def get(self, url: str, robots: bool = False):
        """(status, final_url, body bytes, content type). Status 0 = network error."""
        self.wait()
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT, context=SSL_CONTEXT) as r:
                body = r.read(MAX_BYTES)
                if body[:2] == b"\x1f\x8b":  # gzip sent without a Content-Encoding header (iaspacegrant.org)
                    try:
                        body = gzip.decompress(body)
                    except (OSError, EOFError):
                        pass
                if not robots and (r.status == 202 or BOT_CHECK.search(body[:20000].decode("utf-8", "replace"))):
                    self.stopped = f"HTTP {r.status} with a bot check"
                    return 0, url, b"bot check page (HTTP 202 or a challenge)", ""
                return r.status, r.geturl(), body, r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            if not robots and e.code in (403, 429):
                self.stopped = f"HTTP {e.code}"
            elif not robots and 300 <= e.code < 400 and not e.headers.get("Location"):
                # A redirect to nowhere is a firewall's challenge (Sucuri answers 307 so).
                self.stopped = f"HTTP {e.code} with no Location, a bot check"
            return e.code, url, b"", ""
        except Exception as e:  # timeouts, DNS, TLS
            return 0, url, type(e).__name__.encode(), ""


# Second-level suffixes where the registrable domain has three labels.
THREE_LABEL = {"ac.uk", "co.uk", "edu.au", "gov.au", "ac.jp", "edu.cn", "ac.in", "edu.mx"}


def domain_of(url: str) -> str:
    labels = host_key(url)[1].split(".")
    keep = 3 if ".".join(labels[-2:]) in THREE_LABEL else 2
    return ".".join(labels[-keep:])


def host_key(url: str) -> tuple[str, str]:
    p = urllib.parse.urlsplit(url)
    return p.scheme or "https", (p.hostname or "").lower()


def human_only(url: str) -> bool:
    host = host_key(url)[1]
    return host in HUMAN_ONLY_HOSTS or any(host == d or host.endswith("." + d) for d in HUMAN_ONLY)


def site_root(url: str) -> tuple[str, str]:
    """(hostname, path prefix) that bounds one site. On a shared host that is
    the site's own folder (sites.google.com/view/x/), elsewhere the folder of
    the page itself (/reu/ for /reu/home)."""
    host = host_key(url)[1]
    parts = [x for x in urllib.parse.urlsplit(url).path.split("/") if x]
    if any(host == h or host.endswith("." + h) for h in SHARED_HOSTS):
        n = 3 if parts[:1] == ["a"] else 2 if host == "sites.google.com" else 1
        return host, "/" + "/".join(parts[:n]) + "/"
    path = urllib.parse.urlsplit(url).path
    return host, path[: path.rfind("/") + 1] or "/"


def link_rank(main_url: str, target: str) -> int | None:
    """0 = under the main page's folder, 1 = same host, 2 = same domain,
    None = not the same site (or a shared host outside the site's folder)."""
    host, prefix = site_root(main_url)
    t_host, t_path = host_key(target)[1], urllib.parse.urlsplit(target).path
    shared = any(host == h or host.endswith("." + h) for h in SHARED_HOSTS)
    if t_host == host and (t_path + "/").startswith(prefix):
        return 0
    if shared:
        return None
    if t_host == host:
        return 1
    return 2 if domain_of(target) == domain_of(main_url) else None


def save_page(folder: Path, n: int, url: str, status: int, final: str, body: bytes,
              ctype: str, role: str, link_text: str = "") -> tuple[dict, list, bool]:
    """Write one fetched page. Returns its manifest record, its links as
    (url, text, inside the main content), and whether it marks main content."""
    rec = {"n": n, "role": role, "url": url, "final_url": final, "status": status,
           "fetched_at": dt.datetime.now().isoformat(timespec="seconds"),
           "link_text": link_text, "bytes": len(body)}
    links: list = []
    if status != 200 or not body:
        return rec, links, False
    is_pdf = "pdf" in ctype.lower() or url.lower().endswith(".pdf")
    stem = f"{n:02d}-{role}"
    if is_pdf:
        (folder / f"{stem}.pdf").write_bytes(body)
        try:
            text = subprocess.run(["pdftotext", "-layout", str(folder / f"{stem}.pdf"), "-"],
                                  capture_output=True, text=True, timeout=60).stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            text = ""
        (folder / f"{stem}.txt").write_text(f"SOURCE: {final}\nFETCHED: {rec['fetched_at']}\n\n{text}\n")
        rec.update(file=f"{stem}.txt", pdf=f"{stem}.pdf", text_chars=len(text), js_suspect=False)
        return rec, links, False
    raw = body.decode("utf-8", "replace")
    (folder / f"{stem}.html").write_text(raw)
    parser = TextAndLinks(final)
    parser.feed(raw)
    text = parser.text()
    (folder / f"{stem}.txt").write_text(f"SOURCE: {final}\nFETCHED: {rec['fetched_at']}\n\n{text}\n")
    rec.update(file=f"{stem}.txt", html=f"{stem}.html", text_chars=len(text),
               js_suspect=len(text) < 600 and ("<noscript" in raw or len(raw) > 20_000))
    return rec, parser.links, parser.has_main


def choose_links(url: str, final: str, links: list, has_main: bool):
    """Pick up to MAX_EXTRA_PAGES links to follow, and list the portal and
    off-site links worth recording. Links in the page's main content come
    first, then links under the main page's folder. Outside the main content,
    only links on the same host are followed (site menus, not campus menus)."""
    seen = {url.split("#")[0], final.split("#")[0]}
    picks, not_fetched = [], []
    for order, (href, text, in_main) in enumerate(links):
        target = href.split("#")[0]
        key = f"{text} {target}".lower()
        if not target or target in seen or SKIP.search(target.lower()):
            continue
        rank = link_rank(final, target)
        if PORTALS.search(target) or rank is None:
            if (PORTALS.search(target) or NOTE_OFFHOST.search(key)) and target not in not_fetched:
                not_fetched.append(target)
            continue
        outside = has_main and not in_main
        names_season = SEASON in key
        if (FOLLOW.search(key) or names_season) and not (outside and rank == 2):
            picks.append((not names_season, outside, rank, order, target, text))
    chosen = []
    for *_, target, text in sorted(picks):
        if target not in seen and len(chosen) < MAX_EXTRA_PAGES:
            seen.add(target)
            chosen.append((target, text))
    return chosen, not_fetched


def work_domain(dom: Domain, programs: list[tuple[str, str]], log) -> dict[str, dict]:
    """Fetch one domain's programs in order, following a few links for each."""
    results = {}
    for pid, url in programs:
        folder = PAGES / pid
        folder.mkdir(parents=True, exist_ok=True)
        manifest = {"id": pid, "main": url, "pages": [], "links_not_fetched": [], "problems": []}
        results[pid] = manifest
        if human_only(url):
            manifest["problems"].append("this site refused scripts before, so it was not asked again")
            continue
        if dom.stopped_for(url):
            manifest["problems"].append(f"not fetched, {host_key(url)[1]} answered {dom.stopped_for(url)} earlier")
            continue
        if not dom.allowed(url):
            manifest["problems"].append("robots.txt disallows this page")
            continue
        status, final, body, ctype = dom.get(url)
        rec, links, has_main = save_page(folder, 0, url, status, final, body, ctype, "main")
        manifest["pages"].append(rec)
        log(f"{pid}: main {status} {final}")
        if status != 200:
            manifest["problems"].append(f"main page: {'HTTP ' + str(status) if status else body.decode()}")
            continue
        if rec.get("js_suspect"):
            manifest["problems"].append("main page looks JavaScript-rendered (little text)")
        chosen, not_fetched = choose_links(url, final, links, has_main)
        manifest["links_not_fetched"] = not_fetched
        n = 0
        for target, text in chosen:
            if dom.stopped_for(target):
                manifest["problems"].append(f"stopped before {target}: host answered {dom.stopped_for(target)}")
                break
            if not dom.allowed(target):
                manifest["problems"].append(f"robots.txt disallows {target}")
                continue
            n += 1
            st, fin, bd, ct = dom.get(target)
            rec, _, _ = save_page(folder, n, target, st, fin, bd, ct, "linked", text[:80])
            manifest["pages"].append(rec)
            log(f"{pid}: linked {st} {target}")
            if st != 200:
                manifest["problems"].append(f"linked page {target}: HTTP {st}")
    for pid, m in results.items():
        (PAGES / pid / "manifest.json").write_text(json.dumps(m, indent=2))
        build_reading(PAGES / pid, m)
    return results


def build_reading(folder: Path, manifest: dict):
    """reading.txt: every saved page of one program, main page first, with any
    line already printed for an earlier page dropped (menus, footers). A line
    repeated within one page is kept: pages often repeat a deadline or a
    citizenship rule in a second section, and dropping it hid both in step 3."""
    out = [f"PROGRAM: {manifest['id']}", f"MAIN PAGE: {manifest['main']}", ""]
    if manifest["problems"]:
        out += ["PROBLEMS:"] + [f"- {x}" for x in manifest["problems"]] + [""]
    printed: set[str] = set()
    for rec in manifest["pages"]:
        if not rec.get("file"):
            continue
        lines = (folder / rec["file"]).read_text().splitlines()[3:]  # drop SOURCE/FETCHED header
        out.append(f"===== PAGE {rec['n']} ({rec['role']}): {rec['final_url']}  fetched {rec['fetched_at'][:10]}")
        used = 0
        this_page: set[str] = set()
        for line in lines:
            key = line.strip()
            if key and key in printed:
                continue
            this_page.add(key)
            if used + len(line) > MAX_PAGE_CHARS_IN_READING:
                out.append(f"[page cut here for length; the whole page is in {rec['file']}]")
                break
            used += len(line) + 1
            out.append(line)
        printed |= this_page
        out.append("")
    if manifest["links_not_fetched"]:
        out += ["===== LINKS SEEN BUT NOT FETCHED (portals, forms, other sites)"]
        out += [f"- {u}" for u in manifest["links_not_fetched"]]
    (folder / "reading.txt").write_text("\n".join(out) + "\n")


def plan_batches(kb: int) -> int:
    """Print reader batches of about `kb` KB of reading.txt each, for saved
    programs not yet in any batch file. A domain's programs stay together."""
    import yaml
    batched = set()
    for b in (ROOT / "opportunities/_notes/sources/batches").glob("*.yml"):
        batched |= {e["id"] for e in yaml.safe_load(b.read_text()) or []}
    groups: dict[str, list[tuple[str, int]]] = {}
    no_text = []
    for pid, url in in_rows():
        r = PAGES / pid / "reading.txt"
        if pid in batched or not r.exists():
            continue
        m = json.loads((PAGES / pid / "manifest.json").read_text())
        if not any(p.get("file") for p in m["pages"]):
            no_text.append(pid)
            continue
        groups.setdefault(domain_of(url or m["main"]), []).append((pid, r.stat().st_size))
    bins: list[list] = []
    for dom, progs in sorted(groups.items(), key=lambda kv: -sum(s for _, s in kv[1])):
        size = sum(s for _, s in progs)
        target = next((b for b in bins if b[0] + size <= kb * 1000), None)
        if target is None:
            target = [0, []]
            bins.append(target)
        target[0] += size
        target[1] += [pid for pid, _ in progs]
    for i, (size, ids) in enumerate(bins, 1):
        print(f"batch {i:02d} ({size // 1000} KB, {len(ids)} programs): {','.join(ids)}")
    print(f"{sum(len(b[1]) for b in bins)} programs in {len(bins)} batches; "
          f"{len(no_text)} saved with no text (capture list): {', '.join(no_text)}")
    return 0


def fetch_wanted(batches: list[Path]) -> int:
    """Fetch the pages reading agents listed under `wanted`, with the same
    rules as the main run, and add them to each program's folder."""
    import yaml
    want: dict[str, list[tuple[str, str]]] = {}
    for b in batches:
        for e in yaml.safe_load(b.read_text()) or []:
            for url in e.get("wanted") or []:
                want.setdefault(domain_of(url), []).append((e["id"], url))
    lock = threading.Lock()

    def work(name: str, items: list[tuple[str, str]]):
        dom = Domain(name)
        for pid, url in items:
            folder = PAGES / pid
            manifest = json.loads((folder / "manifest.json").read_text())
            why = ("refused scripts before" if human_only(url) else "a portal or form"
                   if PORTALS.search(url) else dom.stopped_for(url)
                   or (None if dom.allowed(url) else "robots.txt disallows it"))
            if why:
                manifest["problems"].append(f"wanted page {url} not fetched: {why}")
            else:
                n = max([r["n"] for r in manifest["pages"]] + [-1]) + 1
                st, fin, bd, ct = dom.get(url)
                rec, _, _ = save_page(folder, n, url, st, fin, bd, ct, "wanted")
                manifest["pages"].append(rec)
                if st != 200:
                    manifest["problems"].append(f"wanted page {url}: HTTP {st}")
                why = f"HTTP {st}"
            (folder / "manifest.json").write_text(json.dumps(manifest, indent=2))
            build_reading(folder, manifest)
            with lock:
                print(f"{pid}: wanted {why} {url}", flush=True)

    with ThreadPoolExecutor(max_workers=MAX_DOMAINS_AT_ONCE) as pool:
        list(pool.map(lambda kv: work(*kv), want.items()))
    return 0


def ingest(pid: str, file: Path, source: str, date: str | None) -> int:
    """Add a page Saxon saved by hand to a program's folder as a manual page."""
    folder = PAGES / pid
    folder.mkdir(parents=True, exist_ok=True)
    mf = folder / "manifest.json"
    manifest = json.loads(mf.read_text()) if mf.exists() else {
        "id": pid, "main": source, "pages": [], "links_not_fetched": [], "problems": []}
    raw = file.read_text()
    m = re.search(r"```html\n(.*?)(```|\Z)", raw, re.S)  # a page source pasted into markdown
    body = (m.group(1) if m else raw).encode()
    day = date or dt.date.fromtimestamp(os.path.getmtime(file)).isoformat()
    rec = ingest_body(pid, body, source, f"{day}T00:00:00", file.name, manifest)
    print(f"{pid}: page {rec['n']} from {file.name}, {rec['text_chars']} characters of text, dated {day}")
    return 0


def ingest_body(pid: str, body: bytes, source: str, when: str, label: str,
                manifest: dict | None = None) -> dict:
    """Save one page a person got in a browser (Saxon's file, or capture_pages.py's copy)
    as the program's next manual page, and rebuild its reading.txt. Returns the record."""
    folder = PAGES / pid
    folder.mkdir(parents=True, exist_ok=True)
    mf = folder / "manifest.json"
    if manifest is None:
        manifest = json.loads(mf.read_text()) if mf.exists() else {
            "id": pid, "main": source, "pages": [], "links_not_fetched": [], "problems": []}
    n = max([r["n"] for r in manifest["pages"]] + [-1]) + 1
    rec, _, _ = save_page(folder, n, source, 200, source, body, "text/html", "manual")
    rec["fetched_at"] = when
    rec["captured_from"] = label
    txt = folder / rec["file"]
    txt.write_text(re.sub(r"^FETCHED: .*$", f"FETCHED: {rec['fetched_at']} (saved by hand)",
                          txt.read_text(), count=1, flags=re.M))
    manifest["pages"].append(rec)
    mf.write_text(json.dumps(manifest, indent=2))
    build_reading(folder, manifest)
    return rec


def write_capture_list(all_results: dict[str, dict], missing_url: list[str]):
    lines = ["# Pages to capture by hand", "",
             f"Made by scripts/fetch_program_pages.py on {dt.date.today()}. The quick way: "
             "`uv run python scripts/capture_pages.py` opens each page in your browser, and one "
             "click on its bookmark saves the page and ticks its box (`--bookmark` once, first, "
             "to install the bookmark). By hand: save the page (File, Save Page As, \"Web Page, "
             "HTML Only\") and add it with `fetch_program_pages.py --ingest <id> <file> --source <url>`.", ""]
    for pid in sorted(all_results):
        m = all_results[pid]
        main_ok = any(p["role"] in ("main", "manual") and p["status"] == 200 for p in m["pages"])
        if not main_ok:
            lines.append(f"- [ ] `{pid}`: {m['main']}  \n  save as `manual-main.html`. "
                         f"Why: {'; '.join(m['problems']) or 'not fetched'}")
        elif any("JavaScript" in p for p in m["problems"]):
            lines.append(f"- [ ] `{pid}`: {m['main']}  \n  save as `manual-main.html`. "
                         "Why: the page builds its text with JavaScript")
    for pid in missing_url:
        lines.append(f"- [ ] `{pid}`: no URL known yet. Find the program's page, then save it as "
                     "`manual-main.html`.")
    CAPTURE_LIST.write_text("\n".join(lines) + "\n")
    return sum(1 for l in lines if l.startswith("- [ ]"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ids", help="comma-separated ids (default: every `in` row)")
    ap.add_argument("--dry-run", action="store_true", help="list the work, fetch nothing")
    ap.add_argument("--refetch", action="store_true", help="also fetch programs already saved")
    ap.add_argument("--plan-batches", type=int, metavar="KB",
                    help="print reader batches of about KB kilobytes for saved, unbatched programs")
    ap.add_argument("--ingest", nargs=2, metavar=("ID", "FILE"),
                    help="add a page saved by hand (HTML, or HTML pasted into a .md) to ID's folder")
    ap.add_argument("--source", help="with --ingest: the address the saved page came from")
    ap.add_argument("--date", help="with --ingest: the day it was saved (default: the file's date)")
    ap.add_argument("--wanted", nargs="+", type=Path, metavar="BATCH",
                    help="fetch the pages listed under `wanted` in these step 3 batch files")
    args = ap.parse_args()
    if args.wanted:
        return fetch_wanted(args.wanted)
    if args.plan_batches:
        return plan_batches(args.plan_batches)
    if args.ingest:
        if not args.source:
            ap.error("--ingest needs --source")
        return ingest(args.ingest[0], Path(args.ingest[1]), args.source, args.date)

    rows = in_rows()
    if args.ids:
        want = set(args.ids.split(","))
        rows = [r for r in rows if r[0] in want]
        unknown = want - {r[0] for r in rows}
        if unknown:
            print("not `in` rows:", ", ".join(sorted(unknown)))
    elif not args.refetch:  # never fetch a site twice: skip programs already saved
        done = [r for r in rows if (PAGES / r[0] / "manifest.json").exists()]
        rows = [r for r in rows if r not in done]
        print(f"skipping {len(done)} programs already saved (--refetch to fetch them again)")
    missing_url = [pid for pid, url in rows if not url]
    by_domain: dict[str, list] = {}
    for pid, url in rows:
        if url:
            by_domain.setdefault(domain_of(url), []).append((pid, url))
    print(f"{len(rows)} programs, {len(by_domain)} domains, {len(missing_url)} without a URL")
    if args.dry_run:
        for name, progs in sorted(by_domain.items(), key=lambda kv: -len(kv[1])):
            print(f"  {name}: {', '.join(p for p, _ in progs)}")
        return 0

    lock = threading.Lock()
    def log(msg):
        with lock:
            print(msg, flush=True)

    all_results: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=MAX_DOMAINS_AT_ONCE) as pool:
        futures = [pool.submit(work_domain, Domain(name), progs, log)
                   for name, progs in by_domain.items()]
        for f in futures:
            all_results.update(f.result())
    if not args.ids:
        on_disk = {pid: json.loads((PAGES / pid / "manifest.json").read_text()) for pid, _ in in_rows()
                   if (PAGES / pid / "manifest.json").exists()}
        n = write_capture_list(on_disk, [pid for pid, url in in_rows() if not url])
        print(f"capture list: {n} pages -> {CAPTURE_LIST.relative_to(ROOT)}")
    ok = sum(1 for m in all_results.values()
             if any(p["role"] == "main" and p["status"] == 200 for p in m["pages"]))
    print(f"main page fetched for {ok} of {len(all_results)} programs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
