---
slug: memoria-contraddizioni-notturne
title: Old memory no longer silently overrides new rules
area: memoria
where_it_runs: PC on
level: medium
cost: One Claude call per batch. About 20 minutes to set up.
package: pacchetti/memoria-contraddizioni-notturne/
status: PC version of mine
---
# Old memory no longer silently overrides new rules

**The problem.** A Claude Code memory can remain true for months. Then I change a rule in `CLAUDE.md`, while the memory keeps saying the opposite. In the next session both look like valid instructions, and the old one may guide the work.

**How I solved it.** Every night I compare project memory files with `CLAUDE.md` and the index's golden rules. Claude runs non-interactively, with no tools. It receives only a batch within a size cap. It writes a report and a list of open contradictions. It changes neither memory nor rules. An optional hook shows the first five at session start.

**Why this way.** The model is useful for deciding whether two sentences truly conflict. The choice of what to correct remains mine. The cap keeps cost predictable. An exception phrase makes an intentional difference visible without reporting it every night.

**When you need it.** If automatic memory contains operating rules and your `CLAUDE.md` changes over time.

**When you DON'T need it.** If you do not use Claude Code memory, or keep only facts that cannot conflict with rules. The check uses your Claude plan and runs only while the PC is on.

**How to get it.** Point it to memory, `CLAUDE.md`, the index and a report folder. Test with fake files first. Instructions: [package guide](../../pacchetti/memoria-contraddizioni-notturne/LEGGIMI.md).
