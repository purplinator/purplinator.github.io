# Step 3g brief: the searcher pass (addendum to step3c-brief.md)

Read `step3-brief.md`, then `step3c-brief.md`, and follow both. This file adds what is different in the
pass of 2026-12-09, when the Gemini searcher pointed at pages that may hold summer 2027 dates. Where the
files disagree, this one wins, then step3c, then step3.

## What is different

- Each `reading.txt` now ends with one or two pages whose `===== PAGE` line says `(wanted)` and
  `fetched 2026-12-09`. Those are the newest copies. Lines repeated from earlier pages were dropped, so
  a wanted page shows only what is new or moved. A date, a "summer 2027" line, a closing notice or a
  funding notice will usually sit there.
- When an older page and a 2026-12-09 page disagree, the 2026-12-09 page wins, and the `review` line
  says what changed.
- Some ids may still have no 2027 date. That is a normal outcome: re-read every field, leave what the
  pages do not state null, and say "no 2027 date on the 2026-12-09 page" under `review`.
- `nrao-nac` is a held row: its old page is gone. Read the 2026-12-09 page for the NRAO program for
  undergraduates (the NRAO Astronomy Center, or whatever the page now calls it). If the page does not
  name a program a student could apply to, leave the entry null and say so under `review`.
- A "reviewed starting" or "priority review" date is not a deadline (step3c, "a range of dates"). Say
  so under `review` and quote it there, so the lead can decide whether it becomes a `season_note`.

## When you finish

Write `undergrad/_notes/sources/batches/<batch>.yml` as step3 says, then reply with one line per id as
step3c says. Nothing else.

## For the checkers

Follow `step3-check-brief.md` and the checkers' section of `step3c-brief.md`, and for each id also check
every page fetched on 2026-12-09 for a 2027 date, a closing notice or a funding notice the reader
missed. One rule the readers may not know: a "best consideration" or priority date that the page calls
the date to apply by wins over a later official close (plan.md, step 3c rules), but a "reviewed
starting" date is not a deadline. The lead set lanl-sarra's expected date back to its best-consideration
date in g05: check that too.
