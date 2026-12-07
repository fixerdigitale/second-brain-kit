---
componente: "01"
slug: contesto
titolo: "Context"
gradino: "2 · Don't re-explain"
---

# 01 · Context

🇮🇹 [Italiano](../../componenti/01-contesto.md)

**In one line.** Claude finds instructions, state and next step next to the files you already use,
without replacing the rules that work.

## What it is for

**Context** is what Claude must know before it works: who it is helping, how to answer,
where the files are and what not to touch.
`CLAUDE.md` is the instruction file that Claude Code reads; `AGENTS.md` plays a similar role for Codex.
`HANDOFF.md` is a handover note: it keeps the state, decisions and next step of an open job.
`SISTEMA.md` keeps the stable facts of the project instead.

## Signs you have it

Ask first which folders you may look at. Everything here is read-only.

- **Mac and Linux.** `find ~/.claude -maxdepth 2 \( -name 'CLAUDE.md' -o -name 'HANDOFF.md' -o -name 'SISTEMA.md' \) 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude -Recurse -Depth 2 -Include CLAUDE.md,HANDOFF.md,SISTEMA.md`.
- In the work folder, look for `CLAUDE.md`, `AGENTS.md`, `HANDOFF.md` and `SISTEMA.md`;
  count the lines, the `##` headings and the date.
- Don't use Read on `settings.json` and `~/.claude.json`: follow the
  [fixed rules in AUDIT.md](../AUDIT.md).

| Level | Criterion |
|---|---|
| 0 | no `CLAUDE.md` |
| 1 | fewer than 3 sections or under 20 lines |
| 2 | at least 3 sections (who I am, how to answer, where things are, rules), under ~300 lines, touched in the last 90 days |
| 3 | 2 plus handoff files (`HANDOFF.md`) or details in linked files |

## Prerequisites

- Claude Code or the assistant the person already uses.
- An automatic copy: [10 · Security and backup](10-sicurezza-e-backup.md).
- A long project before you add `HANDOFF.md` and `SISTEMA.md`.
- One declared place for the common rules.

## When you don't need it

- For a one-off task, a few instructions in the request are enough.
- `HANDOFF.md` and `SISTEMA.md` don't help a job that ends in one or two sessions.
- A new file is not needed if the claude.ai Project or the editor already covers everything.
- If several files contradict each other, show the conflict first; don't add another rule.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| A very long `CLAUDE.md` | Keep yours; move only the agreed details into linked files | valid rules and their order |
| Codex's `AGENTS.md` or Cursor rules | A matching pointer in `CLAUDE.md`, only if you also use Claude Code | the other assistant's files |
| Instructions of a claude.ai Project | Local files only for paths and state that live on the computer | the Project's instructions |
| Several `CLAUDE.md` files that contradict each other | A list of the conflicts with origin and precedence | all the files until the person chooses |
| `HANDOFF.md` or a diary | `SISTEMA.md` only if stable facts are mixed with open work | existing history |
| Rules inside Obsidian or Notion | A pointer to the exact file, if Claude can reach it | notes and databases |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: short instructions (30 minutes).**

1. Open the [model's LEGGIMI](../../../pacchetti/memoria-claude-md-a-sezioni/LEGGIMI.md).
2. Choose `~/.claude/CLAUDE.md` or `<project>/CLAUDE.md`.
3. If it exists, create `CLAUDE.md.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Copy only the useful sections. Don't change `AGENTS.md`, Cursor or claude.ai.

**Step 2: long project (20-40 minutes).**

5. Open the [LEGGIMI for HANDOFF and SISTEMA](../../../pacchetti/memoria-handoff-e-sistema/LEGGIMI.md).
6. Show `<project>/HANDOFF.md`, `<project>/SISTEMA.md` and the lines for `CLAUDE.md`.
7. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
8. Copy the models: open work in the first one, stable facts in the second.

**Variant: state at session start (10 minutes).**

9. Open the [LEGGIMI for the starting state](../../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md).
10. Show `~/.claude/hooks/stato_inizio.py`, `stato_file.txt` and the block for `settings.json`.
11. Create the dated copies, show the differences and wait for the yes; don't read `settings.json`.
12. Copy and test only with the commands in the LEGGIMI. The hooks already there stay unchanged.

## Test

- Open a new session: «How do you answer, where do you look for the state and what is the next step?».
- It must name the chosen files and the written next step, without inventing details.
- Change the next step in `HANDOFF.md`: the new session must report the new one.
- For the starting state, use the test in the LEGGIMI and check the output it names.

## How to go back

- Restore the dated copy of the one file you changed, or remove the block you added.
- Remove the pointers to `HANDOFF.md` and `SISTEMA.md`; the files can stay as notes.
- For the starting state, remove the block and files named in the LEGGIMI.
- The other assistants and their rules stay unchanged.

## Kit cards and packages

- [CLAUDE.md in sections](../../../catalog/memoria/memoria-claude-md-a-sezioni.md) · [package](../../../pacchetti/memoria-claude-md-a-sezioni/LEGGIMI.md)
- [HANDOFF and SISTEMA](../../../catalog/memoria/memoria-handoff-e-sistema.md) · [package](../../../pacchetti/memoria-handoff-e-sistema/LEGGIMI.md)
- [Layered memory](../../../catalog/memoria/memoria-a-livelli.md)
- [State at session start](../../../catalog/automazioni/hook-stato-a-inizio-sessione.md) · [package](../../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md)
