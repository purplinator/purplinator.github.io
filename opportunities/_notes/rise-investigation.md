# Rutgers RISE and RiSE: one program or two?

Investigated 2026-12-02 for Saxon's question. Page numbers are those in
`opportunities/_notes/sources/pages/rutgers-rise/reading.txt` (git-ignored) unless the line says
`rutgers-physics`, which means `opportunities/_notes/sources/pages/rutgers-physics/reading.txt`.
reading.txt drops lines already seen on an earlier page, so a quote from page 4 or 6 is checked in
that page's own text file (`04-wanted.txt`, `06-wanted.txt`) in the same folder.

## Answer

**One program.** "RiSE (Research in Science and Engineering)" at www.rise.rutgers.edu and the Aresty
"Research Intensive Summer Experience (RISE)" are the same program under two names. Keep the single
row `rutgers-rise`. No second row is needed, so no `rutgers-rise-national`.

## Why they are one program

1. **The RiSE address now lands on the Aresty RISE page.** Page 4 was requested as
   `https://www.rise.rutgers.edu/` (the address both Aresty page 3 and the physics department link).
   The script recorded the final address as
   `https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience`
   (manifest.json, page 4, `final_url`). The saved HTML of page 4 is byte for byte the same file as
   page 0, and its text carries the same "Summer 2027 Applications are Now Open." line
   (`04-wanted.txt`, line 256).
2. **The Aresty apply link is a joint RISE and REU application, which is what page 3 says RiSE is.**
   Page 0, `https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience`:
   "Apply Here <https://grad.admissions.rutgers.edu/Rise/>". That address (page 5, final address
   `https://grad.admissions.rutgers.edu/Rise/Login.aspx?ReturnUrl=%2fRise%2f`) is titled
   "RISE and REU Common Application - Login Page" and headed
   "RISE and Research Experience for Undergraduates Common Application".
   Page 3, `https://aresty.rutgers.edu/resources/information-undergraduate-students`, on RiSE:
   "By applying to RiSE, you will automatically be considered for our sister National Science
   Foundation REU (Research Experience for Undergraduates) and other partners at Rutgers."
3. **The physics department calls the rise.rutgers.edu link by the Aresty name.** `rutgers-physics`
   page 0, `https://reu.astro.rutgers.edu/` (line breaks joined): "students from other institutions
   who are interested in research opportunities at Rutgers are encouraged to consider applying to
   the Research Intensive Summer Experience <https://www.rise.rutgers.edu/> (RISE) program."
4. **Same shape.** Page 0: "a structured 10-week summer program" with "faculty mentors". Page 3:
   "10 weeks of cutting-edge research ... under the guidance of carefully matched faculty mentors."

Not established from the pages: when or why the name changed from "Research in Science and
Engineering" to "Research Intensive Summer Experience". Page 3 still carries the old name and
undated text, so its "50 outstanding undergraduates" figure may be out of date.

## The program, field by field

**Exact name.** "The Research Intensive Summer Experience (RISE)" (page 0, title and heading,
`https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience`). Older name
on page 3: "RiSE at Rutgers: Research in Science and Engineering"
(`https://aresty.rutgers.edu/resources/information-undergraduate-students`).

