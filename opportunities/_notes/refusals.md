# Why sites refused the fetch script

Diagnosis of 2026-12-03, for Saxon's question. One request per host, with the script's own user agent,
reading the status, the response headers and the page title. The 33 programs on `capture-list.md` on
2026-12-02, plus uw-imod from the materials fetch, fall into these groups.

| Group | Programs | What the site does | What we can do |
|---|---|---|---|
| Not a refusal now | colostate-lasers, columbia-nevis, nau-astro, purdue-physics, umich-paris-optics, umich-physics, wvu-astro, coe-spectroscopy | Answers normally. They were blocked on our side: step 2 put whole domains (columbia.edu, umich.edu, nau.edu, wvu.edu) on the never-ask list after one host refused curl, and early certificate failures came from the macOS trust list (fixed with certifi on 2026-12-02). | Done: the never-ask list is now per host, and all eight are fetched or read. |
| Cloudflare challenge | fermilab-leeteng, fermilab-prism, fermilab-qcipu, fermilab-uscms (internships.fnal.gov), odu-accelerator (jlab.org), princeton-biophysics, umich-biophysics (lsa.umich.edu), uw-imod (imod-stc.org) | Answers 403 with a "Just a moment..." page: Cloudflare's bot check, which runs JavaScript in the browser and decides whether a person is there. | A person's visit. |
| Cloudflare CAPTCHA | amnh-astro | Answers 403 with a page titled "CAPTCHA". | A person's visit. |
| Imperva (Incapsula) challenge | msu-physics (msu.edu) | Answers 200, but with a JavaScript challenge page instead of the content. | A person's visit. |
| Firewall "Access Denied" | harvard-banneker, ucmerced-physics, lacc-cure | Answers 403 "Access Denied" or "Access Forbidden" to the script, even for robots.txt. No challenge to pass: the firewall rejects non-browser clients. | A person's visit. |
| Moved, behind Cloudflare | jpl-sip, jpl-surp-planetary, nasa-pggurp (jpl.nasa.gov) | The old address redirects to a new one under /edu/internships/, and the site carries Cloudflare's CAPTCHA markers. | New addresses, then a person's visit. |
| robots.txt says no | caltech-surf (sfp.caltech.edu) | robots.txt disallows the page for scripts. The site asks not to be read by robots. | A person's visit. robots.txt does not cover a person reading the page. |
| Moved | carnegie-cassi, carnegie-epiic, carnegie-epl-surf | The old hosts redirect to Carnegie's general pages (carnegiescience.edu/obs, /epl). The program pages moved. | Find the new addresses (in progress). |
| Gone from DNS | nasa-goddard-sesi, navy-nreip | The host names no longer exist. | Find the new addresses (in progress). |
| Login wall | utexas-taurus | The address now redirects to UT's login page. | Find a public page, if one exists. |
| Server misconfiguration | hawaii-ifa, umd-cresst | hawaii-ifa sends an incomplete certificate chain (browsers repair this by downloading the missing certificate; Python does not). umd-cresst redirects to https, which then fails. | Fixable on our side without bypassing anything. |
| No address | umich-picasso | | Find the address (in progress). |

## Where the line is

robots.txt, Cloudflare and Imperva challenges, CAPTCHAs and firewall rules are each a site owner's
choice about automated access. Getting past them by script means pretending to be a person: a
browser user agent, a headless browser tuned to pass the challenge, or a CAPTCHA-solving service. The
project's rule since 2026-11-10 is to identify ourselves and stop when a site says no, and that rule
stays. A good purpose does not change what the site asked for, and those workarounds also break
whenever the vendor updates its checks.

A person visiting the page is what those sites allow. So the work that stays automatable is making
Saxon's visits fast (see the plan's status line for the capture tool), fixing our own side (per-host
blocks, moved addresses, certificate chains), and, if Saxon wants, asking a site's webmaster to let the
link check through. Cloudflare lets a site owner allow a named bot.
