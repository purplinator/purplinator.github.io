"""Save the pages on the capture list from Saxon's own browser, one click per page.

The sites on opportunities/_notes/capture-list.md refuse scripts (bot checks,
firewalls, robots.txt) but let a person read them. This helper makes that
person's visit fast. It opens each program's page in the default browser, and
Saxon clicks a bookmark ("Save for REU list") on every page worth keeping: the
main page, eligibility, FAQ. The bookmark copies the page as the browser shows
it, with its address, to the clipboard. This script watches the clipboard, saves
each copy into the program's folder as a manual page (the same as --ingest in
fetch_program_pages.py), ticks the program's box on the capture list, and opens
the next program when Saxon presses Enter.

Nothing here talks to the program sites: the browser does, with Saxon at it.
The clipboard is read once a second while the helper runs. Anything on it that
does not start with the bookmark's marker line is ignored and never stored.

macOS only (pbpaste), since the saved pages live on the Mac. Run from the repo
root:

    uv run python scripts/capture_pages.py --bookmark    # once: opens a page to drag the bookmark from
    uv run python scripts/capture_pages.py               # every unticked program on the capture list
    uv run python scripts/capture_pages.py --ids amnh-astro,caltech-surf
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import re
import select
import subprocess
import sys
import urllib.parse
import webbrowser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_program_pages as fetch  # noqa: E402

MARKER = "SXCAPTURE 1"
BOOKMARK_PAGE = fetch.ROOT / "opportunities/_notes/sources/capture-bookmark.html"
ITEM = re.compile(r"^- \[ \] `([a-z0-9-]+)`: (\S+)(.*?)(?=^- \[|\Z)", re.M | re.S)

# The bookmark's code. It copies the page as the browser shows it (after its scripts ran),
# never sends it anywhere, and shows a note in the corner of the page for two seconds.
BOOKMARK_JS = r"""(function(){
var d=document,h='<!DOCTYPE html>\n'+d.documentElement.outerHTML;
var t='SXCAPTURE 1\n'+location.href+'\n'+new Date().toISOString()+'\n'+h;
function show(m,c){var b=d.createElement('div');b.textContent=m;
b.style.cssText='position:fixed;top:12px;right:12px;z-index:2147483647;background:'+c+
';color:#fff;font:15px sans-serif;padding:10px 14px;border-radius:6px';
d.body.appendChild(b);setTimeout(function(){b.remove();},2500);}
var good='Copied for the REU list.',bad='Could not copy this page. Use File, Save Page As.';
var a=d.createElement('textarea');a.value=t;a.setAttribute('readonly','');
a.style.cssText='position:fixed;top:-1000px;left:0';d.body.appendChild(a);a.select();
var ok=false;try{ok=d.execCommand('copy');}catch(e){}a.remove();
if(ok){show(good,'#1a7f37');}
else if(navigator.clipboard){navigator.clipboard.writeText(t).then(
function(){show(good,'#1a7f37');},function(){show(bad,'#b42318');});}
else{show(bad,'#b42318');}
})();"""


def bookmark_href() -> str:
    code = " ".join(line.strip() for line in BOOKMARK_JS.splitlines())
    return "javascript:" + urllib.parse.quote(code, safe="(){};,.:=+'!*/[]")


def write_bookmark_page() -> Path:
    href = bookmark_href().replace("&", "&amp;").replace('"', "&quot;")
    BOOKMARK_PAGE.parent.mkdir(parents=True, exist_ok=True)
    BOOKMARK_PAGE.write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Capture bookmark</title>
<style>body{{font:17px/1.5 -apple-system,sans-serif;max-width:40em;margin:3em auto}}
a.bm{{display:inline-block;padding:.5em 1em;background:#4d1979;color:#fff;border-radius:6px;
text-decoration:none}}</style></head><body>
<h1>Capture bookmark</h1>
<p>Show the bookmarks bar (View, Always Show Bookmarks Bar in Chrome or Safari), then drag
this button onto it:</p>
<p><a class="bm" href="{href}">Save for REU list</a></p>
<p>Then run <code>uv run python scripts/capture_pages.py</code> from the website folder.
On each page it opens, wait until the page itself shows (not a "checking your browser"
screen), and click the bookmark. A green note in the corner means the helper has it.
Click it again on any other page of the same program worth keeping, such as eligibility
or a FAQ. Press Enter in the terminal for the next program.</p>
</body></html>
""")
    return BOOKMARK_PAGE


def read_clipboard() -> str:
    r = subprocess.run(["pbpaste"], capture_output=True, env={**os.environ, "LANG": "en_US.UTF-8"})
    return r.stdout.decode("utf-8", "replace")


def parse_capture(text: str) -> tuple[str, str, str] | None:
    """(url, when, html) from the bookmark's copy, or None for anything else."""
    if not text.startswith(MARKER + "\n"):
        return None
    parts = text.split("\n", 3)
    if len(parts) < 4 or not parts[1].startswith(("http://", "https://")):
        return None
    return parts[1].strip(), parts[2].strip(), parts[3]


def local_time(iso: str) -> str:
    try:
        t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone()
        return t.replace(tzinfo=None).isoformat(timespec="seconds")
    except ValueError:
        return dt.datetime.now().isoformat(timespec="seconds")