**Who runs it.** The Aresty Research Center. Page 0's title is "The Research Intensive Summer
Experience (RISE) | Aresty Research Center", and it is listed under Aresty's Programs & Funding
(page 6, `https://aresty.rutgers.edu/programs-funding`: "Explore the Research Intensive Summer
Experience (RISE) Program"). The application runs on the graduate admissions system
(`grad.admissions.rutgers.edu`, page 5). No page names a director or a department beyond Aresty.

**Who may apply.**
- Year in school and GPA, established. Page 0: "The Research Intensive Summer Experience (RISE) is
  open to sophomores, juniors, or non-graduating seniors; GPA ≥ 3.0".
- Students from other colleges, established. `rutgers-physics` page 0 (quote in point 3 above):
  "students from other institutions ... are encouraged to consider applying to the Research
  Intensive Summer Experience ... (RISE) program." Page 3: "chooses 50 outstanding undergraduates
  from across the U.S. and its territories". Page 0: "Students selected for the program travel to
  Rutgers with housing and travel costs provided, along with stipends for the duration of the
  program."
- Whether Rutgers students may also apply: **not established.** No page says. (Page 3's warning,
  "some programs, while located at Rutgers, do not accept Rutgers students", is general and does not
  name RISE.)
- Citizenship: **not established.** No fetched page mentions citizenship or permanent residence.
  "from across the U.S. and its territories" says where students come from, not a citizenship rule,
  so `noncitizens` stays null. A web search pointed to a 2021 RISE brochure
  (`https://grad.rutgers.edu/sites/default/files/2021-09/RISE%20Trifold%20Brochure.pdf`) and a
  Graduate School FAQ (`https://grad.rutgers.edu/node/1180`). Neither appears in a saved page, so
  neither was fetched, and a search result is not evidence. If Saxon wants citizenship settled,
  those two are where to look, and the brochure is five years old.

**How to apply.** The application starts at `https://grad.admissions.rutgers.edu/Rise/` (page 0,
"Apply Here"). It redirects to a login portal (page 5, "Please enter your email address and
password." and "First Time Users Register Here
<https://grad.admissions.rutgers.edu/Rise/Register.aspx>"). Nothing behind the login was fetched.

**Summer 2027 deadline.** February 15, 2027. Page 0: "Summer 2027 Applications are Now Open." and
"Applications close February 15, 2027." (The Aresty overview, page 6, still says "Summer 2026
applications now open!" beside RISE. That line is stale, and page 0 governs. Saxon's earlier note in
`saxon_investigation.md` that applications "will open in Spring" is also superseded by page 0.)

**Physics or astronomy research.**
- Physical sciences, established for the program as described on page 3: "cutting-edge research in
  the biological, physical, and social sciences; math, engineering, and exciting interdisciplinary
  areas".
- The physics and astronomy department sends outside students to it (`rutgers-physics` page 0,
  quote in point 3 above).
- Physics or astronomy projects for summer 2027 specifically: **not established.** Page 0 gives no
  field list. Aresty's project search (page 9, `https://webapps.rutgers.edu/urs/search/project.aspx`)
  lists "SAS - Physics & Astronomy" as a department, but its program menu has no RISE entry ("Aresty
  Research Assistant", "Aresty Summer Science", "Chemistry", "General Research", "GREAT Project
  (Costa Rica)", "Life Sciences Alliance SURF", "RAD Collaboratory SURF"), so it shows no RISE
  projects.

**Main page.** `https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience`
(page 0). `https://www.rise.rutgers.edu/` redirects there (page 4).

**Stipend, for the record.** Page 0: "Receive generous stipend $6,000-$7,000 to support summer
research at Rutgers."

## Recommended row

One row, `rutgers-rise`, with these four fields:

| field | value |
|---|---|
| id | `rutgers-rise` |
| title | Research Intensive Summer Experience (RISE) |
| url | https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience |
| apply_url | https://grad.admissions.rutgers.edu/Rise/ |

These match the row already in `sources/batches/b08.yml`. Suggested changes to its review notes:
- Replace "unclear whether it is the same application" with: one program. www.rise.rutgers.edu
  redirects to the Aresty page (page 4), and the apply link is the "RISE and Research Experience for
  Undergraduates Common Application" (page 5).
- Replace "Page does not say whether students from other schools may apply" with: outside students
  are welcome (`rutgers-physics` page 0, page 3). Whether Rutgers students may apply, and any
  citizenship rule, are still not on any fetched page.
- `kind: other` stays right. Page 5 and page 3 tie RISE to a "sister" NSF REU through a common
  application, but no page calls RISE itself an NSF REU.
- The note could add that one application also puts a student in the running for Rutgers' NSF REU
  sites (page 3, quoted in point 2).

## Fetch log

Six pages fetched on 2026-12-02 with `scripts/fetch_program_pages.py --wanted`, all HTTP 200, added as
pages 4 to 9:

| page | requested | result |
|---|---|---|
| 4 | https://www.rise.rutgers.edu/ | redirected to the Aresty RISE page, identical to page 0 |
| 5 | https://grad.admissions.rutgers.edu/Rise/ | login portal ("RISE and REU Common Application"); only the login screen saved |
| 6 | https://aresty.rutgers.edu/programs-funding | Aresty overview; RISE card with stale "Summer 2026" line |
| 7 | https://aresty.rutgers.edu/about/announcements | no RISE announcement |
| 8 | https://aresty.rutgers.edu/about/information-sessions | nothing on RISE |
| 9 | https://webapps.rutgers.edu/urs/search/project.aspx | project search; no RISE program in its menu |

Not fetched: `https://grad.admissions.rutgers.edu/Rise/Register.aspx` (behind the portal),
`https://rise.rutgers.edu/` without `www` (not in a saved page; the `www` form was fetched), and the
two grad.rutgers.edu addresses above (search results only).
