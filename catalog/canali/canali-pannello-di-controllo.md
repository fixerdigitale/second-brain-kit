---
slug: canali-pannello-di-controllo
title: "My control panel: five questions, one place"
area: canali
where_it_runs: server
level: advanced
cost: "For mine: weeks of work, on the server I already pay for. For a file version: an hour."
package: "pacchetti/canali-pannello-di-controllo/"
status: "PC version of mine"
---

# My control panel: five questions, one place

**The problem.** What happened in my work with AI was in ten places: tasks in a board, approval requests in chat, reports in folders, images on the server, costs in the invoices of the services. To know "where are we" I had to ask Claude to go and look.

**How I solved it.** I built one panel, with a single login, that answers five questions. What is waiting for me? An approvals page with one card per request. What is happening? A task board, with comments and a place for each job. What has been produced? A catalogue of reports, pages, images and videos, each linked to a client, project and task. What does it cost? The usage of the services, split by source. Who can see what? Permissions by role, where what isn't granted is closed by default, and a login code that opens a window of a few minutes for sensitive actions. The panel also shows services, scheduled jobs and logs, read-only. It also works from the phone.

**Why this way.** One place means I don't have to remember where to look. And each piece started from a real problem: the panel grew one piece at a time, it wasn't designed in one go.

**When you need it.** If several people and several agents work together, and you already know which two or three questions cost you the most time.

**When you DON'T need it.** If you work alone or with few projects: a board you already use, plus the vault, is enough. Building and keeping a panel secure is real work, not a gadget.

**How to get it.** You do not need to copy my software. `pannello.py` reads the local files you already have and generates one HTML page that opens with a double click. The pieces stay separate: [task board](canali-board-task.md), [approvals](canali-pannello-approvazioni.md), [catalogue of everything](canali-catalogo-elementi.md), [reports as pages](canali-report-pagine.md). Instructions: [package guide](../../pacchetti/canali-pannello-di-controllo/LEGGIMI.md).
