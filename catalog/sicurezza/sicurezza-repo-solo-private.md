---
slug: sicurezza-repo-solo-private
title: A list warns me if a repository has become public
area: sicurezza
where_it_runs: PC on
level: medium
cost: €0. Fifteen minutes.
package: pacchetti/sicurezza-repo-solo-private/
status: PC version of mine
---
# A list warns me if a repository has become public

**The problem.** A new repository can start public because of one wrong choice. Its visibility can also change months later. Checking every organization by eye is not a routine I can maintain.

**How I solved it.** I have a check that asks GitHub which public repositories belong to my account and organizations. It compares them with a short list of repositories that are public by choice. Everything left is reported. The PC version changes nothing by default. It can make repositories private only when I run `--applica` and then type a second yes.

**Why this way.** The current visibility comes from the source, not a list maintained from memory. The exception file makes my publishing choices explicit. The two steps keep a scheduled check from changing access to a project before I have read the names.

**When you need it.** If work repositories should stay private, especially across several organizations.

**When you DON'T need it.** If you use GitHub only for public projects. If your organization already enforces private visibility reliably, this may only duplicate that control. The PC must be on at the scheduled time.

**How to get it.** Fill in the allowed list, run the check without `--applica`, and compare its output with GitHub. Instructions: [package guide](../../pacchetti/sicurezza-repo-solo-private/LEGGIMI.md).
