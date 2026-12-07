---
componente: "07"
slug: mcp-e-connettori
titolo: "MCP and connectors"
gradino: "4 · Don't redo"
---

# 07 · MCP and connectors

🇮🇹 [Italiano](../../componenti/07-mcp-e-connettori.md)

**In one line.** Connects Claude to the tools you already use with the minimum access needed,
without changing where the data lives.

## What it is for

**MCP** is a standard through which a program gives Claude tools and data.
A local MCP runs on the computer; a remote one runs on a service reached over the network.
A **connector** is an authorized link from the account to a service.
Every link widens what Claude sees or does: start from read-only.

## Signs you have it

Follow the [fixed rules in AUDIT.md](../AUDIT.md): don't read `.mcp.json`, `settings.json`,
`~/.claude.json`, `.env` or credentials.

- With the kit: `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi`.
- Otherwise `claude mcp list`; report only name and type, never addresses or commands.
- On Mac, Linux and Windows, ask the person about the account connectors that are not visible on disk.

| Level | Criterion |
|---|---|
| 0 | none |
| 1 | Claude account connectors only |
| 2 | at least one MCP server added by the person for a tool they use |
| 3 | 2 plus tight permissions (read-only where enough) and a list of what each one can do |

## Prerequisites

- Stable context: [01 · Context](01-contesto.md).
- Checks and copies: [10 · Security and backup](10-sicurezza-e-backup.md).
- A tool already in use and a concrete action to connect.
- A scan before installing third-party code.

## When you don't need it

- You don't need an MCP for a few local files that are already reachable.
- You don't need it if `gh` or another command already covers the job with fewer permissions.
- Don't add a connector that asks for more access than the problem needs.
- Zapier, Make or n8n are still better for deterministic flows that already work reliably.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Claude account connectors | Keep yours; add a list of capabilities and limits | synced connectors |
| Local MCP servers | Tight permissions and a card saying what they read and write | servers and configurations |
| Remote MCP servers | Read-only where enough, and a documented way to revoke | the remote service |
| Command-line tools, such as `gh` | Keep yours if it already does the job with less access | commands and logins |
| Zapier, Make or n8n | Keep yours for the flows; connect Claude only if a human decision is needed | scenarios and workflows |
| Direct APIs | Keep the API if it is already controlled and logged | the integration |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: inventory and permissions.**

1. Run the names-only check described above.
2. For each link, write: one capability, data read, writes and network.
3. Save only on request, in `<project>/MCP-CAPACITA.md`.
4. If it exists, create `MCP-CAPACITA.md.bak-YYYYMMDD`, show the difference and wait for the yes.

**Variant: QMD search (15-30 minutes plus indexing).**

5. Open the [QMD LEGGIMI](../../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md).
6. Do the check on the [scan card](../../../catalog/sicurezza/sicurezza-scan-prima-di-installare.md).
7. Show the entry for `<project>/.mcp.json` and the lines for `CLAUDE.md`.
8. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
9. Install, connect and test only with the commands in the LEGGIMI.

**Variant: external MCP or connector.**

10. Open the official documentation and show source, capabilities, data and permissions requested.
11. Show the files and entries that will be created; hide secret values.
12. Create dated copies, show the differences and wait for the yes.
13. Set up read-only first, following the source; a write needs a separate yes.

## Test

- Ask for a test item, read-only.
- The answer must name the source and must not change the tool.
- The names check must show only the new server you planned.
- A request outside the permissions must be refused with no effect.

## How to go back

- Remove only the entry of the server you added, or restore the dated copy.
- Revoke the authorization of the new connector, if one was created.
- Remove the capabilities card only if the person doesn't want to keep it.
- Original data, CLIs, workflows and services stay unchanged.

## Kit cards and packages

- [Scan before installing](../../../catalog/sicurezza/sicurezza-scan-prima-di-installare.md)
- [External texts without tools](../../../catalog/sicurezza/sicurezza-testi-esterni-senza-strumenti.md)
- [QMD on the PC](../../../catalog/ricerca/ricerca-qmd-sul-pc.md) · [package](../../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md)
