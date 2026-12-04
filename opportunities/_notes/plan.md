# Opportunities: the plan

For any session picking this up. Read this file first, then `brainstorm.md` beside it for the reasons
behind the direction. The schema itself lives in the header of `opportunities/reu/programs.yml`, which
wins if this file and it ever disagree. Update the status line at every step boundary.

**Status (2026-12-03):** Steps 1 and 2 done. Step 3 reading done for every saved program: waves 1 to 4
(b01 to b16), re-reads r01 and r02, 15 new rows (n01 to n04) for distinct programs named on saved pages,
and 24 more (m01 to m05): 14 of the 15 materials, optics and space-science REUs Saxon added on 2026-12-03
(uw-imod needs a person), BU's nanomanufacturing REU, which shares bu-biophotonics' application, 7
programs that the old domain-wide blocks had kept out (now fetched), navy-nreip at its new address, and
hawaii-ifa after its certificate fix. All checked by Opus and merged. `programs.yml` has 142 entries, 141
verified. Only nrao-nac, whose page is gone, stays held. utaustin-mrsec, ucsb-mrsec and rice-nanotech came
from NSF's REU site list, but their pages do not call them NSF REUs, so their kind is other.
`refusals.md` answers Saxon's question of 2026-12-03 on why sites refused the script. Since then the
never-ask list is per host, the fetch script carries one missing intermediate certificate
(`scripts/certs/`), and a redirect with no Location stops it as a bot check. 23 programs need a person's
visit (`capture-list.md` lists 24, but coe-spectroscopy is already read). Next: the live link pass
(`check_programs.py` without `--no-net`), then step 3b. Open for Saxon: the capture list, whether to build
a capture helper that ingests the page he has open in his browser, and CELL-MET (BU's cardiac tissue
REU), left out as biomedical engineering. The 8 SPS policy, outreach and history positions stay under
sps-internships, and the Breakthrough Listen sites in Europe wait with the other international programs
(Later).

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
3. Answered by Saxon on 2026-11-10: yes, commit `opportunities/`, `scripts/` and `data/` to the public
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

### 7. Publish (Saxon's go-ahead)

Remove `draft: true`, uncomment every `OPPORTUNITIES DRAFT` entry, commit, push, check the Actions run and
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
Action. Graduate school pages in `opportunities/grad-school/`.

## Files

| Path | What |
|---|---|
| `opportunities/_notes/plan.md` | this plan |
| `opportunities/_notes/brainstorm.md` | the ideas, the reasons, Saxon's decisions |
| `opportunities/reu/programs.yml` | the list and its schema |
| `opportunities/reu/_reu.ejs`, `index.qmd` | the list page (three listings, browser regrouping) |
| `scripts/check_programs.py` | the checker |
| `scripts/fetch_program_pages.py` | step 3 fetch, `--ingest` for Saxon's saved pages |
| `scripts/merge_programs.py` | step 3 quote check and merge into `programs.yml` |
| `opportunities/_notes/step3-brief.md` | the reading agents' brief |
| `opportunities/_notes/step3-check-brief.md` | the checking agent's brief |
| `opportunities/_notes/capture-list.md` | pages for Saxon to save by hand (made by the fetch script) |
| `opportunities/_notes/sources/` | git-ignored: saved pages, Saxon's raw captures, NSF exports, batches |
| `opportunities/_metadata.yml` | the draft switch |
| `scripts/build_programs_csv.py`, `data/summer-programs.csv` | step 5, not written yet |
