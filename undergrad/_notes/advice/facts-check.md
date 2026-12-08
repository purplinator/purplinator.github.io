# Check of facts.md

Checked 2026-12-08 by a second agent that did not write the cards. Every quote was searched in its named source
with whitespace collapsed. Web pages: 12 fetches with `pfetch get --raw --full` (www.nsf.gov solicitation fetched
fresh, the other 11 served from pfetch's cache of the first agent's fetch earlier today), HTML stripped to text by a
local script. Local pages: `undergrad/_notes/sources/pages/<id>/reading.txt`, and the page section each quote sits
in was matched to the URL and date the card names. Result of the quote search: of 129 quotes, 122 appear word for word,
4 differ only by a typographic apostrophe (B6 lsu, C1, C11, and the colorado-solar line in E8, all fine), D2 matches
with spaces removed (a flattened table), and 2 do not appear as written (A20, the E17 "Unofficial Transcript"
fragment). Most problems are claims that say more than their quotes, though the page usually supports the extra
words, so the fix is to add the quote.

Verdicts: 48 ok, 27 fix, 0 drop.

## Verdicts

A1 | fix: the quote does not say "run by a host institution" (that is A2's wording). Corrected claim: an REU Site is a project, set up through its own proposal to NSF, that engages a number of students in research.
A2 | ok
A3 | fix: the page says faculty request the supplement for "a new or ongoing" NSF-funded project, not only an existing one. Corrected claim: faculty can request additional NSF funding (an REU Supplement) to involve undergraduates in a new or ongoing NSF-funded project. The full sentence on the page begins "Faculty can apply for funding".
A4 | ok
A5 | ok
A6 | ok
A7 | ok
A8 | ok
A9 | ok
A10 | ok (the inference holds: about 20 saved programs state a graduating-senior rule, every REU site among them excludes graduating seniors, and only non-REU programs accept them: NIST SURF, Fermilab Lee Teng, DOE SULI's recent-graduate rule. See counts.)
A11 | fix: this card's quote says nothing about wages ("not a wage" is A12's quote). Corrected claim: REU students receive stipends, and in many cases help with housing, meals and travel.
A12 | ok
A13 | ok
A14 | ok
A15 | ok
A16 | fix: the quoted fragment does not show that reviewers are meant. Quote the full item: "Appropriateness of the student recruitment and selection plans, including plans for conducting outreach, awareness, and recruitment of applicants from underrepresented groups, from outside the host institution, and from academic institutions with limited research opportunities in STEM." It sits under "Reviewers will be asked to ... place emphasis on the following considerations". Corrected claim: NSF asks proposal reviewers to weigh a site's plan to recruit from those three groups ("score" overstates it).
A17 | fix: neither quote says NSF encourages anything. Add the page's sentence "projects are encouraged to involve students at earlier stages in their college experience." The first quote on the page starts with "Historically," so the claim should read "Historically, most REU participants have been juniors and seniors".
A18 | ok
A19 | ok
A20 | fix: the first quote is not on the page as written. The page shows two separate lines, "Active funding opportunity" (no period) and "This document is the current version." Quote them separately. The page also says "Replaces: NSF 22-601", worth adding.
B1 | ok
B2 | ok (the claim is supported. The note's one-profile-for-several-programs point stays UNVERIFIED: none of the three NSF pages says it, and etap.nsf.gov was not retried.)
B3 | ok
B4 | fix: "and others do not" is not in the quote. Add "All investigators with REU Site awards or REU Supplement awards are welcome to use ETAP" and "When use of ETAP is required, it will be indicated in the award notice for the REU Site." Corrected claim: some NSF units require their sites to use ETAP, and any site may choose to.
B5 | ok
B6 | ok (the five quotes and URLs check out. No saved ETAP page was found collecting letters another way, but the claim still rests on five sites. Write "at sites that use ETAP for letters" rather than all ETAP sites.)
B7 | fix: neither quote mentions a site's own letter form (Nevis's Google form is the application, and the letter goes by email). The umd-trend sentence ends "...it is the applicant's responsibility to ask their recommenders to send their letter", and the line before it says letters are "sent to trend-reu@umd.edu". Corrected claim: some sites do not use ETAP, and the applicant asks the recommender to email the letter to the site (Columbia Nevis, UMD TREND). Neither saved page mentions ETAP.
B8 | fix: the count is 48, not 50. A plain "etap" substring search also hits "netapps" (marshall-mathphysics) and "Metaplasmonic" (utaustin-mrsec). Pattern: `\bETAP\b|etap\.nsf\.gov`, case-insensitive. The uah-heliophysics quote is exact.
C1 | ok
C2 | ok
C3 | fix: "AP and high school credit do not count" has no quote. The page supports it: "Advanced Placement (AP) or other pre-matriculation credits do not count towards the one-semester completion requirement." and "Advanced Placement (AP) or undergraduate credits earned as a high school student do not count towards the minimum credit hours requirement." Add one of them. The page also says the 6 and 12 credits must be completed "By the application deadline".
C4 | ok
C5 | ok
C6 | ok
C7 | fix: "essays" is not in the quotes. The page lists "Essays" among the required fields ("Contact and Education Information Citizenship Status Laboratory/facility choice and research interests Essays"). Add it.
C8 | ok
C9 | ok
C10 | fix: the claim covers CCI, but the source names only the SULI page. Add https://science.osti.gov/wdts/cci/how-to-apply, which carries both sentences word for word. Both pages also say "Degree audits or advising reports" and screenshots are not accepted, and that the current transcript must be "printed or accessed no earlier than the application opening date". Those are worth a card.
C11 | ok
C12 | ok
C13 | fix: "one completed semester" has no quote. Add "Have completed at least one semester as a matriculated undergraduate." (on the CCI eligibility page word for word). The AP exclusion is on this page too.
C14 | fix: age 18 and the two-internship limit have no quote. Add "Age: Must be 18 years or older at the time the internship begins." and "Applicants are limited to participation in the CCI program to no more than two internships." (both on the CCI eligibility page).
C15 | fix: the page says offers are "contingent upon approval for site access", not that access can delay an offer, and the advice to contact the lab is not quoted. Add "Applicants with an LPR status are encouraged to contact your prospective DOE National Laboratory/facility of interest during the application period." Corrected claim: lawful permanent residents are encouraged to contact their lab during the application period, because offers depend on site-access approval before the start date.
C16 | fix: "essays" is not in the quotes. The CCI page lists "Essays" among the required fields. Add it.
C17 | ok (the same CCI home page also still shows "now closed for applications for the Spring 2026 Term", so the page carries stale notices next to current ones)
D1 | ok
D2 | ok (the quote matches only with spaces removed, because it is a flattened table. "Start an End Date" is the page's own typo.)
D3 | ok
D4 | ok
D5 | ok
D6 | ok
D7 | fix: the same page's Quick Facts say "The majority of interns receive a paid stipend award, which is based on academic level and session duration." So "OSTEM interns are paid a stipend" overstates it. Corrected claim: most NASA interns receive a stipend based on academic level and session length, and the OSTEM application has no letters of recommendation.
D8 | fix: "encourages" is not in the quote. The page's FAQ has "Can I apply for multiple internships? Yes! In fact, it is encouraged." Add it.
D9 | fix: "long internship that can lead to a job" and Pathways' citizenship rule are not quoted. The FAQ's Pathways list starts "Be a U.S. citizen." and the programs page table says "Long-term developmental program leading to federal employment". Add both. The same list also requires "Be able to complete at least 480 hours of work prior to completing degree/certificate requirements" and "Be pursuing a degree or certificate", which a guide should not leave out.
D10 | fix: USAJOBS is not quoted. Add the FAQ sentence "In order to be ready to apply, you can visit USAJobs.gov to create your profile, build your resume, and set up a notification that will alert you when our positions open." The FAQ also says openings are posted on "the NASA Careers: Pathways site". The programs page table lists the application systems as "NASA STEM Gateway" (OSTEM) and "USA Jobs" (Pathways).
E1 | fix: the count. A recount finds 14 programs with an explicit sentence that research experience is not required (10 sites, since BU's five share one page), 15 counting NASA Pathways ("Prior experience is not required!", a jobs program, not research), and 19 when the softer statements are added (byu-fri and byu-physics "We frequently consider and accept students without prior research experience", iastate-launch "those new to research are encouraged to apply", ucdavis-physics). Corrected claim: about 14 saved programs (10 sites) say outright that research experience is not required. The berkeley-assure quote is exact.
E2 | ok
E3 | ok
E4 | ok
E5 | ok
E6 | ok
E7 | ok
E8 | fix: the Texas A&M quote is exact, but the "other ids" list includes rutgers-rise wrongly. The only such sentence on that saved page ("First-year students, sophomores, and juniors with no previous research experience are eligible to apply.") is about Rutgers' Aresty Research Assistant Program for Rutgers students, not RISE. Drop rutgers-rise from the list. berkeley-seti's sentence is "Prior astronomy research experience is not a prerequisite". The colorado-solar, nasa-pathways and ucdavis-physics quotes are exact.
E9 | ok (the recount agrees: 10 programs, 6 sites. The rutgers-rise page names first-generation students, but for Project L/EARN, not RISE. carnegie-cassi, etamu-physics, fsu-sunshine and yale-hoffleit mention first-generation students only in links, form fields or outreach.)
E10 | ok
E11 | ok
E12 | ok
E13 | fix: (1) the count: the recount finds 20 programs that state they want or welcome students from schools with limited research opportunities, 22 with the weaker duke-tunl and ucdavis-physics lines (pattern under Counts). (2) The duke-tunl quote is a general statement about REU programs ("REU programs are especially valuable for students attending..."), not Duke saying it wants such students. Replace it or drop it from the list. The other seven quotes are exact and in context.
E14 | fix: the count and what the pages describe. 17 saved pages describe coordinated first-round dates: the 16 the card lists plus umd-trend. Of these, 13 give a common reply date or deadline: catholic-physics, columbia-nevis, lsu-physics, notredame-physics, oklahoma-physics, rochester-physics, ucsb-physics, umich-physics, washingtonstate-physics, ucdavis-physics, byu-fri and byu-physics (BYU's 2026 schedule asks for decisions by Mar 9), and umich-biophysics, which is a separate Biophysics REU directors' agreement. The other 4 give only an agreed earliest offer or notification date: cfa-astro ("we do not contact students before March 1st"), wisconsin-astro ("no earlier than March 1st"), northwestern-ciera (offers March 1, one week to reply, "coordinated") and umd-trend (offers not before March 3, 2025). The 2027 dates disagree across pages: Notre Dame prints March 3, 2027, Oklahoma and Rochester say the second Monday in March (March 8, 2027), LSU says "early in March 2027", and Catholic prints "March, 2027" with no day. Corrected claim: about 13 saved physics REU pages describe a common deadline in early to mid March for replies to first-round offers at domestic sites, and astronomy sites describe a separate agreement not to send offers before about March 1. The Notre Dame quote is exact.
E15 | fix: the three quotes describe two different agreements. BYU and Wisconsin describe offer or notification dates, and Michigan describes a reply date. Add northwestern-ciera: "Please note that Astronomy and Physics REU site directors may have slightly different offer and response dates, though we have coordinated". Corrected claim: the sites describe the coordination in their own words. Physics sites set a common reply deadline, and astronomy sites a no-earlier-than notification date. The umich-physics page also still carries a 2024 date (March 8, 2024).
E16 | fix: the claim does not match its quotes. Rochester is inside the agreement, not outside it (it "joins other Physics REU sites", with offers on the first Monday and replies by the second Monday of March). "Domestic sites only" comes from the E14 quote, not from these. Only Carnegie EPIIC shows a site with its own dates, and its page does not say whether it is part of any agreement. Corrected claim: some sites print their own offer and reply dates (Carnegie EPIIC: offers March 5, replies by March 12). Rochester's page shows the physics agreement covers both an offer date and a reply date. Cite E14 for the domestic-only limit.
E17 | fix: (1) "Unofficial Transcript" is not on the lsu-physics page as written. The page has "Unofficial transcripts are acceptable" (lower-case t, mid-sentence). Drop that fragment. (2) "Resume or CV ... Also lsu-physics" is wrong: the saved LSU page never mentions a resume or CV. Remove lsu-physics from that line. (3) Letters 112 and transcript 111 reproduce exactly. The other counts depend on the pattern and do not reproduce: resume or CV 79 (the card says 83), personal statement 62 narrow and 80 with "essay" (75 and 84), "list of courses" 7 (4), coursework 45 (47), statement plus transcript plus letters 54 to 68 (73). Give the guides ranges, not single numbers. The notredame-physics quotes are from its 2027 application instructions PDF (page 1 of the saved page), not the program page, so cite that URL. The ucsb, jpl-sip, byu-fri and umd-trend quotes are exact.
F1 | ok
F2 | ok (there is no quote and none is possible: robots.txt refuses the page, and it was not retried. The link exists. Both NSF pages link /funding/initiatives/reu/search as "Search the Directory of REU Sites". Guides may link it but should say nothing about what is on it.)
F3 | ok

## Counts

All counts are over the 180 `reading.txt` files (180 program folders confirmed). Patterns are Python regexes on text
with whitespace collapsed. A program counts if any saved page in it matches.

| Card | Card says | Recount | Pattern and notes |
|---|---|---|---|
| B8 ETAP mentions | 50 | 48 | `\bETAP\b\|etap\.nsf\.gov` (case-insensitive). The 2 extra in a plain substring search are "netapps" and "Metaplasmonic". |
| A10 graduating-senior rule | "many", "most exclude" | about 20 programs exclude, 3 non-REU programs accept | `graduating senior\|seniors? (who\|that) (will )?(have )?graduat\|(who\|that) (will )?(have )?graduated? (before\|prior)\|graduate before\|already (have\|hold\|received\|earned) (a\|their) (bachelor\|undergraduate)`, read by hand. Exclude: arkansas-physics, binghamton-energy, BU x5, caltech-wave, cfa-astro, columbia-nevis, florida-astro, hawaii-ifa, montanastate-solar, rit-dber, rutgers-rise, ucf-creol, umich-biophysics, umich-cern, utaustin-mrsec. Accept: nist-surf, fermilab-leeteng (with conditions), doe-suli (recent graduates). |
| E1 to E8 no research experience required | about 16 (26 loose) | 14 explicit (10 sites), 15 with NASA Pathways, 19 with softer statements | Explicit: `(no\|not\|n't\|without)...experience...(required\|necessary\|needed\|a requirement\|a prerequisite)` variants, each hit read. Explicit list: berkeley-assure, berkeley-seti, binghamton-energy, BU x5, colorado-solar, columbia-nevis, lehigh-physics, nau-astro, ndsu-per, tamu-cyclotron. Softer: byu-fri, byu-physics, iastate-launch, ucdavis-physics. rutgers-rise does not count (Aresty RA program). |
| E9 first-generation | about 10 | 10 (6 sites) | `first[- ]gen(eration)?\b\|first generation of their family\|first in (their\|your) family`, read by hand. 15 pages match, 5 are links, form fields, outreach, or another program on the page. |
| E13 limited research opportunities | about 24 (30 loose) | 20 (22 with weaker lines) | `limited research\|opportunities (in STEM )?(are\|is) limited\|access to research is limited\|lack (comparable )?(summer )?research (opportunities\|programs)\|limited (access to\|opportunities for) research\|without (access to )?research opportunities\|does not provide (\w+ )?research opportunities`. 23 match, nist-surf is a false hit, and duke-tunl and ucdavis-physics are weaker. |
| E14 common offer or reply date | about 15 | 17 (13 reply date, 4 offer date only) | Reply: `common (deadline\|date)...(accept or decline\|decide\|respond)\|sites? directors...(accept or decline\|decide)\|by agreement...(accept or decline\|decide)`. Offer: `by agreement (with\|among)...(offers?\|notif\|contact)\|agreed...(offers?\|notif)\|common offer date\|have coordinated`. Each hit read. |
| E17 letters | 112 | 112 | `letters? of (recommendation\|reference\|support)\|recommendation letters?\|reference letters?` |
| E17 transcript | 111 | 111 | `transcript` |
| E17 resume or CV | 83 | 71 (résumé only), 79 (with case-sensitive CV), 86 (case-insensitive CV) | `r[ée]sum[ée]`, `\bCV\b\|curriculum vitae` |
| E17 statement or essay | at least 75 narrow, 84 loose | 62 narrow, 80 with "essay", 112 any "statement" | narrow: `personal statement\|statement of (purpose\|interest)\|research statement\|personal essay` |
| E17 list of courses | 4 | 7 | `list of (the )?(\w+ )?(and \w+ )?courses`: byu-fri, byu-physics, fermilab-prism, lsu-physics, minnesota-physics, ohiostate-physics, utah-physics |
| E17 coursework | 47 | 45 | `course ?work\|courses (taken\|completed)\|completed courses` |
| E17 statement + transcript + letters | 73 | 54 to 68 (85 loose) | the patterns above combined |

Verdict on the counts: the two exact ones (letters, transcripts) reproduce. The rest are pattern-dependent and land
within about 20 percent of the card's figure, except E14, where the classification is wrong, and B8, where two hits
were false. Guides should use words like "most", "about half" or "many", not the single numbers.

## Cards tied to a year, cycle or document version

Phrase these so they age well ("for the summer 2027 cycle, DOE's page gave...", "check the page for this year's date"):

- A20, and every card quoting NSF 23-601 (A1, A5, A7, A8, A9, A12 to A17, B1, B2, B4): tied to that solicitation (posted June 29, 2023, replaces NSF 22-601). A new solicitation number would mean rechecking them.
- A18: the January to March deadline window is NSF's description of typical sites, not a fixed rule.
- C8 and C17: Summer 2027 term, due January 6, 2027 at 5:00 PM ET. The CCI home page also still shows a stale Spring 2026 notice.
- C9 and C11: "17 participating" DOE laboratories/facilities, a count that can change.
- C3, C5, C6, C13, C14: GPA floors (3.0 and 2.7), credit hours, the two-internship limit and the four or three application limits are program policy as of the 2026-12-08 page. Say "currently".
- D3: Summer 2027 (June 7 to Aug. 13) and Fall 2027 (Aug. 23 to Dec. 3) session dates.
- D4: Summer 2027 deadline March 1, 2027, Fall 2027 deadline May 24, 2027.
- D5, D6, D9: eligibility numbers (3.0 and 2.9 GPA, ages 18 and 16, three internships per level, four sessions after graduation). Policy, so say "currently".
- D10: "typically around February and September".
- E14, E15, E16: every printed date (March 3, 2027 at Notre Dame, March 9, 2026 at Columbia and UCSB, March 1, 2025 and March 10, 2025 at Michigan, March 5 at Washington State, March 5 and 12 at Carnegie). Several are from past cycles, and the 2027 dates disagree across pages. A guide should say "early to mid March, check each site" and give no date.
- A10 (BU): "will not graduate before December of the program year" is relative and ages well, but the bu-cellmet FAQ line about "May 2026" seniors does not.
- B8, E1, E9, E13, E14, E17: counts from the saved-page snapshot of 2026-12-02 to 2026-12-06.
- F1: "1,000+" programs on Pathways to Science.
