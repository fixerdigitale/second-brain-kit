---
slug: sicurezza-produzione-come-base
title: "Before editing, I start from what is live"
area: sicurezza
where_it_runs: PC
level: basic
cost: "0 € extra. 5 minutes before each change to a page or project that others also touch."
package: "none: idea only"
status: "I use it"
---

# Before editing, I start from what is live

**The problem.** Someone else also works directly on some of my pages, live. One day a collaborator added videos and images to the production page. My working copies were behind: if I had published, I would have wiped his work. Another time I opened a new branch from an old base. Production was a different branch, with about 600 more commits: releasing would have removed features.

**How I solved it.** The base for every change is the live version, not my copy. First I download and save it, then I align my sources, then I edit that. For code, before opening a branch I check which commit is really in production and start from there.

**Why this way.** Publishing from your own copy silently erases whatever changed elsewhere. There's no visible error: you find out when someone asks where their work went. A dated copy before publishing is still useful, but it isn't enough alone: you need to start from the right version.

**When you need it.** When several people (or several Claude sessions) work on the same page, site or project, and production can change without going through you.

**When you DON'T need it.** If you work alone and everything goes through your copy: then your copy already is production. For files nobody else touches, a dated copy is enough.

**How to get it.** Write in CLAUDE.md: "before editing a shared page or project, download the production version and save it; start from that". Have Claude write a script that downloads production into a dated folder. For branches, add a check that prints the commit in production before the new branch is created.
