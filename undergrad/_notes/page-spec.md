# REU list page: spec for the rough draft (2026-12-06)

From the advisor's review of 2026-12-06, adopted by the lead. Saxon asked for a rough-draft page live
that night. T = in tonight's draft, L = later.

## Facts the spec rests on (counted from programs.yml on 2026-12-06)

- 159 verified rows. 71 have a summer 2027 deadline ahead (Dec 1, Jan 26, Feb 36, Mar 8), 1 has passed
  (noirlab-chile), and 87 have no 2027 date: 52 with a usual time, 35 with none. Grouping by usual
  month is therefore a main part of the design, not an edge case.
- `_reu.ejs` before this build showed no apply, eligibility or projects links, no flags, no
  `usual_deadline` and no year limits.
- Two placeholder sentences in index.qmd contradicted the data ("Many are waiting on funding news",
  true of 4 of 88 rows, and ETAP as the portal most NSF REU sites use, 43 ETAP rows against 110 NSF REU
  rows). They leave the page with the other placeholder text.

## 1. The page

Order (T): banner, computed summary line, jump row of month links, legend, H2 "Deadline ahead", H2 "No
2027 deadline posted yet", H2 "Deadline passed" (last), H2 "Other lists".

- Deadline ahead (T): one `<section>` per month, `<h3 id="due-2027-01">January 2027</h3>` with a count,
  entries by date then title. Headings inside the raw HTML get no table-of-contents entry, so ids are
  set by hand and the jump row links them.
- No 2027 deadline (T): sections by usual time, in season order from August: November or December,
  January, February, March, April or later, Rolling, No usual date known, then "Not running in summer
  2027" (the cancelled rows, pulled out of the others). Inside a section: early, mid, late, then title.
- Passed (T): flat, most recent first.
- Rows with `last_verified: null` are left out (nrao-nac). Acceptance: 71 + 87 + 1 = 159 entries.
- Script (T): move only entries whose group changed into the target box's catch list, re-sort passed,
  recount groups and months, set `hidden` on empty month sections. Test at faked dates 2027-02-02 and
  2027-08-02. Every built `data-deadline` is YYYY-MM-DD or empty. Without JavaScript the build-time
  grouping stands.

One entry (T), everything visible, no `<details>`, so Ctrl-F and print work:

- Date rail on the left (5rem, a line above the title under 576px). Dated: `<time datetime>` "Jan 31"
  bold in `--sx-primary`, plus the weekday. Undated: "Usually late January" muted, plus "2027 date not
  posted". Neither: "No date posted". Solid left border for dated, dashed for undated, so the
  difference is in words and shape, not colour.
- Title linking to `url`. Host and location. `note` as the snippet. `season_note` under it, muted,
  prefixed "Summer 2027:".
- Chips: kind, up to 4 area tags then "+N", "Apply on ETAP", and status only when it informs:
  "Awaiting funding", "Not running in summer 2027", "Confirmed for 2027" (confirmed with no date),
  "Not confirmed for 2027" (unknown with a date).
- Facts, only what the page states: `noncitizens` true as a primary chip "Open without U.S.
  citizenship or a green card", false as plain text "Not open without U.S. citizenship or a green card"
  (this wording, because the field cannot tell citizens-only from citizens and residents),
  `community_college` true or false in the CSV header's words, `year_limits` as "Year in school: ...".
  Null prints nothing, and the legend says so.
- Links row: Apply, Eligibility, Projects, each only when set, each with `aria-label` "Apply: <title>",
  44px tap height, no `target=_blank`.
- Foot: "Checked Dec 2, 2026" in `<time>`, and "Report a correction" (mailto, the id in the subject).

Dark mode and contrast (T): tokens only. Remove the `opacity: 0.72` on passed entries (muted text falls
to about 3.6:1) and use a plain border plus the word "Closed". Use `--sx-ink-muted`, not
`--sx-ink-faint`, for small text on the card surface (about 4.4:1 in dark mode).

Accessibility (T): real `<ul>`, `<h3>` with ids, status in words, no sticky bars. Playwright at 390x844
and 1280, light and dark, `scrollWidth <= innerWidth`.

Later (L): days-left cue, a calendar file per deadline, "recently updated" from the watcher, a marker
for old checks, print style, the workbook link, same-day grouping, one merged timeline if Saxon wants it.

## 2. Filters

- Tonight, stretch only, built last and inserted by script so nothing is dead without JavaScript: a
  Field `<select>` (All plus the area tags, matched on a `data-area` attribute holding every tag), one
  checkbox "Hide programs not open without U.S. citizenship or a green card", a `role="status"` line
  "N of 159 shown", a "Show all" button, and empty month sections hidden. Cut all of it if the list,
  the checks and the publish steps are not done with an hour to spare.
