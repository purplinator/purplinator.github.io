# Candidate list (step 2)

Date: 2026-11-10. Names and links only. Deadlines, eligibility and flags are step 3.

**Saxon: the Include column is pre-filled with the lead's suggestion. Change any you disagree with,
and answer the rows marked `ask` with `in` or `out`.**

How the suggestions were made (2026-11-10): every row in the four main tables is `in`, since they are in
scope by definition. In Maybe, `in` covers solar and space physics, radio astronomy, planetary science,
the NASA Space Grant pointer, materials, condensed matter and optics sites, physics and astronomy
programs whose NSF award has ended or was not found (step 3 records whether they run in 2027, and
students search for them by name), and physics- or astronomy-specific programs run by universities,
societies or consortia outside NSF (SPS, LPI, KNAC, LA community college CURE, NDSU physics education).
Those last ones would carry Type `other`, a small widening of the "NSF, labs, NASA" scope. `ask` marks
programs open to all fields or not physics-specific (Caltech SURF and WAVE, Rutgers RISE, Wisconsin SROP,
DOE MLEF, AAPM medical physics, Princeton biophysics, RIT education research, Marshall math and physics).
`out` marks the one international program (ASTRON and JIVE), which waits for a later scope decision.

Sources used:

- NSF's REU site search (https://www.nsf.gov/funding/initiatives/reu/search) did not load. It returned an empty page to both automated tools, so it was not retried. In its place the NSF tables come from NSF's own award data (api.nsf.gov): active awards (ending on or after 2026-11-10) whose record says "REU Site", funded by the Physics (PHY) or Astronomical Sciences (AST) divisions. Three physics sites funded through Materials Research (DMR) are in the physics table because their names say physics. NSF's search filters by research area, not by funding division, so a few sites may sit under a different area there.
- Official lab, DOE and NASA pages.
- Juan's List, 2023 snapshot, as a checklist only. No text copied from it.
- Web search, only to find a program's own page. Every main page below was loaded on the program's own site unless the cell says "not loaded".

Key to "Found via": `NSF 1234567` is the NSF award number, `Juan 2023` means the program was on Juan's 2023 list, `search` means the page was found by web search and then loaded.

Counts: NSF REU (physics) 48, NSF REU (astronomy) 16, National labs 10, NASA 2, Maybe 46. Main tables 76. Needs a human 16. Not found or gone 21.

Updated 2026-11-11 with Saxon's answers and finds (`saxon_investigation.md`, `findings.md`): 135 rows marked `in`, 2 `ask` left (`utah-bryce`, and `engineering-first` for a group of six), 15 new rows in "Added 2026-11-11", and a "For later" list at the end.

The five ids already in `programs.yml` are kept: `florida-astro`, `byu-physics`, `kentucky-physics` and `doe-suli` are in the main tables. `stonybrook-physics` is in Maybe, because no active NSF award was found for it (its award ended 2026-03-31).

## NSF REU (physics)

