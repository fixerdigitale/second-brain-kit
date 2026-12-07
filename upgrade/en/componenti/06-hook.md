---
componente: "06"
slug: hook
titolo: "Hooks"
gradino: "4 · Don't redo"
---

# 06 · Hooks

🇮🇹 [Italiano](../../componenti/06-hook.md)

**In one line.** Adds an automatic check to a Claude event,
without replacing hooks, statuslines or plugins already there.

## What it is for

A **hook** is a script that runs when an event happens, for example before a command.
It can show the state, remind you of a procedure or stop a risky action.
A **statusline** is the information line visible in the Claude Code interface.
Every hook has a purpose, a positive test, a negative test and a way to be removed.

## Signs you have it

Follow the [fixed rules in AUDIT.md](../AUDIT.md): don't read `settings.json` or `~/.claude.json`.

- With the kit: `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi`.
- Without the kit, ask only for the names of the configured events.
- **Mac and Linux.** `find ~/.claude/hooks -maxdepth 1 -type f 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\hooks -File`.
- Count the files without printing commands or setting values.

| Level | Criterion |
|---|---|
| 0 | none |
| 1 | 1 hook |
| 2 | security or context hooks (for example `PreToolUse`, `SessionStart`, `PreCompact`) |
| 3 | 2 plus tests or a log of what they stopped |

## Prerequisites

- Stable context: [01 · Context](01-contesto.md).
- Dated copies: [10 · Security and backup](10-sicurezza-e-backup.md).
- A behavior you observed and want to correct.
- Python 3 for the packages that say so.

## When you don't need it

- If Claude already follows the rule, a hook adds maintenance.
- Without a written procedure, the router doesn't know what to call.
- If your sessions are short, the compaction hooks are not needed.
- If a statusline or plugin already does the job, keep yours.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Hooks of your own | Only one new event, with a positive and a negative case | existing hooks and their order |
| A statusline | Keep yours if it already shows what you need | script and configuration |
| Hooks that came with a plugin | Keep the plugin; count the hook separately and add only what is missing | plugin and updates |
| `deny` permissions | A hook only to explain the alternative; the plain block stays in the permissions | `deny` rules |
| Startup scripts | `SessionStart` only if the current state is missing | existing scripts |
| Written procedures | A router that suggests them, if the call is forgotten | procedures |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Security variant: command guard (20 minutes).**

1. Open the [guard LEGGIMI](../../../pacchetti/hook-guardia-comandi/LEGGIMI.md).
2. Show `~/.claude/hooks/guardia_comandi.py`, `regole_comandi.json` and the block for `settings.json`.
3. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Copy and test the rules only with the commands in the LEGGIMI.

**Context variant: starting state (10 minutes).**

5. Open the [state LEGGIMI](../../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md).
6. Show `~/.claude/hooks/stato_inizio.py`, `stato_file.txt` and the `SessionStart` block.
7. Create dated copies, show the differences and wait for the yes; merge without replacing the hooks already there.
8. Test with the commands in the LEGGIMI.

**Interface variant: statusline (5 minutes).**

9. Open the [statusline LEGGIMI](../../../pacchetti/hook-statusline-contesto/LEGGIMI.md).
10. Show `~/.claude/statusline.py` and the proposed `statusLine` key.
11. Create dated copies, show the differences and wait for the yes.
12. Copy and test only as the LEGGIMI says; if a statusline exists, keep its one.

## Test

- Run the positive case written in the chosen LEGGIMI.
- Run a case that must not trigger the hook: it must stay unchanged.
- The guard blocks the test command and explains the alternative without running it.
- The names check must show the previous hooks and the new one.

## How to go back

- Remove only the block or key you added.
- Remove its files as the LEGGIMI says.
- If the merge caused problems, restore the dated copy.
- Previous hooks, statuslines and plugins stay active.

## Kit cards and packages

- [Command guard](../../../catalog/automazioni/hook-guardia-comandi.md) · [package](../../../pacchetti/hook-guardia-comandi/LEGGIMI.md)
- [Starting state](../../../catalog/automazioni/hook-stato-a-inizio-sessione.md) · [package](../../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md)
- [Status line](../../../catalog/automazioni/hook-statusline-contesto.md) · [package](../../../pacchetti/hook-statusline-contesto/LEGGIMI.md)
