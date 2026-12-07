---
componente: "11"
slug: agenti-e-modelli
titolo: "Agents and models"
gradino: "5 · Delegate"
---

# 11 · Agents and models

🇮🇹 [Italiano](../../componenti/11-agenti-e-modelli.md)

**In one line.** Adds roles and checks to jobs already described,
without removing the main session or the assistants you already have.

## What it is for

A **sub-agent** is a separate session that receives a bounded task and returns the result.
A **model** is the AI engine chosen for cost, risk and complexity.
A **lead** says who does the work, who checks it and when a person decides.
Separating author and reviewer stops the one who builds from approving their own result.

## Signs you have it

Ask permission to count the names and dates of the agent files.

- **Mac and Linux.** `find ~/.claude/agents .claude/agents -type f -name '*.md' 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\agents,.claude\agents -Filter *.md`.
- Ask which other assistants the person uses: Codex, Cursor, OpenClaw or similar.
- Don't open files that contain credentials or personal data.

| Level | Criterion |
|---|---|
| 0 | main session only |
| 1 | one sub-agent |
| 2 | sub-agents by type of work, with the model chosen by cost |
| 3 | 2 plus a lead that says who does what and who checks |

## Prerequisites

- Written procedures: [05 · Skills and pipelines](05-skill-e-pipeline.md).
- Bounded data and permissions: [10 · Security and backup](10-sicurezza-e-backup.md).
- A repeatable task with a clear input and output.
- A person responsible for the final approval.

## When you don't need it

- An agent is not needed for a short task that the main session does well.
- More roles are not needed without written procedures.
- A cheap model doesn't decide high-risk jobs without a review.
- An always-on team is not needed if the work happens only on the PC.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Sub-agents of your own | A lead and a separate reviewer, only if missing | agents and models |
| Codex, Cursor or other assistants | A handover with input, output and a test | tools and subscriptions |
| One model for everything | A different model only for a task you tested and of limited risk | the main model |
| OpenClaw or another agent system | Keep yours; add the kit's roles only for a real gap | gateway, workspace and channels |
| Editor agents | Map equivalent roles before adding more | the editor's configuration |
| Several models | A usage log and criteria for choosing | current choices |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: executor and builder (2 minutes).**

1. Open the [LEGGIMI for the two agents](../../../pacchetti/agenti-esecutore-costruttore/LEGGIMI.md).
2. Show `~/.claude/agents/esecutore.md` and `~/.claude/agents/costruttore.md`.
3. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Copy and test with the read-only count named in the LEGGIMI.

**Step 2: separate reviewer.**

5. Open the [reviewer LEGGIMI](../../../pacchetti/agenti-revisore-prima-di-mandare/LEGGIMI.md).
6. Show `~/.claude/agents/revisore.md` and the line for `CLAUDE.md`, if any.
7. Create dated copies, show the differences and wait for the yes.
8. Test on a dummy file with a known error; the reviewer must not change it.

**Step 3: lead (10 minutes).**

9. Open the [lead LEGGIMI](../../../pacchetti/agenti-regia-e-smistamento/LEGGIMI.md).
10. Show `~/.claude/skills/smistamento/`, `delega-con-controllo/` and the line for `CLAUDE.md`.
11. Create dated copies, show the differences and wait for the yes.
12. Copy and use the tests in the LEGGIMI; the main session stays responsible.

## Test

- Give a dummy case with a checkable output and limited tools.
- The agent must deliver in the requested format and stop outside its perimeter.
- The reviewer must find the known error and give a verdict without changing files.
- The lead must say who works and who checks.

## How to go back

- Remove only the agents and skills you added, or restore the dated copies.
- Remove the pointers to the lead.
- The main session, OpenClaw, Codex, Cursor and the other assistants stay unchanged.
- Keep the test reports until the person decides.

## Kit cards and packages

- [Executor and builder](../../../catalog/agenti/agenti-esecutore-costruttore.md) · [package](../../../pacchetti/agenti-esecutore-costruttore/LEGGIMI.md)
- [Reviewer](../../../catalog/agenti/agenti-revisore-prima-di-mandare.md) · [package](../../../pacchetti/agenti-revisore-prima-di-mandare/LEGGIMI.md)
- [Lead](../../../catalog/agenti/agenti-regia-e-smistamento.md) · [package](../../../pacchetti/agenti-regia-e-smistamento/LEGGIMI.md)
