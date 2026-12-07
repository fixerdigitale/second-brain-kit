# Upgrade: check your setup and build your plan

🇮🇹 [Italiano](../LEGGIMI.md)

This folder is a set of instructions to give to **your** Claude. You don't need to install anything.
It works for people who start from zero and for people who already have memory, skills, hooks, MCP
servers and agents.

Your Claude does three things:

1. **Looks at what you already use**, read-only: 12 components, from memory to the server.
2. **Writes your upgrade plan.** Every step comes from a problem you told it about or a gap it saw in
   your files. It attaches to the tools you already use: if you use Obsidian, the step is on Obsidian;
   if one of your tools already does something well, the step is "keep yours".
3. **Builds it with you**, one step at a time. Before every change it shows you what changes, makes a
   dated copy and waits for your yes.

It is always an upgrade: it adds next to what you have. It doesn't replace, move or delete.

## How to use it

Paste this line into your Claude Code, opened in your work folder:

```text
Read https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/en/AUDIT.md and follow it: audit my setup and give me my upgrade plan. Don't change anything without asking me.
```

Time: 5 minutes of questions, 10-20 minutes of checking, 10 minutes for the plan. Then each step has
its own time, written in the plan.

## What is here

| File | What it contains |
|---|---|
| [AUDIT.md](AUDIT.md) | the instructions for your Claude: rules, questions, check of the 12 components, plan, building |
| [SCALA.md](SCALA.md) | the six steps from the base to the server: what each one adds, prerequisites, time and cost |
| [componenti/](componenti/) | one card per component: how to check it, prerequisites, what to add to the tool you already use, steps, proof, how to go back |

## The 12 components

| # | Component | Step |
|---|---|---|
| 01 | [Context](componenti/01-contesto.md) | 2 · Don't re-explain |
| 02 | [Memory](componenti/02-memoria.md) | 2 · Don't re-explain |
| 03 | [Notes and vault](componenti/03-note-e-vault.md) | 2 · Don't re-explain |
| 04 | [Search and vector database](componenti/04-ricerca-e-database-vettoriale.md) | 3 · Find again |
| 05 | [Skills and pipelines](componenti/05-skill-e-pipeline.md) | 4 · Don't redo |
| 06 | [Hooks](componenti/06-hook.md) | 4 · Don't redo |
| 07 | [MCP and connectors](componenti/07-mcp-e-connettori.md) | 4 · Don't redo |
| 08 | [Data and databases](componenti/08-dati-e-database.md) | 4 · Don't redo |
| 09 | [Scheduled automations](componenti/09-automazioni-programmate.md) | 6 · Always on |
| 10 | [Security and backup](componenti/10-sicurezza-e-backup.md) | 1 · Don't lose |
| 11 | [Agents and models](componenti/11-agenti-e-modelli.md) | 5 · Delegate |
| 12 | [Servers and always-on services](componenti/12-server-e-servizi.md) | 6 · Always on |

## What about the plugin?

If you installed the kit's plugin, `/second-brain:onboarding confronta` makes a similar comparison with
the kit's scripts, card by card. This folder is the way without installation, and it also looks at the
infrastructure: MCP servers, databases, services. The starting cards are the same.
