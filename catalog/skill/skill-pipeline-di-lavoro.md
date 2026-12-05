---
slug: skill-pipeline-di-lavoro
title: "Work pipelines: corrections don't get lost anymore"
area: skill
where_it_runs: PC
level: medium
cost: "€0 extra; about 20-30 minutes for the first pipeline"
package: "pacchetti/skill-pipeline-di-lavoro/"
status: "I use it"
---

# Work pipelines: corrections don't get lost anymore

**The problem.** I kept repeating the same corrections on every landing page and every quote. Once the session ended, Claude forgot them. And I didn't separate rules that apply to everyone from rules for a single client.

**How I solved it.** For seven weeks I kept all pipelines in one document: job types, shared pieces, per-client rules, pipelines, with an ok before and after every step. Then I counted: 40 pipelines written, 7 really used, and the "after 5 approvals in a row it becomes automatic" rule never counted by anyone. Now each pipeline is a one-page **skill** (steps, who does them, checks, 2-3 ok points, what it never does), created with the `crea-pipeline` skill after the job has been done at least once. Next to it there's a one-line-per-run log and a script that says which steps get corrected and when a check can go. The switch to the skill format dates from December 2026: the pipelines I used most had already become skills, I'm converting the others.

**Why this way.** The rule of three (first time I log it, second time the pipeline is born, third time I improve it) avoids imagined pipelines. A skill loads only when needed and can be handed to a colleague as is; nobody opened the long document any more. Corrections stay written inside the step they refer to, for good.

**When you need it.** If you do similar jobs several times a month (reports, quotes, pages, checks) and keep explaining how. Or if you want to hand a job to a colleague or an agent.

**When you don't.** If every job is different, or it's a 10-minute job with few rules: your `CLAUDE.md` is enough.

**How to get it.** With the kit's plugin: `/second-brain:crea-pipeline`. Without it: copy `crea-pipeline/` and `pipeline-lavoro/` into `~/.claude/skills/`. Read the [guide](../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md) first (English summary at the end), with the "your first pipeline" exercise and two examples. Step-by-step: [package read-me](../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md).
