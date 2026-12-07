---
componente: "04"
slug: ricerca-e-database-vettoriale
titolo: "Search and vector database"
gradino: "3 · Find again"
---

# 04 · Search and vector database

🇮🇹 [Italiano](../../componenti/04-ricerca-e-database-vettoriale.md)

**In one line.** Claude finds what you already wrote, even when you search with different words,
without moving or changing your notes.

## What it is for

Claude Code searches by exact words. If you wrote «quote» and ask for «price», it finds nothing
and concludes that the information isn't there.

A **vector database** solves this. It turns every piece of a note into a series of numbers that
stands for the meaning (a «vector», computed by an embedding model). Two texts about
the same thing have numbers that are close, even with different words.

The index is a copy made for searching. Your notes stay where they are, as they are. If you delete
the index, you lose nothing: you rebuild it.

Before the vector database there are two simpler steps, often enough: an archive of
solutions and an inventory of what exists.

## Signs you have it

All read-only. Ask first which folders you may look at.

- **Search MCP server.** Server names with `config_claude.py nomi` or `claude mcp list` (names
  only: see the fixed rules in [AUDIT.md](../AUDIT.md)). Look for names like `qmd`, `basic-memory` or
  similar.
- **Index folders.** Mac and Linux:
  `find ~ -maxdepth 4 \( -name '.qmd' -o -name 'chroma' -o -name '*.lance' -o -name 'qdrant_storage' -o -name '.smart-env' \) 2>/dev/null`.
  Windows (PowerShell): `Get-ChildItem $HOME -Recurse -Depth 4 -Force -Directory -Include .qmd,chroma,qdrant_storage,.smart-env`.
- **Obsidian plugins.** In `<vault>/.obsidian/community-plugins.json` look for plugins that search by
  meaning (for example Smart Connections). They work inside Obsidian: Claude Code uses them only if
  there is an MCP link.
- **Local models.** `ollama list`, if Ollama is there.
- **Solutions archive or inventory.** A `soluzioni/` folder with an index, an `INVENTARIO.md` file
  or similar.
- **How many notes.** `find <vault> -name '*.md' | wc -l` (Windows: `(Get-ChildItem <vault> -Recurse -Filter *.md).Count`).

| Level | Criterion |
|---|---|
| 0 | search by hand only |
| 1 | Claude Code keyword search on tidy notes |
| 2 | solutions archive or an inventory of what exists |
| 3 | search by meaning (vector) connected to Claude and kept up to date |

## Prerequisites

- **Notes in fixed drawers**, with an index: [03 · Notes and vault](03-note-e-vault.md). Indexing
  a mess gives messy results.
- **An automatic copy of the notes**: [10 · Security and backup](10-sicurezza-e-backup.md). Before
  running any tool on the notes, a copy must exist.
- **For QMD on the PC**: Node.js and a few free GB for the local models (the size depends on the
  version: check the official README).
- **For Basic Memory**: `uv` or Homebrew.
- **For search on the server**: a server already on with your agents, see
  [12 · Servers and services](12-server-e-servizi.md).

## When you don't need it

- The notes are few and have clear titles: word search is enough and you have nothing to maintain.
  The kit cards put the threshold at «a few hundred notes».
