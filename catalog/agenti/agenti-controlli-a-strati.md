---
slug: agenti-controlli-a-strati
title: "Checks in layers: before, during, after and overnight"
area: agenti
where_it_runs: PC
level: medium
cost: "No extra cost. An hour for the first layer, then one layer at a time."
package: "none: idea only"
status: "I use it"
---

# Checks in layers: before, during, after and overnight

**The problem.** For a long time I checked everything "at the end", by eye, when the work was already done. Mistakes showed up late: an email sent with the wrong text, an agent that said "done" without looking at the result, a service touched without my OK.

**How I solved it.** I moved the checks to four moments, with a few simple checks in each. Before: a guard stops the wrong commands and explains the right one, and when permissions block an action Claude stops and asks. During: a warning when the session gets too long and a stop when usage passes a threshold. After: whoever did the work doesn't judge it. A separate reviewer looks at it with fresh eyes before it goes out, and I don't say "done" until I have looked at the real result (the page opened, the message read). Overnight and weekly: read-only checks on the state of the system, which warn only when something changes. Above all there is one rule: to publish or touch production I need my written OK in the session, not one reported by someone else.

**Why this way.** A check at the end finds mistakes when they cost the most to fix. Several light layers with different roles stop more than one heavy one, because the checker is not the writer.

**When you need it.** If you let Claude or other agents work while you do something else, or if what they produce goes out to clients.

**When you DON'T need it.** If you work in front of the screen and read everything before using it, your own reading and the chat confirmations are enough. Putting all four layers on a small job only slows it down.

**How to get it.** Start from the last layer, the cheapest: write in CLAUDE.md "before saying done, look at the result" and ask a second Claude to reread what is about to go out. Then add one layer at a time, starting from the mistake that cost you most. The cards: [command guard](../automazioni/hook-guardia-comandi.md), [permissions and blocks](../sicurezza/sicurezza-classificatore-permessi.md), [context warning](../automazioni/hook-contesto-avviso-e-compressione.md), [reviewer](agenti-revisore-prima-di-mandare.md), [direction with checking](agenti-regia-e-smistamento.md), [health checks](../sicurezza/sicurezza-controlli-salute.md).
