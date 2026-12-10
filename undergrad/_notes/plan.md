# Undergrad Support: the plan

The section was called Opportunities, in `opportunities/`, until 2026-12-08. Paths in these notes were
rewritten to `undergrad/` that day, older entries included.

For any session picking this up. Read this file first, then `brainstorm.md` beside it for the reasons
behind the direction. The schema itself lives in the header of `undergrad/reu/programs.yml`, which
wins if this file and it ever disagree. Update the status line at every step boundary.

**Status (2026-12-09, night):** Glossary bubbles (step 6b, below) at Saxon's go-ahead: a link to a
glossary entry now shows the entry on hover or focus, on every page, and the list's notes link eleven
terms. Seven new glossary entries from cards H1 to H19, checked by a second agent (8 card fixes, 7 entry
fixes applied), and the code reviewed (4 fixes applied). Committed and pushed. For Saxon:
`needs-saxon.md` items 20 and 21.

**Status (2026-12-09, late evening):** Gemini searcher pass (step 3g, below) at Saxon's request: four
Gemini runs looked for 2027 dates for the 87 rows without a 2027 deadline and for programs missing from the
list. Their pointers went through the usual path (fetch, Sonnet readers on `step3g-brief.md`, the merge
script, two Opus checkers, 25 fixes applied) and 29 entries were merged: 7 new programs (169 entries, 168
verified), 2 of the 31 no-date rows now carry an expected date (caltech-surf, ucf-creol), ucsd-mrsec is
confirmed for 2027, and smaller corrections. Committed and pushed at Saxon's word, with the two tool
fixes the pass showed (pfetch's certificates, parts in the Gemini seat's tools). Seven pages for his capture
list and the NNSA-IMPACT page are in `needs-saxon.md` (18, 19).

**Status (2026-12-09, evening):** Three guides live as first versions at Saxon's word: Is a Summer
Research Program for Me?, The Application Season, Letters of Recommendation. He wrote into the
preview pages (`undergrad/reu/draft-<slug>.qmd`, git-ignored, read-only copies in `_notes/advice/`),
then round 2 ran: an editor per page, a fact check, a writer per page, a section review, a second fact
check, a cold read as two students, one revision. The brief and every report are the git-ignored
`_notes/advice/draft-r2-*.md`. The guides are now in the sidebar ("Guides"), behind the hub's "New to
Summer Research?" door and in the list's start box. Open: his questions and the first-person sentences
he has not approved (`draft-r2-open-questions.md`), the other five guides, the hub intro.

**Status (2026-12-09, early morning):** Push 2 done (see the commit): list accessibility (h4 titles
without anchors, fieldset, quiet count), two eligibility filters with presets (#noncitizens opens on
"say you can apply", 14; #community-college on "all but those that say no", 156; the citizenship
"also do not say" option leaves out NSF REU sites, 37), a "New to summer research?" box and three new
legend lines resting on fact cards, the legend folded, a live 28-term glossary (rough draft, drafted
and checked by models from `_notes/advice/facts.md`), hub doors by situation, a home page card, a
site-wide skip link. A cold read as a first-generation sophomore drove the last round. Left from it,
for later: glossary entries for national lab, accredited, GPA waiver, NASA Space Grant and "rising";
terms in list notes (matriculated, ORISE, MRSEC) unexplained; the hub's intro (Saxon's). Three guide
drafts wait for Saxon in `_notes/advice/` (untracked on purpose), each with its own questions.

**Status (2026-12-08, night):** Launched at Saxon's word: navbar and footer link, hub and list
indexed, docked sidebar, `/reu/` short alias, placeholders noindex. Push 2 (accessibility, eligibility
filters, glossary, hub doors) and three held guide drafts follow the advisor's plan of that night,
recorded under Decided.

**Status (2026-12-08):** The section is now Undergrad Support at `/undergrad/` (Saxon, 2026-12-08, see
Decided): hub, the REU list and its guides at `/undergrad/reu/`, and the graduate school placeholder,
all live as one unlinked, noindex rough draft switched by `undergrad/_metadata.yml`. The old addresses
`/opportunities/` and `/opportunities/reu/` redirect. Next: step 3b, then the advice pages. Earlier
status follows.

