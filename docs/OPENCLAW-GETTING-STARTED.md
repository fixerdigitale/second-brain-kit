# OpenClaw: where to start

🇮🇹 [Italiano](OPENCLAW-COME-INIZIARE.md)

This page comes **after** installation. What OpenClaw is, which server to pick and how to install it are in [Server and OpenClaw](SERVER-AND-OPENCLAW.md). Here are the six steps I would take again, in the order I would take them, with how I set each one up and what I dropped along the way.

These are options, not instructions: take what fits you. Commands are the ones in `openclaw --help` for version 2026.9 (December 2026); if yours differs, the [official documentation](https://docs.openclaw.ai) wins, and it is more current than this page.

## The six steps

| # | Step | Done when |
|---|---|---|
| 1 | [Get the house ready](#1-get-the-house-ready) | agents run under their own user, keys live in one file, `openclaw security audit` reports nothing serious |
| 2 | [One agent, then the team](#2-one-agent-then-the-team) | the main agent answers; you add a specialist only when a job repeats |
| 3 | [A channel to talk to it](#3-a-channel-to-talk-to-it) | you message it from your phone and it answers only people you approved |
| 4 | [Memory](#4-memory) | something said today is found again in a month, and a correction reaches the right agent |
| 5 | [Models and saving money](#5-models-and-saving-money) | every agent has the model that fits its job, and no work goes through a pay-per-use API without you knowing |
| 6 | [Voice notes and transcripts](#6-voice-notes-and-transcripts) | a voice note becomes text on your server, with no paid credits |

At the end: [After the six steps](#after-the-six-steps) (scheduled jobs and upkeep) and [a prompt to let your AI guide you](#let-your-ai-guide-you).

---

## 1. Get the house ready

Before giving tools to an agent, decide what it can touch.

- **A system user just for the agents**, with few permissions. If an agent gets something wrong, it does so inside its own house: [card](../catalog/sicurezza/sicurezza-utente-separato-agenti.md).
- **Keys in one file**, loaded only when needed, never pasted into a chat: [card](../catalog/sicurezza/sicurezza-segreti-file-unico.md) and [package](../pacchetti/sicurezza-segreti-file-unico/). OpenClaw also has *SecretRefs* so keys don't sit in files the agent can read ([Secrets](https://docs.openclaw.ai/gateway/secrets)).
- **A dated copy of the configuration** before every change to `~/.openclaw/openclaw.json`: [card](../catalog/sicurezza/sicurezza-copie-datate.md). OpenClaw also has `openclaw backup` for full archives.
- **The security check**: `openclaw security audit`. And `openclaw doctor` when something is off.
- **The gateway port stays closed to the internet**: reach it through an SSH tunnel or Tailscale ([Linux server](https://docs.openclaw.ai/vps)).

## 2. One agent, then the team

Start with **one main agent**: the one you talk to and that hands work out. `openclaw onboard` creates it; `openclaw agents list` shows what you have.

Each agent has a working folder (workspace) with a few text files: `AGENTS.md` (how it works), `SOUL.md` (character and limits), `USER.md` (who you are). Keep them short and true: they are the first thing it reads.

I add a new specialist **only when a job repeats** and has a craft of its own (copy, pages, code, servers). `openclaw agents add` creates it, `openclaw agents bind` decides which messages reach it ([multi-agent](https://docs.openclaw.ai/concepts/multi-agent)).

**How I set it up.** A main agent that talks to me and hands work out, and specialists by role, not by person. The rule that matters most: **whoever builds something doesn't approve it**; another agent reviews it. The full team, with instructions, skills and an example configuration without my data, is in the [agenti-squadra-per-ruolo](../pacchetti/agenti-squadra-per-ruolo/LEGGIMI.md) package. The routing idea is in [Direction and routing](../catalog/agenti/agenti-regia-e-smistamento.md) and the reviewer one in [A fresh-eyed reviewer](../catalog/agenti/agenti-revisore-prima-di-mandare.md).

## 3. A channel to talk to it

A channel is where you write from: WhatsApp, Slack, Telegram, Discord and others.

- `openclaw channels list --all` shows what is available.
- `openclaw channels add` opens the guided setup.
- `openclaw channels status --probe` checks they are really connected.

**Who can write to it.** By default, someone unknown gets a code and their message isn't processed until you approve it (`openclaw pairing`, [Pairing](https://docs.openclaw.ai/channels/pairing)). To keep it fully closed there is the list of allowed senders, `allowFrom`, and `groupAllowFrom` for groups ([access control](https://docs.openclaw.ai/gateway/security/access-control)). I keep the lists closed: it answers only the people I wrote down.

**WhatsApp: the two routes I tried.**

| Route | When it makes sense | What to know |
|---|---|---|
| OpenClaw's WhatsApp channel ([page](https://docs.openclaw.ai/channels/whatsapp)) | you use only OpenClaw and want the simplest route | it's what I used at first |
| My own bridge on **OpenWA**, passing messages to Claude Code | you use Claude Code as the center of everything and want to talk to it from WhatsApp | it's what I use today; I describe it in [WhatsApp with my assistant](../catalog/canali/canali-whatsapp-assistente.md), and why I left the first route is in [discarded](../catalog/discarded.md#the-agent-engines-built-in-whatsapp-channel) |

Either way, WhatsApp goes through **unofficial** tools: the number can get banned. That's why I use a **dedicated number**, never my personal one. OpenWA is third-party software: get it from the source and check it before installing ([card](../catalog/sicurezza/sicurezza-scan-prima-di-installare.md)). If you want zero ban risk, Telegram has an official bot API.

**Slack.** I use it for teamwork. One lesson: follow it **by events**, not by checking every few minutes, and with a single connection per app ([Slack and WhatsApp by events](../catalog/canali/canali-slack-tempo-reale.md)).

## 4. Memory

Without memory every conversation starts from zero. The memory that works for me has three layers.

1. **The agent's files**, always read: `AGENTS.md`, `SOUL.md`, `USER.md`, and `MEMORY.md` for what it must keep in mind. `openclaw memory promote` suggests what to move there from conversations.
2. **An archive of Markdown notes** (a *vault*, which Obsidian can also open), with fixed folders for clients, projects and resources. In OpenClaw I connect it with the [memory-wiki](https://docs.openclaw.ai/plugins/memory-wiki) plugin and search it by meaning: `openclaw memory search "…"`, and `openclaw memory status` for the index. If two agents must not see the same things, each can have its own vault ([per-agent vaults](https://docs.openclaw.ai/concepts/multi-agent)).
3. **The history**, not read every time but searched when needed.

The ideas holding it together, each with its card:

- [Memory in levels](../catalog/memoria/memoria-a-livelli.md): what is always read, what is searched, what is archived.
- [Facts in the vault, corrections in memory](../catalog/memoria/memoria-fatti-vs-correzioni.md): a fact about a client and a "don't do it that way again" go in different places.
- [The archivist carries corrections to the agents](../catalog/memoria/memoria-archivista-correzioni-agli-agenti.md): at night, a correction you give one agent also reaches the others that need it.
- [Vault with labels at birth](../catalog/memoria/memoria-vault-etichette-alla-nascita.md) and [HANDOFF and SISTEMA](../catalog/memoria/memoria-handoff-e-sistema.md): how I keep clients and long jobs in order.
- [Search filtered by person](../catalog/ricerca/ricerca-filtrata-per-persona.md): a collaborator sees only the part of memory that concerns them.

**Claude Code and OpenClaw on the same memory.** I use Claude Code as the director and OpenClaw for the always-on agents. `openclaw mcp` connects the two: from Claude Code I see the agents' sessions and search the same memory ([mcp](https://docs.openclaw.ai/cli/mcp)). That way I don't keep two memories that contradict each other.

## 5. Models and saving money

This is where you really spend or save.

**How I set it up.**

- **Subscriptions, not pay-per-use APIs.** Claude and ChatGPT on subscription; OpenClaw's onboarding can reuse an existing Claude Code or Codex login. Pay-per-use APIs stay only as the last fallback.
- **The right model for the job**, not the strongest for everyone. In my team:
  - the main agent and sales copy on the strongest model;
  - most specialists on the mid model;
  - the curator that reads and flags on the smallest model;
  - whoever builds long pages and code on ChatGPT (Codex), so the second subscription gets used too.
  The default for new agents is the smallest model: if an agent needs more, I raise it. Commands: `openclaw models status`, `openclaw models set`.
- **Fallbacks**: if a model doesn't answer or the plan is at its limit, the next one on the list takes over (`openclaw models fallbacks`, [failover](https://docs.openclaw.ai/concepts/model-failover)). I put another model from the same subscription first, and a pay-per-use one only at the bottom.
- **A list of allowed models** in the agents' configuration, so nobody picks an expensive model by mistake ([agent configuration](https://docs.openclaw.ai/gateway/config-agents)).
- **Lean context**: pruning old tool results (`contextPruning`, mode `cache-ttl`) keeps short what the model rereads every turn ([session pruning](https://docs.openclaw.ai/concepts/session-pruning)).

The same ideas, on the Claude Code side:

- [Executor and builder](../catalog/agenti/agenti-esecutore-costruttore.md): two cheap sub-agents for mechanical work.
- [Claude decides, ChatGPT runs the long jobs](../catalog/agenti/agenti-lavori-lunghi-codex.md).
- [Usage traffic light](../catalog/automazioni/automazioni-semaforo-consumi.md): long jobs stop on their own when the plan is nearly used up.

## 6. Voice notes and transcripts

A WhatsApp voice note, a recorded call, a video: I transcribe them **on the server**, with local Whisper. No paid credits, and the audio never leaves the machine.

- How, and what server it needs: [Local Whisper](SERVER-AND-OPENCLAW.md#local-whisper).
- The ready script: [ricerca-trascrizioni-locali](../pacchetti/ricerca-trascrizioni-locali/LEGGIMI.md).
- From chats and voice notes to the vault: [facts from chats and voice notes](../catalog/memoria/memoria-fatti-da-chat-e-vocali.md).

---

## After the six steps

- **Scheduled jobs.** `openclaw cron list` and `openclaw cron add` wake an agent at the right time ([automation](https://docs.openclaw.ai/automation)). The first ones I would add: the [morning brief](../catalog/canali/canali-brief-mattino.md) and the [night work to review in the morning](../catalog/canali/canali-lavoro-notte.md).
- **Upkeep.** `openclaw status` and `openclaw doctor` for health; the [weekly read-only sysadmin](../catalog/agenti/agenti-sistemista-settimanale.md); [never-automatic updates](../catalog/sicurezza/sicurezza-aggiornamenti-mensili.md); the [nightly backup](../catalog/sicurezza/sicurezza-backup-notturno.md) and the [restore test](../catalog/sicurezza/sicurezza-prova-ripristino.md).
- **My day, to picture the result:** [My day with AI](../catalog/canali/canali-giornata-con-ai.md).

## Let your AI guide you

Paste this into your AI (Claude Code, or OpenClaw's main agent):

```text
Read the "OpenClaw: where to start" guide in the Second Brain Kit (https://github.com/fixerdigitale/second-brain-kit/blob/main/docs/OPENCLAW-GETTING-STARTED.md). Look at what I already have: agents (openclaw agents list), channels (openclaw channels status), memory (openclaw memory status), models (openclaw models status). Tell me which of the six steps I'm at, what's missing to close it and the next thing to do, in five lines. Don't change anything without my yes.
```
