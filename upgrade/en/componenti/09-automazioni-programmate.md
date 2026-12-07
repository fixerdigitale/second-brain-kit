---
componente: "09"
slug: automazioni-programmate
titolo: "Scheduled automations"
gradino: "6 · Always on"
---

# 09 · Scheduled automations

🇮🇹 [Italiano](../../componenti/09-automazioni-programmate.md)

**In one line.** Schedules a job already tested on the system the person uses,
with a readable result and an alert when it fails.

## What it is for

`cron` is the traditional scheduler on Linux and macOS: it starts commands at set times.
`launchd` is the equivalent system on macOS; Task Scheduler is the one on Windows.
A **systemd timer** starts a service at intervals on Linux.
n8n, Make and Zapier are visual tools for connecting applications and steps.

## Signs you have it

Ask permission to see only names, times and the last result.

- **Linux.** `crontab -l` and `systemctl --user list-timers`.
- **macOS.** `crontab -l` and `launchctl list`, limited to the person's own entries.
- **Windows.** `schtasks /query`.
- For n8n, Make, Zapier and GitHub Actions, ask only for names and last status; don't open credentials.

| Level | Criterion |
|---|---|
| 0 | nothing |
| 1 | recurring manual runs |
| 2 | at least one useful scheduled job (backup, inventory, summary) |
| 3 | 2 plus an alert when a job fails |

## Prerequisites

- A procedure tested by hand: [05 · Skills and pipelines](05-skill-e-pipeline.md).
- A reliable backup: [10 · Security and backup](10-sicurezza-e-backup.md).
- A PC that is on at the planned time, or [12 · Servers and services](12-server-e-servizi.md).
- An alert channel you already use.

## When you don't need it

- Don't schedule a job that has not passed a manual test.
- A job doesn't run if the computer is off, unless the scheduler is set to catch up.
- A brief is not needed if tasks and calendar are already read well.
- Don't duplicate a reliable workflow that already alerts when it fails.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| `cron` | A separate entry with a result file and an alert | the existing crontab |
| `launchd` | A separate plist and a test after waking | existing agents |
| Windows Task Scheduler | A single task tested by hand | existing tasks |
| `systemd` timers | A separate user timer with a readable status | existing services and timers |
| n8n, Make or Zapier | Keep yours; add a result and an error branch if missing | active workflows |
| GitHub Actions | Keep yours if the job belongs to the repository; add an alert on failure | workflows and secrets |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: up-to-date inventory (10 minutes).**

1. Open the [inventory LEGGIMI](../../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md).
2. Show `~/.claude/strumenti/genera_inventario.py`, `<project>/INVENTARIO.md` and the scheduler.
3. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Test by hand with the command in the LEGGIMI; schedule only after a correct result.

**Variant: vault backup (20 minutes).**

5. Open the [backup LEGGIMI](../../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md).
6. Show `<vault>/strumenti/backup_vault.py`, `cerca_segreti.py`, `ultimo-backup.txt`
   and the file or task of the chosen scheduler.
7. Create dated copies, show the differences and wait for the yes.
8. Run the manual test and the one with a dummy secret from the LEGGIMI; then schedule.

**Variant: morning brief (a few minutes).**

9. Open the [brief LEGGIMI](../../../pacchetti/canali-brief-mattino/LEGGIMI.md).
10. Show `~/.claude/skills/brief-mattino/` and the planned task.
11. Create dated copies, show the differences and wait for the yes.
12. Test `/brief-mattino` by hand; schedule only if it uses real sources and doesn't duplicate data.

## Test

- Run by hand the same command the scheduler will run.
- The dated output described in the LEGGIMI must appear and the command must succeed.
- Simulate the expected error on dummy data: the alert must arrive.
- Watch one run of the scheduler before adding another.

## How to go back

- Switch off or remove only the job you added.
- Remove the package files as the LEGGIMI says.
- Restore the dated copy of every configuration you changed.
- Keep the outputs already produced until the person decides.

## Kit cards and packages

- [Nightly backup](../../../catalog/sicurezza/sicurezza-backup-notturno.md) · [package](../../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md)
- [Inventory](../../../catalog/ricerca/ricerca-inventario-notturno.md) · [package](../../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md)
- [Morning brief](../../../catalog/canali/canali-brief-mattino.md) · [package](../../../pacchetti/canali-brief-mattino/LEGGIMI.md)