Count: 48

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | asu-cxfel | REU Site at the Compact X-ray Free Electron Laser (CXFEL) | Arizona State University | Tempe, AZ | https://biodesign.asu.edu/cxfel/get-involved/ | NSF 2447869, search |
| in | bhsu-underground | Multidisciplinary Underground Science at the Sanford Underground Research Facility | Black Hills State University | Spearfish, SD | https://www.bhsu.edu/university-resources/research/reu.html | NSF 2447788, Juan 2023 |
| in | byu-physics | Summer Research Programs at BYU | Brigham Young University | Provo, UT | https://reu.byu.edu/home | NSF 2348770, Juan 2023, also astronomy |
| in | queensborough-physics | Research Experiences for Community College Students in Physics and Astronomy | CUNY Queensborough Community College | Bayside, NY | https://www.qcc.cuny.edu/physics/reu.html | NSF 2548073, Juan 2023, also astronomy |
| in | caltech-ligo | LIGO SURF (Gravitational-Wave Science in the LIGO Project) | California Institute of Technology | Pasadena, CA | https://ligosurf.caltech.edu/ | NSF 2547402, Juan 2023 |
| in | catholic-physics | Physics Research in the Nation's Capital | The Catholic University of America | Washington, DC | https://sites.google.com/cua.edu/cua-physreu | NSF 2349155, Juan 2023 |
| in | coe-spectroscopy | Spectroscopy at Coe College (REU/RET) | Coe College | Cedar Rapids, IA | https://sites.google.com/a/coe.edu/coe-reu/ | NSF 2349118, Juan 2023 |
| in | columbia-nevis | Nevis Labs REU Program | Columbia University, Nevis Laboratories | Irvington, NY | https://www.nevis.columbia.edu/reu/ | NSF 2349438, Juan 2023. A second Nevis award (2608840) is based in Geneva, not checked |
| in | columbia-plasma | REU Site: Plasma Physics, Plasma Astrophysics, and Fusion | Columbia University | New York, NY | https://fusion.columbia.edu/reu-site | NSF 2447137, search. Read by Saxon 2026-11-11 (entered in programs.yml) |
| in | duke-tunl | Undergraduate Research in Nuclear and Particle Physics at TUNL and Duke | Duke University | Durham, NC | https://tunl.duke.edu/education/reu | NSF 2547627, Juan 2023 |
| in | etamu-physics | Summer Research Program for Community College and Liberal Arts College Students | East Texas A&M University | Commerce, TX | https://www.etamu.edu/physics-and-autonomy/reu/ | NSF 2349111, search. The page title reads "Physics and Autonomy REU" |
| in | kstate-physics | Physics at Kansas State: Interactions of Matter, Light, and Learning | Kansas State University | Manhattan, KS | https://www.phys.ksu.edu/reu/ | NSF 2548403, Juan 2023 |
| in | lehigh-physics | Physics REU at Lehigh University | Lehigh University | Bethlehem, PA | https://physics.cas.lehigh.edu/undergraduate/reu-program | NSF 2446742, search |
| in | lsu-physics | Research in Physics and Astronomy at LSU | Louisiana State University | Baton Rouge, LA | https://www.lsu.edu/physics/undergraduate/research-experience.php | NSF 2447783, Juan 2023 (address changed) |
| in | msu-physics | REU in Physics at Michigan State | Michigan State University | East Lansing, MI | https://pa.msu.edu/undergraduate-program/reu-program.aspx (2026-12-06: old address 404, new one from a search result, not yet read) | NSF 2446884, Juan 2023 |
| in | ohiostate-physics | Summer Research Experience in Physics at Ohio State | The Ohio State University | Columbus, OH | https://physics.osu.edu/summer2026REU | NSF 2447734, search. The address names a year, so it may move |
| in | okstate-physics | Oklahoma State University Physics REU | Oklahoma State University | Stillwater, OK | https://physicsreu.okstate.edu/ | NSF 2349581, search |
| in | odu-accelerator | ODU/JLab REU in Accelerator and Nuclear Physics | Old Dominion University with Jefferson Lab | Norfolk, VA | https://www.jlab.org/accelerator/reu | NSF 2348822, Juan 2023 (old page shows 2018) |
| in | pennstate-physics | Sustainable Physics: From Subatomic to the Cosmos | Pennsylvania State University | University Park, PA | https://sites.psu.edu/physicsreu/ | NSF 2349159, search |
| in | purdue-physics | Multidisciplinary Physics at Purdue | Purdue University | West Lafayette, IN | https://www.physics.purdue.edu/research/reu/ | NSF 2244297, Juan 2023 |
| in | umich-paris-optics | Optics in the City of Light | University of Michigan | Paris, France | https://java.engin.umich.edu/ParisREU/ | NSF 2547056, Juan 2023 |
| in | umich-biophysics | Interdisciplinary Research Opportunities in Biophysics | University of Michigan | Ann Arbor, MI | https://reu.biop.lsa.umich.edu/ (2026-12-06: old lsa.umich.edu page 404, the REU now has its own site, found by search) | NSF 2242779, Juan 2023 |
| in | tamu-cyclotron | Cyclotron Institute REU in Nuclear Science | Texas A&M University | College Station, TX | https://cyclotron.tamu.edu/reu | NSF 2447482, Juan 2023. Redirects to /reu-archive/, which carries the 2026 call |
| in | tcu-physics | Physics and Astrophysics at TCU | Texas Christian University | Fort Worth, TX | https://cse.tcu.edu/physics-astronomy/research/reu.php | NSF 2548326, Juan 2023, also astronomy |
| in | bu-physics | BU-PRO: Boston University Physics Research Opportunities | Boston University | Boston, MA | https://sites.bu.edu/physics-resources/physics-reu/ | NSF 2244795 (ends 2026-12-31, no renewal found), Juan 2023 |
| in | ucdavis-physics | UC Davis Physics REU | University of California, Davis | Davis, CA | https://london.ucdavis.edu/~zieve/REU/reu.html | NSF 2150515, Juan 2023 |
| in | ucsb-physics | Summer Research in Physics and Astronomy at UC Santa Barbara | University of California, Santa Barbara | Santa Barbara, CA | https://reu.physics.ucsb.edu/ | NSF 2349677, Juan 2023 |
| in | colorado-jila | Physics/JILA REU Program | University of Colorado Boulder | Boulder, CO | https://www.colorado.edu/physics-jila-reu/ | NSF 2548510, Juan 2023 |
| in | florida-gravity-ireu | International REU in Gravitational Physics | University of Florida | Several sites | https://ireu.phys.ufl.edu/ | NSF 2348913, Juan 2023 (old address 404). Research is abroad |
| in | illinois-physics | Physics REU at Illinois | University of Illinois Urbana-Champaign | Urbana, IL | https://physics.illinois.edu/research/reu | NSF 2244433, Juan 2023 |
| in | kansas-physics | KU Physics and Astronomy REU | University of Kansas | Lawrence, KS | https://physastroreu.ku.edu/ | NSF 2447841, Juan 2023 |
| in | kentucky-physics | Research in Symmetries (Physics and Astronomy REU) | University of Kentucky | Lexington, KY | https://pa.as.uky.edu/reu | NSF 2349261, Juan 2023 |
| in | miami-physics | REU in Physical Sciences | University of Miami | Coral Gables, FL | https://physics.as.miami.edu/undergraduate-program/current-students/reu-in-physics-sciences/index.html | NSF 2244126, search |
| in | minnesota-physics | Physics and Astronomy REU | University of Minnesota | Minneapolis, MN | https://cse.umn.edu/physics/reu-program | NSF 2348668, Juan 2023 |
| in | unm-physics | Physics and Astronomy REU | University of New Mexico | Albuquerque, NM | https://physics.unm.edu/undergraduate/reu-program.html | NSF 2349212, Juan 2023 (old address 404) |
| in | notredame-physics | Physics REU and RET Programs | University of Notre Dame | Notre Dame, IN | https://physics.nd.edu/research/reu-program/ | NSF 2050527, Juan 2023 |
| in | oklahoma-physics | Physics and Astronomy REU (REU/RET) | University of Oklahoma | Norman, OK | https://www.ou.edu/cas/physics-astronomy/students/undergraduate/research/reu | NSF 2548211, Juan 2023 (old address 404) |
| in | rochester-physics | REU in Physics, Astrophysics, and Optics | University of Rochester | Rochester, NY | https://www.pas.rochester.edu/undergraduate/reu/index.html | NSF 2446653, Juan 2023 |
| in | southcarolina-physics | Undergraduate Research in Physics | University of South Carolina | Columbia, SC | https://sc.edu/study/colleges_schools/artsandsciences/physics_and_astronomy/research/reu/ | NSF 2349326, search |
| in | utdallas-physics | REU in Theoretical and Experimental Physics | University of Texas at Dallas | Richardson, TX | https://sites.utdallas.edu/reuphysics/ (from NSF's search export, not loaded yet) | NSF 2348872 |
| in | toledo-physics | Physics and Astronomy REU | University of Toledo | Toledo, OH | https://www.utoledo.edu/nsm/physast/programs/reu/ | NSF 2349585, search |
| in | utah-physics | Physics and Astronomy REU | University of Utah | Salt Lake City, UT | https://www.physics.utah.edu/reu-opportunities/ | NSF 2349237, Juan 2023 (address changed) |
| in | virginiatech-neutrino | Neutrino Physics at Virginia Tech | Virginia Tech | Blacksburg, VA | https://www.phys.vt.edu/Undergraduate/REU.html | NSF 2149165, Juan 2023 |
| in | washingtonstate-physics | The Physics of Waves from the Nanoscale to the Cosmic Scale | Washington State University | Pullman, WA | https://physics.wsu.edu/overview-research/reu/ | NSF 2349426, Juan 2023 |
| in | washu-physics | Artificial Intelligence in Modern Physics Research | Washington University in St. Louis | St. Louis, MO | https://physics.washu.edu/reu | NSF 2547979, search |
| in | gatech-physics | Broadening Participation and Resiliency in Physics | Georgia Institute of Technology | Atlanta, GA | https://physicsreu.gatech.edu/ | NSF 2244423 (DMR), Juan 2023 |
| in | howard-physics | REU Site in Physics at Howard University | Howard University | Washington, DC | https://physics.howard.edu/summer-internship-opportunities/reu (from NSF's search export) | NSF 2349300 (DMR), Juan 2023 |
| in | arkansas-physics | Summer Research in Physics | University of Arkansas | Fayetteville, AR | https://physics.uark.edu/undergraduate/reu-program/ | NSF 2547774 (DMR), Juan 2023 |

## NSF REU (astronomy)

