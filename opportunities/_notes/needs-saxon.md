# What the REU work needs from Saxon

Kept by the lead. Started 2026-12-07. Strike an item through, or tell the lead, when it is settled, and
the lead records the decision in `plan.md`. Most urgent first.

## Decisions

1. **Expected deadlines on the page.** The lead's default, built unless you say otherwise: expected
   dates sit in the month timeline beside confirmed ones, marked "Expected" with a dashed edge and the
   date they copy ("based on the summer 2026 deadline"). The alternative is a separate section under
   the confirmed dates. Which do you want?
   Built that way on 2026-12-07, so this is a look at the live page and a yes or no.
1b. **Rules the lead set for expected dates (2026-12-07), any of which you can reverse:** only the
   last two summers are copied (a 2024 date stays "usually"), an extension never replaces the
   original date, the "best consideration" date wins over a later official close, and a program
   cancelled or on pause for 2027 gets no expected date. Details in `plan.md`, step 3c.
2. **Internet Archive limit.** Your `pfetch_hosts.json` caps web.archive.org at 20 requests a day.
   The archive pass needs about two per program, for roughly 30 to 40 programs. At 20 a day that is
   three or four days. Raise the cap for this pass (your file, agents cannot edit it), or keep 20 and
   let it run over the week? Less urgent than it looked: the first 20 requests (2026-12-07) found
   copies for 16 programs, but only 4 of those copies state a deadline, since most programs post the
   date on a subpage the copy does not include. 22 programs are left.
3. **CELL-MET** (BU, cardiac tissue engineering): in or out? And should the rule be that a program is
   listed when its own page invites physics or astronomy majors?
4. **ASPIRE and DUNE South Dakota.** ASPIRE (engineering students only) is in, DUNE South Dakota
   (mining engineering) is out. Keep ASPIRE with its note, or apply one test to every row: could a
   physics or astronomy major apply?
5. **Launch.** The list is live but unlinked and noindex. When should it get a navbar link, be shared
   with SPS chapters and TCU physics undergraduates, and should the CSV and workbook be published then?

## Writing (yours, no model drafts it)

6. **Advice pages.** Answers to `advice-interview.md`, the four pages to write first. Any form works.
7. **Intro text.** The old paragraphs are in `placeholder-text.md` for you to rework. The page has
   only labels until then.
8. **Credit to Juan Cabanela's list.** The page will carry a factual credit line in its LABELS block,
   with a link to the last archived copy. Reword it as you like.

## Fixes only you can make (protected files)

9. **Agent guard scratch path.** Read-only agents could write only under `/tmp/claude-504/s/`. This
   session's scratchpad is now under that path, so it may already be fixed. Confirm.
10. **Researcher agent:** add "copy page text exactly, never summarise it in a saved file" to its file.

## By hand, when convenient

11. Two apply links are Google Forms that asked for a sign-in when a script tried them:
    columbia-plasma and lanl-sarra. Open each while signed out and say whether a student can reach it.
12. After the date pass, a short capture list may follow for programs whose hosts refuse scripts and
    have no date yet. The lead will add them to `capture-list.md`.
