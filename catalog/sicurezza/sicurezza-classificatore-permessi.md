---
slug: sicurezza-classificatore-permessi
title: "When Claude gets blocked, it stops and asks"
area: sicurezza
where_it_runs: PC
level: medium
cost: "€0 extra with the Claude subscription. 10 minutes to write the rule."
package: "pacchetti/sicurezza-classificatore-permessi/"
status: "I use it"
---

# When Claude gets blocked, it stops and asks

**The problem.** In auto mode Claude Code has a check that sometimes denies a risky action, for example a production release, a permanent timer, a write to another server or inside an installed skill, even when I've already said yes in chat. The block isn't a bug and it isn't a refusal from me. The temptation, for Claude, is to find another route to do the same thing.

**How I solved it.** I have a fixed rule in CLAUDE.md. If an action is denied, Claude stops and tells me what it wanted to do and why. If I give a written ok naming the precise action, not a generic "yes", it retries the identical command once. If it's denied again, it proposes a permission rule or gives me the command to run myself. Only I change permissions. No workarounds: another tool, a split command, a renamed file. On top of that it keeps actions that change something in a separate command from reads, so if it's denied it's clear why. If an unattended job ends with a publication, I prepare it as a dry run and write "publish" at the end.

**Why this way.** The block is a second pair of eyes, and getting around it means switching it off. I've seen that an ok naming the exact action usually passes, while a generic ok to a list of suggestions doesn't. Working with several sessions, I found a few more details. An ok written in another session doesn't count: the check wants the ok given in the session that executes. If a child session is stuck, Claude doesn't work around the block: it sends me the exact sentence to type there. And a block given to a sub-agent isn't retried from the main session, because that would be circumventing it.

**When you need it.** If you use auto mode or let Claude work alone for a long time on things that touch production or clients, especially with parallel sessions or sub-agents.

**When you DON'T need it.** If you always work with manual permission prompts, you approve every step yourself and the check almost never fires, so the rule adds little.

**How to get it.** Paste `regola-claude-md.md` into `~/.claude/CLAUDE.md`. Instructions: [package guide](../../pacchetti/sicurezza-classificatore-permessi/LEGGIMI.md). If you'd rather write it yourself, put in CLAUDE.md: "if an action is denied, stop, explain what you wanted to do, ask yes/no, retry the same command once, never variants". Add: "for production actions, an ok counts only if written in the session that acts; prepare them as a dry run and ask for confirmation at the end".
