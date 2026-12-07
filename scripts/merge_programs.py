"""Check a step 3 batch against the saved pages and merge it into programs.yml.

A batch is a YAML list written by a reading agent from the saved pages in
opportunities/_notes/sources/pages/<id>/ (see opportunities/_notes/step3-brief.md).
Each entry carries the schema fields plus:

    evidence:   field -> {page: N, quote: "..."}, N being the page number in
                the program's manifest.json (the "===== PAGE N" lines of reading.txt)
    review:     notes for the checker and the lead (dropped at merge)
    wanted:     page addresses the agent needed but did not have (dropped)

An entry missing a field that verified rows require (host, location, status,
kind or area, usually because no page could be read) is written unverified,
with a comment saying why, so it stays out of the CSV but keeps its links.

This script, not the agent, sets three fields:

    last_verified    the oldest fetch date among the pages the evidence cites, leaving out
                     the pages cited only for expected_deadline and expected_cycle, and
                     archived copies (web.archive.org) altogether
                     (the main page if it cites none)
    source_url       the address of the page the deadline quote came from
    expected_source  the address of the page the expected_deadline quote came
                     from (a web.archive.org address for an archived copy)

It refuses a batch entry when:
  * the id is not a row marked `in` in candidates.md
  * a key is outside the schema
  * a quote is not word for word in the page it names (spacing ignored)
  * a deadline quote does not contain the deadline's year
  * an expected_deadline quote does not contain the date's month (its name or
    usual abbreviation) and day, or, when expected_cycle is set, neither that
    quote nor a second one under expected_cycle contains that year
  * a deadline, an expected_deadline, a non-null flag, a status other than
    unknown, a season_note, a year_limits or (with no deadline) a
    usual_deadline has no evidence
  * a link is not one the program's saved pages show
  * note or season_note carries an email address or a phone number

Then it writes every accepted entry into programs.yml as text, in schema order,
keeping the file's header and comments as they are. An unverified seed row with
the same id is replaced. A verified row is replaced only with
--replace-verified, after a diff is printed. Nothing is written unless
check_programs.py --no-net passes on the result.

Run from the repo root:

    uv run python scripts/merge_programs.py opportunities/_notes/sources/batches/batch-00.yml
    uv run python scripts/merge_programs.py <batch.yml> --write
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_programs import DATA, FLAGS, KEYS, MONTHS, REQUIRED_VERIFIED, URL_KEYS, as_date  # noqa: E402
from fetch_program_pages import PAGES, in_rows  # noqa: E402

EXTRA = {"evidence", "review", "wanted"}
SET_HERE = {"last_verified", "source_url", "expected_source"}
# Evidence for these fields is about an earlier cycle by design (often a dated archived copy), so
# its pages do not count toward last_verified, the day the season fields were last read.
HISTORICAL = {"expected_deadline", "expected_cycle"}
# A dated archived copy is never the program's own page read that day, whatever it is cited for.
ARCHIVED = re.compile(r"^https?://web\.archive\.org/")
# Portal entry pages a program's own pages may not link, accepted anyway
# (Saxon, 2026-12-02: ETAP's search beats ETAP's home page as an apply link).
PORTAL_ENTRY = {"https://etap.nsf.gov/search"}
CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b")
# A month as pages write it: the full name or the usual abbreviation (Feb,
# Sept), capitalized or in capitals, so the verb "may" is not read as May.
MONTH_RE = {
    i: re.compile(r"\b(?:" + "|".join(f"{w}|{w.upper()}" for w in
                  dict.fromkeys([m, m[:3], "Sept" if m == "September" else m[:3]])) + r")\b")
    for i, m in enumerate(MONTHS, 1)
}


def squash(text: str) -> str:
    """Spacing-insensitive form for quote matching. Curly quotes and dashes
    are folded too, since agents retype them."""
    text = text.translate(str.maketrans({"‘": "'", "’": "'", "“": '"',
                                         "”": '"', "–": "-", "—": "-",
                                         " ": " "}))
    return " ".join(text.split())


def date_quote_problems(field: str, date: dt.date, quote: str) -> list[str]:
    """What a quote for a month and day lacks. The day must sit next to the
    month ("February 15", "Feb. 15th", "15 February", "15th of February"), so
    an 11 in "11:59 PM" or a 1 in "$1,000" does not count. A numeric U.S. date
    (2/15 or 02/15/2025) holds both."""
    problems = []
    if re.search(rf"(?<!\d)0?{date.month}/0?{date.day}(?!\d)", quote):
        return problems
    month = MONTH_RE[date.month].pattern
    if not MONTH_RE[date.month].search(quote):
        problems.append(f"{field} quote does not contain the month {MONTHS[date.month - 1]}")
    elif not (re.search(rf"{month}\.?,?\s+0?{date.day}(?:st|nd|rd|th)?(?!\d)", quote) or
              re.search(rf"(?<!\d)0?{date.day}(?:st|nd|rd|th)?\s+(?:of\s+)?{month}", quote)):
        problems.append(f"{field} quote does not give the day {date.day} next to the month "
                        f"(\"{MONTHS[date.month - 1]} {date.day}\" or \"{date.day} {MONTHS[date.month - 1]}\")")
    return problems


def check_entry(e: dict, known: set[str]) -> tuple[list[str], dict]:
    """Return (problems, the entry ready to write)."""
    pid = e.get("id")
    problems = []
    if pid not in known:
        return [f"id '{pid}' is not a row marked `in` in candidates.md"], {}
    for k in e:
        if k not in KEYS and k not in EXTRA:
            problems.append(f"unknown key '{k}'")
    folder = PAGES / pid
    mf = folder / "manifest.json"
    if not mf.exists():
        return problems + ["no saved pages for this program"], {}
    manifest = json.loads(mf.read_text())
    pages = {p["n"]: p for p in manifest["pages"] if p.get("file")}
    if not pages:
        return problems + ["no saved page with text for this program"], {}
    texts = {n: squash((folder / p["file"]).read_text()) for n, p in pages.items()}
    every = " ".join(texts.values())
    known_urls = {p["url"] for p in manifest["pages"]} | {p["final_url"] for p in manifest["pages"]}
    known_urls |= set(manifest["links_not_fetched"])

    ev = e.get("evidence") or {}
    cited = []
    for field, item in ev.items():
        if not isinstance(item, dict) or "quote" not in item or "page" not in item:
            problems.append(f"evidence for {field} needs page and quote")
            continue
        n = item["page"]
        if n not in texts:
            problems.append(f"evidence for {field} names page {n}, which was not saved")
            continue
        q = squash(str(item["quote"]))
        if len(q) < 8 or q not in texts[n]:
            problems.append(f"quote for {field} is not word for word on page {n}: \"{item['quote'][:80]}\"")
            continue
        if field not in HISTORICAL and not ARCHIVED.search(pages[n].get("final_url", "")):
            cited.append(n)

    needs = []
    if e.get("deadline") is not None:
        needs.append("deadline")
        year = str(e["deadline"])[:4]
        if "deadline" in ev and year not in str(ev["deadline"].get("quote", "")):
            problems.append(f"deadline quote does not contain the year {year}")
    elif e.get("usual_deadline") is not None:
        needs.append("usual_deadline")
    expected = None
    if e.get("expected_deadline") is not None:
        needs.append("expected_deadline")
        try:
            expected = as_date(e["expected_deadline"])
        except ValueError:
            problems.append(f"expected_deadline '{e['expected_deadline']}' is not a YYYY-MM-DD date")
        item = ev.get("expected_deadline")
        if expected and isinstance(item, dict):
            quote = str(item.get("quote", ""))
            problems += date_quote_problems("expected_deadline", expected, quote)
            cycle = e.get("expected_cycle")
            if cycle is not None:
                second = ev.get("expected_cycle")
                quotes = [quote] + ([str(second.get("quote", ""))] if isinstance(second, dict) else [])
                if not any(str(cycle) in q for q in quotes):
                    problems.append(f"no quote for expected_deadline or expected_cycle contains "
                                    f"the year {cycle}")
    needs += [k for k in FLAGS if e.get(k) is not None]
    if e.get("status") not in (None, "unknown"):
        needs.append("status")
    for k in ("season_note", "year_limits"):
        if e.get(k):
            needs.append(k)
    for k in needs:
        if k not in ev:
            problems.append(f"{k} is set but has no evidence")

    for k in URL_KEYS:
        v = e.get(k)
        if v and k not in SET_HERE and v not in known_urls and v not in every and v not in PORTAL_ENTRY:
            problems.append(f"{k} {v} is not a link on the saved pages")
    for k in ("note", "season_note"):
        if e.get(k) and CONTACT.search(str(e[k])):
            problems.append(f"{k} contains an email address or phone number")

    out = {k: e.get(k) for k in KEYS}
    use = [n for n in cited] or [min(pages)]
    out["last_verified"] = min(dt.date.fromisoformat(pages[n]["fetched_at"][:10]) for n in use)
    out["source_url"] = None
    if e.get("deadline") is not None and "deadline" in ev and ev["deadline"].get("page") in pages:
        out["source_url"] = pages[ev["deadline"]["page"]]["final_url"]
    out["expected_source"] = None
    item = ev.get("expected_deadline")
    if e.get("expected_deadline") is not None and isinstance(item, dict) and item.get("page") in pages:
        out["expected_source"] = pages[item["page"]]["final_url"]
    # An entry missing a field every verified row needs (host, location,
    # status, kind, area: usually a program with no readable pages) is kept,
    # with its links, but unverified, so it stays out of the CSV. A missing
    # date or way to apply no longer holds a row back (Saxon, 2026-12-02).
    missing = [k for k in REQUIRED_VERIFIED if out.get(k) in (None, "", [])]
    if missing:
        out["last_verified"] = None
        out["_held"] = missing
    return problems, out


def evidence_sheet(batch: Path) -> Path:
    """<batch>-evidence.md: each entry's values beside the page text around
    each quote, so the checking agent judges quotes without reading every page."""
    out = [f"# Evidence for {batch.stem}", "",
           "Each quote is shown inside the page text around it (about 400 characters each side). "
           "The merge script has already confirmed every quote is word for word on its page.", ""]
    for e in yaml.safe_load(batch.read_text()) or []:
        pid = e.get("id")
        out += [f"## {pid}", ""]
        for k in KEYS:
            if k not in SET_HERE and e.get(k) not in (None, "", []):
                out.append(f"- {k}: {e[k]}")
        for r in e.get("review") or []:
            out.append(f"- review: {r}")
        mf = PAGES / str(pid) / "manifest.json"
        pages = {p["n"]: p for p in json.loads(mf.read_text())["pages"] if p.get("file")} if mf.exists() else {}
        for field, item in (e.get("evidence") or {}).items():
            n, q = item.get("page"), squash(str(item.get("quote", "")))
            text = squash((PAGES / pid / pages[n]["file"]).read_text()) if n in pages else ""
            i = text.find(q)
            ctx = text[max(0, i - 400): i + len(q) + 400] if i >= 0 else "(quote not found)"
            out += ["", f"### {field} = {e.get(field)!r} (page {n})", "", f"> {ctx}"]
        out.append("")
    path = batch.with_name(batch.stem + "-evidence.md")
    path.write_text("\n".join(out) + "\n")
    return path


def render(e: dict) -> str:
    """One entry as YAML text in schema order, in the file's own style."""
    lines = []
    for i, k in enumerate(KEYS):
        v = e.get(k)
        if v is None:
            s = "null"
        elif isinstance(v, bool):
            s = "true" if v else "false"
        elif isinstance(v, (int, dt.date)):
            s = str(v)
        elif isinstance(v, list):
            s = "[" + ", ".join(str(x) for x in v) + "]"
        elif k in URL_KEYS and re.fullmatch(r"https?://\S+", str(v)) and " #" not in str(v):
            s = str(v)
        elif k in ("id", "kind", "status", "applies_via") and re.fullmatch(r"[a-z0-9-]+", str(v)):
            s = str(v)  # slugs stay bare, as in the hand-written entries
        else:
            s = json.dumps(str(v), ensure_ascii=False)
        lines.append(("- " if i == 0 else "  ") + f"{k}: {s}")
    if e.get("_held"):
        lines.insert(0, f"# Not verified: its pages give no {', '.join(e['_held'])} (as of "
                        f"{dt.date.today()}).")
    return "\n".join(lines) + "\n"