Count: 16

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | nrao-reu | NRAO/GBO Summer Student Research (REU) | National Radio Astronomy Observatory and Green Bank Observatory | Several sites | https://science.nrao.edu/opportunities/student-programs/summerstudents | NSF 2349110, Juan 2023 (old address 404). Link taken from NRAO's Student Programs page. Also an NSF facility |
| in | noirlab-chile | NOIRLab REU Chile | NSF NOIRLab (AURA) | La Serena, Chile | https://noirlab.edu/science/resources/REU-PIA/REU-Chile | NSF 2349023, search. Also an NSF facility |
| in | cornell-astro | Astrophysics and Planetary Science REU | Cornell University | Ithaca, NY | https://astro.cornell.edu/undergraduate-research | NSF 2244064, Juan 2023. Old address redirects to this general undergraduate research page |
| in | mariamitchell-astro | REU Internship in Astronomy | Maria Mitchell Association | Nantucket, MA | https://www.mariamitchell.org/reu-internship-in-astronomy | NSF 2349202, Juan 2023 |
| in | nau-astro | NAU Astro REU | Northern Arizona University | Flagstaff, AZ | https://in.nau.edu/astro-reu/ (confirmed by Saxon) | NSF 2349774, Juan 2023 |
| in | northwestern-ciera | CIERA REU | Northwestern University | Evanston, IL | https://sites.northwestern.edu/cierareu/ | NSF 2446392, Juan 2023 |
| in | rit-multimessenger | REU in Multimessenger Astrophysics | Rochester Institute of Technology | Rochester, NY | https://www.rit.edu/ccrg/research-experience-undergraduates-multimessenger-astrophysics | NSF 2349530, Juan 2023 (old address 404), also physics |
| in | rutgers-physics | Rutgers Physics and Astronomy REU | Rutgers University | Piscataway, NJ | https://reu.astro.rutgers.edu/ | NSF 2050950, Juan 2023, also physics |
| in | seti-institute | Life in the Universe REU | SETI Institute | Mountain View, CA | https://www.seti.org/education/reu/ | NSF 2447895, Juan 2023 |
| in | berkeley-seti | Berkeley SETI Research Center REU | University of California, Berkeley | Berkeley, CA | http://seti.berkeley.edu/Internship.html | NSF 2547394, Juan 2023 |
| in | ucsc-lamat | Lamat Summer Research Program | University of California, Santa Cruz | Santa Cruz, CA | https://lamat.ucsc.edu/ | NSF 2447606, Juan 2023 (old address 410 Gone) |
| in | florida-astro | Computational and Data Intensive Astrophysics REU | University of Florida | Gainesville, FL | https://astro.ufl.edu/reu/ | NSF 2348547, Juan 2023 |
| in | hawaii-ifa | Institute for Astronomy REU | University of Hawaii | Honolulu, HI | https://student.ifa.hawaii.edu/reu/ | NSF 2548017, search |
| in | utexas-astro | UT Austin Astronomy NSF REU Program | University of Texas at Austin | Austin, TX | https://astronomy.utexas.edu/research/student-research-opportunities/ut-austin-astronomy-nsf-reu-program | NSF 2244278, Juan 2023 (address changed) |
| in | wisconsin-astro | Astronomy and Astrophysics REU | University of Wisconsin-Madison | Madison, WI | https://www.astro.wisc.edu/undergraduate-program/uw-madison-reu-program/ | NSF 2447323, search. Link taken from the department's REU application page |
| in | wvu-astro | Undergraduate Astrophysics Research in Appalachia | West Virginia University | Morgantown, WV | https://gwac.wvu.edu/reu (not loaded, 403) | NSF 2348764, Juan 2023 |

## National labs

Count: 10

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | doe-suli | Science Undergraduate Laboratory Internships (SULI) | U.S. Department of Energy national laboratories | Several sites | https://science.osti.gov/wdts/suli | DOE WDTS, Juan 2023. Juan's separate Fermilab SULI and PPPL SULI entries are part of this |
| in | doe-cci | Community College Internships (CCI) | U.S. Department of Energy national laboratories | Several sites | https://science.osti.gov/wdts/cci | DOE WDTS |
| out | fermilab-prism | Program for Research Innovation and STEM Mentorship (PRISM) | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/fermilab-program-for-research-innovation-and-stem-mentorship-prism/ | Fermilab undergraduate programs page. Out 2026-12-06: a high school program (seniors and recent graduates), not open to undergraduates |
| in | fermilab-qcipu | Quantum Computing Internship for Physics Undergrads (QCIPU) | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/quantum-computing-internship-for-physics-undergraduates-program/ | Fermilab undergraduate programs page |
| in | fermilab-uscms | U.S. CMS Undergraduate Internship | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/u-s-cms-undergraduate-internship/ | Fermilab undergraduate programs page. The same page also lists a computational science internship and an LBNF/DUNE far site internship, left out |
| in | lanl-undergrad | Undergraduate Student Internship Program | Los Alamos National Laboratory | Los Alamos, NM | https://www.lanl.gov/engage/collaboration/student-programs/undergrad | LANL student programs |
| in | llnl-internships | Student Internship Programs | Lawrence Livermore National Laboratory | Livermore, CA | https://www.llnl.gov/join-our-team/careers/student-internship-veteran-programs | LLNL careers. An umbrella page for many internships |
| in | llnl-summer-scholar | Summer Scholar Internship Program | Lawrence Livermore National Laboratory (laser, fusion and extreme matter facilities) | Livermore, CA | https://lmf.llnl.gov/education/summer-scholar-internship-program | search |
| in | nist-surf | Summer Undergraduate Research Fellowship (SURF) | National Institute of Standards and Technology | Several sites | https://www.nist.gov/surf | NIST |
| in | stsci-sasp | Space Astronomy Summer Program | Space Telescope Science Institute | Baltimore, MD | https://www.stsci.edu/opportunities/space-astronomy-summer-program | search |

NRAO and NOIRLab are in the astronomy table, since NSF funds them as REU sites.

## NASA

Count: 2

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | nasa-internships | NASA Internship Programs | NASA Office of STEM Engagement | Several sites | https://www.nasa.gov/learning-resources/internship-programs/ | intern.nasa.gov redirects here. Applications go through the NASA STEM Gateway, https://stemgateway.nasa.gov/public/s/explore-opportunities |
| in | jpl-sip | JPL Summer Internship Program | NASA Jet Propulsion Laboratory | Pasadena, CA | https://www.jpl.nasa.gov/edu/internships/apply/jpl-summer-internship-program/ (address updated 2026-12-06, read in a browser) | search |

The other JPL programs and Space Grant are in Maybe.

## Maybe

