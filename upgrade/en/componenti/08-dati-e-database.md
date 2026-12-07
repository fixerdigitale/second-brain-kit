---
componente: "08"
slug: dati-e-database
titolo: "Data and databases"
gradino: "4 · Don't redo"
---

# 08 · Data and databases

🇮🇹 [Italiano](../../componenti/08-dati-e-database.md)

**In one line.** Declares one source of truth and adds controlled writes
next to the sheets, boards, CRMs and databases you already use.

## What it is for

A **source of truth** is the declared place to read the current data from.
A **database** keeps structured data in tables and relations; SQLite is a file, Postgres is a service.
A **CRM** is the system that keeps contacts and sales activity.
Controlled writes show before and after, ask for a yes and leave a log.

## Signs you have it

Ask which folders and tools you may look at.

- **Mac and Linux.** `find <work-folder> -maxdepth 3 \( -name '*.sqlite' -o -name '*.db' \)`.
- **Windows.** `Get-ChildItem <work-folder> -Depth 3 -Include *.sqlite,*.db`.
- If Docker is already there, `docker ps`; in the snapshot report only the image names.
- For connected services, look at names and counts, not credentials or personal records.

| Level | Criterion |
|---|---|
| 0 | data only in their head or in chat |
| 1 | scattered sheets or files |
| 2 | one source of truth per type of data (tasks, clients) that Claude reads |
| 3 | 2 plus controlled writing (copy, a yes, a log) |

## Prerequisites

- Stable context: [01 · Context](01-contesto.md).
- Copies and log: [10 · Security and backup](10-sicurezza-e-backup.md).
- An owner of the data and a source already in use.
- A read-only connector, if needed: [07 · MCP and connectors](07-mcp-e-connettori.md).

## When you don't need it

- A board is not needed if the current tasks are already clear.
- A catalog is not needed if the items are few and easy to find.
- A new database is not needed when your current sheet or CRM is already the reliable source.
- The log is too much for throwaway local data.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Google Sheets or Excel | Declare which sheet and tab is the source | formulas, tabs and permissions |
| Notion databases | A view or a log only if missing | databases and pages |
| Airtable | Read-only for the audit and a log for writes | base, views and automations |
| NocoDB or Baserow | Tight permissions and a declared source per table | tables and API |
| SQLite or Postgres | Backup, a read-only user and a log | schema and data |
| A CRM | Keep yours; document object, owner and allowed actions | contacts, pipelines and workflows |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: declare the sources.**

1. List, read-only, the types of data and the tool that governs each.
2. Show `<project>/FONTI-DATI.md` with type, source, owner and access.
3. If it exists, create `FONTI-DATI.md.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Write the file without copying records or personal data.

**Variant: board on files (10 minutes).**

5. Open the [board LEGGIMI](../../../pacchetti/canali-board-task/LEGGIMI.md).
6. Show `<vault>/strumenti/board.py`, `<vault>/task/task.json`, `TASK.md` and the line for `CLAUDE.md`.
7. Create dated copies, show the differences and wait for the yes.
8. Test in an empty folder with the commands in the LEGGIMI.

**Step 3: controlled writing (two minutes per change).**

9. Open the [log LEGGIMI](../../../pacchetti/sicurezza-registro-modifiche/LEGGIMI.md).
10. Show the log files and the point where it hooks into the existing tool.
11. Create dated copies, show the differences and wait for the yes.
12. Test on a dummy record: show before/after, ask for the yes and log the result.

## Test

- Ask: «What is the source of the test task and when was it last updated?».
- The answer must name a single tool and a proof you can check.
- The test board must produce `task.json` and `TASK.md` as the LEGGIMI says.
- A dummy write must appear in the log and be possible to undo.

## How to go back

- Switch off only the new integration or view.
- Restore the dated copy of the files you changed.
- Remove only the test data that the LEGGIMI identifies.
- Don't delete sheets, databases, CRMs, boards or folders that were already there.

## Kit cards and packages

- [Task board](../../../catalog/canali/canali-board-task.md) · [package](../../../pacchetti/canali-board-task/LEGGIMI.md)
- [Dated copies](../../../catalog/sicurezza/sicurezza-copie-datate.md) · [package](../../../pacchetti/sicurezza-copie-datate/LEGGIMI.md)
- [Change log](../../../catalog/sicurezza/sicurezza-registro-modifiche.md) · [package](../../../pacchetti/sicurezza-registro-modifiche/LEGGIMI.md)
