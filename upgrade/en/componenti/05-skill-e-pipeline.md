---
componente: "05"
slug: skill-e-pipeline
titolo: "Skills and pipelines"
gradino: "4 · Don't redo"
---

# 05 · Skills and pipelines

🇮🇹 [Italiano](../../componenti/05-skill-e-pipeline.md)

**In one line.** Turns a job you already repeat into a procedure you can call,
without deleting prompts, commands or procedures that work.

## What it is for

A **skill** is a package of instructions that the assistant opens when it recognizes a job.
A **pipeline** is the written sequence of steps, checks, responsibilities and approvals.
A slash command is a shortcut like `/name` that calls a prompt.
A history of corrections stops you repeating the same mistakes.

## Signs you have it

Ask permission to count files and dates.

- **Mac and Linux.** `find ~/.claude/skills .claude/skills ~/.claude/commands -type f 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\skills,.claude\skills,$HOME\.claude\commands -Recurse -File`.
- Count personal skills, slash commands and third-party plugins separately.
- Don't open settings or files with credentials.

| Level | Criterion |
|---|---|
| 0 | none |
| 1 | 1-2 skills or saved prompts |
| 2 | skills for at least 2 recurring jobs, touched in the last 90 days |
| 3 | 2 plus a history of corrections or a usage log |

## Prerequisites

- Stable context: [01 · Context](01-contesto.md).
- Memory of corrections: [02 · Memory](02-memoria.md).
- A job already done from start to finish.
- A scan and a separate yes for third-party skills or plugins.

## When you don't need it

- A pipeline is not needed for a one-off task or one you don't know yet.
- A draft that was never tested should not become a skill.
- A new skill is not needed if your current slash command or prompt already gives the right result.
- A roadmap is too much for a short job with no dependencies.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Slash commands in `~/.claude/commands` | A usage log or a pipeline behind the most useful command | existing commands |
| Prompts saved in a file | Turn into a skill only the one you already tested | the original file and prompts |
| Third-party skills or plugins | Keep yours if it works; add a scan, the source and a test | the installed package |
| Projects or custom GPTs | A local pipeline only for files and checks that live on the computer | online instructions |
| Personal skills | History of corrections and a dry run | skills that work |
| A checklist in Notion | A pointer from the skill, if Claude can reach the checklist | database and view |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: first pipeline (20-30 minutes).**

1. Read the [guide](../../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md) and the
   [LEGGIMI](../../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md).
2. Show `~/.claude/skills/crea-pipeline/`, `~/.claude/skills/pipeline-lavoro/`,
   `<job>/pipeline/INDICE.md` and `registro_pipeline.py`.
3. Also show `<job>/.claude/skills/pipeline-<name>/SKILL.md`, which will be created after the questions.
4. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
5. Copy the package and do the test with only the commands in the LEGGIMI.

**Variant: roadmap (5-10 minutes of session for an average roadmap).**

6. Open the [roadmap LEGGIMI](../../../pacchetti/skill-roadmap-lavoro/LEGGIMI.md).
7. Show `~/.claude/skills/roadmap-lavoro/` and `<project>/ROADMAP.md`.
8. Create dated copies, show the differences and wait for the yes before writing.
9. Test on a dummy request with the sentence in the LEGGIMI.

**Variant: third-party skills (about 20 minutes the first time, then one minute per check).**

10. Open the [cerca-strumento LEGGIMI](../../../pacchetti/skill-cerca-strumento/LEGGIMI.md) and the
    [scan card](../../../catalog/sicurezza/sicurezza-scan-prima-di-installare.md).
11. Show source, files, permissions and differences; wait for a separate yes.
12. Install only by following the LEGGIMI or the catalog card, then test on dummy data.

## Test

- Ask for the chosen job in normal words.
- Claude must open the right skill, show the steps and stop at the approval points.
- A correction must end up in the history of the relevant step.
- A previous prompt, command or GPT must keep working.

## How to go back

- Remove only the folders of the new skill, or restore the dated copies.
- Leave the pipelines you created and the previous prompts and commands until the person decides.
- Remove the pointer you added to `CLAUDE.md`.
- Stop only the related job, if there is one.

## Kit cards and packages

- [Work pipeline](../../../catalog/skill/skill-pipeline-di-lavoro.md) · [LEGGIMI](../../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md) · [guide](../../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md)
- [Work roadmap](../../../catalog/skill/skill-roadmap-lavoro.md) · [package](../../../pacchetti/skill-roadmap-lavoro/LEGGIMI.md)
- [Find a tool](../../../catalog/skill/skill-cerca-strumento.md) · [package](../../../pacchetti/skill-cerca-strumento/LEGGIMI.md)
