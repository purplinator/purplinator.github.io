"""Check the summer research list for problems before a push.

Reads undergrad/reu/programs.yml (schema in its header) and reports, one
line each:

  errors (exit 1)
    * unknown keys, so a typo such as `deadine` cannot hide
    * missing id, title, url or summer on any entry
    * an id that is not a lowercase slug, or the same id twice
    * a kind, status, applies_via or area tag outside the vocabulary
    * a flag that is not true, false or null
    * a date that is not YYYY-MM-DD, or a usual_deadline in the wrong form
    * an expected_deadline on a row that has a deadline, or outside the
      application season of its summer (August to December of the year before,
      January to July of the summer's year)
    * an expected_cycle that is not one of the two summers before, an
      expected_deadline on a cancelled row, or an
      expected_cycle or expected_source with no expected_deadline
    * an email address or phone number in note or season_note (the repo is
      public, and people's contact details never go in it)
    * on verified entries: a missing required field, a deadline with no
      source_url, or an expected_deadline with no expected_source
    * a glossary term in the TERMS list of _reu.ejs with no {#id} entry in
      glossary.qmd (the list would link the top of the glossary and the
      bubble would not show)
    * a link that fails to load (skip with --no-net). Internet Archive copies
      (web.archive.org) are never requested: a snapshot does not change, and
      the archive's request limit is kept for fetching.

  warnings
    * entries not verified yet (they stay out of the CSV)
    * entries last checked more than --stale days ago
    * entries still on an older summer than the current season
    * a deadline outside the year before or the year of its summer
    * the same title or program page twice
    * a link the site refused to a script (403 or 429): check it by hand
    * a link that asks for a sign-in (401), such as some Google Forms

Run from the repo root:

    uv run python scripts/check_programs.py
    uv run python scripts/check_programs.py --no-net --stale 45
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import urllib.robotparser

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_program_pages as fpp  # noqa: E402  (registrable domains, the refused-hosts list)

DATA = Path(__file__).resolve().parent.parent / "undergrad/reu/programs.yml"
TEMPLATE = DATA.parent / "_reu.ejs"
GLOSSARY = DATA.parent / "glossary.qmd"

# Every key an entry may have, in CSV order (expected_source and source_url
# are YAML only).
KEYS = [
    "id", "title", "host", "location", "deadline", "usual_deadline",
    "expected_deadline", "expected_cycle", "expected_source",
    "season_note", "status", "kind", "area", "applies_via", "noncitizens",
    "year_limits", "community_college", "apply_url", "eligibility_url",
    "projects_url", "url", "summer", "last_verified", "note", "source_url",
]
REQUIRED_ALWAYS = ["id", "title", "url", "summer"]
# usual_deadline and applies_via may be null on a verified row: a program whose
# pages give no date or no way to apply is still listed (Saxon, 2026-12-02).
REQUIRED_VERIFIED = [
    "host", "location", "status", "kind", "area",
]
FLAGS = ["noncitizens", "community_college"]
URL_KEYS = ["url", "apply_url", "eligibility_url", "projects_url", "source_url",
            "expected_source"]

KINDS = {"nsf-reu", "national-lab", "nasa", "other"}
STATUSES = {"confirmed", "awaiting-funding", "cancelled", "unknown"}
VIA = {"etap", "nasa-gateway", "doe-wdts", "own"}
AREAS = {
    "astronomy", "astrophysics", "planetary", "solar", "space",
    "particle", "nuclear", "condensed-matter", "optics", "amo",
    "plasma", "gravitational", "biophysics", "computational",
    "physics-general", "education", "medical-physics",
    # related fields (Saxon, 2026-12-07: list more rather than fewer, and tag them so a
    # physics student can see a program centred on another field)
    "engineering", "materials", "chemistry", "biology", "earth-science", "mathematics",
}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MONTHS = ("January February March April May June July August "
          "September October November December").split()
CONTACT_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b")
USUAL_RE = re.compile(r"^(rolling|(early|mid|late) (" + "|".join(MONTHS) + "))$")


def season(today: dt.date) -> int:
    """Next summer, rolling over on August 1. Same rule as _reu.ejs."""
    return today.year + 1 if today.month >= 8 else today.year


def in_season(date: dt.date, summer: int) -> bool:
    """The application season of a summer: its own year or the year before."""
    return date.year in (summer - 1, summer)


def archived(url: str) -> bool:
    """An Internet Archive copy rather than the program's own page."""
    return host_of(url) == "web.archive.org"


def as_date(value) -> dt.date | None:
    """PyYAML turns unquoted dates into date objects. Accept both forms."""
    if value is None or isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value))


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

