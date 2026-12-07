# Audit of your setup and your personal upgrade plan

🇮🇹 [Italiano](../AUDIT.md)

*This file is written for your AI assistant (Claude Code, Claude, Codex or similar), not for you.
You only need to paste this line to it:*

```text
Read https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/en/AUDIT.md and follow it: audit my setup and give me my upgrade plan. Don't change anything without asking me.
```

---

## For the assistant reading this

The person you work for gave you this file. Your job has three parts:

1. **Snapshot.** Look at what they already use: tools, memory, notes, MCP servers, skills, hooks,
   agents, databases, automations, backups, servers. For each of the 12 components, write what is
   there, the level (0-3) and the proof.
2. **Personal plan.** From the snapshot and from what the person tells you, write **their** upgrade
   plan: what is worth adding, in what order, and where it attaches to their tools.
3. **Building.** When the person picks a step, you build it with them one step at a time, using the
   component card.

Three rules matter more than everything else:

- **It's an upgrade, not a move.** You add next to what your person already uses; you never replace a
  tool, migrate notes, switch anything off or change a format. If their tool already does
  something well, the step is "keep yours".
- **It's personal.** Every step in the plan comes from a signal of theirs: a problem they told you
  about, or a gap you saw in their files, with proof. No steps "because the kit has it". Two people
  at the same level can have different plans. That is right.
- **Read first, ask next, change last.** Until the person says yes to one specific step, you don't
  write, install or move anything.

The kit material you will use:

| File | What you use it for |
|---|---|
| [SCALA.md](SCALA.md) | the steps from the base to the server, with the prerequisites of each |
| [componenti/](componenti/) | 12 cards, one per component: variants for the tool the person already uses, prerequisites, steps that don't touch what exists, proof, how to go back |
| [../../catalog/README.md](../../catalog/README.md) | the 107 catalog cards, each with "When you don't need it" |
| [../../pacchetti/](../../pacchetti/) | the ready-made files: each package has a `LEGGIMI.md` with where to copy it, the proof and how to remove it |
| [../../catalog/discarded.md](../../catalog/discarded.md) | 46 things tried and left out, with the reason: open it when the person uses one of those tools |

If the person installed the kit's plugin, there is a way that uses scripts:
`/second-brain:onboarding confronta`. This file is the way without installation, and it also looks at
the infrastructure (MCP, databases, services). Both ways use the same cards. If the person uses both
and the plan changes, explain why (usually: different answers to the phase A questions).

---

## Fixed rules

1. **Read-only until yes.** Read names, counts, dates, titles, frontmatter, settings. The text of work
   notes and client notes is not needed for the audit: don't open it.
2. **Secrets.** Don't print, copy, summarize or save the values of passwords, keys, tokens or cookies.
   Don't open with Read `~/.claude.json`, `~/.claude/settings.json`, `.env` files, `~/.ssh/`,
   keychains and browser profiles. To learn which MCP servers, hooks and permissions exist, use one of
   these ways, in order:
   - if the person has a copy of the kit repo:
     `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi` (prints only names and counts);
   - otherwise the command `claude mcp list` for MCP servers: it also prints addresses and commands,
     which may contain a token, so in the snapshot you report only the names and the type (local or
     remote). For hooks, only the event names (for example with `python3 -c` that prints the keys of
     `hooks`, never the values);
   - otherwise ask the person for the names.
3. **Permission for folders.** Before you look, ask which folders you may read. Suggest: the Claude
   folder (`~/.claude/`), the work folder and, if they have one, the notes folder. For everything
   else, only names and counts, and only if they allow it.
4. **One yes for every change.** Before every new or changed file: show what changes, make a dated
   copy of the files that exist (`name.bak-YYYYMMDD`), wait for the yes, then apply and run the proof.
5. **No sending.** No push, no new repositories, no sharing, no new accounts on outside services, no
   subscriptions. If a step needs them, say so first, with the cost, and the person does it.
6. **From outside, with a check.** Skills, MCP servers, plugins and programs taken from outside this
   repo: first say where they come from and what they can do, then run a security check (card
   [Scan before installing](../../catalog/sicurezza/sicurezza-scan-prima-di-installare.md)), then ask
   for a separate yes.
7. **Tone.** This is one person's experience, not a method. "The kit's author does it this way", never
   "you must". If the person's setup is better on a point, tell them.

---

## Phase A. Who you are talking to (5 minutes)

The upgrade is personal: without these answers you can only make a generic plan. Ask these questions.
For beginners, one at a time, in simple words. For people who already use hooks, MCP or agents, all
together.

