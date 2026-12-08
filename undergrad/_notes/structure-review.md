# Site structure review (advisor, 2026-12-07)

Saxon asked for an assessment of the site's structure as it expands. The advisor's report follows as
it was returned, then the lead's decisions on it. Saxon has the final say on everything here.

The lead's 2026-12-07 decisions and the advisor's report name paths as they stood that day, under
`opportunities/`. The section moved to `undergrad/` on 2026-12-08 (Saxon's answers, below the decisions).

## Lead's decisions (2026-12-07)

- Adopted now: recommendation 1 (guide pages without number prefixes, `order:` keeps the sequence),
  2 (guides stay with the REU track), and the now-part of 4 (one `opportunities/reu/_metadata.yml`
  holds the rough-draft switches, and grad-school gets its own `draft: true`).
- For launch, in `plan.md` step 7: the `/reu/` alias (3), the placeholder check (4), the hub routing
  and the "Start here" line (5), the home page doors (6).
- Later: filter state in the URL hash (7, with plan step 6), and the accessibility notes below, which
  start the accessibility pass Saxon asked for.
- Outside this section, for Saxon: the empty Teaching sections in navigation, and a minimal live hub
  for the 90-byte `/opportunities/` stub (needs his go-ahead and a sentence or two of his).
- The five questions at the end are copied into `needs-saxon.md`.

## Saxon's answers (2026-12-08)

- The section is "Undergrad Support", at `/undergrad/` (the lead's pick of address). REU, the list and
  every guide, sits under it at `/undergrad/reu/`, and graduate school beside it at
  `/undergrad/grad-school/` as a "work in progress" placeholder. The folder moved from `opportunities/`,
  and aliases keep `/opportunities/` and `/opportunities/reu/` working. So the advisor's lean on
  question 1 (keep `opportunities`) is overtaken, and the question of the visible name is answered.
- The rough-draft switches now cover the whole section from `undergrad/_metadata.yml` (marker
  `UNDERGRAD DRAFT`). `reu/_metadata.yml` and grad-school's own `draft: true` are gone, because the
  hub and the placeholder are now meant to be seen. The hub shows its cards only, without the
  scaffolding intro.
- Corrections stay on his TCU address for now. The list opens on every field. Teaching is left alone.

## The advisor's report

### Verdict

The structure is sound and does not need a separate site or a reorganisation. One domain, one navbar
entry per section, a sidebar per section: that scales to what is planned. Three things should be settled
before any URL is shared, and the first is urgent because the advice placeholders are about to be
created: the advice pages should not carry numbers in their URLs, they should stay with the REU track
instead of a shared guides area, and the folder word in the address should be chosen on purpose,
separately from the visible name. The one truly irreversible URL is the CSV, and
`/data/summer-programs.csv` is the right call.

### Ranked recommendations

1. **Advice pages: flat under `/opportunities/reu/`, no number prefix.** `reu/personal-statements.qmd`
   with `order: 6`, not `06-personal-statements.qmd` (`opportunities/_notes/page-spec.md:125`). Why:
   these pages are shared one at a time, and the set will be reordered and added to (the spec already
   writes 02, 03, 06, 07 first). A number in the URL turns every insertion into a rename. Quarto's auto
   sidebar sorts by `order`, so nothing else changes. Lab guides keep their numbers, which mean the lab.
   Delete `01-how-to-apply.qmd` (a blank stub, never shared, no redirect needed). Effort: none extra.
   **Now, before the files exist.**
2. **Guides stay with their track. No shared guides area.** Why: an REU statement and a graduate
   statement of purpose are different documents, and a page serving both is conditional in every
   paragraph, harder for Saxon to write from his own experience and harder for a sophomore to read. The
   grad pages are unwritten, so a shared area is structure for content that does not exist. Cross-link
   the parallel pages when the grad track has some. Effort: none. **Now.**
3. **Choose the folder word, and keep it apart from the label.** The navbar label can change any day.
   The folder cannot once shared. My lean: keep `/opportunities/reu/` (already live, three scripts
   point at it mid-pipeline, `reu` is the word students use even for lab internships), and add
   `aliases: ["/reu/"]` to the list page so the address printed on a slide or in an SPS email is
   `saxonstockton.com/reu`, which survives any later section rename. Page renames are recoverable:
   Quarto 1.10.18's alias redirect keeps the `#anchor` (checked in its template, JavaScript only). A
   CSV cannot be redirected on GitHub Pages, which is why it sits outside the section. Effort: one
   line. **Decide now, alias at launch.**
4. **The launch switch would publish placeholders.** Plan step 7 (`opportunities/_notes/plan.md:356`)
   removes `draft: true` for the whole folder. That publishes `opportunities/grad-school/index.qmd:7`
   and `opportunities/index.qmd:7` with their "Placeholder for Saxon" callouts. Give grad-school its
   own `draft: true`, and add a launch check that the phrase appears in no rendered page. Also consider
   moving the rough-draft switches (draft off, search off, noindex, page-navigation off) into one
   `opportunities/reu/_metadata.yml` instead of ten front matters, verified by a full render, so launch
   is one deletion. Effort: small. **Now for the metadata file, at launch for the check.**
5. **Hub routes by situation. The list is the tool.** Hub: two sentences from Saxon, then doors ("never
   applied", "ready to pick programs", "tracking applications" with the workbook). Drop the How to
   Apply card (`opportunities/index.qmd:28` points at the file being removed). Graduate School is one
   line marked planned, not a card or a sidebar section, until it has a page. On the list: one "New to
   this? Start here" line above the jump row, legend terms and chips (ETAP, REU, SULI) linked to
   glossary anchors, and each guide ends with a link back to the list. The section sidebar does the
   rest once `sidebar: false` goes. Share the list, not the hub. Effort: medium, mostly his words.
   **At launch.**
6. **Home page doors by audience.** `index.qmd:48` says everything lives in three places: Research,
   Teaching, CV. Research points at a CV anchor three times, and the third audience has no door. At
   launch: "in my lab section", "looking for summer research", "here for my work". Effort: small.
   **At launch.**
7. **Related fields: one list, field as a filter, filter state in the URL hash**, so a link preset to
   astronomy or materials can go to a club. No per-field pages. Keep one page (Ctrl-F and print are
   goals). Effort: with the planned filters. **Later.**

### Already a problem

- `/opportunities/`, `/opportunities/grad-school/` and the how-to page are live as empty 90-byte
  documents. Anyone who shortens the draft address gets a white page with no navigation. A minimal
  live hub (title, banner, one link) fixes it without prose in his name. His go-ahead needed.
- Teaching advertises two empty sections: the cards at `teaching/index.qmd:40-58`, the sidebar, and
  the home page card lead to "Nothing here is written yet". For readers who struggle with navigation,
  half the Teaching doors are dead ends. Rule: a section enters navigation with its first page.
- With Research and Notes back, the navbar holds six items plus search and four tools at the 992px
  breakpoint. Test it before choosing a long label.

### Accessibility notes for the later pass (structural)

- No skip link on any page (checked the built HTML). Add one site-wide to `#quarto-document-content`.
  It matters most on the list: fixed header, 717 links.
- List entries have no heading: titles are `<p>` (`opportunities/reu/_reu.ejs:387`). Make each an
  `<h4>` under its month `<h3>` so a screen-reader user can step program to program.
- Landmarks: the navbar and sidebar `<nav>` are unlabelled, the breadcrumb nav is emitted twice, the
  list has an empty `<nav aria-label="Page Navigation">`, and the jump row repeats the H2's words as
  its label (`_reu.ejs:518`).
- Length: filters must take hidden entries out of the tab order, announce counts only on user action,
  and the date regrouping must never move focus. A return link after each month helps.
- Link text is good on the list (534 `aria-label`s carrying the program title, no `target=_blank`).
  Check later: whole-card links, the dark-mode toggle (a link with only a `title`), the spacing toggle,
  the Lab Help wizard and the Pyodide editors for keyboard traps.
- Headings are clean on the three pages checked (home, list, one lab guide).

### Not recommended

- A subdomain or second site: a second build and theme for no gain in findability.
- Top-level `/reu/` as the real folder: moves `programs.yml` under running scripts. The alias gives the
  same short address.
- Folding the section into Teaching: different audience, and that sidebar is already three levels deep.

### Questions only Saxon can answer

1. Has the draft address been given to anyone? If not, changing the folder word is free today and never
   again. Is `opportunities` the word you want in the address for good?
2. The visible name. On an academic's site "Opportunities" often reads as openings to work with that
   person. "Summer Research and Grad School", "Applying", or yours?
3. Corrections go to `s.stockton@tcu.edu` (`_reu.ejs:97`, 159 links). Before the workbook and the SPS
   emails carry an address that ends with TCU, should it be one at saxonstockton.com?
4. When engineering, materials and chemistry programs are added, does the page open on physics and
   astronomy by default or on everything?
5. Graduate School at launch: shown as planned, or hidden until a page exists?

### Confidence

High on items 1, 2 and 4. Medium on 3: the lean reverses if the address is unshared and he has a word
he prefers. The name is taste.

### Checked

Read: `README.md`, `_quarto.yml`, the three hub pages, `opportunities/reu/index.qmd`, the stubs,
`plan.md`, `page-spec.md`, `needs-saxon.md`, the accessibility section of `brainstorm.md`, the four
memory notes, `.gitignore`, the deploy workflow. Inspected the local build of 12:26 on 2026-12-07:
landmarks, headings, labels, stubs, sitemap. Read Quarto 1.10.18's redirect template and confirmed
`order` sorting in Quarto's docs. Not done: the live site, a browser, a screen reader. Sources: Quarto
Website Navigation (https://quarto.org/docs/websites/website-navigation.html), Quarto HTML Options
(https://quarto.org/docs/reference/formats/html.html).
