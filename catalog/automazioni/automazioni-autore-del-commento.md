---
slug: automazioni-autore-del-commento
title: "An automation that reads comments must know who wrote them"
area: automazioni
where_it_runs: PC on
level: advanced
cost: "0 € extra with the Claude subscription. About half an hour to add the author and the check."
package: "none: idea only"
status: "I use it"
---

# An automation that reads comments must know who wrote them

**The problem.** I have an automation that looks at open tasks, reads the comments and closes the ones already done by itself, writing down the evidence. Once it closed a task with the reason "Daniel wrote that the check is done". The comment was from a collaborator. Two other tasks were at risk of the same thing. The change had even reached another tool, under my name.

**How I solved it.** The model only received the comment text, not the author. Now the author is written inside the evidence source ("written by X, NOT Daniel"). The prompt has two rules: evidence counts only if it comes from me, and other people's comments are context. On top of that there is a check in code: if a "done" rests on someone else's comment, it doesn't close, and becomes a question for me.

**Why this way.** A rule in the prompt can be ignored. A check in code can't. I tested the two real cases and some fake "done" results citing a collaborator: all stopped. Those with evidence from me go through.

**When you need it.** When an automation decides from comments synced from other tools, and the consequences (closing, approving, sending) matter.

**When you DON'T need it.** If only you work on those tasks, or if the automation only suggests and never closes anything by itself. My check only covers task comments: not other people's messages quoted from chats or notes.

**How to get it.** Ask Claude Code to always pass the author along with the text, everywhere the automation reads comments. Then add a function that compares the quote's author with the person whose OK is needed. If they differ, the result becomes a question.
