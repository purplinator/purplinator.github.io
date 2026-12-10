# Check of section H cards and the seven new glossary entries

Checked 2026-12-09 by an agent that did not write them. Cards H1 to H19 in facts.md section H against
their cited pages, re-fetched with `pfetch get --raw --full` (HTML stripped, whitespace joined, each
quote tested as an exact substring). The seven new entries in undergrad/reu/glossary.qmd against those
cards, programs.yml and the saved NNSA-IMPACT page. Every quote in H1 to H19 is on its cited page,
word for word. The fixes below are about headings that say more than their quotes, and about entries.

Verdicts: cards 11 ok, 8 fix, 0 cut. Entries 0 ok, 7 fix, 0 cut.

## Cards

H1 | fix: add the quote "Each of the 17 DOE National Laboratories is stewarded by a program office in the Department." (same page, verified). The two quotes say "17 DOE laboratories" but never "national laboratories", which the heading and the entry rest on.
H2 | fix: heading to "The contractors who manage and operate the Office of Science's ten national laboratories are evaluated by the Office of Science each year", and replace the quote with the full sentence "Each year, the Office of Science (SC) conducts an evaluation of the scientific, technological, managerial, and operational performance of the contractors who manage and operate its ten national laboratories." (verified). The evaluation was in the heading but not the quote, and "Outside" is in neither.
H3 | ok
H4 | ok
H5 | fix: replace the first quote with "reporting information the accrediting agency may wish to submit voluntarily to ensure that the Department's Database of Accredited Postsecondary Institutions and Programs is accurate and comprehensive" (verified). The two fragments as carded never connect the agencies' reporting to the database, which is what "fed by" claims.
H6 | fix: add the CCI quote "Current Enrollment: Be a currently enrolled at a community college or accredited two-year college." (verified, already in C12). The carded line only says CCI "encourages applications from" these students, which does not back the entry's "asks for".
H7 | ok
H8 | fix: add the quote "The Space Grant national network includes over 850 affiliates from universities, colleges, industry, museums, science centers, and state and local agencies." (same page, verified). It backs the plain gloss of "consortia" proposed for the entry below.
H9 | ok
H10 | ok
H11 | fix: replace the first quote with "To allow students from outside the MRSEC to benefit from the breadth of the MRSEC, a Research Experiences for Undergraduates (REU) program with at least 50% off campus participation is required." and add "The MRSEC REU program will be funded through the MRSEC award" (both verified, NSF 26-500). "Funded by the MRSEC award" was in the heading but in no quote, and the longer quote says what "off campus" means.
H12 | ok
H13 | ok
H14 | ok
H15 | ok
H16 | ok (the statute's Part B definition also requires accreditation. The heading does not claim to be the whole definition.)
H17 | fix: heading to "A Hispanic-serving institution, in the statute, must be an eligible institution and must have undergraduate full-time-equivalent enrollment that is at least 25 percent Hispanic", and add the quote "(A) is an eligible institution" (verified). "(enrollment share sets eligibility)" overstates: the share is one of two conditions.
H18 | fix: heading to "Under the Tribally Controlled Colleges and Universities Assistance Act, as CRS summarizes it, a qualifying TCCU is controlled, sanctioned or chartered by a tribe's governing body, has a majority of Indian students and is run to meet the needs of Indians. Some TCCUs are instead named in other statutes", and extend the second quote to "must have a majority of students who are Indians and must be operated for the purpose of meeting the needs of Indians." (verified). "Qualifies as a TCCU if" dropped the third condition and the other routes. No entry cites H18 yet.
H19 | ok (both quotes verified on CCI Eligibility. CCI How to Apply has no "waiver" and no "statement", so the heading's last claim holds. Never-store verdict in Notes.)

## Entries

National laboratory | fix: replace "One of the 17 laboratories of the U.S. Department of Energy (DOE), which together form a federal research system, often called national labs for short." with "Most often, one of the 17 laboratories of the U.S. Department of Energy (DOE). Together they form a federal research system, and people often call them national labs for short. <!-- H1 --> A few other research centers on the list, such as the National High Magnetic Field Laboratory, also have national laboratory in their names. <!-- programs.yml maglab-reu -->" (the list carries the National MagLab REU, and a student told that a national lab is one of DOE's 17 would take it for one of them. "Often called national labs" also hung off "federal research system".)
NASA Space Grant | fix: replace "It works through 52 consortia, in all 50 states, the District of Columbia and Puerto Rico, and the consortia fund fellowships and scholarships for students in STEM." with "It works through 52 consortia in all 50 states, the District of Columbia and Puerto Rico. A consortium here is a group of colleges, universities and other organizations, such as museums and science centers. <!-- H8 --> The consortia fund fellowships and scholarships for students in science, technology, engineering and mathematics (STEM). <!-- H9 -->" ("consortia" is used with no explanation, and a first-year may not know the word. The gloss needs H8's added quote.)
MRSEC | fix: replace "NSF requires each MRSEC to run an REU program with at least half of its students from off campus, so several programs on the list are MRSEC REUs." with "NSF requires each MRSEC to run an REU program in which at least half of the students come from schools outside the center. <!-- H11 --> Several programs on the list are MRSEC REUs. <!-- programs.yml: illinois-mrsec, pennstate-mrsec, wisc-mrsec, ucsd-mrsec, utaustin-mrsec, ucsb-mrsec -->" ("from off campus" can read as living or working off campus. The solicitation says "students from outside the MRSEC". The list clause had no card, and "so" made it follow from NSF's rule.)
GPA waiver statement | fix: replace "A statement the DOE's [CCI](#cci) internship asks for when an applicant's cumulative GPA is below 3.0." with "A statement the DOE's [CCI](#cci) internship currently requires when an applicant's cumulative GPA is below 3.0. <!-- H19 --> It does not waive CCI's minimum, which is currently a GPA of 2.7. <!-- C13 -->" (the page says "required", and "asks for" reads as optional. Program policy takes "currently", per facts-check. A student below 2.7 could read "waiver" as a way around the minimum.)
Matriculated | fix: replace "The DOE's [SULI](#suli) asks for at least one completed semester as a matriculated undergraduate, and Advanced Placement or other credit earned before that does not count toward it." with "The DOE's [SULI](#suli) currently asks for at least one completed semester as a matriculated undergraduate, and Advanced Placement (AP) or other credit earned before the student matriculated does not count toward it." (program policy takes "currently". "Before that" can point at the semester instead of at matriculation, and the source says "pre-matriculation credits".)
Accredited | fix: replace "The DOE's [SULI](#suli) asks for students at an accredited institution, and its [CCI](#cci) for students at a community college or an accredited two-year college." with "The DOE's [SULI](#suli) currently asks for students at an accredited institution, and its [CCI](#cci) for students at a community college or an accredited two-year college." (program policy takes "currently", as the SULI entry already does for the same rule. CCI's "asks for" needs H6's added quote.)
Minority Serving Institution | fix: (1) replace "A college or university that serves a high share of students from minority groups that have historically been underrepresented in higher education, often shortened to MSI." with "A college or university, often called an MSI for short, that serves a high share of students from minority groups that have historically been underrepresented in higher education." (the trailing phrase attached to "higher education".) (2) replace "Federal law defines each kind: an HBCU, for example, was founded before 1964 with the education of Black Americans as its principal mission, and an HSI's undergraduate enrollment is at least 25 percent Hispanic." with "Federal law defines each kind: an HBCU, for example, was founded before 1964 with the education of Black Americans as its principal mission, and an HSI must have an undergraduate enrollment that is at least 25 percent Hispanic, among other conditions." and make its comment `<!-- H16, H17, H18 -->` (a student at a school that is 25 percent Hispanic would take it for an HSI. H18 backs the TCCU part of "each kind".) (3) replace "NNSA-IMPACT, a national lab internship on the list, is only for students at these schools." with "NNSA-IMPACT, a national lab internship on the list, is currently only for students at these schools, and its page links the list of schools that count." (programs.yml says only "for students at Minority Serving Institutions". "Only" and the list link rest on the saved Fermilab page, `sources/pages-before-3c/fermilab-nnsa-impact/reading.txt` line 254, which names Fall 2025 enrollment, so an older cycle. If the row moves to the ORISE page, needs-saxon item 19, recheck the list link before keeping that clause.)

## Notes

- Never-store, H19 and the GPA waiver statement entry: not a statement prompt in the rule's sense, keep. The rule (brainstorm.md, plan.md) covers per-program application content rewritten each cycle and stored on a program's row: essay questions, letter counts, money. This sentence says what the document is for, comes from CCI's eligibility rules rather than its application questions, gives no wording, length or format, and would still describe a GPA waiver statement if CCI reworded its page. It is no more stale-prone than the GPA floor the glossary already states, and the fix above gives that entry "currently". If the lead reads the rule the other way, plan.md says reversing it is Saxon's call: then replace the second sentence with "CCI's eligibility page says what the statement should cover." and drop H19's second quote.
- Links: every anchor added in glossary.qmd exists (#national-laboratory from Summer research program and SULI, #accredited from SULI and CCI, #gpa-waiver-statement from CCI, #nasa-space-grant from NASA internships). Every id in the TERMS list in _reu.ejs is an entry in glossary.qmd.
- Voice: the new prose, comments removed, passes `collab/voice_check.py --tells` (0 semicolons, dashes, contractions, exclamation points or lingo words, no "obviously", "clearly" or "trivially"). Every apostrophe is a possessive. The replacement prose above also passes.
- No stipend amounts, housing terms or letter counts appear in the cards or entries.
- Outside the brief: the jump list now puts "Eligibility filters" before "Eligibility".

## Provenance

| Host | How reached | Notes |
|---|---|---|
| www.energy.gov | pfetch, 1 page (Office of Science national laboratories) | 200, served from pfetch's cache |
| science.osti.gov | pfetch, 4 pages (SULI home, SULI Eligibility, CCI Eligibility, CCI How to Apply) | 200, from cache |
| www.govinfo.gov | pfetch, 4 pages (34 CFR 602.3, Federal Register 2025-23576, 20 U.S.C. 1061, 20 U.S.C. 1101a) | 200, from cache |
| www.nasa.gov | pfetch, 2 pages (Space Grant about, consortium directors) | 200. About from cache, consortium directors fetched live |
| www.nsf.gov | pfetch, 2 pages (MRSEC program page, NSF 26-500 solicitation) | 200. Program page fetched live, solicitation from cache |
| mrsec.org | pfetch, 1 page (outreach) | 200, from cache |
| rce.csuchico.edu | pfetch, 1 page | 200, from cache |
| casrai.org | pfetch, 1 page | 200, from cache. CASRAI Dictionary, a research-administration standards body, not an agency |
| www.everycrsreport.com | pfetch, 1 page (CRS R43237) | 200, from cache. Mirror of crsreports.congress.gov, as the card says |
| Local files | programs.yml, the saved Fermilab NNSA-IMPACT page (sources/pages-before-3c/fermilab-nnsa-impact/reading.txt, saved 2026-12-06), facts-check.md, brainstorm.md, plan.md | No requests |

17 pfetch calls, 2 of them network requests. The other 15 were served from pfetch's cache (`cached=fresh`),
the bytes those servers returned to the writer's fetches earlier on 2026-12-09, so this check confirms the
quotes against what was served, not that the pages are unchanged since. No fetch failed: every call
exited 0 with status 200. No other route, mirror or archive was used.