def split_blocks(text: str) -> list[tuple[str | None, str]]:
    """The file as (id or None, text) pieces: one piece per entry, None for
    everything else (header, comments, blank lines)."""
    pieces, cur_id, cur = [], None, []
    for line in text.splitlines(keepends=True):
        m = re.match(r"- id:\s*[\"']?([a-z0-9-]+)", line)
        if m:
            held = cur.pop() if cur_id is None and cur and cur[-1].startswith("# Not verified:") else None
            if cur:
                pieces.append((cur_id, "".join(cur)))
            cur_id, cur = m.group(1), ([held] if held else []) + [line]
        elif cur_id is not None and line.startswith("  "):
            cur.append(line)
        else:
            if cur_id is not None:
                pieces.append((cur_id, "".join(cur)))
                cur_id, cur = None, []
            cur.append(line)
    if cur:
        pieces.append((cur_id, "".join(cur)))
    return pieces


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("batches", nargs="+", type=Path)
    ap.add_argument("--write", action="store_true", help="write programs.yml (default: report only)")
    ap.add_argument("--sheet", action="store_true",
                    help="also write <batch>-evidence.md for the checking agent")
    ap.add_argument("--replace-verified", action="store_true",
                    help="allow replacing an entry that is already verified")
    args = ap.parse_args()

    known = {pid for pid, _ in in_rows()}
    if args.sheet:
        for b in args.batches:
            print("evidence sheet:", evidence_sheet(b))
    accepted, refused = [], 0
    for b in args.batches:
        for e in yaml.safe_load(b.read_text()) or []:
            problems, out = check_entry(e, known)
            if problems:
                refused += 1
                print(f"REFUSED {e.get('id')} ({b.name})")
                for p in problems:
                    print("    ", p)
            else:
                accepted.append(out)
                held = f", HELD unverified, no {', '.join(out['_held'])}" if out.get("_held") else ""
                print(f"ok      {out['id']}: last_verified {out['last_verified']}, "
                      f"deadline {out['deadline']}, status {out['status']}{held}")
    latest = {}
    for e in accepted:  # a later batch file (a re-read) replaces an earlier one
        if e["id"] in latest:
            print(f"note    {e['id']}: the later batch file replaces the earlier entry")
        latest[e["id"]] = e
    accepted = list(latest.values())
    print(f"{len(accepted)} accepted, {refused} refused")
    if not accepted:
        return 1 if refused else 0

    text = DATA.read_text()
    current = {pid: block for pid, block in split_blocks(text) if pid}
    existing = {e["id"]: e for e in yaml.safe_load(text) or []}
    new_ids = {e["id"] for e in accepted}
    for e in accepted:
        old = existing.get(e["id"])
        if old and old.get("last_verified") and not args.replace_verified:
            print(f"\n{e['id']} is already verified. Diff (rerun with --replace-verified to take it):")
            sys.stdout.writelines(difflib.unified_diff(
                current[e["id"]].splitlines(True), render(e).splitlines(True), "programs.yml", "batch"))
            new_ids.discard(e["id"])
    # A replaced entry keeps its place in the file, so a merge's diff shows only what changed.
    # Entries the file does not hold yet go at the end.
    taking = {e["id"]: e for e in accepted if e["id"] in new_ids}
    body = "".join(render(taking.pop(pid)) if pid in taking else block
                   for pid, block in split_blocks(text)).rstrip("\n") + "\n"
    for e in taking.values():
        body += "\n" + render(e)

    with tempfile.NamedTemporaryFile("w", suffix=".yml", delete=False) as tmp:
        tmp.write(body)
    check = subprocess.run([sys.executable, str(Path(__file__).parent / "check_programs.py"),
                            "--file", tmp.name, "--no-net"], capture_output=True, text=True)
    errors = [line for line in check.stdout.splitlines() if line.startswith("ERROR")]
    print(check.stdout.splitlines()[0] if check.stdout else check.stderr)
    for line in errors:
        print(line)
    if errors:
        print("Not written: fix the errors above.")
        return 1
    if args.write:
        DATA.write_text(body)
        print(f"wrote {len(new_ids)} entries to {DATA.relative_to(DATA.parents[2])}")
    else:
        print(f"would write {len(new_ids)} entries (add --write)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