Count: 46. Physics or astronomy next door: solar and space physics, planetary science, materials physics, optics, NSF sites whose award has ended, and programs that are not NSF REUs.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | montanastate-solar | Space Physics and Solar Astrophysics REU | Montana State University | Bozeman, MT | http://solar.physics.montana.edu/reu/ | NSF 2244344 (GEO), Juan 2023. Solar |
| in | colorado-solar | Boulder Solar Alliance REU | University of Colorado Boulder (LASP) | Boulder, CO | https://lasp.colorado.edu/reu/ | NSF 2447549 (GEO), Juan 2023. Solar and space |
| in | cfa-solar | SAO/NSF Solar REU Program | Center for Astrophysics, Harvard and Smithsonian | Cambridge, MA | https://www.cfa.harvard.edu/opportunities/graduate-undergraduate-programs/heassp-solar-physics-reu-program | NSF 2548366 (GEO), Juan 2023. Solar |
| in | uah-heliophysics | Heliophysics REU | University of Alabama in Huntsville | Huntsville, AL | https://www.uah.edu/cspar/reu | NSF 2548506 (GEO), search. Solar and space |
| in | njit-spaceweather | REU in Solar, Terrestrial, and Space Weather Sciences | New Jersey Institute of Technology | Newark, NJ | https://spaceweather.njit.edu/reu | NSF 2050792 (GEO), search. Solar and space |
| in | berkeley-assure | Advancing Space Science through Undergraduate Research Experiences (ASSURE) | University of California, Berkeley, Space Sciences Laboratory | Berkeley, CA | https://www.ssl.berkeley.edu/assure/ | NSF 2548067 (GEO), Juan 2023. Space sciences. Some page text is from 2016 |
| in | umich-picasso | Program in Climate and Space Science Observation (PICASSO) | University of Michigan | Ann Arbor, MI | https://picasso-reu.engin.umich.edu | NSF 2348598 (GEO). Space and climate. Saxon's Michigan contacts . Address found 2026-12-03 (address-hunt.md) |
| in | mit-haystack | Haystack Observatory REU | MIT Haystack Observatory | Westford, MA | https://www.haystack.mit.edu/haystack-public-outreach/research-experiences-for-undergraduates-reu/ | NSF 2243909 (GEO), Juan 2023. Radio astronomy and geoscience |
| in | amnh-astro | Earth and Planetary Science and Astrophysics REU | American Museum of Natural History | New York, NY | https://www.amnh.org/research/richard-gilder-graduate-school/reu-undergraduate-internships (address updated 2026-12-06, the old one redirects to the general Fellowships page) | NSF 2348998 (GEO), Juan 2023. Planetary and astrophysics |
| in | carnegie-epiic | Earth and Planetary Science Interdisciplinary Internships at Carnegie (EPIIC) | Carnegie Science, Earth and Planets Laboratory | Washington, DC | https://carnegiescience.edu/epiic-reu | NSF 2244322 (GEO), search. Planetary . Address updated 2026-12-03 (address-hunt.md) |
| in | lpi-intern | LPI Summer Intern Program in Planetary Science | Lunar and Planetary Institute (USRA) | Houston, TX | https://www.lpi.usra.edu/lpiintern/ | Juan 2023. Planetary |
| out | jpl-surp-planetary | Summer Undergraduate Program for Planetary Research (SUPPR) | Lunar and Planetary Institute (USRA) | not checked | https://www.lpi.usra.edu/suppr/ (2026-12-06: the JPL page is 404. Search results say NASA's PGGURP was renamed SUPPR and LPI runs it. lpi.usra.edu refused the researcher, so not yet read) | search. Planetary. Out: SUPPR: no page on 2026-12-06 (JPL 404, LPI's /suppr/ a dead end on Saxon's capture run) |
| out | nasa-pggurp | NASA Planetary Geology and Geophysics Undergraduate Research Program | NASA Jet Propulsion Laboratory | not checked | https://www.jpl.nasa.gov/edu/intern/apply/nasa-planetary-geology-and-geophysics-undergraduate-research-program/ (2026-12-06: 404. Renamed SUPPR, so it is jpl-surp-planetary's row) | search. Planetary |
| in | nasa-space-grant | NASA Space Grant (state consortia, one row for all) | NASA | Several sites | https://www.nasa.gov/learning-resources/national-space-grant-college-and-fellowship-project/ | search. Each state consortium runs its own programs |
| in | maglab-reu | National MagLab REU | National High Magnetic Field Laboratory | Tallahassee, FL | https://nationalmaglab.org/education/college-students/reu | NSF 2128556 (DMR, part of the MagLab award), Juan 2023. Materials physics |
| in | georgetown-physics | Georgetown REU for Materials Physics | Georgetown University | Washington, DC | https://physics.georgetown.edu/reu/ | NSF 2349397 (DMR), Juan 2023. Materials physics |
| in | vcu-magnetics | REU Site in Magnetics | Virginia Commonwealth University | Richmond, VA | https://egr.vcu.edu/departments/mechanical-nuclear-engineering/magnetics-reu/ | NSF 2349694 (DMR), search. Materials physics |
| in | wooster-physics | Physics and Chemistry Research at the College of Wooster | The College of Wooster | Wooster, OH | https://physics.wooster.edu/reu/ (not loaded, connection failed) | NSF 2348889 (DMR), search |
| in | marshall-mathphysics | Math and Physics REU at Marshall (the successor to AMPS) | Marshall University | Huntington, WV | https://mathphysicsreu.marshall.edu | NSF 2349289 (DMS), Saxon. The old AMPS site, https://amps.marshall.edu, is for the program that is ending |
| in | ohiostate-cem | Center for Emergent Materials REU | The Ohio State University | Columbus, OH | https://cem.osu.edu/education-and-outreach/reu | Juan 2023. Materials |
| in | illinois-mrsec | Illinois MRSEC REU | University of Illinois Urbana-Champaign | Urbana, IL | https://mrsec.illinois.edu/reu-program | Juan 2023. Materials |
| in | colostate-lasers | REU in Ultraintense Lasers and High Field Photonics | Colorado State University | Fort Collins, CO | https://lasers.colostate.edu/research-experience-for-undergraduate-students/ | NSF 2447907 (ENG), search. Optics |
| in | ucf-creol | Unleashing the Light: Building the Future of Laser Technologies | University of Central Florida, CREOL | Orlando, FL | https://creol.ucf.edu/reu/ | NSF 2349439 (ENG), search. Optics |
| in | rochester-optics | Nanophotonics, Quantum Photonics, and Vision/Biomedical Optics REU | University of Rochester, Institute of Optics | Rochester, NY | https://hajim.rochester.edu/optics/undergraduate/reu.html | NSF 2244031 (ENG), search. Optics |
| in | stonybrook-physics | Physics and Astronomy REU at Stony Brook | Stony Brook University | Stony Brook, NY | https://www.stonybrook.edu/commcms/physics-reu/ | Juan 2023. NSF award 2243856 ended 2026-03-31, no active award found. Page loads |
| in | indiana-physics | Summer REU Program in Physics | Indiana University | Bloomington, IN | https://physics.indiana.edu/outreach/reu-program/index.html | Juan 2023. NSF award 2150234 ended 2025-04-30, no active award found. Page loads |
| in | cornell-classe | Accelerator Physics and Synchrotron Radiation Science REU | Cornell University, CLASSE | Ithaca, NY | https://www.classe.cornell.edu/StudentOpportunities/ReuProgram.html | Juan 2023. NSF award 2150125 ended 2026-02-28, no active award found. Page loads |
| in | umd-trend | TREND REU in Nonlinear Dynamics | University of Maryland | College Park, MD | https://trend.umd.edu | Juan 2023. NSF award 2150399 ended 2026-01-31, no active award found. Page loads |
| in | gsu-astro | REU in Astronomy and Physics | Georgia State University | Atlanta, GA | https://physics-astro.gsu.edu/reu/ | Juan 2023. No NSF award found. Page loads |
| in | cfa-astro | SAO Astronomy Summer Intern Program (Astro REU) | Center for Astrophysics, Harvard and Smithsonian | Cambridge, MA | https://www.cfa.harvard.edu/opportunities/graduate-undergraduate-programs/reu-summer-intern-program | Juan 2023. Page calls it an REU, no matching active NSF award found |
| in | knac-astro | Keck Northeast Astronomy Consortium | KNAC (member colleges) | Several sites | https://sites.google.com/wellesley.edu/knac/ | Juan 2023 (address changed). Recruits mostly from member colleges |
| in | cmu-physics | NSF REU in Physics | Carnegie Mellon University | Pittsburgh, PA | https://www.cmu.edu/physics/outreach/nsf-reu/index.html | search. No matching PHY REU Site award found |
| in | florida-physics | Physics REU | University of Florida | Gainesville, FL | https://phys.ufl.edu/undergraduate/reu-research-experiences-for-undergraduates/ | search. No active PHY REU Site award found apart from the international one |
| in | caltech-surf | Summer Undergraduate Research Fellowships (SURF) | California Institute of Technology | Pasadena, CA | https://www.sfp.caltech.edu/undergraduate-research/programs/surf | Juan 2023. All fields |
| in | caltech-wave | WAVE Fellows Program | California Institute of Technology | Pasadena, CA | https://sfp.caltech.edu/undergraduate-research/programs/wavefellows | Juan 2023. All fields |
| in | sps-internships | SPS Summer Internship Program | Society of Physics Students (AIP) | Several sites | https://students.aip.org/internships/program-details | Juan 2023 (old address redirects). Research, policy and outreach placements |
| out | astron-summer | ASTRON and JIVE Summer Research Programme | ASTRON, Netherlands Institute for Radio Astronomy | Netherlands | https://www.astron.nl/education/summer-research-programme/ | Juan 2023. Saxon: not meant for undergraduates. Kept under For later |
| in | rutgers-rise | Research Intensive Summer Experience (RISE) | Rutgers University, Aresty Research Center | New Brunswick, NJ | https://aresty.rutgers.edu/programs-funding/the-research-intensive-summer-experience | Juan 2023 (address changed). All fields |
| in | wisc-srop | Summer Research Opportunity Program (SROP) | University of Wisconsin-Madison Graduate School | Madison, WI | https://grad.wisc.edu/explore/prepare/summer-research-opportunities/ | Juan 2023 (old address 404). Umbrella application that the UW-Madison astronomy REU uses |
| in | doe-mlef | Mickey Leland Energy Fellowship (MLEF) | U.S. Department of Energy (run by ORISE) | Several sites | https://orise.orau.gov/mlef/ | Juan 2023. Energy, not physics specific |
| in | ndsu-per | Physics Education Research REU | North Dakota State University | Fargo, ND | https://www.ndsu.edu/dber/reu-program | Juan 2023 (address changed). Physics education |
| in | rit-dber | Discipline-Based Education Research REU | Rochester Institute of Technology, CASTLE | Rochester, NY | https://www.rit.edu/castle/research-experience-undergraduates | Juan 2023 (address changed). STEM education |
| in | aapm-sfp | Summer Undergraduate Fellowship Program | American Association of Physicists in Medicine | Several sites | https://aapm.secure-platform.com/gaf/page/SFP | Saxon (AAPM fellowships page), Juan 2023. Medical physics |
| in | aapm-dream | DREAM: Driving Recruitment through Education and Mentoring | American Association of Physicists in Medicine | Several sites | https://aapm.secure-platform.com/gaf/page/dream | Saxon (AAPM fellowships page). Medical physics |
| in | princeton-biophysics | Summer Research in Molecular Biophysics REU | Princeton University | Princeton, NJ | https://reumolbiophysics.princeton.edu (not loaded, 403) | Juan 2023. Biophysics |
| out | lacc-cure | Consortium for Undergraduate Research Experiences (CURE) | Los Angeles City College | Los Angeles, CA | https://www.lacc.edu/academics/pathways/stem/physics-engineering-dept/cure (not loaded, 403) | Juan 2023 (address changed). Astronomy and planetary, LA-area community college students. Out: no page on 2026-12-06: a dead end on Saxon's capture run |
| in | ucmerced-physics | Physics REU at UC Merced | University of California, Merced | Merced, CA | https://physics.ucmerced.edu/PhysicsREU (not loaded, 403) | Juan 2023. NSF award 2150531 ended 2025-02-28 |

