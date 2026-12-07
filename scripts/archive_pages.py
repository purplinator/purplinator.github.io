"""Save a dated Internet Archive copy of a program's main page, for programs with no date on any
page we hold (plan.md step 3c, Saxon's decision of 2026-12-07: an archived copy is a marked,
secondary source).

Every request goes through `pfetch`, so the archive's own limit in ~/.claude/tools/pfetch_hosts.json
holds (web.archive.org: 20 a day, Saxon's setting), along with robots.txt, the gap between requests and
the back-off. One request per program: the Wayback address with a target date redirects to the nearest
copy. A copy is saved into the program's folder like a page saved by hand, with the archive's viewer
address as its source and the copy's own date as its date, so `reading.txt` shows
"===== PAGE N (manual): https://web.archive.org/web/<timestamp>/<page>  fetched <copy date>".

Stops at the first answer that says try later (cap, cooldown), blocked or robots. Each result is
appended to opportunities/_notes/sources/archive-log.tsv, and a program already in the log is skipped.

    uv run python scripts/archive_pages.py --targets FILE        # a TSV whose first column is the id
    uv run python scripts/archive_pages.py --ids a,b --target 20250115
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_program_pages as fetch  # noqa: E402

LOG = fetch.PAGES.parent / "archive-log.tsv"
STOP = {3: "the archive blocks automated clients", 4: "robots.txt disallows it",
        5: "try later (daily cap, cooldown or busy)"}
STAMP = re.compile(r"web\.archive\.org/web/(\d{14})(?:id_)?/(.+)$")


def rows_by_id() -> dict:
    data = yaml.safe_load((fetch.ROOT / "opportunities/reu/programs.yml").read_text())
    rows = data if isinstance(data, list) else data["programs"]
    return {r["id"]: r for r in rows}


def logged() -> set[str]:
    if not LOG.exists():
        return set()
    return {line.split("\t")[0] for line in LOG.read_text().splitlines()[1:] if line}


def log(pid: str, result: str, copy: str = "", note: str = ""):
    new = not LOG.exists()
    with LOG.open("a") as f:
        if new:
            f.write("id\twhen\tresult\tcopy\tnote\n")
        f.write(f"{pid}\t{dt.datetime.now().isoformat(timespec='seconds')}\t{result}\t{copy}\t{note}\n")


def pfetch(url: str) -> tuple[int, str, str]:
    """(exit code, header lines, body) from `pfetch get --raw --full`."""
    r = subprocess.run(["pfetch", "get", "--raw", "--full", url], capture_output=True)
    out = r.stdout.decode("utf-8", "replace")
    lines = out.split("\n")
    head = []
    while lines and (lines[0].startswith("=== ") or lines[0].startswith("# ")):
        head.append(lines.pop(0))
    return r.returncode, "\n".join(head) + r.stderr.decode("utf-8", "replace"), "\n".join(lines)


def one(pid: str, page: str, target: str) -> int | None:
    """Fetch and save one copy. Returns an exit code that should stop the run, else None."""
    code, head, body = pfetch(f"https://web.archive.org/web/{target}000000id_/{page}")
    if code in STOP:
        print(f"{pid}: stopped, {STOP[code]}")
        return code
    final = re.search(r"final=(\S+)", head)
    status = re.search(r"status=(\d+)", head)
    if code != 0 or not status or status.group(1) != "200":
        why = status.group(0) if status else f"exit {code}"
        log(pid, "no copy", "", why)
        print(f"{pid}: no copy ({why})")
        return None
    m = STAMP.search(final.group(1) if final else "")
    if not m:
        log(pid, "unexpected", final.group(1) if final else "", "no timestamp in the final address")
        print(f"{pid}: no timestamp in the final address, not saved")
        return None
    stamp, original = m.group(1), m.group(2)
    viewer = f"https://web.archive.org/web/{stamp}/{original}"
    if fetch.BOT_CHECK.search(body[:20000]):
        log(pid, "bot check", viewer)
        print(f"{pid}: the copy is a bot check page, not saved")
        return None
    when = dt.datetime.strptime(stamp, "%Y%m%d%H%M%S").isoformat(timespec="seconds")
    rec = fetch.ingest_body(pid, body.encode(), viewer, when, "archived copy")
    log(pid, "saved", viewer, f"page {rec['n']}, {rec['text_chars']} characters")
    print(f"{pid}: saved page {rec['n']} from {viewer} ({rec['text_chars']} characters)")
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--targets", help="TSV file, first column the program id")
    ap.add_argument("--ids", help="comma-separated ids")
    ap.add_argument("--target", default="20260115", help="date to look near, YYYYMMDD (default 20260115)")
    args = ap.parse_args()
    ids = (args.ids.split(",") if args.ids else
           [line.split("\t")[0] for line in Path(args.targets).read_text().splitlines() if line.strip()])
    rows, done = rows_by_id(), logged()
    for pid in ids:
        if pid in done:
            continue
        if pid not in rows:
            print(f"{pid}: not in programs.yml, skipped")
            continue
        if one(pid, rows[pid]["url"], args.target) is not None:
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