USER_AGENT = "Mozilla/5.0 (compatible; saxonstockton.com link check)"
# Politeness (Saxon, 2026-11-10: never flood a domain). Requests to one
# registrable domain (columbia.edu, nasa.gov) go one at a time, at least
# max(--gap, MIN_GAP) seconds apart, robots.txt included. Different domains run
# side by side, at most MAX_HOSTS_AT_ONCE of them. A 403 or 429 stops all further
# requests to that domain for this run. Hosts on fetch_program_pages.HUMAN_ONLY
# (they refused scripts before) are never asked, and a page robots.txt disallows
# is not fetched: both are reported as "check by hand".
MIN_GAP = 5.0
MAX_HOSTS_AT_ONCE = 6


def fetch(url: str) -> tuple[str, str | None, bool]:
    """(url, problem or None, problem is only a warning)."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20, context=SSL_CONTEXT) as resp:
            return url, None if resp.status < 400 else f"HTTP {resp.status}", False
    except urllib.error.HTTPError as e:
        if e.code == 401:  # e.g. a Google Form that requires signing in
            return url, "HTTP 401, the page asks for a sign-in", True
        return url, f"HTTP {e.code}", e.code in (403, 429)
    except Exception as e:  # timeouts, DNS, TLS
        return url, type(e).__name__, False


def host_of(url: str) -> str:
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def check_domain(urls: list[str], gap: float) -> list[tuple[str, str | None, bool]]:
    """Check one registrable domain's URLs in order, one request at a time, gap seconds
    apart (robots.txt requests included), stopping on 403 or 429."""
    results, stopped, robots = [], None, {}
    last = [0.0]

    def wait():
        pause = last[0] + gap - time.monotonic()
        if pause > 0:
            time.sleep(pause)
        last[0] = time.monotonic()

    for url in urls:
        if fpp.human_only(url):
            results.append((url, "not checked, this host refuses scripts (check by hand)", True))
            continue
        if stopped:
            results.append((url, f"not checked, the domain answered {stopped} earlier", True))
            continue
        parts = urllib.parse.urlsplit(url)
        origin = f"{parts.scheme}://{parts.netloc}"
        if origin not in robots:
            wait()
            rp = urllib.robotparser.RobotFileParser()
            _, problem, _ = fetch_robots(origin + "/robots.txt", rp)
            robots[origin] = rp if problem is None else None
        rp = robots[origin]
        if rp is not None and not rp.can_fetch(USER_AGENT, url):
            results.append((url, "not checked, robots.txt disallows it (check by hand)", True))
            continue
        wait()
        result = fetch(url)
        results.append(result)
        if result[1] in ("HTTP 403", "HTTP 429"):
            stopped = result[1]
    return results


def fetch_robots(url: str, rp) -> tuple[str, str | None, bool]:
    """Read one robots.txt into rp. A missing file allows everything."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20, context=SSL_CONTEXT) as resp:
            rp.parse(resp.read(500_000).decode("utf-8", "replace").splitlines())
            return url, None, False
    except urllib.error.HTTPError as e:
        rp.parse([] if e.code == 404 else ["User-agent: *", "Disallow: /"])
        return url, None, False
    except Exception as e:  # timeouts, DNS, TLS: the page check reports the problem
        return url, type(e).__name__, False


