# What the REU work needs from Saxon

Kept by the lead. Started 2026-12-07. Tell the lead when an item is settled, and the lead records the
decision in `plan.md` and moves it to "Settled" below. Most urgent first.

## Decisions

1. **Rules the lead set for expected dates (2026-12-07), any of which you can reverse:** only the last
   two summers are copied (a 2024 date stays "usually"), an extension never replaces the original
   date, the "best consideration" date wins over a later official close, and a program cancelled or on
   pause for 2027 gets no expected date. Details in `plan.md`, step 3c.
2. **Sharing.** The section is launched (2026-12-08, your go-ahead: navbar, footer, indexed). When
   should it be shared with SPS chapters and TCU physics undergraduates, and should the CSV and
   workbook be published then?

## From the night of 2026-12-08 (morning read)

10. **Three guide drafts** for your review in `_notes/advice/`: `draft-is-it-for-me.md`,
    `draft-season.md`, `draft-letters.md`. Each opens with its advice claims, numbered: mark each keep,
    change or cut, fill the `STORY:` slots or delete them, and say publish or not per page. Done
    differently on 2026-12-09: you wrote into the preview pages, the team rewrote and checked them,
    and you said publish. See 15.
11. **The glossary is live** under the list's "Rough draft" banner, drafted by a model from checked
    fact cards (`_notes/advice/facts.md`, `facts-check.md`) and checked again. Keep it or pull it?
12. **Say so?** Should pages drafted with a model's help say that on the page?
13. **A first and second year filter** would need a structured year field in the data (today it is
    free text in `year_limits`, 82 programs state a limit). Your schema call.
14. **Refused sites:** aps.org and aas.org (bot checks) and astrobites.org (bot check) refused the
    fetch client tonight, which is final for the client. Which of their student pages should be
    linked? The Astrobites REU link on the list stays as it was (http, unverified).

## From 2026-12-09

15. **The three guides are live as first versions** (Is It for Me, The Season, Letters), at your word.
    Their open questions, the first-person sentences that are not your words (for you to approve or
    cut), and one unfilled story slot are in the git-ignored `_notes/advice/draft-r2-open-questions.md`.

## From the Gemini searcher pass (2026-12-09, evening)

18. **Seven pages to capture** for programs whose hosts refuse scripts, in `capture-list.md` (Added
    2026-12-09), among them Lee Teng at a new anl.gov address: it may still run.
19. **NNSA-IMPACT.** The searcher read ORISE's page for the whole program (orise.orau.gov/NNSA-IMPACT/).
    Our row `fermilab-nnsa-impact` points at Fermilab's page for it. The lead will make the ORISE page
    its main page unless you say otherwise.

## From the glossary bubbles (2026-12-09, late)

20. **Bubbles are live with the next push** (plan step 6b). A link to a glossary entry now shows the
    entry on hover, and the list's notes link terms such as national lab, MRSEC and rising junior. Seven
    entries are new. Read them on the glossary page when convenient: they are model-drafted from checked
    cards, like the rest of the glossary.
21. **ed.gov refused** (bot check). The accredited and minority-serving institution entries rest on the
    Federal Register, the U.S. Code on govinfo.gov and a Congressional Research Service report, not on the
    Department of Education's own pages. If you capture its pages on accreditation and on MSIs, a card can
    cite them. A search snippet said the Department has ended some MSI grant programs: not read, not
    used.

## Writing (yours, no model drafts it unless you say)

3. **Advice pages.** The placeholders are up. Answers to `advice-interview.md` start the first four.
   Any form works.
4. **Intro text.** The old paragraphs for the list and the hub are in `placeholder-text.md` for you to
   rework. Both pages have only labels until then.
5. **Credit to Juan Cabanela's list.** The line is live in the LABELS block of `_reu.ejs`. Reword it as
   you like.

## Fixes only you can make (protected files)

6. **Agent guard scratch path.** Read-only agents could write only under `/tmp/claude-504/s/`. This
   session's scratchpad is now under that path, so it may already be fixed. Confirm.
7. **Researcher agent:** add "copy page text exactly, never summarise it in a saved file" to its file.

## By hand, when convenient

8. Two apply links are Google Forms that asked for a sign-in when a script tried them:
   columbia-plasma and lanl-sarra. Open each while signed out and say whether a student can reach it.
9. After the archive pass, a short capture list may follow for programs whose hosts refuse scripts and
   have no date yet. The lead will add them to `capture-list.md`.

## Settled

- pfetch's certificates and the Gemini seat's long results (items 16 and 17 of 2026-12-09): fixed that night
  at Saxon's word, after a review. pfetch checks certificates with certifi (installed into its Python), or
  the macOS root store if certifi is missing, and the seat's two tools answer in parts of 5,000 characters
  (`collab/pfetch_mcp.py` 1.2, TCU commit ab50e1f, not pushed: TCU main is ahead of GitHub by other
  sessions' commits too).

- Expected dates sit in the month timeline (Saxon, 2026-12-07).
- The Internet Archive cap is 60 a day, the default (Saxon, 2026-12-07, raised by the lead at his word).
- Scope: no "could a physics or astronomy major apply" test for now, more rather than fewer. CELL-MET
  and DUNE South Dakota are in, ASPIRE stays, and related-field tags mark programs centred on another
  field (Saxon, 2026-12-07).
- Accessibility pass: later, noted in `plan.md` (Saxon, 2026-12-07).
- Site structure (Saxon, 2026-12-08, answering the advisor's questions in `structure-review.md`): the
  section is "Undergrad Support" at `/undergrad/`, with REU (the list and its guides) at
  `/undergrad/reu/` and a "work in progress" graduate school placeholder beside it. The old
  `/opportunities/` addresses redirect. Corrections keep going to the TCU address for now. The list
  opens on every field (it already did). Teaching stays as it is.
