# Pages to capture by hand

Made by scripts/fetch_program_pages.py on 2026-12-03. The quick way: `uv run python scripts/capture_pages.py` opens each page in your browser, and one click on its bookmark saves the page and ticks its box (`--bookmark` once, first, to install the bookmark). By hand: save the page (File, Save Page As, "Web Page, HTML Only") and add it with `fetch_program_pages.py --ingest <id> <file> --source <url>`.

- [x] `amnh-astro`: https://www.amnh.org/our-research/richard-gilder-graduate-school/academics-and-research/fellowship-and-grant-opportunities/undergraduate-fellowships  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [x] `caltech-surf`: https://www.sfp.caltech.edu/undergraduate-research/programs/surf  
  save as `manual-main.html`. Why: robots.txt disallows this page
- [x] `carnegie-cassi`: https://carnegiescience.edu/cassi  
  save as `manual-main.html`. Why: main page: HTTP 307
- [x] `carnegie-epiic`: https://carnegiescience.edu/epiic-reu  
  save as `manual-main.html`. Why: the browser test of 2026-12-06 saved the page, but not its Requirements panel. Open the page and click the bookmark (the panel's text is in the page even when closed)
- [x] `coe-spectroscopy`: https://sites.google.com/a/coe.edu/coe-reu/  
  save as `manual-main.html`. Why: the page builds its text with JavaScript
- [x] `columbia-paqm`: https://mrsec.columbia.edu/content/research-experiences-undergraduates-reu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [x] `fermilab-leeteng`: https://internships.fnal.gov/lee-teng-undergraduate-internship/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [x] `fermilab-prism`: https://internships.fnal.gov/fermilab-program-for-research-innovation-and-stem-mentorship-prism/  
  save as `manual-main.html`. Why: main page: HTTP 403
- [x] `fermilab-qcipu`: https://internships.fnal.gov/quantum-computing-internship-for-physics-undergraduates-program/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [x] `fermilab-uscms`: https://internships.fnal.gov/u-s-cms-undergraduate-internship/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [x] `harvard-banneker`: https://bannekerinstitute.fas.harvard.edu/program  
  save as `manual-main.html`. Why: out: a dead end on Saxon's capture run, 2026-12-06
- [x] `jpl-sip`: https://www.jpl.nasa.gov/edu/intern/apply/summer-internship-program/  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [x] `jpl-surp-planetary`: https://www.lpi.usra.edu/suppr/  
  save as `manual-main.html`. Why: now SUPPR at the Lunar and Planetary Institute. lpi.usra.edu refused the researcher on 2026-12-06. Also save /suppr/requirements/ if it is linked
- [x] `lacc-cure`: https://www.lacc.edu/academics/pathways/stem/physics-engineering-dept/cure  
  save as `manual-main.html`. Why: out: a dead end on Saxon's capture run, 2026-12-06
- [x] `msu-physics`: https://pa.msu.edu/undergraduate-program/reu-program.aspx  
  save as `manual-main.html`. Why: the old page is gone. This address is from a search result, and msu.edu refuses scripts
- [x] `nasa-pggurp`: https://www.lpi.usra.edu/suppr/  
  save as `manual-main.html`. Why: out: renamed SUPPR, which is jpl-surp-planetary's row
- [x] `odu-accelerator`: https://www.jlab.org/accelerator/reu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [x] `princeton-biophysics`: https://reumolbiophysics.princeton.edu  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [x] `ucmerced-physics`: https://physics.ucmerced.edu/PhysicsREU  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [x] `umd-cresst`: https://cresst2.umd.edu/opportunities/summerintern.html  
  save as `manual-main.html`. Why: the old host is gone. This one serves a certificate for cresst2.astro.umd.edu, so skip it if your browser warns
- [x] `umich-biophysics`: https://reu.biop.lsa.umich.edu/  
  save as `manual-main.html`. Why: done: the REU's new site answered the fetch script on 2026-12-06
- [x] `umich-picasso`: https://picasso-reu.engin.umich.edu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [x] `utexas-taurus`: https://sites.cns.utexas.edu/taurus/home  
  save as `manual-main.html`. Why: out: a dead end on Saxon's capture run, 2026-12-06
- [x] `uw-imod`: https://imod-stc.org/reu  
  save as `manual-main.html`. Why: main page: HTTP 403