## Added 2026-11-11 (AAS list and NSF search export, from Saxon)

Programs on the AAS "Internships and Summer Jobs" page or in NSF's own REU search export that the first
pass missed. Main pages are as those sources give them, not loaded yet. Step 3 confirms each.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| out | harvard-banneker | Banneker Institute | Harvard University | Cambridge, MA | https://bannekerinstitute.fas.harvard.edu/program | AAS. Out: no page on 2026-12-06: a dead end on Saxon's capture run |
| in | carnegie-cassi | Carnegie Astrophysics Summer Student Internship (CASSI) | Carnegie Observatories | Pasadena, CA | https://carnegiescience.edu/cassi | AAS . Address updated 2026-12-03 (old host redirects to a general page; address-hunt.md) |
| out | carnegie-epl-surf | Summer Undergraduate Research Internship | Carnegie Science, Earth and Planets Laboratory | Washington, DC | https://epl.carnegiescience.edu/summer-undergraduate-research-internship | AAS. May be the same program as carnegie-epiic, step 3 decides . Out (lead, 2026-12-03): renamed EPIIC in 2024, the same program as carnegie-epiic (address-hunt.md) |
| in | umd-cresst | CRESST Summer Internship Program | University of Maryland and NASA Goddard | Greenbelt, MD | https://cresst2.umd.edu/opportunities/summerintern.html (2026-12-06: the old host is gone. This one, from a search result, serves a certificate for cresst2.astro.umd.edu, so a person must open it) | AAS |
| in | yale-hoffleit | Dorrit Hoffleit Undergraduate Research Scholarship | Yale University | New Haven, CT | https://astronomy.yale.edu/undergraduate-program/research/dorrit-hoffleit-undergraduate-research-scholarship | AAS. May be for Yale students only, step 3 decides |
| out | fermilab-leeteng | Lee Teng Undergraduate Internship | Argonne National Laboratory and Fermilab | Several sites | https://internships.fnal.gov/lee-teng-undergraduate-internship/ | AAS. Out: no page on 2026-12-06: Saxon's capture run found a dead end, and Fermilab's internships index no longer names it |
| in | nrao-nac | National Astronomy Consortium (NAC) | National Radio Astronomy Observatory | Several sites | https://science.nrao.edu/opportunities/student-programs/nac/goals | AAS |
| out | nasa-goddard-sesi | Science and Engineering Student Internship (SESI) in heliophysics | NASA Goddard Space Flight Center | Greenbelt, MD | http://sesi.gsfc.nasa.gov/ | AAS (listed both for undergraduates and for high school students) . Out (lead, 2026-12-03): sesi.gsfc.nasa.gov is gone from DNS and no current page was found (address-hunt.md) |
| in | navy-nreip | Naval Research Enterprise Internship Program (NREIP) | U.S. Navy research laboratories | Several sites | https://www.onr.navy.mil/Education-Outreach/undergraduate-graduate/NREIP-naval-internship | AAS . Address updated 2026-12-03 (nreip.asee.org gone from DNS; address-hunt.md) |
| out | utexas-taurus | TAURUS | University of Texas at Austin and McDonald Observatory | Austin, TX | https://sites.cns.utexas.edu/taurus/home | AAS. Out: no public page on 2026-12-06: a login wall, then a dead end on Saxon's capture run |
| in | iastate-launch | LAUNCH Space | Iowa State University (Iowa Space Grant) | Ames, IA | https://www.iaspacegrant.org/events/launch_space/ | NSF search export (astronomy and space, engineering) |
| in | umich-physics | Summer Undergraduate Research in Physics | University of Michigan | Ann Arbor, MI | http://reu.physics.lsa.umich.edu | NSF search export. NSF award ended 2026-04-30. Saxon can ask his Michigan contacts |
| in | umich-cern | University of Michigan CERN REU | University of Michigan | Geneva, Switzerland | http://www.um-cern-reu.org | NSF search export. NSF award ended 2026-05-31 |
| ask | utah-bryce | Bryce Canyon Astronomy Outreach Internship | University of Utah | Bryce Canyon, UT | https://www.physics.utah.edu/~aseth/Bryce_Internship.html | AAS. Outreach rather than research |
| ask | engineering-first | Six NSF sites that list physics as one area among engineering or computing: ASU quantum machine learning, Auburn CASE, Boston University nanomanufacturing, Michigan Tech InSPiRES, Montana State remote sensing, Oakland electrical engineering | Several | Several | see NSF search export | NSF search export. One row for all six: answer in or out for the group |

## Added 2026-12-02 (programs named on saved pages, Saxon: every distinct program its own row)

