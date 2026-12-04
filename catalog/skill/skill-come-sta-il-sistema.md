---
slug: skill-come-sta-il-sistema
title: “How is my system?” with evidence, dates and missing checks
area: skill
where_it_runs: PC
level: basic
cost: €0. Ten minutes to set the paths.
package: pacchetti/skill-come-sta-il-sistema/
status: I use it every day
---
# “How is my system?” with evidence, dates and missing checks

**The problem.** I may have backups, health checks and separate reports, but no single place that answers the simple question: “is everything all right?” If I only inspect what exists, I may also call a check broken when I never installed it.

**How I solved it.** A read-only skill reads the latest kit results: health, backup and restore test, contradictions, updates, local versions and private repositories. For each one it gives green, yellow or red, together with evidence and date. If a source is not configured, it says “not installed” and does not count it as red.

**Why this way.** A color alone is not enough. Evidence tells me what the check saw, and the date tells me whether I can still trust it. Keeping “not installed” separate from “broken” avoids an always-red dashboard and makes the pieces I chose not to use visible.

**When you need it.** When you have at least two checks installed and want one summary before starting a diagnosis.

**When you DON'T need it.** If you have no automatic checks yet: the skill would only show “not installed”. It repairs nothing and starts no backups or updates. Green describes the last result; it does not promise the future.

**How to get it.** Copy the skill and fill `fonti.json` only with results you actually have. Instructions: [package guide](../../pacchetti/skill-come-sta-il-sistema/LEGGIMI.md).
