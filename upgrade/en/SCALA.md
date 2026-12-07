# The upgrade ladder: from the base to the server

🇮🇹 [Italiano](../SCALA.md)

Six steps. Each one **adds** something to what you already have: no step asks you to remove or
change a tool you use.

The ladder is not a required path. Your plan takes only the steps you need, starting from the problem
you have now (see [AUDIT.md](AUDIT.md), phase C). One rule always holds, though: you don't build a step
without its prerequisites. Search by meaning without a copy of your notes, for example, indexes
something you could lose tomorrow.

You can be at step 4 on skills and at step 0 on backup: that is normal, and the plan says so.

| Step | What it adds | Components | Prerequisites | Time | Extra cost |
|---|---|---|---|---|---|
| 0 · Base | Claude Code that works in your work folder | — | a paid Claude plan | 10 minutes | 0 € |
| 1 · Don't lose | automatic copies, rules that keep Claude away from your keys, secrets out of the chat | [10](componenti/10-sicurezza-e-backup.md) | step 0 | 30-60 minutes | 0 € with a disk or a private repository you already have |
| 2 · Don't re-explain | a `CLAUDE.md` in sections, a memory with the corrections and their reason why, handoff files for long jobs, notes in fixed drawers | [01](componenti/01-contesto.md) · [02](componenti/02-memoria.md) · [03](componenti/03-note-e-vault.md) | step 1 for the notes that matter | 1-2 hours, can be split | 0 € |
| 3 · Find again | a solutions archive, an inventory of what exists, then search by meaning (vector database) when the notes grow | [04](componenti/04-ricerca-e-database-vettoriale.md) | step 2 (tidy notes), step 1 (copy of the notes) | 30 minutes for the archive, 15-30 minutes plus indexing for vector search | 0 € with local models |
| 4 · Don't redo | skills and pipelines for jobs that repeat, light hooks, MCP servers to the tools you use, a source of truth for data | [05](componenti/05-skill-e-pipeline.md) · [06](componenti/06-hook.md) · [07](componenti/07-mcp-e-connettori.md) · [08](componenti/08-dati-e-database.md) | step 2 (Claude knows who you are and how you work) | 20-40 minutes for each skill or connection | 0 €, except services you already pay for |
| 5 · Delegate | sub-agents by type of work, the right model for the cost, a reviewer before sending | [11](componenti/11-agenti-e-modelli.md) | step 4 (written procedures to give the agents) | 30-60 minutes | 0 € in the subscription; more only if you add other subscriptions |
| 6 · Always on | scheduled jobs (backup, inventory, summaries), a server with services and agents that work even when the PC is off, alerts on your phone | [09](componenti/09-automazioni-programmate.md) · [12](componenti/12-server-e-servizi.md) | steps 1, 2 and 4; for the server, knowing how to use SSH or having someone who does | from 1 hour (a job on the PC) to a few days (server with agents) | 0 € on the PC; from a few euros a month for a server ([prices and choice](../../docs/SERVER-AND-OPENCLAW.md)) |

## How to read a step

- **Signal that you need it.** The problem from phase A of the audit that the step solves: re-explaining,
  not finding, redoing, fear of losing, wanting to delegate or wanting things that run on their own.
- **Signal that you can skip it.** The "When you don't need it" section of every component card.
  Skipping a step is fine; building on top of a missing prerequisite is not.
- **Where it attaches.** Every component card has an "If you already use…" table: the step is built on
  the tool you have (Obsidian, Notion, a database, your hooks), not in its place.

## The tools, step by step

What the kit's author uses, and the alternatives described in the cards. These are examples: if you
already have a tool that does the same thing, keep yours.

| Step | Example tools |
|---|---|
| 1 · Don't lose | git with a private repository or a copy on an external disk; `deny` rules in the Claude Code permissions; one single file for the keys, outside the work folder |
| 2 · Don't re-explain | `CLAUDE.md`, the automatic memory of Claude Code (`MEMORY.md`), `HANDOFF.md` and `SISTEMA.md`; for notes, a vault of markdown files (with Obsidian or even without) |
| 3 · Find again | solutions archive in markdown; search by meaning on the PC with QMD, or Basic Memory; on the server, an index with a local embedding model (Ollama) |
| 4 · Don't redo | Claude Code skills (`SKILL.md`), hooks in `settings.json`, MCP servers (`.mcp.json`), a database or a board for tasks and data |
| 5 · Delegate | sub-agents in `.claude/agents/`, different models for different jobs, other assistants for long jobs |
| 6 · Always on | cron, launchd or the Windows Task Scheduler; a VPS; OpenClaw for the agents; channels to your phone |
