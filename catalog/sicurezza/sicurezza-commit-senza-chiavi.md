---
slug: sicurezza-commit-senza-chiavi
title: A commit stops before carrying a key with it
area: sicurezza
where_it_runs: PC
level: basic
cost: €0. Ten minutes to test it.
package: pacchetti/sicurezza-commit-senza-chiavi/
status: I use it every day
---
# A commit stops before carrying a key with it

**The problem.** A key can sit in a file for only a few minutes. Add that file to a commit and the key enters git history. Removing it from the file later is no longer enough. I can remember to run a scan, but repeated steps are exactly the ones I forget.

**How I solved it.** I use a global `pre-commit` hook. It checks what is actually about to enter the commit, not the current working folder. If it finds a possible key, it blocks the commit without printing the value. If gitleaks is installed, it uses it. Otherwise it uses the kit's scanner. I kept a conscious escape for a false positive: `--no-verify` applies to one commit only.

**Why this way.** The check sits where the mistake becomes history. A global hook also covers a repository I have just created. The fallback keeps a missing program from silently removing the check.

**When you need it.** If you use git and work with `.env` files, APIs or configuration that may contain credentials.

**When you DON'T need it.** If you do not use git. If a global hook already performs the same scan, I keep it and test that it really blocks a fake case. A hook lowers risk, but an exposed key still has to be revoked.

**How to get it.** Copy the package, enable `core.hooksPath`, and make the two test commits. Instructions: [package guide](../../pacchetti/sicurezza-commit-senza-chiavi/LEGGIMI.md).