**Status (2026-12-06, evening):** Steps 1 and 2 done. Step 3 done: every program with a readable page is
read, checked by Opus and merged (waves b01 to b16, re-reads r01 and r02, new rows n01 to n04 and m01 to
m05, and c01 to c04 from the browser test run and Saxon's capture run). `programs.yml` has 160 entries,
159 verified. Only nrao-nac, whose page is gone, stays held. `capture-list.md` is empty. Saxon's capture
run (2026-12-06) found dead ends for Lee Teng (he could not find it anywhere, and Fermilab's index no
longer names it), SUPPR, Harvard Banneker, LACC and UT TAURUS, now out in candidates.md. His Fermilab
pages gave two new rows (fermilab-aspire, an accelerator engineering fellowship, and fermilab-nnsa-impact,
for students at Minority Serving Institutions). fermilab-prism is out (a high school program), and so are
the DUNE South Dakota internship (mining engineering majors only) and VFP (students join with their
faculty member). Live link pass done the same evening (commit 6a3574d, paced per domain, robots.txt
honoured): 384 links, 1 broken (umd-cresst, the host's certificate names cresst2.astro.umd.edu, not
fixable here), 58 on hosts that refuse scripts and 18 that robots.txt disallows (mostly form and ETAP
pages, to check by hand), 2 Google Forms behind a sign-in. Step 6 started early at Saxon's request
(2026-12-06): the advisor's spec is `page-spec.md`, and the rough draft of the list page went live that
night (commit 8027b05, checked live: 159 entries, noindex, hub still blank, no link in from the site),
with the rest of the section still draft. The placeholder paragraphs moved to `placeholder-text.md` for
Saxon to rework. The pre-push review's open items, none blocking: a jump link logs a TypeError from
quarto-listing.js (scrolling works), the builder's test script (session scratchpad, not kept) printed
results without asserting them, and the local `_site` holds the held-back research/ and notes/ pages, so
never `quarto publish` from it (CI does not build them). The Rice nanotech apply link was a Google
redirect wrapper, unwrapped to the address inside it. Step 3c (2026-12-07, Saxon's request): expected deadlines are live (commit 1173c7e). Later that day: the archive pass finished (41 programs, 35 copies, 7 dates kept), CELL-MET and DUNE South Dakota came in, 38 rows carry related-field tags, nine placeholder guides are up, and the advisor's structure review is in `structure-review.md`. Now 162 entries, 161 verified: 75 posted, 42 expected, 44 with neither. What the work needs from Saxon is in `needs-saxon.md`. Next: step 3b, then the advice pages
(`page-spec.md` section 5, Saxon first, questions in `advice-interview.md`). Open
for Saxon: CELL-MET (BU's cardiac tissue REU), left out as biomedical engineering, whether a dated
Internet Archive copy of a program's own page may serve as a source (`refusals.md`, last section), and
two scope calls he can reverse: ASPIRE is in although it takes engineering students only, and DUNE South
Dakota is out. Found on 2026-12-06, his to fix: his agent guard lets read-only agents write only under
/tmp/claude-504/s/, not where Claude Code puts this Mac's session scratchpads, and the researcher
summarised parts of saved page files (its agent file should say to copy page text exactly). Standing notes:
utaustin-mrsec, ucsb-mrsec and rice-nanotech came from NSF's REU site list, but their pages do not call
them NSF REUs, so their kind is other. The 8 SPS policy, outreach and history positions stay under
sps-internships, and the Breakthrough Listen sites in Europe wait with the other international programs
(Later).

## Goal

A free resource on saxonstockton.com that helps undergraduates find physics and astronomy summer research
programs and build their applications. It grew out of Juan Cabanela's list (MSU Moorhead, last updated
2023-02-23, gone by July 2024; last good copy at
https://web.archive.org/web/20230927051031/http://jupyter.mnstate.edu/reulist/) but is not a copy of it.
Saxon's three problems from applying himself: program and application information buried on department
sites, tracking applications and deadlines, and understanding what programs ask for.

## Decided (do not re-decide without Saxon)

Saxon, 2026-11-06:

- Direct links approach: store where things are (apply, eligibility, projects pages), not what they say.
- Spreadsheet first, so students have a usable reference as soon as possible.
- Non-citizens: a tag on each program, nothing more for now.
- Scope: physics and astronomy NSF REUs, national labs, NASA. The schema stays open to more kinds.
- Data before page and UX changes.
- Decoder and explanation pages later. Saxon collects notes on confusing parts and asks others.
- His old statements: private until he has reviewed them. Never put them in this public repo for review.

Saxon, 2026-12-02:

- Err on the side of giving students the information. A program that is unclear, paused or possibly
  ending is listed, not held back: a student who never sees it never gets the chance to apply.
- Every distinct program gets its own row, even when it shares an application or links with another,
  because a student may notice their fit from one description and not the other.
- knac-astro is listed (open only to students at its member colleges, which its note says).

Saxon, 2026-12-03:

- Add the materials, optics and space-science REUs. The scope may widen further later.
- DACA: no separate field or rule. Few programs mention DACA. The `noncitizens` flag records what a
  page says: a page that names DACA recipients among those who may apply makes it true (aapm-dream).
- Refusals: asked whether bot walls could be worked around. The lead's answer, in `refusals.md`: no
  script gets past a robots.txt rule, a challenge, a CAPTCHA or a firewall (the 2026-11-10 rule stands).
  Our own blocks were narrowed to the hosts that refuse, moved addresses were found, and a person's
  visit covers the rest. Saxon asked for a helper to make those visits fast: `scripts/capture_pages.py`
  (built 2026-12-04).

Saxon, 2026-12-06:

- A real-browser test run on the 23 capture-list programs, by a researcher subagent with Claude in
  Chrome on his Mac. It stops at any bot check, CAPTCHA, login or certificate warning, and his browser
  hook refuses flagged hosts. Pages it reached are used, marked as read through Claude in Chrome.
- Pages: organise the list by due date, with a short snippet and a link to each program, the part of
  Juan's list he found most useful. A rough draft of the list goes live that night. Advice pages
  (personal statements, how to look for programs, how many to apply to) come after the list. Questions
  while he was away went to the advisor, whose calls are in `page-spec.md`, section 6 held for him.

Saxon, 2026-12-07:

- Juan Cabanela's list is gone, but the page credits it as a source of inspiration.
- A dated Internet Archive copy may serve as a source, marked on the page as an archived copy (an
  asterisk, "source*"): secondary, not the program's own current page, so the page shows the
  uncertainty. The program's own page still wins wherever both exist.
- Expected deadlines: programs tend to keep the same date every year, so when no 2027 date can be
  confirmed but an earlier deadline is known, the page shows it as an expected deadline, clearly not a
  confirmed one. See step 3c.
- Take another shot at the dates of the undated programs (step 3c).
- Later the same day: keep expected dates in the timeline (the layout stands). Raise the archive cap
  (now 60 a day, the default, in `pfetch_hosts.json`, raised by the lead at his word). No "could a
  physics or astronomy major apply" test for now: he would rather end up with more than needed than
  fewer, so CELL-MET and DUNE South Dakota come in and ASPIRE stays. Related-field tags (engineering,
  materials, chemistry, biology, earth-science, mathematics) so students are not confused. Placeholder
  advice pages go up now, then the advisor assesses the site's structure as it grows
  (`structure-review.md`). Noted for later: an accessibility pass (screen readers and so on).

Saxon, 2026-12-08, answering the structure questions:

- The section is "Undergrad Support", for undergraduates, with more resources to come. Under it, REU
  (the list and every guide) and, beside it, graduate school as a "work in progress" placeholder.
  The address is `/undergrad/` (the lead's pick, short and independent of the visible name), with
  `/undergrad/reu/` and `/undergrad/grad-school/`. Aliases keep the old `/opportunities/` addresses
  working. The hub and the placeholder are live with the list, unlinked and noindex.
- Corrections keep going to his TCU address for now.
- The list opens on every field by default (it already did: the Field filter starts at All).
- Teaching stays as it is. Its empty sections are his to fill when he gets to them.

Saxon, 2026-12-08, night, before bed: get the section up and running today. Add it to the navbar and
make the changes the lead or the advisor think best: typical decisions are theirs. His priorities, in
order: (1) student-forward, what best helps a student and levels the exclusionary academic playing
field, (2) ease of use, readability, accessibility, (3) effective and personable communication. The
advice guides may wait for him, but models may draft them first for his review. The advisor's plan that
night (adopted by the lead): launch in two pushes, switches first. Facts go live (a fact-checked
glossary under the list's "Rough draft" banner), advice in his voice is held as drafts in
`_notes/advice/` for his morning read (is-it-for-me, season, letters), because unreviewed advice under
his name is trusted most by the students least able to check it. Placeholders stay noindex and out of
the sidebar until written. The list keeps its "Rough draft" banner.

Lead and advisor, at Saxon's request, 2026-11-10:

- One workbook that is both the reference and the tracker, in Google Sheets only (no separate .xlsx).
- `programs.yml` is the only source. A script writes `data/summer-programs.csv`, which is committed and
  published on the site. The Sheet's Programs tab reads it with IMPORTDATA, so the master and every
  student copy stay current. The CSV is never edited by hand. It is not built in CI, so a data problem
  can never block a Lab Help deploy. `check_programs.py` will fail if the committed CSV is out of date.
- Entries with `last_verified: null` never reach the CSV.
- The CSV URL is `https://saxonstockton.com/data/summer-programs.csv`, outside the section's folder
  (then `/opportunities/`, a working title, now `/undergrad/`) because this URL is permanent.
- Permanent once published: the CSV URL, the CSV header names (new columns are only appended), and every
  `id`. Students' sheets look programs up by id and by header text, never by row or column position.
- Letters are tracked as a grid inside "My applications", not a separate long table.
- Formulas use INDEX/MATCH, not XLOOKUP, so a downloaded Excel copy still works.

## Rules that hold everywhere

- `last_verified` is the day the program's own pages were fetched (the oldest fetch among the pages its
  evidence cites; for a page Saxon saved by hand, the day he saved it). The merge script sets it, never
  an agent. A search result or an aggregator is never a source.
- Unknown is null. Never guess a deadline, a flag or a link.
- Never flood a domain (Saxon, 2026-11-10). Every script and every agent that fetches pages sends at
  most one request every 3 seconds to any one domain, never two at once to the same domain, identifies
  itself as the saxonstockton.com link check, and stops asking a domain that answers 403 or 429 (that
  page goes to "needs a human", no retries). Parallel agents are split by domain, so two agents never work
  the same domain at once. `check_programs.py` enforces this in code (`--gap`, 3 seconds minimum).
- Never store stipend, housing, letter count or statement prompts. Link to the program.
- Notes are one factual line in our own words. Never copy Juan's descriptions or anyone else's.
- At the August 1 rollover: bump `summer`, clear `deadline`, `season_note` and `source_url`. Remove an
  entry only then, never mid-season.
- Nothing is committed, pushed, published or shared without Saxon's go-ahead. He gave it for the
  launch on 2026-12-08 (navbar, footer, indexing). Sharing the section with people stays his act.
  Placeholder pages stay out of search until written (their own PLACEHOLDER lines).
- Anything written in his name (page text, the How to use tab) follows `~/TCU/voice-card.md` and is
  scaffolding for him to rewrite. Run `python collab/voice_check.py <file> --tells` from `~/TCU`.

## Steps

### 1. Fields (done 2026-11-10, waiting on Saxon's review)

Schema in the header of `undergrad/reu/programs.yml`. Five seed rows migrated, all unverified.
`scripts/check_programs.py` rewritten: unknown keys, id slugs and duplicates, vocabularies, true/false/null
flags, date and usual-deadline forms, required fields on verified rows, source_url with a deadline, all
five link fields (403 and 429 are warnings), `--file` for testing. `_reu.ejs` updated for `season_note` and
`location`. Page and UX work is step 6, not here.

### 2. Candidate list (one agent, then Saxon)

Gather names only, no details: physics and astronomy sites on NSF's REU search
(https://www.nsf.gov/funding/initiatives/reu/search), national lab programs (DOE SULI and the labs' own
undergraduate programs), NASA internships (the NASA Gateway and center programs such as JPL), and the
non-NSF programs in Juan's 2023 copy above. Output: `undergrad/_notes/candidates.md`, a table per
kind with name, host, main page URL and a proposed id, plus counts. Saxon marks what is in or out before
step 3. Expect 60 to 90.

### 3. Verify (fetch once, read offline, check, merge)

Agreed with Saxon on 2026-11-11, reviewed by the advisor the same day.

1. **Fetch, no AI.** `scripts/fetch_program_pages.py` downloads each `in` program's main page and up to
   four linked pages (links in the page's main content first, then under its own folder; on shared hosts
   such as sites.google.com only inside the site's folder). It keeps link targets in the text, converts
   PDFs with `pdftotext`, and writes `sources/pages/<id>/reading.txt`, all of a program's pages in one
   file with repeated menu lines dropped. Politeness is in the code: one request per 3 seconds per
   registrable domain, robots.txt with our own user agent and any longer Crawl-delay, a 403, 429, 202
   or bot-check page stops the domain for the run, portals and forms (ETAP, STEM Gateway, Google Forms)
   are never fetched, and the domains in `HUMAN_ONLY` (they refused us in step 2) are never asked again.
   Pilot programs are fetched first, the rest just before their wave, so no site is fetched twice and
   dates stay fresh.
2. **Saxon's capture list.** Pages the script cannot get go to `capture-list.md`. He saves each as HTML
   (File, Save Page As, "Web Page, HTML Only"), including the page that states the deadline, and
   `--ingest <id> <file> --source <address> --date <day>` adds it to the program's folder.
3. **Read, Sonnet, no web tools.** Agents follow `step3-brief.md`. Batches are sized by the bytes of
   `reading.txt` (about 200 KB each), and all of a domain's programs go to one agent:
   `fetch_program_pages.py --plan-batches 200` prints them for every saved program not yet in a batch.
   A full run skips programs already saved, so no site is fetched twice (`--refetch` overrides). Each writes
   `sources/batches/<name>.yml`: the schema fields plus `evidence` (a word-for-word quote and page number
   for the deadline, which must name its year, for every true or false flag, for any status but unknown,
   for `season_note`, and for `usual_deadline` when there is no deadline), `review` and `wanted`.
4. **Mechanical check.** `scripts/merge_programs.py <batch>` refuses an entry whose quote is not on the
   page it names, whose links are not on the saved pages, whose id is not an `in` row, or whose note
   carries contact details. It sets `last_verified` and `source_url` itself, writes entries as text in
   schema order (the header and comments survive), will not replace a verified entry without
   `--replace-verified` and a printed diff, and writes nothing unless `check_programs.py --no-net` passes.
5. **Judgment check, Opus, a different agent, `step3-check-brief.md`.** `merge_programs.py <batch>
   --sheet` first writes `<batch>-evidence.md`, each quote inside the page text around it (about a
   tenth of the pages' size), so the checker reads whole pages only for its re-reads. For every batch: does each quote support its value (every
   deadline and every flag), plus a full re-read of about 15 percent of entries against `reading.txt`.
   Nobody signs off their own batch.
6. **Merge.** The lead runs `merge_programs.py --write`, then one live link pass
   (`check_programs.py` without `--no-net`) after the last wave.

**Pilot first** (10 programs, two agents): known answers `columbia-plasma` and `aapm-sfp`, a Google Sites
site (`catholic-physics`), a page named for last year (`ohiostate-physics`), an umbrella page
(`llnl-internships`), an ended award (`stonybrook-physics`), an ETAP site (`byu-physics`), a shared host
(`pennstate-physics`), `doe-suli` and `nasa-internships`. Saxon checks against the live pages: the deadline
year, every flag, that each apply link lands where the application starts, any field filled that the page
does not state, and the note. The brief and the link picker are tuned from that before the waves.

**Answered by Saxon, 2026-12-02:** list them. `usual_deadline` and `applies_via` may be null on a
verified row. Only a row with no readable pages (no host, location, status, kind or area) stays held.

### Step 3 waves (planned 2026-12-02)

Reader batches from `--plan-batches 200`, four per wave. Batch files are `sources/batches/b<NN>.yml`. Fill in the last three columns as each step finishes. The 31 programs with no saved text are on `capture-list.md` for Saxon; once he saves them and they are ingested, `--plan-batches` puts them in new batches.

| Batch | Wave | Programs | Read | Checked | Merged |
|---|---|---|---|---|---|
| b01 | 1 | nrao-reu, nrao-nac, caltech-ligo, caltech-wave, msu-physics | done | done | 2026-12-02 |
| b02 | 1 | noirlab-chile, lsu-physics | done | done | 2026-12-02 |
| b03 | 1 | cfa-solar, cfa-astro, mariamitchell-astro, ohiostate-cem | done | done | 2026-12-02 |
| b04 | 1 | maglab-reu, rochester-physics, rochester-optics, ndsu-per | done | done | 2026-12-02 |
| b05 | 2 | minnesota-physics, nasa-space-grant, colorado-jila, colorado-solar | done | done | 2026-12-02 |
| b06 | 2 | nist-surf, rit-multimessenger, rit-dber, southcarolina-physics | done | done | 2026-12-02 |
| b07 | 2 | ucdavis-physics, stsci-sasp, njit-spaceweather, ucsc-lamat | done | done | 2026-12-02 |
| b08 | 2 | seti-institute, cornell-astro, cornell-classe, rutgers-physics, rutgers-rise, marshall-mathphysics | done | done | 2026-12-02 |
| b09 | 3 | miami-physics, doe-cci, iastate-launch, doe-mlef | done | done | 2026-12-02 |
| b10 | 3 | bhsu-underground, illinois-physics, illinois-mrsec, utah-physics, toledo-physics | done | done | 2026-12-02 |
| b11 | 3 | arkansas-physics, notredame-physics, gsu-astro, wooster-physics, lpi-intern | done | done | 2026-12-02 |
| b12 | 3 | northwestern-ciera, unm-physics, wisconsin-astro, wisc-srop, florida-gravity-ireu, florida-astro, florida-physics, mit-haystack | done | done | 2026-12-02 |
| b13 | 4 | georgetown-physics, duke-tunl, queensborough-physics, llnl-summer-scholar, uah-heliophysics, yale-hoffleit | done | done | 2026-12-02 |
| b14 | 4 | etamu-physics, berkeley-seti, berkeley-assure, indiana-physics, kentucky-physics, ucsb-physics, virginiatech-neutrino, montanastate-solar, oklahoma-physics | done | done | 2026-12-02 |
| b15 | 4 | washingtonstate-physics, utexas-astro, kansas-physics, gatech-physics, howard-physics, umich-cern, coe-spectroscopy, knac-astro, umd-trend, bu-physics, kstate-physics, aapm-dream, sps-internships, vcu-magnetics, lehigh-physics, lanl-undergrad | done | done | 2026-12-02 |
| b16 | 4 | tcu-physics, tamu-cyclotron, washu-physics, utdallas-physics, ucf-creol, cmu-physics, asu-cxfel, okstate-physics | done | done | 2026-12-02 |
| m01 | 5 | psu-2d-materials, umich-paris-optics, umich-physics, umich-shore, purdue-physics, ucsd-mrsec | done | done | 2026-12-03 |
| m02 | 5 | sdmines-metallurgy, cleveland-softmatter, fsu-sunshine, bu-biophotonics, wvu-astro | done | done | 2026-12-03 |
| m03 | 5 | nau-astro, utaustin-mrsec, colostate-lasers, ucsb-mrsec, unh-earth-space, rice-nanotech | done | done | 2026-12-03 |
| m04 | 5 | columbia-nevis, columbia-nanonyc, binghamton-energy, wisc-cmre | done | done | 2026-12-03 |
| m05 | 5 | navy-nreip, hawaii-ifa, bu-nanomanufacturing | done | done | 2026-12-03 |
| c01 | browser | carnegie-epiic, carnegie-cassi, umich-picasso, amnh-astro, columbia-paqm, jpl-sip, odu-accelerator, princeton-biophysics | done | done | 2026-12-06 |
| c02 | 6 | umich-biophysics | done | done | 2026-12-06 |
| c03 | capture | fermilab-qcipu, fermilab-uscms, fermilab-aspire, fermilab-nnsa-impact | done | done | 2026-12-06 |
| c04 | capture | uw-imod, caltech-surf, ucmerced-physics, umd-cresst, msu-physics, carnegie-epiic (re-read) | done | done | 2026-12-06 |

### 3b. The watcher (right after step 3, added 2026-11-10)

Catches programs posting or changing their details during the season, without re-verifying everything.
Most valuable November to February, so it is built before the workbook, not after publication.

- `scripts/watch_programs.py`, no AI: for each entry, fetch `url`, `apply_url`, `eligibility_url` and
  `source_url` (each URL once), keep only the lines that matter (dates, the words deadline, apply,
  eligibility, citizen, the season year), and compare with last week's copy. Report pages whose lines
  changed, and flag "now mentions <season>" for entries with no deadline yet.
- Last week's copies live on a separate `watch-state` branch, never on `main` (every push to `main`
  redeploys the site). The repo is public, so that branch and the issue hold hashes and our own summary
  lines, never other sites' text, and never names, emails or phone numbers.
- Corrected 2026-11-11 (advisor): the pages saved in step 3 cannot be the watcher's first copy. They stay
  on this machine, and GitHub's runners see some sites differently (more of them refuse). The baseline is
  the watcher's own first run. What step 3 does give it is the fetch and text code and a tested list of
  addresses.
- `.github/workflows/watch-programs.yml`: weekly schedule plus a manual button. Runs the script, opens or
  updates one GitHub issue listing the changes, never touches `main`. GitHub pauses scheduled workflows
  after 60 days without repository activity, so a quiet summer can stop it.
- Then an agent re-reads only the flagged pages and proposes edits to `programs.yml`. The lead merges
  them once the checker shows 0 errors, and Saxon sees the list of changes.
- Blind spots: pages that refuse scripts or are built in JavaScript (ETAP) cannot be watched. They stay on
  the "needs a human" list in `candidates.md`.
- Polite by design: weekly, one request per page, the same per-domain spacing and 403/429 stop as the
  checker (reuse its `check_host`), and it honours each domain's robots.txt, including any Crawl-delay
  longer than 3 seconds. A page robots.txt disallows goes to "needs a human" instead of being fetched.
- The same signal feeds a "recently updated" banner on the list page in step 6.

### 3c. Date pass and expected deadlines (Saxon, 2026-12-07)

Why: 87 of 159 verified rows had no 2027 deadline. Their readers' notes (2026-12-07 count): 47 pages
showed only the 2026 cycle's dates, 12 gave a date with no year (so the year rule left `deadline`
null), 6 showed an older cycle, 5 showed no date, 16 other.

New fields, after `usual_deadline` in the schema (the lead's design, from Saxon's decision):

- `expected_deadline`: YYYY-MM-DD in the `summer` season, or null. Set only when `deadline` is null:
  the most recent deadline a source states for this program, moved to this season with the same month
  and day. Not a promise, and the page says so.
- `expected_cycle`: the summer whose deadline it copies (2026, 2025), or null when the page gave the
  date without a year.
- `expected_source`: where that date was read, required with `expected_deadline`: the program's own
  page, or a `web.archive.org` address for an archived copy (the page marks those with an asterisk).
- `usual_deadline` stays as the coarse fallback. The year rule for `deadline` does not change.

Order of work:

1. Back up the 83 targets' page folders to `sources/pages-before-3c/` (a refetch writes a fresh
   manifest), then refetch the 73 whose hosts take scripts. The 10 read from Saxon's captures keep
   their pages. Done 2026-12-07.
   The new pages were then appended after the old ones (old numbering kept, so existing evidence
   still points at the right page), and the fresh fetch is kept in `sources/pages-3c-fetch/`.
2. Result of the refetch: no new 2027 deadline on any of the 73 (50 barely changed since Dec 2 to 3).
   So the full re-read by readers was dropped. Instead, 42 rows already had a verified
   `usual_deadline` quote holding an exact date (27 with the year, 15 without): a script derived their
   expected fields from those quotes (`sources/batches/x01-expected.tsv` and `x01-expected-check.md`),
   and one Opus checker reviews the table against the pages before it is applied.
3. Internet Archive pass for the other 41 (no specific date on any page we hold):
   `scripts/archive_pages.py`, one request per program through `pfetch` (the Wayback address with a
   target date of 2026-01-15 redirects to the nearest copy), so the archive's limit holds (20 a day in
   `~/.claude/tools/pfetch_hosts.json`, Saxon's setting, counted for archive.org too). Results in
   `sources/archive-log.tsv`. Copies are saved like hand-saved pages with the archive address and the
   copy's date, then read with `step3c-brief.md` (expected fields only) and checked.
4. The page shows expected deadlines in the month timeline (`page-spec.md` section 7).

Rules settled in the pass (the lead's, 2026-12-07, Saxon may reverse them):

- An expected date copies only the last two summers (2025 or 2026). An older date stays as
  `usual_deadline` only (indiana-physics and njit-spaceweather had only 2024 dates).
- An extension never replaces the original date ("extended to March 15": March 1 stands).
- A program cancelled for 2027, or on pause, gets no expected date (cornell-astro, umd-trend).
- "Apply before February 1" is not a February 1 deadline, so no expected date (purdue-physics keeps
  "late January").
- `last_verified` counts only the program's own pages: the merge leaves out pages cited only for the
  expected fields, and archived copies altogether. A merge now replaces a row where it stands.
- Results so far: x01 (36 from verified quotes), x02 (3 from archived copies), x03 (4 full re-reads:
  berkeley-seti posted February 1, 2027, cornell-astro will not run in 2027). The archive pass has 22
  programs left, about 20 requests a day.

### 3g. Gemini searcher pass (2026-12-09, Saxon's request)

Four runs of `collab/gemini_research.py` (Neon, high), briefs and row lists in `_notes/gemini/`, reports in
`sources/gemini/` (git-ignored): three on the 87 rows without a 2027 deadline (29 each, split by domain),
one on programs missing from the list. Each item came back read or lead, and none was used as a source.

- Pointers to the program's own pages went into `sources/batches/g01-wanted.yml` and `g09-wanted.yml` and
  were fetched by `fetch_program_pages.py --wanted` (27 of 27 answered, including 8 hosts pfetch could not
  open because of its certificate list). Readers g02 to g07 followed `step3g-brief.md`, a new addendum.
- How the searcher did: none of its nine "2027 deadline" claims became a `deadline`. Four dates have no
  year on the page (three Caltech programs, Rochester), two are a review start (Penn State), one is a
  letters date (Kansas), one an extension (Navy), and one is unread (Columbia, a lead). The year and
  extension rules held them back. Only Caltech SURF's became a new expected date. Its coverage dates for six programs
  already on the list matched ours exactly. Most of its "2027 page up" finds were already in the
  2026-12-07 copies. Treat its dates as pointers, never as values.
- Coverage: 21 names, 13 already ours (its read of the list file failed). 7 new rows merged:
  santafe-ucr, ucar-soars, asa-suriea, rice-quantum, rice-rami, rice-aeop-acoustics,
  illinois-quantum-networks (renamed from illinois-daces before its first merge). pppl-pfuro (403) waits
  on a capture, whoi-ssf's address was a 404. The Rice portal row is out, split into three, and its
  bioengineering, ecology and leadership programs left out (the lead's call, reversible).
- Lead's calls from the checkers' reports: nrao-nac stays held (the NAC is gone, and NRAO's summer page is
  already nrao-reu, nrao-ussr, nrao-ping and nrao-wvsg). navy-nreip keeps deadline null and late
  November (an extension never replaces the date), with the December 2 closing in its season note.
  ucar-soars gets "mid January" and its MLK Day rule as the season note. caltech-wave's noncitizens
  became true under the DACA ruling of 2026-12-03. lanl-sarra keeps its best-consideration date.
- Checks: `g02-g07-check.md` and `g08-g09-check.md` in `sources/batches/`.

### 4. Saxon's review (about 30 minutes)

He spot-checks about 10 entries and clears the "needs a human" list.

### 5. The workbook

1. `scripts/build_programs_csv.py`: a pure function of the YAML. Verified rows only, sorted by id, headers
   in the schema order, flags printed Yes / No / Not stated, area joined with ", ". Add the out-of-date
   check to `check_programs.py`. Add `data/summer-programs.csv` to `project.resources` in `_quarto.yml`.
2. Build the workbook locally as .xlsx (`openpyxl` is not in `.venv` yet). Tabs:
   - Programs: `=IFERROR(IMPORTDATA(Settings!B1), Snapshot!A:Z)`.
   - My applications: 25 pre-filled rows, per-row formulas (no ARRAYFORMULA), edits warned not blocked.
     Columns: Program (dropdown of ids, warn but accept anything typed) | Deadline (looked up, can be
     typed over) | Days left | Status (Considering, Working on it, Submitted, Offer, Waitlisted, Not
     offered, Accepted, Declined) | three letter columns headed by writer names, each blank, Needed,
     Requested or Received | Apply link | Apply through | Reply by | Notes | Program name.
   - Letter writers: name, email, asked on, said yes on, sent my list on, thanked.
   - How to use: short, in Saxon's name, scaffolding for him to rewrite.
   - Snapshot (hidden): a static copy of the CSV, the fallback when IMPORTDATA has not been allowed.
   - Settings (hidden): B1 holds the CSV URL, so a student can repair it.
   - A template version number somewhere visible.
3. Answered by Saxon on 2026-11-10: yes, commit `undergrad/`, `scripts/` and `data/` to the public
   repo and publish the CSV of verified rows while the pages stay draft. The Drive connector's Google
   account is his personal one and stays active after TCU, so the master lives there. Yes, share the
   master view-only by link (it guards the master against accidental edits).
4. Push, confirm the CSV URL returns 200, then upload the .xlsx through the Drive connector with
   conversion to a Google Sheet. The conversion may drop the formula or the protection; fix by hand once.
5. **Saxon:** in a desktop browser, open the master and click "Allow access" for IMPORTDATA (the phone
   app cannot). Then make a copy on his phone and confirm the snapshot shows and the dropdown works.
   IMPORTDATA consent is per spreadsheet and editors only, so every student copy needs the same click.
   If the IFERROR fallback misbehaves, use a bare IMPORTDATA and make "open once on a computer and click
   Allow access" step 1 of How to use.
6. Share the master view-only, and link its `/copy` URL from one place on the site.

### 6. Pages and UX, with the real data

The list shows the three links and the flags, falls back to `usual_deadline`, gets filters (checkboxes in
a fieldset, a live region for the count), a calendar file per deadline and a "report a correction" link
per entry. The hub links to the workbook, and the placeholder text is rewritten. Accessibility notes in
`brainstorm.md`. Screenshots for Saxon, then the voice scan.

### 6b. Glossary bubbles (2026-12-09, Saxon's go-ahead)

Saxon asked for hover bubbles like the footnote ones in the teaching section, for terms that need more
explanation. Built:

- `assets/glossary-preview.html`, on every page through `include-after-body` in `_quarto.yml`. A link in a
  page's main column to `/undergrad/reu/glossary.html#<id>` shows that entry in a bubble on hover or
  keyboard focus, with the tippy copy Quarto loads for footnotes. The script reads the entry from the
  rendered glossary page (one fetch per visit), so a definition is written in one place only. Escape
  closes it, touch screens follow the link instead, and links in the glossary's term headings, nav and
  sidebar are skipped. A failed fetch or a missing tippy leaves plain links.
- The list's notes: `_reu.ejs` links the first mention in each card of the terms in `TERMS` (above
  `fill`) to the glossary, shown with a dotted underline (`a.sx-term`, `styles.css` section 21). Add a term
  with one row in `TERMS` naming its glossary anchor.
- Seven new glossary entries from cards H1 to H19 (`_notes/advice/facts.md`, checked in
  `glossary-h-check.md`): national laboratory, NASA Space Grant, MRSEC, GPA waiver statement,
  matriculated, accredited, minority-serving institution. The A to Z index was regenerated (35 terms), and
  Is It for Me links the GPA waiver statement.
- `scripts/check_programs.py` errors if a `TERMS` id has no `{#id}` entry in `glossary.qmd`.
- Reviewed by a reviewer agent (fixed: no bubbles on the glossary's own A to Z row, a bad link skips
  itself, same-origin only, Escape inside a bubble returns focus to its link). Tested with Playwright on
  the list, Is It for Me, the season guide and the glossary, both themes and a phone (a tap follows the
  link), no console errors.

### 7. Publish (Saxon's go-ahead)

From the structure review (`structure-review.md`), at launch: the `aliases: ["/reu/"]` line on
the list page, a check that "Placeholder for Saxon" appears in no rendered page, the hub routing
by situation with a "Start here" line on the list, and the home page doors by audience.

Delete the rough-draft lines in `undergrad/_metadata.yml`, uncomment every `UNDERGRAD DRAFT` entry (the
navbar's "Undergrad Support" and the footer link), decide whether the docked sidebar shows on the list
page, commit, push, check the Actions run and
the live pages. Then share with SPS chapters, the TCU physics undergraduates and other contacts.

## Adding a field later

1. Add the key to the schema in `programs.yml` and to `KEYS` in `check_programs.py`.
2. Append its column to the end of the CSV, never in the middle, so students' sheets keep working.
3. Backfill it with one agent pass that starts from each entry's stored links.
4. Decide whether it changes yearly. If it does, add it to the seasonal check and the August rollover.
   If it does not, check it every few years. Stipend, housing, letter count and prompts are on the
   never-store list by decision, not by limitation: adding one means Saxon reverses that decision.

## Later, not in this plan

The decoder, glossary, timeline and FAQ. Annotated statements (Saxon's call, after his private review).
An after-the-deadline page. A mentor handout. More kinds (industry, international). A monthly link-check
Action. Graduate school pages in `undergrad/grad-school/`.

Accessibility pass (Saxon, 2026-12-07, for later): screen-reader friendliness first. Start from the
advisor's structural notes in `structure-review.md` and the accessibility notes in `brainstorm.md`. Test
with VoiceOver on the Mac and keyboard-only use, check landmarks, heading order, link text, skip links,
the length of the list page, the filters' live region and the date rails as read aloud, and the
contrast of every token in both themes.

Done at launch (2026-12-08, axe-core scans of home, hub, list, a guide and Lab Help, both themes, no
serious findings left): skip link on every page (`assets/skip-link.html`, moved to the top of
`<body>` by script), names for the logo and the footer's icon links, program titles as `h4`, filters
in a fieldset with a legend, a quiet first count, the empty listing pagination landmark hidden, the
jump row named "Jump to a month", hub cards as `h2`. Left for the pass: Quarto's duplicate banner and
navbar landmarks, the home page's content outside landmarks (custom layout), `h4` under the
"Deadline passed" `h2`, Lab Help's listing cards as `h5` under `h1`, the navbar toggler's
`role="menu"`, the Teaching hub's card titles (Quarto puts an anchor link inside each card's link:
add `no-anchor` to them, as the Undergrad Support hub does, left alone tonight because Saxon asked
that Teaching be left as it is), and a VoiceOver run by Saxon.

To go over with Saxon (his note, 2026-12-09): the navbar's reading options (dark mode, the dyslexia
friendly font, the spacing toggle) are bare icons that a visitor may not understand. Find a clearer
design, such as a labeled "Reading options" menu or visible text beside the icons. This is site-wide,
not only this section.

## Files

| Path | What |
|---|---|
| `undergrad/_notes/plan.md` | this plan |
| `undergrad/_notes/brainstorm.md` | the ideas, the reasons, Saxon's decisions |
| `undergrad/reu/programs.yml` | the list and its schema |
| `undergrad/reu/_reu.ejs`, `index.qmd` | the list page (three listings, browser regrouping) |
| `scripts/check_programs.py` | the checker |
| `scripts/fetch_program_pages.py` | step 3 fetch, `--ingest` for Saxon's saved pages |
| `scripts/merge_programs.py` | step 3 quote check and merge into `programs.yml` |
| `undergrad/_notes/step3-brief.md` | the reading agents' brief |
| `undergrad/_notes/step3-check-brief.md` | the checking agent's brief |
| `undergrad/_notes/capture-list.md` | pages for Saxon to save by hand (made by the fetch script) |
| `undergrad/_notes/sources/` | git-ignored: saved pages, Saxon's raw captures, NSF exports, batches |
| `undergrad/_metadata.yml` | the rough-draft switches for the whole section |
| `scripts/build_programs_csv.py`, `data/summer-programs.csv` | step 5, not written yet |
