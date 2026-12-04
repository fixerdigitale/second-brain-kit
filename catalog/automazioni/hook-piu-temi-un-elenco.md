---
slug: hook-piu-temi-un-elenco
title: For multi-topic messages, first list what I asked
area: automazioni
where_it_runs: PC
level: basic
cost: €0. Five minutes.
package: pacchetti/hook-piu-temi-un-elenco/
status: I use it every day
---
# For multi-topic messages, first list what I asked

**The problem.** When I dictate a long message, I move between topics with “then”, “by the way”, or “another thing”. The answer may handle the first point well and lose the rest. I notice only afterwards.

**How I solved it.** A hook looks only at the prompt text. If it is long and contains multi-topic signals, it adds a small instruction: Claude starts with an “I understood” numbered list. It must then address every item and check the list before finishing. It recognizes Italian and English phrases, as well as written lists.

**Why this way.** I immediately see whether the whole message was understood. I can correct an interpretation before work starts. The hook neither rewrites my text nor blocks anything. A false positive only adds a short list at the start.

**When you need it.** If you send long messages, especially dictated ones, and often combine two or more requests.

**When you DON'T need it.** If you send one request per message or already use numbered briefs. This does not split large tasks; it only keeps topics from being lost in the answer.

**How to get it.** Copy the script into your hooks and merge the configuration block. Test it first with fake text. Instructions: [package guide](../../pacchetti/hook-piu-temi-un-elenco/LEGGIMI.md).