def glossary_term_errors() -> list[str]:
    """TERMS ids in _reu.ejs that have no entry in glossary.qmd."""
    block = re.search(r"var TERMS = \[(.*?)\];", TEMPLATE.read_text(), re.S)
    if not block:
        return [f"{TEMPLATE.name}: no TERMS list found"]
    ids = re.findall(r'\[\s*"([a-z0-9-]+)"\s*,', block.group(1))
    anchors = set(re.findall(r"\{#([a-z0-9-]+)\}", GLOSSARY.read_text()))
    return [f"{TEMPLATE.name}: term '{i}' has no {{#{i}}} entry in {GLOSSARY.name}"
            for i in ids if i not in anchors]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-net", action="store_true", help="skip the link check")
    ap.add_argument("--stale", type=int, default=60, help="days before a check counts as stale")
    ap.add_argument("--file", type=Path, default=DATA, help="data file (default: the real one)")
    ap.add_argument("--gap", type=float, default=3.0,
                    help="seconds between requests to the same host (minimum 3)")
    args = ap.parse_args()

    entries = yaml.safe_load(args.file.read_text()) or []
    today = dt.date.today()
    now_season = season(today)
    errors, warnings = [], []
    seen = {"id": {}, "title": {}, "url": {}}
    links: dict[str, list[str]] = {}  # url -> entries that use it
    verified_count = 0

    for i, e in enumerate(entries, 1):
        tag = f"[{i}] {e.get('id') or e.get('title') or 'no id'}"
        err = lambda msg: errors.append(f"{tag}: {msg}")
        warn = lambda msg: warnings.append(f"{tag}: {msg}")

        for k in e:
            if k not in KEYS:
                err(f"unknown key '{k}'")
        for k in REQUIRED_ALWAYS:
            if e.get(k) in (None, ""):
                err(f"missing '{k}'")

        if e.get("id") and not ID_RE.match(str(e["id"])):
            err(f"id '{e['id']}' is not a lowercase slug")
        if e.get("kind") is not None and e["kind"] not in KINDS:
            err(f"unknown kind '{e['kind']}'")
        if e.get("status") is not None and e["status"] not in STATUSES:
            err(f"unknown status '{e['status']}'")
        if e.get("applies_via") is not None and e["applies_via"] not in VIA:
            err(f"unknown applies_via '{e['applies_via']}'")
        for a in e.get("area") or []:
            if a not in AREAS:
                err(f"unknown area tag '{a}'")
        for k in FLAGS:
            if e.get(k) not in (True, False, None):
                err(f"'{k}' must be true, false or null, not '{e[k]}'")
        if e.get("usual_deadline") is not None and not USUAL_RE.match(str(e["usual_deadline"])):
            err(f"usual_deadline '{e['usual_deadline']}' should look like 'early February' or 'rolling'")

        for k in ("note", "season_note"):
            if e.get(k) and CONTACT_RE.search(str(e[k])):
                err(f"{k} contains an email address or phone number")

        try:
            deadline = as_date(e.get("deadline"))
            checked = as_date(e.get("last_verified"))
            expected = as_date(e.get("expected_deadline"))
        except ValueError as exc:
            err(f"bad date ({exc})")
            deadline = checked = expected = None

        cycle = e.get("expected_cycle")
        if expected and e.get("deadline") is not None:
            err("expected_deadline is set but so is deadline (expected is only for rows with no deadline)")
        if cycle is not None:
            if e.get("expected_deadline") is None:
                err("expected_cycle is set but expected_deadline is not")
            if not isinstance(cycle, int) or isinstance(cycle, bool):
                err(f"expected_cycle '{cycle}' should be a year such as 2026, or null")
            elif isinstance(e.get("summer"), int) and cycle not in (e["summer"] - 1, e["summer"] - 2):
                err(f"expected_cycle {cycle} is not one of the two summers before {e['summer']} "
                    "(older dates stay as usual_deadline only, plan.md step 3c)")
        if expected and e.get("status") == "cancelled":
            err("expected_deadline is set on a cancelled row (a program that is not running gets none)")
        if e.get("expected_source") and e.get("expected_deadline") is None:
            err("expected_source is set but expected_deadline is not")

        if checked is None:
            warn("not verified yet, so it stays out of the CSV")
        else:
            verified_count += 1
            for k in REQUIRED_VERIFIED:
                if e.get(k) in (None, "", []):
                    err(f"verified but missing '{k}'")
            if deadline and not e.get("source_url"):
                err("verified deadline has no source_url")
            if expected and not e.get("expected_source"):
                err("verified expected_deadline has no expected_source")
            if (today - checked).days > args.stale:
                warn(f"last checked {checked}, over {args.stale} days ago")

        summer = e.get("summer")
        if isinstance(summer, int):
            if summer < now_season:
                warn(f"still on summer {summer}, the season is {now_season}")
            if deadline and not in_season(deadline, summer):
                warn(f"deadline {deadline} is an odd year for summer {summer}")
            if expected and expected.year != (summer - 1 if expected.month >= 8 else summer):
                err(f"expected_deadline {expected} is not in the season of summer {summer} "
                    f"(August to December {summer - 1}, January to July {summer})")

        for key, store in seen.items():
            v = e.get(key)
            if v in store:
                (err if key == "id" else warn)(f"same {key} as entry {store[v]}")
            elif v:
                store[v] = i

        for k in URL_KEYS:
            if e.get(k) and not archived(e[k]):
                links.setdefault(e[k], []).append(f"{tag} {k}")

    errors.extend(glossary_term_errors())

    if not args.no_net and links:
        by_domain: dict[str, list[str]] = {}
        for url in links:
            by_domain.setdefault(fpp.domain_of(url), []).append(url)
        with ThreadPoolExecutor(max_workers=MAX_HOSTS_AT_ONCE) as pool:
            batches = pool.map(lambda urls: check_domain(urls, max(args.gap, MIN_GAP)), by_domain.values())
            for url, problem, soft in (r for batch in batches for r in batch):
                if problem:
                    where = "; ".join(links[url])
                    msg = f"{where}: link {'refused a script' if soft else 'failed'}, {problem}: {url}"
                    (warnings if soft else errors).append(msg)

    print(f"{len(entries)} entries ({verified_count} verified), season {now_season}, "
          f"{len(links)} links{' (not checked)' if args.no_net else ''}, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    for line in errors:
        print("ERROR  ", line)
    for line in warnings:
        print("warn   ", line)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