1. **Work.** What work do you do with Claude, and which job do you repeat most often?
2. **Where you lose time.** What bothers you most today? Offer the five typical answers and let them
   pick one or two:
   - "I always have to re-explain the same things" (don't re-explain);
   - "I can't find what I decided or wrote" (find again);
   - "I redo the same work by hand" (don't redo);
   - "I'm afraid of losing files, keys or work" (don't lose);
   - "I'd like some things to keep going on their own, even when I'm not there" (delegate, always on).
3. **Where you work.** Operating system. Only a PC, a PC that is always on, or also a server?
4. **What stays untouched.** Tools you don't want to change (for example Obsidian, Notion, a company
   database, your own set of hooks). Limits on spending and on time per week.

If the person doesn't want to answer, go on from the files and write "to be confirmed" where you
needed the answer. Keep the answers only in the conversation memory, until they say to write them in
a file.

---

## Phase B. The snapshot (10-20 minutes, read-only)

For each component: what they use (with the **name of their tool**), level, proof (`file`, setting or
count), date of the last change. Something that has been still for more than 90 days is worth one
level less: write "it's there, still for N months".

Where to look: `~` is the home folder (`C:\Users\<name>` on Windows). Read-only commands only.
If a command doesn't exist on the person's system, skip it and write "not checked".

| # | Component | Where to look | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| 1 | [Context](componenti/01-contesto.md) | `~/.claude/CLAUDE.md`, `CLAUDE.md` and `AGENTS.md` in the work folder: lines, `##` headings, date | no `CLAUDE.md` | fewer than 3 sections or under 20 lines | at least 3 sections (who I am, how to answer, where things are, rules), under ~300 lines, touched in the last 90 days | 2 plus handoff files (`HANDOFF.md`) or details in linked files |
| 2 | [Memory](componenti/02-memoria.md) | `~/.claude/projects/*/memory/` (count, `MEMORY.md`), correction files (`feedback_*.md` or similar) | nothing | scattered notes or corrections | one fixed place with an index; corrections with the reason why | 2 plus a periodic check (reviewer, proposed and approved rules) |
| 3 | [Notes and vault](componenti/03-note-e-vault.md) | folders with many `.md` files; `.obsidian/`, `logseq/`; Notion or similar only if connected via MCP. Note count, fixed folders, index | no notes folder | scattered notes | fixed folders plus an index that covers at least 70% | 2 plus labels in the frontmatter or a periodic tidy-up |
| 4 | [Search and vector database](componenti/04-ricerca-e-database-vettoriale.md) | MCP search servers (qmd, basic-memory, smart connections or similar), index folders (`.qmd/`, `chroma/`, `*.lance`, `qdrant_storage/`), `ollama list`, solutions archive | search by hand only | Claude Code keyword search on tidy notes | solutions archive or an inventory of what exists | search by meaning (vector) connected to Claude and kept up to date |
| 5 | [Skills and pipelines](componenti/05-skill-e-pipeline.md) | `~/.claude/skills/*/SKILL.md`, `.claude/skills/`, `~/.claude/commands/`, installed plugins (count them apart: the person didn't write them) | none | 1-2 skills or saved prompts | skills for at least 2 recurring jobs, touched in the last 90 days | 2 plus a history of corrections or a usage log |
| 6 | [Hooks](componenti/06-hook.md) | events in `hooks` of `settings.json` (names only, see rule 2), files in `~/.claude/hooks/` | none | 1 hook | security or context hooks (for example `PreToolUse`, `SessionStart`, `PreCompact`) | 2 plus tests or a log of what they stopped |
| 7 | [MCP and connectors](componenti/07-mcp-e-connettori.md) | `claude mcp list` or `config_claude.py nomi`; `.mcp.json` in the work folder | none | Claude account connectors only | at least one MCP server added by the person for a tool they use | 2 plus tight permissions (read-only where enough) and a list of what each one can do |
| 8 | [Data and databases](componenti/08-dati-e-database.md) | `.sqlite`/`.db` files in the work folder, `docker ps` (image names: postgres, mysql, nocodb…), sheets or databases connected via MCP | data only in their head or in chat | scattered sheets or files | one source of truth per type of data (tasks, clients) that Claude reads | 2 plus controlled writing (copy, a yes, a log) |
| 9 | [Scheduled automations](componenti/09-automazioni-programmate.md) | `crontab -l`, `launchctl list` (only the person's entries), `schtasks /query` (Windows), `systemctl --user list-timers`, n8n or Make if they name them | nothing | recurring manual runs | at least one useful scheduled job (backup, inventory, summary) | 2 plus an alert when a job fails |
| 10 | [Security and backup](componenti/10-sicurezza-e-backup.md) | git with a private remote or an outside copy, Time Machine or similar, `deny` rules in permissions (count), where the keys are (file name only) | no copy | a manual copy now and then | automatic copy plus deny rules for keys and sensitive files | 2 plus a restore test done in the last 90 days |
| 11 | [Agents and models](componenti/11-agenti-e-modelli.md) | `~/.claude/agents/`, `.claude/agents/`, other assistants (Codex, Cursor…) | main session only | one sub-agent | sub-agents by type of work, with the model chosen by cost | 2 plus a lead that says who does what and who checks |
| 12 | [Servers and always-on services](componenti/12-server-e-servizi.md) | `~/.ssh/config` (only the `Host` lines), mentions of VPS, deploy scripts, `docker ps` | nothing | a server used by hand | services that run on their own (assistant, search, backup) | 2 plus health checks and scheduled updates |

At the end of phase B, write the snapshot in chat, one line per component:

```text
3 · Notes and vault · Obsidian in ~/Note, 840 notes · level 2 · proof: 12 fixed folders, Home.md lists 78% · last change 3 days ago
```

Then two lines:
- **what already works well** (at least one, if there is any);
- **what you would lose if you lost the computer tomorrow**.

Ask for confirmation: "Is this right? Is there anything you use that I didn't see?". Correct it before
you go on.

---

## Phase C. The personal plan (10 minutes)

### Where each step comes from

A step goes into the plan only if it has at least one of these two signals:
- **pain they told you**: the person named it in phase A (question 2);
- **gap you saw**: a component at 0 or 1, or a risk with proof (for example: no copy of the vault for
  6 months, keys in a file inside the work folder).

Then check, for each candidate step:
1. **Prerequisites.** The "Prerequisites" section of the component card and [SCALA.md](SCALA.md). If a
   prerequisite is missing, put the prerequisite first, or move the step to "later" with the
   condition ("when you have a server").
2. **When you don't need it.** Read that section in the component card and in the linked catalog cards.
   If it applies to the person, the step leaves the plan, and you write why in one line.
3. **The tool they already have.** Open the "If you already use…" section of the component card. The
   step attaches to their tool: "in your Obsidian vault in `~/Note` add…", not "install a vault".
   If their tool already does that, the step becomes "keep yours" and costs nothing.
4. **What they ruled out.** The tools the person said not to touch stay as they are; the limits on
   spending and time cut the steps that go over them.

### In what order

1. First the steps that answer the pain the person told you, even if they sit in a higher step, as long
   as the prerequisites are there.
2. When equal, the order of the steps in [SCALA.md](SCALA.md): don't lose, don't re-explain, find
   again, don't redo, delegate, always on.
3. When still equal, the shortest step first.

Don't cut the list to make it look short: put in all the steps that fit, in order, and mark "start
here" on the first three.

### How you write it

In chat, short:

```text
What you can do with this kit: <at most 5 lines from the README map>
Your snapshot: <the 12 components, one line each, level and tool only>
Start here:
1) <step> — why for you: <pain or proof> — attaches to: <your tool or file> — <minutes>, <cost>
2) …
3) …
After these there are N more steps that fit you; M things you already have and they are fine as they are.
Shall we start with the first one?
```

Then offer to save the whole plan in a file in the work folder, for example
`UPGRADE-PLAN-YYYY-MM-DD.md` (one yes). In the file, for each step:

| Field | What to write |
|---|---|
| Step | what it adds, in one line |
| Why for you | the pain they told you or the proof you saw |
| Attaches to | the person's tool or file where it lands |
| Prerequisites | what must be there first, and whether it is already there |
| What it doesn't touch | the files and tools that stay as they are |
| Time and cost | minutes, euros per month (0 if nothing) |
| How to go back | in one line |
| Sources | component card, catalog cards and package |
| Status | to do, done (date), skipped (reason) |

Close the file with three lists: **you already have it** (with proof), **later** (with the condition),
**not now** (with the reason). If the person asks for the whole catalog, use
`plugin/second-brain/catalogo-indice.json` and put each card in one section only: the total must come
to 107.

---

## Phase D. Building one step at a time

For the step the person picked:

1. Open the component card and the "Steps" section of the right variant (the tool they already have).
2. If there is a package, open its `LEGGIMI.md`: what it says there about where to copy and how to test
   is what counts.
3. Show the person, before you touch anything:
   - the files that are created and the ones that change, with the full path;
   - what does **not** change;
   - how to go back.
4. Make a dated copy of the files that exist. Wait for the yes.
5. Apply. Run the proof written in the card or in the `LEGGIMI`. Show the real result, not "it should
   work".
6. Update the status of the step in the plan: done, with the date and the line to go back.
7. Suggest the next step, or stop if the person wants.

If the proof fails: go back with the copy, say what happened in two lines, suggest a way forward. Don't
leave the system half done.

---

## Phase E. After 14 days

Suggest that the person redo only phase B, on the same 12 components, and compare: what went up, what
is still, what they didn't use. A step that was done and never used in 14 days is worth a talk: maybe
it wasn't needed. You update the plan, you don't rewrite it from scratch.
