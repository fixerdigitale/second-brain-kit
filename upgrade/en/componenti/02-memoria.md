---
componente: "02"
slug: memoria
titolo: "Memory"
gradino: "2 · Don't re-explain"
---

# 02 · Memory

🇮🇹 [Italiano](../../componenti/02-memoria.md)

**In one line.** Corrections stay in one fixed place, with the reason and an index,
without moving the facts kept in the tools you already use.

## What it is for

**Claude Code's automatic memory** is a folder per project that is read between sessions.
`MEMORY.md` is its index. A useful correction is lost if it stays only in the chat.
Writing the **why** too stops a rule from being applied badly in nearby cases.
A periodic reviewer can propose rules, but it doesn't make them fixed without the person's yes.

## Signs you have it

Ask permission to read only names, counts, titles and dates.

- **Mac and Linux.** `find ~/.claude/projects -path '*/memory/*' -type f -name '*.md' 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\projects -Recurse -Filter *.md`.
- Look for `MEMORY.md`, `feedback_*.md` and an index; don't read private notes.
- Don't use Read on `settings.json` and `~/.claude.json`: follow the
  [fixed rules in AUDIT.md](../AUDIT.md).

| Level | Criterion |
|---|---|
| 0 | nothing |
| 1 | scattered notes or corrections |
| 2 | one fixed place with an index; corrections with the reason why |
| 3 | 2 plus a periodic check (reviewer, proposed and approved rules) |

## Prerequisites

- A clear context: [01 · Context](01-contesto.md).
- An automatic copy: [10 · Security and backup](10-sicurezza-e-backup.md).
- A first real correction to remember.
- Python 3 only for the packages that say so.

## When you don't need it

- With a few simple corrections, one line in `CLAUDE.md` is enough.
- Another system is not needed if Basic Memory or Mem0 already finds things reliably.
- A periodic reviewer is not needed if there are no new corrections.
- Facts stay in the vault or database you chose: memory must not duplicate them.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Claude Code's automatic memory (`MEMORY.md`) | `feedback_*.md` files with Why and How; then a compact index if needed | existing memories and folder |
| Corrections written inside `CLAUDE.md` | Reason and exceptions in a detail file only if needed | valid rules |
| Basic Memory or Mem0 | Keep yours if it finds the corrections; add only an index that can be read without the service | service and database |
| A rules file of your own | Date, why and exceptions on the new corrections | history and format |
| Obsidian or Logseq | Keep the facts there; use memory for the way of working | vault |
| A periodic check | Keep yours if it proposes changes and waits for approval | schedule |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: one correction with the reason (2 minutes per correction).**

1. Open the [Why/How LEGGIMI](../../../pacchetti/memoria-feedback-why-how/LEGGIMI.md).
2. Show `~/.claude/projects/<project>/memory/feedback_<name>.md` and the line for `MEMORY.md`.
3. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Copy the model with what happened, Why and How to apply.

**Step 2: compact index (60 minutes).**

5. Open the [index LEGGIMI](../../../pacchetti/memoria-indice-e-regole-doro/LEGGIMI.md).
6. Show the proposed structure for `~/.claude/projects/<project>/memory/MEMORY.md`.
7. Create `MEMORY.md.bak-YYYYMMDD`, show the difference and wait for the yes.
8. Reorder by hand with the package's sections. The memory files stay where they are.

**Step 3: periodic proposals (15 minutes).**

9. Open the [LEGGIMI for proposed rules](../../../pacchetti/impara-regole-proposte-con-ok/LEGGIMI.md).
10. Show `~/.claude/strumenti/regole_doro.py`, the proposal files and the planned jobs.
11. Create dated copies, show the differences and wait for the yes.
12. Test in an empty folder with dummy files, using only the commands in the LEGGIMI.
13. Schedule the check only after the test; a proposal stays a proposal until it is approved.

## Test

- In a new session ask: «What are the Golden Rules and where do you save a correction?».
- It must name the index and, after the yes, a file with Why and How to apply.
- A repeated correction updates its own file; it doesn't create a duplicate.
- The periodic check produces a proposal; `MEMORY.md` stays identical without approval.

## How to go back

- Stop only the scheduled job you added.
- Remove the files of the chosen package; don't delete earlier corrections.
- Restore `MEMORY.md.bak-YYYYMMDD` if the index had changed.
- Basic Memory, Mem0, vault and personal rules stay unchanged.

## Kit cards and packages

- [Why/How feedback](../../../catalog/memoria/memoria-feedback-why-how.md) · [package](../../../pacchetti/memoria-feedback-why-how/LEGGIMI.md)
- [Index and Golden Rules](../../../catalog/memoria/memoria-indice-e-regole-doro.md) · [package](../../../pacchetti/memoria-indice-e-regole-doro/LEGGIMI.md)
- [Rules proposed with a yes](../../../catalog/impara/impara-regole-proposte-con-ok.md) · [package](../../../pacchetti/impara-regole-proposte-con-ok/LEGGIMI.md)