Found by the survey in `new-rows.md`, from pages saved in step 3. Main pages are as those pages give them,
or the parent program's page where the program has none of its own. Step 3 confirms each.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | nrao-ussr | Undergraduate Summer Student Research program | National Radio Astronomy Observatory | Several sites | https://science.nrao.edu/opportunities/student-programs/summerstudents | nrao-reu page. Same NRAO form as the REU, open to graduating seniors |
| in | nrao-ping | Physicists Inspiring the Next Generation (PING) | National Radio Astronomy Observatory and Green Bank Observatory | Green Bank, WV | https://science.nrao.edu/opportunities/student-programs/summerstudents | nrao-reu page. Same NRAO form |
| in | nrao-wvsg | West Virginia Space Grant Summer program | Green Bank Observatory | Green Bank, WV | https://science.nrao.edu/opportunities/student-programs/summerstudents | nrao-reu page. Same NRAO form, West Virginia students |
| out | nrao-coop | Co-Op Education and Undergraduate Research Positions | National Radio Astronomy Observatory | Several sites | https://science.nrao.edu/opportunities/co-op-internships/coop | nrao-nac page. Co-op terms . Out (lead, 2026-12-02): semester co-op terms, no application posted |
| out | lanl-scholars | LANL Scholars Program | Los Alamos National Laboratory | Los Alamos, NM | https://www.lanl.gov/engage/collaboration/student-programs/undergrad | lanl-undergrad page. Paid internships for LAESF scholars . Out (lead, 2026-12-02): one sentence about a perk of the LAESF scholarship, no way to apply |
| in | lanl-sarra | Service Academies and ROTC Research Associates (SARRA) | Los Alamos National Laboratory | Los Alamos, NM | https://www.lanl.gov/engage/collaboration/internships/service-academies-and-rotc-research-associates | lanl-undergrad page |
| out | llnl-veteran-military | Veteran and Military Programs | Lawrence Livermore National Laboratory | Livermore, CA | https://st.llnl.gov/opportunities/vet-military-programs | llnl-internships page . Out (lead, 2026-12-02): its page now forwards to veterans career help, no internship or way to apply |
| in | sps-llnl-physics-ed | SPS intern at Lawrence Livermore National Laboratory (physics education) | Society of Physics Students and LLNL | Several sites | https://students.aip.org/careers/internships/lawrence-livermore-national-laboratory-ai-laboratory-guide-for-physics-with-smartphones-intern | sps-internships page. One SPS application |
| in | sps-stsci | SPS intern at the Space Telescope Science Institute | Society of Physics Students and STScI | Baltimore, MD | https://students.aip.org/careers/internships/space-telescope-science-institute-intern | sps-internships page. One SPS application |
| in | wisc-mrsec | REU in Materials | University of Wisconsin-Madison MRSEC | Madison, WI | https://reumaterials.mrsec.wisc.edu/ | wisc-srop page. SROP portal |
| in | illinois-remat | REMAT REU | University of Illinois Urbana-Champaign | Urbana, IL | https://remat.illinois.edu/ | illinois-mrsec page. One portal with I-MRSEC |
| in | cornell-cbb | Center for Bright Beams summer program | Cornell University | Ithaca, NY | http://www.cbb.cornell.edu/ | cornell-classe page. Accelerator physics |
| in | byu-fri | Fletcher Research Internship (FRI) | Brigham Young University | Provo, UT | https://reu.byu.edu/home | pilot review. Common form with the BYU REU |
| in | pennstate-mrsec | MRSEC REU (with the Physics REU) | Pennsylvania State University | University Park, PA | https://sites.psu.edu/physicsreu/ | pennstate-physics pages name two REU programs |
| out | seti-cc-internship | Community College Internships | SETI Institute | Mountain View, CA | https://www.seti.org/education/community-college-internship/ | seti-institute page . Out (lead, 2026-12-02): a spring-semester internship for four local colleges, not summer |
| out | seti-nccn | NASA Community College Network (NCCN) | SETI Institute | Mountain View, CA | https://www.seti.org/education/nccn/ | seti-institute page. Summer research role to confirm . Out (lead, 2026-12-02): a network for community college instructors, nothing for students to apply to |
| in | nasa-pathways | Pathways Internships | NASA | Several sites | https://www.nasa.gov/careers/pathways/ | nasa-internships page. Federal hiring track through USAJOBS |
| in | caltech-surfjpl | SURF@JPL | California Institute of Technology and JPL | Pasadena, CA | https://sfp.caltech.edu/undergraduate-research/programs/surfjpl | caltech-wave page menu |
| out | caltech-vurp | Visiting Undergraduate Research Program (VURP) | California Institute of Technology | Pasadena, CA | https://sfp.caltech.edu/undergraduate-research/programs/vurp | caltech-wave page menu . Out (lead, 2026-12-02): its pages are restricted to Caltech and JPL networks, nothing readable from outside |
| in | gsu-undergrad-research | Undergraduate summer research | Georgia State University | Atlanta, GA | https://physics-astro.gsu.edu/undergraduate-research/ | gsu-astro page. GSU and nearby universities |
| out | ohiostate-cem-cc | Community College Research Program | Ohio State University Center for Emergent Materials | Columbus, OH | https://cem.osu.edu/undergraduates/community-college | ohiostate-cem page . Out (lead, 2026-12-02): a spring-semester academic-year internship, not summer |
| in | aapm-startup | Startup Fellowships (SUFP and DREAM) | American Association of Physicists in Medicine | Several sites | https://aapm.secure-platform.com/gaf/page/SFP | aapm-sfp page. New for 2027, apply through SUFP or DREAM |

## Added 2026-12-03 (materials, optics and space science, Saxon: add them all)

