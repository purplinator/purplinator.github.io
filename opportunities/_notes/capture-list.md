# Pages to capture by hand

Made by scripts/fetch_program_pages.py on 2026-12-03. The quick way: `uv run python scripts/capture_pages.py` opens each page in your browser, and one click on its bookmark saves the page and ticks its box (`--bookmark` once, first, to install the bookmark). By hand: save the page (File, Save Page As, "Web Page, HTML Only") and add it with `fetch_program_pages.py --ingest <id> <file> --source <url>`.

- [ ] `amnh-astro`: https://www.amnh.org/our-research/richard-gilder-graduate-school/academics-and-research/fellowship-and-grant-opportunities/undergraduate-fellowships  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `caltech-surf`: https://www.sfp.caltech.edu/undergraduate-research/programs/surf  
  save as `manual-main.html`. Why: robots.txt disallows this page
- [ ] `carnegie-cassi`: https://carnegiescience.edu/cassi  
  save as `manual-main.html`. Why: main page: HTTP 307
- [ ] `carnegie-epiic`: https://carnegiescience.edu/epiic-reu  
  save as `manual-main.html`. Why: main page: HTTP 307
- [x] `coe-spectroscopy`: https://sites.google.com/a/coe.edu/coe-reu/  
  save as `manual-main.html`. Why: the page builds its text with JavaScript
- [ ] `columbia-paqm`: https://mrsec.columbia.edu/content/research-experiences-undergraduates-reu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [ ] `fermilab-leeteng`: https://internships.fnal.gov/lee-teng-undergraduate-internship/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [ ] `fermilab-prism`: https://internships.fnal.gov/fermilab-program-for-research-innovation-and-stem-mentorship-prism/  
  save as `manual-main.html`. Why: main page: HTTP 403
- [ ] `fermilab-qcipu`: https://internships.fnal.gov/quantum-computing-internship-for-physics-undergraduates-program/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [ ] `fermilab-uscms`: https://internships.fnal.gov/u-s-cms-undergraduate-internship/  
  save as `manual-main.html`. Why: not fetched, internships.fnal.gov answered HTTP 403 earlier
- [ ] `harvard-banneker`: https://bannekerinstitute.fas.harvard.edu/program  
  save as `manual-main.html`. Why: main page: HTTP 403
- [ ] `jpl-sip`: https://www.jpl.nasa.gov/edu/intern/apply/summer-internship-program/  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `jpl-surp-planetary`: https://www.jpl.nasa.gov/edu/intern/apply/nasa-summer-undergraduate-program-for-planetary-research  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `lacc-cure`: https://www.lacc.edu/academics/pathways/stem/physics-engineering-dept/cure  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `msu-physics`: https://pa.msu.edu/academics/reu-program/  
  save as `manual-main.html`. Why: bot check page (Incapsula, 'Request unsuccessful'); msu.edu not asked again
- [ ] `nasa-pggurp`: https://www.jpl.nasa.gov/edu/intern/apply/nasa-planetary-geology-and-geophysics-undergraduate-research-program/  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `odu-accelerator`: https://www.jlab.org/accelerator/reu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [ ] `princeton-biophysics`: https://reumolbiophysics.princeton.edu  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `ucmerced-physics`: https://physics.ucmerced.edu/PhysicsREU  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `umd-cresst`: http://cresst.umd.edu/opportunities/summerintern.html  
  save as `manual-main.html`. Why: main page: URLError
- [ ] `umich-biophysics`: https://lsa.umich.edu/biophysics/undergraduates/research-opportunities/reu-program.html  
  save as `manual-main.html`. Why: this site refused scripts before, so it was not asked again
- [ ] `umich-picasso`: https://picasso-reu.engin.umich.edu  
  save as `manual-main.html`. Why: main page: HTTP 403
- [ ] `utexas-taurus`: https://sites.cns.utexas.edu/taurus/home  
  save as `manual-main.html`. Why: main page: URLError
- [ ] `uw-imod`: https://imod-stc.org/reu  
  save as `manual-main.html`. Why: main page: HTTP 403