- You already have a search by meaning that Claude uses and that finds things: it would be a duplicate.
- The PC is old or short on space: the first indexing downloads models and keeps the processor busy.
- You work only from the PC: the server version is too much.
- You are thinking of a memory system for agents (Mem0, Letta and similar) instead of notes: the kit's
  author left it out because it adds a second source of truth. The reason and when
  it might still be useful to you are in [discarded](../../../catalog/discarded.md#agent-memory-systems-as-an-alternative-to-a-vault-of-notes-mem0-letta-graphiti-cognee-lightrag-claude-mem-and-similar).

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Obsidian, only its built-in search | QMD that indexes the **same** vault folder, so Claude searches by meaning; the vault stays as it is | notes, folders, plugins, Obsidian settings |
| Obsidian with a search-by-meaning plugin (for example Smart Connections) | Keep the plugin for when you work in Obsidian. If the plugin already offers an MCP link for Claude (check its documentation), use that. Otherwise add QMD on the same folder: it has its own index, separate from the plugin's | the plugin, its index, the notes |
| Notion, Google Drive or other online notes | First check whether Claude can reach them (MCP or connector, see [07](07-mcp-e-connettori.md)). The kit's search by meaning works on local markdown files: if the notes stay online, the step is the link, not an index | the online pages and databases |
| Basic Memory | Keep yours, if it finds things. Add only the solutions archive, if it is missing | Basic Memory's memory, format, database |
| A vector database of your own (Chroma, Qdrant, LanceDB, pgvector…) | Check two things: that Claude can reach it (a tool or an MCP) and that the index updates when notes change. Add only what is missing | the database and its data |
| Mem0, Letta or another memory for agents | Keep it. Add the solutions archive in markdown, readable even without that service | the service and its data |
| A search on the server | The filter by person, if several people read the same notes; the inventory, if missing | the existing service |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

The most common case: markdown notes on a PC, no search beyond Claude Code's own.

**First measurement (5 minutes).**

1. With the person, write 3 real questions that get no answer today («what had I decided about prices
   with client X?»). Save them: they are for the test.
2. Try the 3 questions with Claude Code's search. If it finds them, stop: the step is «keep yours».

**Step 2: solutions archive (15 minutes, no program to install).**

3. Open the [solutions archive LEGGIMI](../../../pacchetti/ricerca-archivio-soluzioni/LEGGIMI.md).
4. Show the files that will be created: the skill in `~/.claude/skills/soluzioni/` and the folder
   `<vault>/soluzioni/`. Nothing changes in the notes that exist. Wait for the yes.
5. Copy and do the test written in the LEGGIMI («Come si prova»).

**Step 3: search by meaning on the PC with QMD (15-30 minutes plus indexing).**

6. Check the number of notes (see «Signs you have it») and the free space. Under a few hundred
   notes, suggest waiting.
7. Open the [QMD LEGGIMI](../../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md) and the official README
   linked there. Install only from that source: projects with the same name exist.
8. Run the safety check for a program that comes from outside
   ([card](../../../catalog/sicurezza/sicurezza-scan-prima-di-installare.md)) and ask for a separate yes.
9. Install and register the vault folder as a collection, with the commands in the LEGGIMI. QMD reads the
   notes where they are: it doesn't copy, move or rewrite them.
10. Build the index. The first time it downloads the local models: tell the person it takes a while.
11. Connect QMD to Claude Code: if `.mcp.json` already exists, make a dated copy
    (`.mcp.json.bak-YYYYMMDD`), show the line you add, wait for the yes. The entries that were there stay.
12. Add to `CLAUDE.md` the lines from the package's `CLAUDE-riga.md` (dated copy first), so that
    Claude searches there before saying «it isn't there».
13. Decide with the person how to keep the index up to date: by hand, at Claude Code start (hook, see
    [06](06-hook.md)) or with a scheduled job (see [09](09-automazioni-programmate.md)).

**Alternative: Basic Memory.** If the person starts from almost zero and wants Claude to write and
link the notes, read the [card](../../../catalog/ricerca/ricerca-basic-memory.md) with them. The kit's
author doesn't use it: it is an idea. It organizes notes its own way, so it shouldn't be put on top of a
vault that is already running.

**On the server.** If the person already has a server with agents, search by meaning can run there
with a local embedding model (Ollama), so the notes don't leave for external services. It is the
[card](../../../catalog/ricerca/ricerca-per-significato-server.md) on how the kit's author uses it:
idea only, no package.

## Test

- Redo the 3 questions from step 1, with words different from the ones written in the notes. Expected result: Claude
  finds the right note and gives the file path.
- Solutions archive: «have we seen this error before?» opens the skill and searches.
- QMD: `/mcp` in Claude Code shows `qmd` connected; the terminal test is in the LEGGIMI.
- Add a test note, update the index, search for it with other words. Then delete the test note.

## How to go back

- QMD: remove its entry from `.mcp.json` (or put back the dated copy), remove the lines from
  `CLAUDE.md`, uninstall as the LEGGIMI says. The index lives in a cache folder and can be
  deleted.
- Solutions archive: remove the skill folder; you can keep the `soluzioni/` folder, they are
  normal notes.
- If you added a hook or a scheduled job to update the index, remove it (see [06](06-hook.md)
  and [09](09-automazioni-programmate.md)).
- The original notes were never touched: there is nothing to restore there.

## Kit cards and packages

- [Solutions archive](../../../catalog/ricerca/ricerca-archivio-soluzioni.md) · [package](../../../pacchetti/ricerca-archivio-soluzioni/LEGGIMI.md)
- [Inventory of what really exists](../../../catalog/ricerca/ricerca-inventario-notturno.md) · [package](../../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md)
- [Search by meaning on the PC with QMD](../../../catalog/ricerca/ricerca-qmd-sul-pc.md) · [package](../../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md)
- [Alternative: Basic Memory](../../../catalog/ricerca/ricerca-basic-memory.md)
- [Search by meaning on the server](../../../catalog/ricerca/ricerca-per-significato-server.md)
- [Search filtered by person](../../../catalog/ricerca/ricerca-filtrata-per-persona.md)
- [Transcribed calls](../../../catalog/ricerca/ricerca-call-trascritte.md) · [package](../../../pacchetti/ricerca-call-trascritte/LEGGIMI.md)
- [Discarded: memory systems for agents](../../../catalog/discarded.md#agent-memory-systems-as-an-alternative-to-a-vault-of-notes-mem0-letta-graphiti-cognee-lightrag-claude-mem-and-similar)
