🇮🇹 [Italiano](README.it.md)

# Second Brain Kit

**Claude Code forgets everything between sessions. Here's what I kept, the 46 things I dropped, and a guided onboarding that looks at your setup first and helps you improve it.**

[![License: MIT](https://img.shields.io/badge/license-MIT-informational)](LICENSE)
[![Version](https://img.shields.io/badge/version-3.2.0-informational)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-informational)](docs/INSTALL.md)
[![Language](https://img.shields.io/badge/language-English%20%7C%20italiano-informational)](README.it.md)

[Italiano](README.it.md) · [Install](docs/INSTALL.md) · [Catalog](catalog/README.md) · [What I dropped](catalog/discarded.md)

**Check your setup, now.** Paste this line into your Claude Code. It looks at what you already use, gives you your own upgrade plan and changes nothing without asking:

```text
Read https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/en/AUDIT.md and follow it: audit my setup and give me my upgrade plan. Don't change anything without asking me.
```

**Using an AI assistant?** Give it this repository's link: [CLAUDE.md](CLAUDE.md) tells it how to look at your setup and tell you where to start. Ready prompts are in [Prompts to paste](#prompts-to-paste).

## What you can do: the map

Everything that's here, at a glance. The commands work after installing (see [Get started](#get-started)); the catalog and packages can be read without it.

| You want to… | How | Where |
|---|---|---|
| check your setup and get **your own** upgrade plan, without installing anything | give your Claude [upgrade/en/AUDIT.md](upgrade/en/AUDIT.md): it looks at 12 components (memory, notes, search and vector database, skills, hooks, MCP, data, automations, backup, agents, server), then a plan that plugs into the tools you already use | [upgrade/](upgrade/en/README.md) |
| know where to start | `/second-brain:onboarding`: looks at what you have, gives you a first result in 15-25 minutes, the MAP and the PLAN with every improvement that fits, in order | plugin |
| compare the kit with a setup you already have | `/second-brain:onboarding compare`: no exercise, a card-by-card comparison | plugin |
| map a notes vault you already have | `/second-brain:mappa-vault`, read-only | plugin |
| put the plan into practice | `/second-brain:installa`: one PLAN step at a time, one yes per file | plugin |
| stop re-explaining things | `/second-brain:salva-in-memoria`: facts, decisions and corrections in the right drawer | plugin |
| turn a job that repeats into a pipeline | `/second-brain:crea-pipeline`: six questions, the full draft shown first, a dry run; in a company, a go-ahead from whoever looks after AI before it goes live | plugin |
| tell a question from a job, and pick the model | `/second-brain:smistamento` | plugin |
| an opinion that doesn't just agree with you | `/second-brain:contro-parere` | plugin |
| find how you solved a problem before | `/second-brain:soluzioni` | plugin |
| work with several Google accounts | `/second-brain:google-account` | plugin |
| safety rules for beginners | `/second-brain:buone-maniere` | plugin |
| an answer on the kit, memory, pipelines, usage limits | `/second-brain:aiuto` | plugin |
| update | `/plugin marketplace update second-brain-kit`, then `/second-brain:aggiorna` | plugin |
| re-measure after 14 days | starts by itself when Claude Code opens and offers it once | plugin |
| helpers for long work | 4 sub-agents: studia, esecutore, costruttore, revisore | plugin |
| pick by hand what to add | 107 cards in 8 areas, each with "when you don't need it" | [catalog/](catalog/README.md) |
| copy ready files | 79 packages, each with a read-me: what it does, where it goes, how to remove it | [pacchetti/](pacchetti/) |
| know what I dropped and why | 46 tools and ideas dropped | [catalog/discarded.md](catalog/discarded.md) |
| a server with OpenClaw | how to choose one, prices read on the official pages, FAQ | [docs/SERVER-AND-OPENCLAW.md](docs/SERVER-AND-OPENCLAW.md) |
| OpenClaw after installing | six steps: security, first agent, channels (WhatsApp, Slack), memory, models and saving money, voice notes | [docs/OPENCLAW-GETTING-STARTED.md](docs/OPENCLAW-GETTING-STARTED.md) |

If you give this repository to an AI assistant, it reads this map and [CLAUDE.md](CLAUDE.md) and tells you what you can do and what would improve your setup first.

![Example of the MAP the onboarding writes: what already works, what you would lose if you lost your computer tomorrow, and the status of the 8 areas with the evidence for each. Fake data.](docs/mappa-esempio.png)

*Example MAP on fake data.*

## Why I'm sharing this

I'm Daniel Martines. I run Fixer Digitale, a small digital studio in Italy, and I'm not a developer by training.
I work with Claude Code every day, together with a small group of agents. I built myself a setup so I don't have to re-explain everything at every session, and a few people asked me how it works.
This is my way of doing it, limits included: it isn't a method and it isn't the only right one. Take what helps you and leave the rest.

Think of it as a piece of my second brain you can borrow. The onboarding guides you one step at a time, at any level: it looks at what you already have, asks when it isn't sure, and shows you every improvement that fits you, in order, with where to start. You decide each one.

## What I dropped

People usually only talk about what works. I also kept a list of what I tried and let go: 46 entries, each with the reason and when it might still suit you. These aren't verdicts: they're choices made for the way I work. Three examples:

- **Agent memory systems (Mem0, Letta and similar).** I dropped them because they add a second source of truth next to my notes, and the real problem turned out to be raw transcripts drowning the good notes in search. They might suit you if you're starting from zero and paying per use is fine with you. [More](catalog/discarded.md#agent-memory-systems-as-an-alternative-to-a-vault-of-notes-mem0-letta-graphiti-cognee-lightrag-claude-mem-and-similar)
- **Trusting a "clean" scan.** I stopped because a scan said "no keys found" after reading zero commits, with the error hidden. A scanner still suits you if you check how many files or commits it actually read. [More](catalog/discarded.md#trusting-a-clean-scan-without-looking-at-what-it-read)
- **Checking chats and channels on a fixed schedule.** I dropped it because I want memory and alerts to start from events, not from a round every few minutes. It might suit you if the service sends no events or one update a day is enough. [More](catalog/discarded.md#checking-chats-and-channels-on-a-fixed-schedule)

[Read everything I dropped](catalog/discarded.md).

## Get started

**What you need.**
- A paid Claude plan: Pro is enough. The free plan doesn't include Claude Code.
- [Claude Code](https://docs.claude.com/en/docs/claude-code/setup) installed, with the login done.
- On Windows, [Git for Windows](https://git-scm.com/downloads/win): Claude Code uses it even if you don't use git yourself.

**Steps.**
1. Inside Claude Code, type:
   ```text
   /plugin marketplace add fixerdigitale/second-brain-kit
   ```
2. Then install the plugin (when it asks, choose the install for you, the user scope):
   ```text
   /plugin install second-brain@second-brain-kit
   ```
3. Close Claude Code and reopen it in **your own** work folder: the folder where you usually work, not the kit's folder and not your whole home folder. From the terminal, go into that folder with `cd` and then type `claude`; in VS Code or the desktop app, choose that folder.
4. Type:
   ```text
   /second-brain:onboarding
   ```
   or, in plain words, "start the onboarding".

**How long it takes.** Install: 2 minutes if you already have Claude Code. First result: 15-25 minutes. Full walk-through: 30-45 minutes, also across several sittings.

In non-interactive mode (`claude -p`), allow `Read` and `Bash(python3:*)`; otherwise the onboarding
cannot read its state or run the kit's checks, and Claude Code will stop those steps.

Tested with Claude Code 2.1.332 on Linux (CI also runs the scripts' tests on macOS and Windows), 27/11/2026. A full session on Mac or Windows is not tried yet: issues welcome.

Other ways in (zip, catalog only) and the details for Mac, Windows and Linux are in [docs/INSTALL.md](docs/INSTALL.md).

## Prompts to paste

Not sure where to start? Paste one of these into Claude Code (or Claude) and let it look at your setup. None of them installs anything without asking you.

**I want my upgrade plan** (nothing to install: it looks at what you already use and adds, never replaces)
```text
Read https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/en/AUDIT.md and follow it: audit my setup and give me my upgrade plan. Don't change anything without asking me.
```

**I don't know where to start**
```text
Read https://github.com/fixerdigitale/second-brain-kit (start from CLAUDE.md), look at my setup and tell me what I should start with, and why. Don't install or change anything without asking me.
```

**I'm starting from scratch** (after installing the plugin, see above)
```text
/second-brain:onboarding
```

**I already have my own setup**
```text
/second-brain:onboarding compare
```
Without the plugin:
```text
Compare my Claude Code setup with the Second Brain Kit catalog (https://github.com/fixerdigitale/second-brain-kit), area by area: what I already have, what I could improve, what I'm missing. Show me the full list, in order, with where to start. "I have it" only with evidence from my files.
```

**I have a specific problem**
```text
I have this problem with Claude Code: <one line>. Is there a Second Brain Kit card that solves it? Also tell me when I wouldn't need it.
```

**I want my first pipeline** (a job I keep redoing, written down once)
```text
/second-brain:crea-pipeline
```
Without the plugin:
```text
Read the Second Brain Kit pipeline guide (https://github.com/fixerdigitale/second-brain-kit/blob/main/pacchetti/skill-pipeline-di-lavoro/GUIDA.md, English summary at the end) and help me turn a job I keep redoing into a pipeline: <which one>. Ask me the questions three at a time, with your suggestion, and show me the whole skill before writing it.
```

**I want a server and a team of agents**
```text
Read the Second Brain Kit server and OpenClaw guide (https://github.com/fixerdigitale/second-brain-kit/blob/main/docs/SERVER-AND-OPENCLAW.md) and the agenti-squadra-per-ruolo package. Ask me three questions about what I want to run, then tell me whether my PC is enough or I need a server, which one, and which agent to start with.
```

**I want one specific package**
```text
Install the <name> package from the Second Brain Kit. First tell me what it does, which files it touches and how to remove it; then one step at a time, with the test written in its read-me.
```

**14 days have passed**
```text
/second-brain:onboarding re-measure
```

**What you dropped and why**
```text
The Second Brain Kit has a list of things tried and dropped. I use <tool>: is it in there? Why was it dropped, and could I still need it?
```

## What's inside

| Part | What it does | Where |
|---|---|---|
| **Onboarding** | First it looks at what you already have, with your permission: names and counts in your personal folders; full read of the Claude folder and the work folder you choose. Then it gives you a first concrete result in 15-25 minutes, a map of your setup and a plan with every improvement that fits, in order. If you already have your own setup, the `compare` mode skips the exercise and compares card by card. After 14 days it takes the same measurements again. | [plugin/second-brain/](plugin/second-brain/) |
| **Catalog** | 107 cards in 8 areas: memory, search, learning, automations, agents, channels, skills, security. I don't use them all the same way: 60 "I use it", 43 "PC version" (adapted from my original, used much less), 4 "proposal" (ideas I don't use this way); the Status column in the catalog says which for each one. Each card covers the problem, how I solved it, why I did it that way, and when you **don't** need it. | [catalog/](catalog/README.md) |
| **Discarded** | 46 tools and ideas I tried or evaluated and then set aside, with the reason and when they might still be useful to you. | [catalog/discarded.md](catalog/discarded.md) |
| **Packages** | Ready-to-copy files for 79 cards: skills, hooks, scripts, note templates. Each one has a LEGGIMI (read-me) explaining what it does, where it goes and how to remove it. | [pacchetti/](pacchetti/) |

**Languages.** Cards: English and Italian. Package read-mes: Italian with an English section. The onboarding speaks English, but the files it writes into your folder (CLAUDE.md block, memory templates), the guides and the script messages are still in Italian. Claude Code reads them fine, and you can ask it to explain or translate any of them as you go.

## Who it's for

- **If you're starting from zero.** The onboarding avoids jargon, asks one question at a time and runs the commands for you. The first result is a real task you do often, done better.
- **If you already have some files and a CLAUDE.md.** It shows you where your setup is leaking (memory, corrections, backups) and suggests the smallest steps to close the gaps.
- **If you already have a vault, your own skills, hooks and agents.** It goes through your setup area by area and talks to you as a peer. Your system is probably better than mine in places: for you the catalog works more as a comparison than as a list of things to install.

### From a personal brain to a team brain

The company brain lives in a company-owned account, private repository, server or shared folder.
Procedures, clients and solutions become shared; personal style and private matters stay with the person.
Every shared note says who can see it, and search applies that boundary.
Test the handover with a second person working for one week from the shared brain alone.
The card and templates are in [The team's brain belongs to the company](catalog/memoria/memoria-brain-di-squadra.md).

It doesn't ask for your level: it reads it from your files, area by area. You can be advanced on memory and at zero on backups, and that's normal.

## Already have a setup? 10 least obvious things

If you already run your own system, these are the things I'd have liked to read earlier. The dropped ones first.

1. **I measured search before changing memory system.** The problem wasn't my notes, it was raw transcripts in the index. [Dropped: agent memory systems](catalog/discarded.md#agent-memory-systems-as-an-alternative-to-a-vault-of-notes-mem0-letta-graphiti-cognee-lightrag-claude-mem-and-similar)
2. **A fast router model didn't make my assistant faster.** The slowness came from the context reloaded every turn. [Dropped: a fast routing model](catalog/discarded.md#a-fast-model-that-routes-requests-before-the-main-assistant)
3. **A deny list can do nothing and say nothing.** On my agents it didn't touch the native tools: I test a block with a fake case first. [Dropped: a deny list in the engine's configuration](catalog/discarded.md#blocking-agents-tools-with-a-deny-list-in-the-engines-configuration)
4. **A "clean" scan can be a scan that read nothing.** I check how many files or commits it read. [Dropped: trusting a clean scan](catalog/discarded.md#trusting-a-clean-scan-without-looking-at-what-it-read)
5. **An AI's free judgment makes a poor alarm.** Red comes from deterministic checks; the AI writes a note to read. [Dropped: AI judgment for red](catalog/discarded.md#letting-an-ais-free-judgment-decide-when-a-check-goes-red)
6. **Corrections with a Why and a How to apply.** With the why, Claude generalizes to cases the rule doesn't name. [Card](catalog/memoria/memoria-feedback-why-how.md)
7. **Rules proposed overnight, made permanent only after my ok.** The machine counts the repeats, I decide what becomes a rule. [Card](catalog/impara/impara-regole-proposte-con-ok.md)
8. **Stable facts and open work in two separate files.** SISTEMA.md is corrected in place, HANDOFF.md holds only open work. [Card](catalog/memoria/memoria-handoff-e-sistema.md)
9. **An inventory of what's really there.** Claude reads it before saying "I don't have it" or rebuilding a tool. [Card](catalog/ricerca/ricerca-inventario-notturno.md)
10. **A restore test, not just a backup.** I reopen the copy in a separate folder once a month. [Card](catalog/sicurezza/sicurezza-prova-ripristino.md)

## My day with AI

How these pieces work together, from the morning brief to the overnight work: [My day with AI](catalog/canali/canali-giornata-con-ai.md).
I run a lot of this on a server. All of it can also run on a PC: the difference is that a PC isn't always on, and a server is. Each card says where it runs.
How I choose a server, what OpenClaw is, and the FAQ (pipelines, skills, alternatives): [Server and OpenClaw](docs/SERVER-AND-OPENCLAW.md). After installing, the six steps I would set it up with again: [OpenClaw: where to start](docs/OPENCLAW-GETTING-STARTED.md). The agent team I use, with their skills and without my data: [agenti-squadra-per-ruolo](pacchetti/agenti-squadra-per-ruolo/LEGGIMI.md). Repeating jobs as pipelines: [the guide](pacchetti/skill-pipeline-di-lavoro/GUIDA.md).

![The second brain loop: capture, organize, find, use, learn, around a memory made of notes](docs/loop.svg)

## Safety

The onboarding works read-only until you say yes. In particular, it never does any of these things on its own:

- read outside the folders you've allowed, or open your browser, email or chats;
- print, copy or store in memory the values of passwords, keys and tokens;
- write, move, rename or delete without a yes for each item (it makes a dated copy first, and instead of deleting it moves things to `_da-cancellare/`, "to delete");
- push, create repositories or share anything;
- install skills, MCP servers or plugins from outside without a check and a yes;
- turn on hooks, broad permissions or auto mode without explaining what they do;
- send anything outside on its own: no telemetry, and the map and the plan stay in your work folder (if that folder is synced online, it tells you first).

What the onboarding reads, folder names included, goes through Claude like any conversation: your Anthropic account's privacy applies. The kit adds no other sends.

Only the first look is technically read-only; the rest relies on Claude following the rules and on your permission prompts: keep them on.

Never paste passwords or keys into the chat, not even here.

## Honest limits

- It's one person's setup, shaped by my work (a small digital studio) and my subscriptions (Claude Max and ChatGPT). Some choices only make sense there.
- Cards marked "server" describe how I do it: on a PC they need adapting, and some have no package.
- The PC versions are adaptations of my originals: I've used them for much less time.
- I tested the packages one by one on Linux, in a fake user folder: installed, tried, removed. Not on Windows or Mac: the scripts are written to run there too, but a real test is missing. The ones that talk to outside services (Google, Slack, ChatGPT…) were tested up to the call, not with your account. Results are in [`docs/PROVA-PACCHETTI.md`](docs/PROVA-PACCHETTI.md) (Italian).
- Claude Code changes often. Some commands or settings may already be different by the time you read this.
- The block the kit offers to add to your `CLAUDE.md` is long (about 970 words), in Italian only, and assumes you work with several clients. It asks before adding it: read [`CLAUDE-blocco.md`](plugin/second-brain/modelli/CLAUDE-blocco.md) first and keep only the parts that fit you. Splitting it into modules is next on my list.
- Everything was written in Italian first; the English version is a translation.
- This isn't professional advice: on backups, permissions and other people's data, you decide, with your own judgment.

## Contributing

I maintain it on my own, in my spare time.
What I'd most like to hear is what didn't work for you: open an issue with your operating system, your Claude Code version and what happened. Don't paste keys or whole logs: the lines around the error are enough.
If you have a better way to do something that's in the catalog, a pull request with a new card or a fix is welcome. Keep the same structure as the other cards, including the "Quando non ti serve" ("When you don't need it") section, and no names of people, clients or real data.
For a security problem, please don't open a public issue: see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Daniel Martines / Fixer Digitale, except `pacchetti/skill-pagine-legali/pagine-legali/` (Apache 2.0, see LICENSE and NOTICE in that folder). Use it, change it, pass it on: if it helped you, I'd be glad to hear about it.