Saxon, 2026-12-03: add the materials, optics and space-science REUs the survey found (`new-rows.md`),
and the scope may widen further later. Main pages as NSF's export gives them. Step 3 confirms each.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | binghamton-energy | REU Site: Renewable Energy Generation and Storage | Binghamton University | Binghamton, NY | https://www.binghamton.edu/physics/undergraduate/reu/index.html | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | bu-biophotonics | REU Site: Translational Biophotonics | Boston University | Boston, MA | https://www.bu.edu/photonics-programs/reu/ | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | cleveland-softmatter | Cleveland State University Soft Matter REU | Cleveland State University | Cleveland, OH | https://artsandsciences.csuohio.edu/physics/soft-matter-reu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | columbia-nanonyc | NanoNYC | Columbia University | New York, NY | https://cni.columbia.edu/nano-reu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | sdmines-metallurgy | REU Site: Back to the Future: Metallurgy and Materials | South Dakota School of Mines and Technology | Rapid City, SD | https://met.sdsmt.edu/backtothefuture | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | utaustin-mrsec | REU Site: Center for Dynamics and Control of Materials: an NSF MRSEC | University of Texas at Austin | Austin, TX | https://mrsec.utexas.edu/education-outreach/research-experience-undergraduates | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | ucsb-mrsec | UC Santa Barbara, Materials Research Laboratory, an NSF MRSEC (REU) | University of California, Santa Barbara | Santa Barbara, CA | https://www.mrl.ucsb.edu/education/undergraduate-opportunities/flam | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | ucsd-mrsec | Advanced Materials Research Experience for Undergraduates (REU) | University of California, San Diego | La Jolla, CA | https://mrsec.ucsd.edu/reu/ | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | uw-imod | The Center for the Integration of Modern Optoelectronic Materials on Demand (IMOD) REU site | University of Washington | Seattle, WA | https://imod-stc.org/reu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | fsu-sunshine | REU Site: Sunshine Institute for the Interaction of Light with Matter | Florida State University | Tallahassee, FL | http://www.chem.fsu.edu/reu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | unh-earth-space | REU Site: Sensors in Earth and Space Science: How We Observe Our Planet | University of New Hampshire | Durham, NH | https://eos.unh.edu/opportunities/earth-oceans-space-reu-program | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | rice-nanotech | REU Site: Nanotechnology REU with Focus on Community Colleges | Rice University | Houston, TX | https://research.rice.edu/rstem/nanomaterials-reu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | psu-2d-materials | Nanomanufacturing of Emerging 2D Materials and Devices | Penn State 2D Crystal Consortium | University Park, PA | https://www.mri.psu.edu/core-research-facilities/2d-crystal-consortium/education-training/2dccnanofab-undergraduate-summer | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | umich-shore | Semiconductor Hands-On Research Experience (SHORE) | University of Michigan | Ann Arbor, MI | https://shorereu.engin.umich.edu/ | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | wisc-cmre | REU in Chemical and Materials Engineering for Future Manufacturing | UW-Madison | Madison, WI | https://reucmre.chem.wisc.edu | NSF REU export (sources/nsf_reusearch_all.csv), outside the step 2 physics and astronomy filter |
| in | columbia-paqm | PAQM MRSEC REU | Columbia University | New York, NY | https://mrsec.columbia.edu/content/research-experiences-undergraduates-reu | columbia-nanonyc page (sister program on the same recruiting) |
| in | bu-nanomanufacturing | NSF REU Site in Integrated Nanomanufacturing (INM) | Boston University Photonics Center | Boston, MA | https://www.bu.edu/photonics-programs/reu/programs/ | bu-biophotonics pages (sister REU) |
| out | bu-materials | BU Materials Science REU (MSE) | Boston University | Boston, MA | https://www.bu.edu/photonics-programs/reu/programs/ | bu-biophotonics pages (BU-funded sister REU) . Out (lead, 2026-12-03): listed under "Past REU Programs (not currently offered)" on its own page |
| out | bu-pursue | Photonics Undergraduate Research Summer Experience (PURSuE) | Boston University Photonics Center | Boston, MA | https://www.bu.edu/photonics-programs/reu/programs/ | bu-biophotonics pages (for rising seniors; may be past) . Out (lead, 2026-12-03): listed under "Past REU Programs (not currently offered)" on its own page |


## Added 2026-12-06 (Saxon's capture run of the Fermilab internships site)

Saxon saved every Fermilab internship page he found. Two are distinct programs a student can apply to.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | fermilab-aspire | Advancing Scholars in Physics and Innovative Research in Engineering (ASPIRE) | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/https-fermilab-wd5-myworkdayjobs-com-en-us-fermilabcareers-details-aspire-fellowship_r_007434qaspire/ | Saxon's capture run. Accelerator engineering fellowship for undergraduate and master's students |
| in | fermilab-nnsa-impact | NNSA Impact Internship Program (NNSA-IMPACT) | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/undergraduate-programs/minority-serving-institutions-internship-program-msiip/ | Saxon's capture run. For students at Minority Serving Institutions, all majors |
| in | fermilab-dune-sd | LBNF/DUNE Internship, South Dakota | Fermi National Accelerator Laboratory | Lead, SD | https://internships.fnal.gov/fermilab-lbnf-dune-far-site-internship/ | Saxon's capture run. For mining and related engineering majors. In (Saxon, 2026-12-07: more rather than fewer, with field tags) |
| in | bu-cellmet | CELL-MET REU (cardiac tissue engineering) | Boston University | Boston, MA | https://www.bu.edu/photonics-programs/reu/programs/ | bu-biophotonics pages: one of BU's three 2027 REUs, one joint application. In (Saxon, 2026-12-07: more rather than fewer, with field tags) |
| out | fermilab-vfp | Visiting Faculty Program, Student | Fermi National Accelerator Laboratory | Batavia, IL | https://internships.fnal.gov/visiting-faculty-program-student-vfp/ | Saxon's capture run. Out: students take part only with their faculty member |
## Added 2026-12-09 (Gemini searcher, coverage run)

From the Gemini searcher's coverage run (`sources/gemini/report-coverage.md`, brief in `gemini/`). It
named 21 programs: 13 were already on the list or in this file (its read of the list file failed), and
these 7 are new. `read` means the searcher opened the page through pfetch, `lead` that it saw only a
search result. Neither is a source: each row is fetched and read in the usual way. In by the 2026-12-07
rule (more rather than fewer, related-field tags), the lead's call. Lee Teng (anl.gov, a lead) and the
NNSA-IMPACT umbrella page went to `needs-saxon.md` instead.

| Include | ID | Program | Host | Location | Main page | Found via |
|---|---|---|---|---|---|---|
| in | santafe-ucr | Undergraduate Complexity Research (UCR) | Santa Fe Institute | Santa Fe, NM | https://www.santafe.edu/engage/learn/programs/undergraduate-complexity-research | Gemini, read. Complex systems, open to physics and math students. The searcher says the page names NSF award 2349052 |
| in | ucar-soars | NSF SOARS | NSF NCAR and UCAR | Boulder, CO | https://soars.ucar.edu/ | Gemini, read. Atmospheric and related sciences, a multi-summer program |
| in | illinois-quantum-networks | REU on Secure and Reliable Quantum Information Networks | University of Illinois Urbana-Champaign | Urbana, IL | https://dacesresearch.org/ | Gemini, read. A research group's page: the REU's own page is not found yet |
| out | rice-reu | Rice REU portal | Rice University | Houston, TX | https://reu.rice.edu/ | Gemini, read. A portal over several REU sites, split into the rows below. Left out as not physics (the lead's call, 2026-12-09, reversible): Cho Lab bioengineering, ENGMED, RLEAD, Plant Invasion. Nanomaterials is rice-nanotech |
| in | rice-quantum | Quantum REU | Rice University | Houston, TX | https://reu.rice.edu/quantum-reu | rice-reu portal (g08 reader) |
| in | rice-rami | Rice Advanced Materials Institute (RAMI) REU | Rice University | Houston, TX | https://reu.rice.edu/rice-advanced-materials-institute-rami | rice-reu portal (g08 reader) |
| in | rice-aeop-acoustics | AEOP Acoustic Metamaterials | Rice University | Houston, TX | https://reu.rice.edu/army-educational-outreach-program-aeop | rice-reu portal (g08 reader) |
| in | asa-suriea | Summer Undergraduate Research Experience in Acoustics (SURIEA) | Acoustical Society of America | Several sites | https://acousticalsociety.org/suriea/ | Gemini, lead |
| in | pppl-pfuro | Plasma and fusion undergraduate research (PFURO) | Princeton Plasma Physics Laboratory | Princeton, NJ | https://www.pppl.gov/pfuro | Gemini, lead. The host refused pfetch with a bot check |
| in | whoi-ssf | Summer Student Fellowship | Woods Hole Oceanographic Institution | Woods Hole, MA | https://www.whoi.edu/what-we-do/educate/undergraduate/summer-student-fellowship/ | Gemini, lead. Physical oceanography and geophysics among its fields |

## Needs a human

Sites that refused automated reading or could not be read. Per the rule, a domain that answered 403 or 429 got no further requests. No retries after a 403.