def capture_items(ids: set[str] | None) -> list[tuple[str, str, str]]:
    """(id, url, why) for each unticked line of the capture list."""
    out = []
    for m in ITEM.finditer(fetch.CAPTURE_LIST.read_text()):
        pid, url, rest = m.group(1), m.group(2), m.group(3)
        if ids is not None and pid not in ids:
            continue
        why = re.search(r"Why: (.*)", rest)
        out.append((pid, url if url.startswith("http") else "", why.group(1).strip() if why else ""))
    return out


def tick(pid: str):
    text = fetch.CAPTURE_LIST.read_text()
    fetch.CAPTURE_LIST.write_text(text.replace(f"- [ ] `{pid}`:", f"- [x] `{pid}`:", 1))


def check_page(html: str, url: str, expected: str) -> str | None:
    """A reason not to save this copy, or None."""
    if fetch.BOT_CHECK.search(html[:20000]):
        return "that is the site's bot check, not the page. Wait for the page, then click again."
    if expected and fetch.domain_of(url) != fetch.domain_of(expected):
        return (f"that page is on {urllib.parse.urlsplit(url).hostname}, not "
                f"{urllib.parse.urlsplit(expected).hostname}. Type a and Enter to keep it anyway.")
    return None


def next_command(timeout: float) -> str | None:
    """A line typed in the terminal, or None if nothing was typed within timeout seconds."""
    ready, _, _ = select.select([sys.stdin], [], [], timeout)
    if not ready:
        return None
    line = sys.stdin.readline()
    return "q" if line == "" else line.strip().lower()


def run(items, read_clip=read_clipboard, command=next_command, open_url=webbrowser.open,
        poll: float = 1.0) -> dict[str, int]:
    """Work through the programs. Returns pages saved per program."""
    seen = {hashlib.sha256(read_clip().encode()).hexdigest()}  # what was there before we began
    saved: dict[str, int] = {}
    try:
        work(items, read_clip, command, open_url, poll, seen, saved)
    except KeyboardInterrupt:
        print("\nStopped.")
    for pid in saved:
        tick(pid)
    return saved


def work(items, read_clip, command, open_url, poll, seen, saved):
    for i, (pid, url, why) in enumerate(items, 1):
        print(f"\n[{i}/{len(items)}] {pid}: {url or '(no address known: find the program page)'}")
        if why:
            print(f"  On the list because: {why}")
        if url:
            open_url(url)
        print("  Click the bookmark on each page worth keeping. Enter: next program. "
              "s: skip it. q: stop.")
        held = None  # a copy from another site, kept until Saxon says a or moves on
        urls_saved: set[str] = set()
        while True:
            cmd = command(poll)
            if cmd is not None:
                if cmd == "a" and held:
                    rec = fetch.ingest_body(pid, held[2].encode(), held[0], local_time(held[1]),
                                            "browser capture")
                    saved[pid] = saved.get(pid, 0) + 1
                    print(f"  saved page {rec['n']} ({rec['text_chars']} characters) from {held[0]}")
                    held = None
                    continue
                if cmd in ("", "s", "q"):
                    break
                print("  Enter, s, q, or a (to keep a page from another site).")
                continue
            text = read_clip()
            h = hashlib.sha256(text.encode()).hexdigest()
            if h in seen:
                continue
            seen.add(h)
            got = parse_capture(text)
            if got is None:
                continue
            page_url, when, html = got
            if page_url in urls_saved:
                print(f"  Already saved {page_url} for {pid}.")
                continue
            problem = check_page(html, page_url, url)
            if problem:
                print(f"  Not saved: {problem}")
                if "Type a" in problem:
                    held = got
                continue
            rec = fetch.ingest_body(pid, html.encode(), page_url, local_time(when), "browser capture")
            saved[pid] = saved.get(pid, 0) + 1
            urls_saved.add(page_url)
            note = "" if rec["text_chars"] >= 400 else " (very little text: is the page all there?)"
            print(f"  saved page {rec['n']} ({rec['text_chars']} characters) from {page_url}{note}")
        if saved.get(pid):
            tick(pid)
        if cmd == "q":
            return


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ids", help="comma-separated ids (default: every unticked program on the list)")
    ap.add_argument("--bookmark", action="store_true", help="write and open the page with the bookmark")
    args = ap.parse_args()
    if sys.platform != "darwin":
        print("This helper reads the clipboard with pbpaste, so it runs on the Mac.")
        return 1
    if args.bookmark:
        page = write_bookmark_page()
        webbrowser.open(page.as_uri())
        print(f"Opened {page}. Drag the button to the bookmarks bar.")
        return 0
    items = capture_items(set(args.ids.split(",")) if args.ids else None)
    if not items:
        print("Nothing unticked on the capture list.")
        return 0
    print(f"{len(items)} programs to capture. The bookmark is on "
          f"{BOOKMARK_PAGE if BOOKMARK_PAGE.exists() else 'the page --bookmark opens'}.")
    saved = run(items)
    print(f"\nSaved {sum(saved.values())} pages for {len(saved)} programs: {', '.join(saved) or 'none'}.")
    if saved:
        print("Next: the step 3 readers (fetch_program_pages.py --plan-batches 200 lists the new batches).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
