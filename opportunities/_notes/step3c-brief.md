# Step 3c brief: the date pass (addendum to step3-brief.md)

Read `step3-brief.md` first and follow all of it. This file adds what is different in the date pass of
2026-12-07 (plan.md, step 3c). Where the two disagree, this file wins.

## What is different

- Every id in your batch is already a verified row in `opportunities/reu/programs.yml`. Its row there
  is the starting point. Re-read every field anyway, because the merge replaces the whole row.
- Each `reading.txt` now holds the pages read before (fetched in November or early December) and, after
  them, pages fetched again on 2026-12-07. Repeated lines are dropped, so a page fetched on 2026-12-07
  shows only the lines that changed since the earlier copy. A new 2027 date will usually sit in one of
  those later pages. A page that says "archived copy" in its `===== PAGE` line is a dated Internet
  Archive copy, not the program's current page.
- Cite the page where the words actually appear. For a fact that did not change, that is usually the
  earlier page.

## The deadline, as before

`deadline` is set only by the year rule in `step3-brief.md`: a date whose quote contains the year, for
the summer 2027 cycle. A date with no year never fills `deadline`, even when the page clearly means this
cycle. It goes into the expected fields below.

## The expected fields (new)

Fill these only when `deadline` is null and a page states an earlier or yearless deadline for this
program.

- `expected_deadline`: the most recent deadline a page states, moved to this season with the same month
  and day, as YYYY-MM-DD. Season: a date in August to December belongs to 2026, a date in January to
  July to 2027 (for summer 2027). Example: "Applications for Summer 2026 were due February 3, 2026" gives
  `expected_deadline: 2027-02-03` and `expected_cycle: 2026`.
- `expected_cycle`: the summer that date belonged to (2026, 2025), as the quote states it. Null when the
  page gives the date without a year ("Applications are due February 1").
- Evidence for `expected_deadline`: the quote must contain the month and the day. When
  `expected_cycle` is set, the same quote or a second quote listed under `expected_cycle` must contain
  that year.
- Several earlier years on the page: use the most recent one. A range of dates ("reviewed starting
  January 15"): use the stated deadline, not a review start, and say so in `review`.
- Rolling admissions or "until filled" with no date: leave the expected fields null and keep
  `usual_deadline: rolling` if that is what the page says.
- Do not write `expected_source`. The merge script sets it from the page you cite.
- `usual_deadline` still follows `step3-brief.md` (early, mid or late plus the month), and it must agree
  with `expected_deadline` when both come from the same date.

## When you finish

Reply with one line per id: the id, deadline or null, expected_deadline (with expected_cycle) or null,
status, and any review line. Nothing else.

## For the checkers

Follow `step3-check-brief.md`, and for each id also check:

- Every page fetched on 2026-12-07 for a 2027 date, a closing notice or a funding notice the reader
  missed. This pass exists to find those.
- `expected_deadline`: the quote holds that month and day, the year is the season year above (August
  to December 2026, January to July 2027), and it is the most recent deadline on the pages.
  `expected_cycle` matches the year the quote gives, or is null when it gives none.
- No yearless date in `deadline`, and no expected field when `deadline` is set.