- Later (plan step 6): one fieldset of checkboxes for Type, Apply through, Eligibility (citizenship,
  community college, each with "include not stated"), Status, Field, plus text search, filter state in
  the URL hash, and sort by name. A year-in-school filter needs a structured field (schema change,
  Saxon's call).

## 3. Publishing tonight: the list page only

Add to the front matter of `undergrad/reu/index.qmd`, nothing else:

```yaml
# OPPORTUNITIES DRAFT: rough draft live and unlinked since 2026-12-06. Delete these lines at launch.
draft: false
search: false
sidebar: false
header-includes: |
  <meta name="robots" content="noindex">
```

Page metadata merges over `_metadata.yml`. `search: false` keeps the page out of search.json, and
`sidebar: false` hides the sidebar. sitemap.xml will still list the URL. The hub, the how-to outline
and the grad stub stay blank stubs. No navbar entry, and the CSV is not published (its URL, headers
and ids become permanent once public). Undo: delete the `draft: false` line, or revert, and push.
Fallback if CI's Quarto ignores the page override: `website: draft-mode: unlinked` with `project.render`
narrowed to this page, both marked OPPORTUNITIES DRAFT.

2026-12-08: superseded. The switches now sit in `undergrad/_metadata.yml` for the whole section
(hub, list, guides and the graduate school placeholder), marked `UNDERGRAD DRAFT`. The checks below
were for that night, when the hub was still a blank stub at `/opportunities/`.

Checks before the push: `check_programs.py --no-net` at 0 errors, a full `quarto render`, 159
`sx-reu-item` in the built page, one `content="noindex"`, no "opportunities" in search.json,
`opportunities/index.html` still a stub, no `.qmd"` hrefs, voice scan of the labels, screenshots
(phone and desktop, light and dark, plus the home page and one Lab Help page) read by a second agent.
After the push: the Actions run, then the live page, the blank hub and a Lab Help page.

## 4. Page text: labels only

The placeholder paragraphs move to `placeholder-text.md` in this folder. Every string sits in one
LABELS block at the top of `_reu.ejs` so Saxon can reword them in one place. Proposed:

- Banner, "Rough draft": "This page is a rough draft and has not been fully reviewed. The program's
  own page is the authority for every date and requirement."
- Summary, computed: "159 programs. 71 with a summer 2027 deadline ahead, 87 with no 2027 deadline
  posted yet, 1 passed. Entries were checked between Nov 11 and Dec 6, 2026."
- Legend: "Checked: the day the program's own pages were last read." "Usually: when this program's
  deadline has fallen before. Its 2027 date was not posted on the day it was checked." "A fact that is
  not shown was not stated on the program's page."
- Changed by the lead after the pre-push review (2026-12-06): the summary says "no 2027 deadline
  posted" without "yet" (it counts the 2 cancelled rows), the legend's last line reads "Citizenship,
  community college and year in school limits appear only when the program's page states them."
  (the old line implied a missing stipend was unstated, but stipends are never stored), and passed
  entries say "Deadline passed", not "Closed" (two programs review late applications).
- "Other lists": the links as bare titles, without describing sentences. Whether to mention Juan
  Cabanela's list is Saxon's call.

## 5. Advice pages (outline only, for later)

Pages in `undergrad/reu/` as `NN-slug.qmd` with `order: NN`, replacing the outline
`01-how-to-apply.qmd`: 01 Is a summer research program for me. 02 How to look for programs. 03 How
many to apply to, and which. 04 The season month by month. 05 What an application contains. 06
Personal statements. 07 Letters of recommendation. 08 After you apply. 09 Glossary. Write 02, 03, 06
and 07 first.

How each is written: Saxon first (a short interview per two pages, saved as his raw text that no model
edits). Outside facts carded, counts computed from programs.yml by script. The planner outlines from
his text and the cards, the referee checks the outline. Paragraphs are his words under the light-edit
rule, or the writer seat's draft from the refereed outline where he gave none, then editor, referee and
citation checks. He marks keep or redo, and the cold reader reads the built page as a sophomore who
has never applied. Every advice claim is his. Pages stay drafts until he says.

## 6. Decisions held for Saxon

- CELL-MET (BU, cardiac tissue engineering): out for now. Question: in or out, and should the rule be
  that a program is listed when its own page invites physics or astronomy majors?
- Internet Archive copies: the advisor leans yes when the copy is of the program's own page, captured
  this season, with `last_verified` set to the copy's date and the archive address in the evidence.
- ASPIRE (engineering students only) in, DUNE South Dakota (mining engineering) out. Question: keep
  ASPIRE with its note, or apply one test to every row: could a physics or astronomy major apply?

## 7. Expected deadlines and archived copies (Saxon, 2026-12-07)

Saxon's decision: a deadline that cannot be confirmed for 2027 but is known from an earlier cycle shows
as an expected deadline, and a dated Internet Archive copy may serve as a marked, secondary source. The
lead's default layout, open for Saxon to change (`needs-saxon.md`, item 1):

- One timeline. Each month section holds posted and expected entries together, by date, posted first
  on the same day. The month heading counts both: "January 2027 (26 posted, 18 expected)". The H2
  stays "Deadline ahead".
- Expected entry rail: the word "Expected", the date ("Feb 3") without a weekday (the weekday moves
  from year to year), dashed left border, date in muted ink, and one line saying what it rests on:
  "Based on the summer 2026 deadline", or "Date posted without a year". When `expected_source` is a
  web.archive.org address, add an asterisk after that line.
- An expected date that has passed by the reader's date, with no posted 2027 deadline, moves to the
  "No 2027 deadline posted" group under its usual-time section, its rail reading "Expected Nov 30, now
  past". It is never shown as passed or closed, since nothing confirms that.
- The no-deadline group keeps only rows with neither date, plus those past expected dates and the
  cancelled rows.
- Summary, computed: "{total} programs. {posted} with a summer 2027 deadline posted, {expected} with an
  expected deadline, {none} with no date known yet, {passed} passed." (wording for Saxon to change).
- Legend lines: "Expected: the 2027 date is not posted yet. This is the program's most recent
  deadline, and programs often keep the same date. Check the program's page." and "*: read from a
  dated archived copy of the program's page, not the current page."
- Filter (stretch): a checkbox "Show only posted deadlines".
- Credit, in the LABELS block for Saxon to reword, under "Other lists": "This list was inspired by
  Juan Cabanela's REU list (Minnesota State University Moorhead, last updated February 2023), now
  offline.", linking the archived copy named in `plan.md` (Goal).