| What | URL | What happened |
|---|---|---|
| NSF REU site search | https://www.nsf.gov/funding/initiatives/reu/search | Empty page (HTTP 202, no content) to curl and to the fetch tool. Not retried. NSF award data used instead |
| Columbia plasma REU | https://fusion.columbia.edu/reu-site | 403. columbia.edu then stopped, so the Geneva-based Nevis award (2608840) was not checked either |
| University of Michigan pages | https://lsa.umich.edu/biophysics/undergraduates/research-opportunities/reu-program.html | 403. umich.edu then stopped. Not requested: UM Physics REU (http://reu.physics.lsa.umich.edu/, NSF award ended 2026-04-30), UM CERN REU (http://cern-reu.physics.lsa.umich.edu, NSF award ended 2026-05-31), PICASSO (no URL found) |
| NAU Astro REU | http://www.physics.nau.edu/~reu/ | 403 on Juan's address. The current page found by search, https://in.nau.edu/astro-reu/, was not requested |
| WVU astrophysics REU | https://gwac.wvu.edu/reu | 403 |
| JPL programs | https://www.jpl.nasa.gov/edu/intern/apply/summer-internship-program/ | TLS error, then 403 to curl. jpl.nasa.gov then stopped (SIP, planetary SURP, PGGURP). www.nasa.gov is a separate host and answered normally |
| AMNH REU | https://www.amnh.org/our-research/richard-gilder-graduate-school/academics-and-research/fellowship-and-grant-opportunities/undergraduate-fellowships | 403 |
| APS/IBM Research Internship | https://www.aps.org/programs/women/scholarships/ibm/index.cfm | 403. Not in any table, so a human should check whether it still runs |
| LA City College CURE | https://www.lacc.edu/academics/pathways/stem/physics-engineering-dept/cure | 403 |
| UC Merced Physics REU | https://physics.ucmerced.edu/PhysicsREU | 403 |
| Princeton Molecular Biophysics REU | https://reumolbiophysics.princeton.edu | 403 |
| College of Wooster REU | https://physics.wooster.edu/reu/ | Connection failed in both tools (certificate problem) |
| Carnegie EPIIC | https://epl.carnegiescience.edu/epiic-reu | Timed out twice |
| AAPM fellowships | https://www.aapm.org/education/GrantsFellowships.asp | Timed out, then redirected to https://gaf.aapm.org/, which failed |
| Howard University Physics REU | https://physics.howard.edu/people/student-support/summer-internship-opportunities/reu | 404 on Juan's address. The NSF award is active (2349300), but no current page was found |
| UT Dallas Physics REU | none found | NSF award active (2348872). Search found only news items, and the physics department site failed a certificate check |

## Out of scope (from Juan's 2023 list)

- AAAS Mass Media Science and Engineering Fellows Program
- Amgen Scholars Program
- Summer Program for Undergraduate Research at the Medical College of Wisconsin
- REU Program in Advanced Technologies for the Preservation of Biological Systems (ATP-Bio)
- REU Program for Energy and the Environment at the University of Minnesota
- Summer Undergraduate Research Experience (SURE) at the USC Viterbi School of Engineering
- Lloyd V. Berkner Space Policy Internships
- Minnesota High Tech Association SciTechsperience Internship
- Smithsonian Institution Hosted Internships (a list of lists)
- American Mathematical Society REU Links (a list of lists)

## Not found or gone

| Program | Juan's or last known URL | What we saw |
|---|---|---|
| Vanderbilt REU in Physics and Astronomy | http://www.vanderbilt.edu/AnS/physics/reu/ | 404. NSF award 2149863 ended 2025-02-28 |
| University of Wyoming Astronomy REU | http://www.uwyo.edu/physics/reu-info/index.html | Server error 500. NSF award 2244317 ended 2026-03-31 |
| University of Nebraska Lasers and Optics REU | https://www.unl.edu/summerprogram/reu-augmented-reality-and-physics | 404. NSF award 2051059 ended 2025-02-28 |
| UTRGV REU and RET Site in Physics | http://www.utrgv.edu/reu | Redirects to the department home page. NSF award 2244167 ended 2026-09-30 |
| University of Chicago Physics REU | https://physics.uchicago.edu/research-experiences-for-undergraduates/ | Page says the Physics REU will not run Summer 2026. NSF award 2051126 ended 2026-02-28 |
| University of Washington Physics and Astronomy REU | https://sites.google.com/uw.edu/uwreu | Page lists Summer 2026 as canceled. NSF award 2243362 ended 2026-03-31 |
| Montana State Quantum and Materials Physics REU | https://physics.montana.edu/reu.html | Page says the program was not offered in summer 2024 |
| Arecibo Observatory REU | https://www.naic.edu/REUT/ | Certificate name mismatch, no page. NSF award 2149880 (Universidad Metropolitana) ended 2026-03-31 |
| Numentus Technologies REU | http://numentus.net/students/ | Page now lists company services, no REU. NSF award 2205624 ended 2026-06-30 |
| USF Applied Physics REU | https://www.usf.edu/arts-sciences/departments/physics/ap-reu/ | 404 |
| UW-River Falls Neutrino Astrophysics | https://www.uwrf.edu/PHYS/Internships-REU-and-Astrophysics.cfm | 404 |
| Miami University (Ohio) Physics REU | http://miamioh.edu/cas/academics/departments/physics/academics/reu-program/index.html | Redirects to the department home page |
| Fermilab SIST | https://internships.fnal.gov/summer-internships-in-science-and-technology-sist/ | 404, and not on Fermilab's current undergraduate programs page |
| National Solar Observatory REU | http://eo.nso.edu/REU | 404. No separate NSO page found |
| DHS HS-STEM Summer Internships | https://orise.orau.gov/dhseducation/hs-power/default.html | Redirects to an ORISE "page not found" page |
| Cornell Center for Materials Research REU | https://www.ccmr.cornell.edu/education/graduate-and-undergraduate-programs/ | 404 |
| Northwestern MRSEC undergraduate program | https://mrsec.northwestern.edu/undergraduate-opportunities/ | 404 |
| University of Chicago MRSEC REU | https://mrsec.uchicago.edu/reu/ | 404 |
| Vanderbilt VINSE REU | https://www.vanderbilt.edu/vinse/reu/ | Redirects to a 2020 news post |
| Mississippi State computational materials REU | https://www.ccs.msstate.edu/conferences/REU2022/ | Page covers 2022 only |
| Rice Planetary Habitability REU | https://earthscience.rice.edu/academics/2022-nsf-reu/ | Host name no longer resolves |

## For later (beyond this list's scope)

Not for this list, kept so a future list (graduate students, international programs, industry) does not
start from nothing. Sources: Saxon's notes and the AAS "Internships and Summer Jobs" page.

- Not for undergraduates: ASTRON and JIVE Summer Research Programme (Netherlands), Kavli Summer Program in
  Astrophysics, Prospects in Theoretical Physics (IAS), NASA/JPL Planetary Science Summer School, UCSC
  astroinformatics summer school, IDA Summer Internship.
- International, open to undergraduates: LEAPS (Leiden and ESA, Netherlands), DAAD RISE (Germany).
- Industry and aerospace fellowships: Ball Aerospace, Boeing, Northrop Grumman internships, Brooke Owens
  Fellowship, Patti Grace Smith Fellowship, Zed Factor Fellowship.
- Not summer research: NASA Psyche Inspired (year-long).
- Other lists to link from the site: AAS Internships and Summer Jobs (https://aas.org/careers/internships-summer-jobs),
  Pathways to Science (http://www.pathwaystoscience.org/).
