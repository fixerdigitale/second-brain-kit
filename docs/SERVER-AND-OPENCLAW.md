# Server and OpenClaw

🇮🇹 [Italiano](SERVER-E-OPENCLAW.md)

This page is how I think about two things: when you need a server, and what OpenClaw is. These are options, not instructions: take what fits you.

## Contents

- [In one line](#in-one-line)
- [The server: where and what to buy](#the-server-where-and-what-to-buy)
- [OpenClaw from scratch](#openclaw-from-scratch)
- [FAQ](#faq)
- [Sources](#sources)

---

## In one line

In my experience most people should start on their own PC with Claude Code: nothing to maintain, and you already get most of the kit there. A server is for when you want **agents that work while your PC is off**, that **answer from WhatsApp or Slack**, or that run **night jobs**. If you don't need that, you can skip this page.

---

## The server: where and what to buy

### How to choose

Prices change and age fast: further down there's a table with the date I read them, but first come the questions I ask myself.

| What to look at | Why, in my experience |
|---|---|
| **RAM** | The limit you feel first: agents, Docker and Whisper all use it. Better to have extra. |
| **Dedicated or shared vCPU** | With shared vCPUs, performance wobbles when neighbours are busy. Fine for agents that mostly wait; for local transcription I prefer dedicated. |
| **CPU with AVX2** | Needed if you want fast local Whisper on CPU: the library underneath (CTranslate2) uses those instructions (not verified on a source: check its docs). Check with `lscpu \| grep -o avx2`. |
| **NVMe disk size** | Sessions, logs, Docker images and models grow. Start generous: growing later is often a hassle. |
| **Location in the EU** | If you handle personal data, an EU location makes the GDPR conversation simpler. It doesn't settle it on its own. |
| **Snapshots and backup** | Servers break, or you break them. A paid snapshot is cheap next to rebuilding everything. |
| **IPv4** | Some plans are IPv6-only or charge for IPv4 separately. Check it if you need to reach the server from networks without IPv6. |
| **Monthly or hourly billing** | Hourly lets you try and throw away. Monthly is cheaper if you keep it. |
| **Plan sold out** | Some cheap plans show as "unavailable" for weeks. Check availability before you fall for one, and have a second option. |

### How big, in three rows

These are my own estimates: measure on your workload.

| Use | RAM | vCPU | Disk | Why |
|---|---|---|---|---|
| Agents only (gateway + a few agents, models via subscription) | 4-8 GB | 2-4 | 40-80 GB | The gateway is a light Node process; the heavy lifting is done by the model, which runs elsewhere. |
| Agents + Docker + a few services | 8-16 GB | 4-8 | 160-320 GB | Containers and their data are what fills memory and disk. |
| Agents + local Whisper | 16-24 GB | 8-12, dedicated, with AVX2 | 320 GB and up | On my server, CPU transcription is the load that keeps the cores busiest. |

OpenClaw's own docs say, for building from source on a VPS, "at least 6 GB RAM"; below that they suggest the pre-built image ([Hetzner guide](https://docs.openclaw.ai/install/hetzner)).

### My server, as an example

As of December 2026: 12 vCPU AMD EPYC Milan with AVX2, 23 GB RAM, 698 GB disk, 77% used. It runs the agents gateway, about a dozen agents, several Docker containers and local Whisper. This isn't a buying recommendation: it's what things look like once they pile up. The disk filled faster than I expected.

### Where to buy

What I know or could verify, no rankings.

| Provider | What it offers | Note |
|---|---|---|
| [Hetzner](https://www.hetzner.com/cloud/) | Cloud (CPX for shared vCPUs, CCX for dedicated) and the [Server Auction](https://www.hetzner.com/sb/) for used dedicated servers | OpenClaw has [a dedicated guide](https://docs.openclaw.ai/install/hetzner). |
| [Netcup](https://www.netcup.com/) | VPS and dedicated servers, Germany | Price in the table below; the rest I haven't verified in detail. |
| [OVHcloud](https://www.ovhcloud.com/) | VPS and dedicated, EU locations | Price in the table below; the rest I haven't verified in detail. |
| [Contabo](https://contabo.com/) | VPS with a lot of RAM per euro | Price in the table below; the rest I haven't verified in detail. |

**Prices, read on the official pages on 5 December 2026** (per month, VAT excluded; they change often: open the pages again before deciding).

| Plan | CPU and RAM | Price | Note |
|---|---|---|---|
| [Hetzner CX43](https://www.hetzner.com/cloud/cost-optimized) | 8 shared vCPU, 16 GB | €16.49 | The whole CX line was marked "unavailable" |
| [Hetzner CPX42](https://www.hetzner.com/cloud/regular-performance) | 8 shared AMD vCPU, 16 GB | €59.49 | Available |
| [Hetzner CCX33](https://www.hetzner.com/cloud/general-purpose) | 8 dedicated vCPU, 32 GB | €117.99 | Available |
| [Hetzner AX42](https://www.hetzner.com/dedicated-rootserver/ax42/) | dedicated server, 8 cores, 64 GB ECC, 2 × 512 GB NVMe | €99.00 + €49 setup | |
| [Netcup RS 2000](https://www.netcup.com/) | 8 dedicated cores, 16 GB, 256 GB NVMe | about €34 | With a 12-month contract; the net figure is my estimate from the VAT-inclusive price |
| [OVHcloud VPS-4](https://www.ovhcloud.com/en/vps/) | 8 vCores, 24 GB, 200 GB NVMe | €19.96 | Daily backup included; doesn't say whether the vCores are dedicated |
| [Contabo Cloud VPS 8](https://contabo.com/en/vps/) | 8 vCPU, 24 GB | €11.20 | Price with a 24-month commitment; the page showed different prices on each visit |

For comparison, my server has 12 AMD EPYC Milan vCPU (with AVX2) and 23 GB of RAM. The price gap between shared and dedicated vCPU is large: shared ones are often enough for agents, dedicated ones make a difference if you transcribe a lot locally.

### Home computer or rented server

| | Home computer | Rented server |
|---|---|---|
| Always on | Only if you never turn it off or let it sleep | Yes, normally |
| Electricity | You pay | Included |
| Public IP | Usually dynamic, behind a router | Fixed |
| Security | Inside your home network, next to your other devices | Isolated, but exposed to the internet: needs hardening |
| Backups | Up to you | Provider snapshots, plus your own |
| Noise | Yes | No |

To try OpenClaw, a PC or mini PC that stays on is enough, in my view. A rented server makes sense when you don't want it to depend on your home.

### Local Whisper

**Why local.** Free and private: client audio never leaves the server. Paid APIs charge per minute and your audio goes to a third party.

**What I use.** [faster-whisper](https://github.com/SYSTRAN/faster-whisper), model `large-v3-turbo`, on CPU, `compute_type="int8"`.

```bash
# 1. convert to 16 kHz mono WAV
ffmpeg -i audio.m4a -vn -ac 1 -ar 16000 audio.wav

# 2. transcribe (Python with faster-whisper installed)
python - <<'PY'
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, _ = m.transcribe("audio.wav", vad_filter=True)  # add language="en" if you know it
print("\n".join(s.text.strip() for s in segs))
PY
```

**How fast is it?** I have no reliable source to quote, and it depends on the CPU. Run a 1-minute file on your own server, time it, and scale up.

---

## OpenClaw from scratch

### What it is

OpenClaw is a **personal agent gateway**, open source under the MIT licence. As its [documentation](https://docs.openclaw.ai) puts it: one process that you keep running on your computer or a server and that connects chat apps (WhatsApp, Telegram, Slack, Discord, Signal and others, through plugins) to agents. You choose the models.

### How it works, simply

```text
Chat apps  ->  Gateway (always on)  ->  Agent
(WhatsApp,      |                       with its own workspace, skills,
 Slack...)      |                       model and permissions
                +-> scheduled jobs, web UI, CLI
```

- **Gateway.** The process that stays on and routes messages.
- **Channels.** Where people write to you from: WhatsApp, Slack, Telegram and so on.
- **Agent.** A role with its own working folder (workspace): files such as `AGENTS.md`, `SOUL.md`, `USER.md` for instructions and character, its own skills, model and tool permissions ([multi-agent](https://docs.openclaw.ai/concepts/multi-agent)).
- **Scheduled jobs.** The built-in scheduler wakes the agent at the right time ([automations](https://docs.openclaw.ai/automation)).

**How it maps to the kit's ideas.**

| Kit idea | In OpenClaw |
|---|---|
| An agent is a role with tools | An agent with its own workspace, skills, model and permissions |
| Director and specialists | A main agent that routes, specialists behind it, wired with *bindings* |
| Brief, work, check, a person's ok | You build it with instructions and reviewers: the software gives you the parts, not the process |

For an example of a team by role see [A team of agents by role](../catalog/agenti/agenti-squadra-per-ruolo.md); the ready files (agents for OpenClaw and for Claude Code, with their skills) are in the [package](../pacchetti/agenti-squadra-per-ruolo/LEGGIMI.md).

### Installing: on your computer or on a server

Same path; only where it runs changes. From the [getting-started guide](https://docs.openclaw.ai/start/getting-started):

1. **Node.js.** You need Node 24.16 or newer, or 26.1 or newer; 26 is the recommended one. Node 22, 23 and 25 are unsupported ([Node page](https://docs.openclaw.ai/install/node)). Check with `node --version`.
2. **Install.** On macOS and Linux: `curl -fsSL https://openclaw.ai/install.sh | bash`. On Windows there's a PowerShell installer and an app. As with any script downloaded from the internet, read it first.
3. **Onboarding.** Starts by itself after install; re-run with `openclaw onboard`. It can reuse an existing Claude Code or Codex login, or an API key.
4. **Background service.** `openclaw gateway install`, then `openclaw gateway status`. The gateway listens on port 18789 by default.
5. **Open the dashboard.** `openclaw dashboard`.

On a VPS, the [Linux server page](https://docs.openclaw.ai/vps) and the [Hetzner guide](https://docs.openclaw.ai/install/hetzner) cover firewall, access and Docker. For the details of each step, the official docs are more current than this page.

**After installing:** the six steps I would set it up with again (security, first agent, channels, memory, models and saving money, voice notes) are in [OpenClaw: where to start](OPENCLAW-GETTING-STARTED.md).

### Security, short

The rules below come from the OpenClaw documentation (version 2026.9, December 2026), except where I say it's a habit of mine.

- **Never expose the gateway port to the internet.** The default is local-only (loopback); the VPS guide suggests reaching it through an SSH tunnel or Tailscale and not opening port 18789 in the firewall ([Linux server](https://docs.openclaw.ai/vps), [Hetzner](https://docs.openclaw.ai/install/hetzner)).
- **Audit your setup:** `openclaw security audit` tells you if you've drifted from the safe defaults ([Security](https://docs.openclaw.ai/gateway/security)).
- **Third-party skills are code.** The docs call them "untrusted code": read them before enabling ([Skills](https://docs.openclaw.ai/tools/skills)). I also run them through a scanner before installing.
- **Pairing and allowlists.** With the `pairing` policy, someone you don't know gets a code and their message is **not processed** until you approve; the code expires after an hour ([Pairing](https://docs.openclaw.ai/channels/pairing)).
- **Keys in one place, never in chat.** One secrets file, never pasted into a conversation: it would end up in transcripts. The docs warn that plaintext credentials stay readable by the agent if they sit in files it can open, and offer *SecretRefs* to avoid that ([Secrets](https://docs.openclaw.ai/gateway/secrets)).
- **One trust boundary per gateway.** OpenClaw isn't meant for users who distrust each other on the same gateway: use separate gateways and credentials ([Security](https://docs.openclaw.ai/gateway/security)).

### The name

For curiosity: the docs' "lore" page says the project was first Clawd/Clawdbot, then Moltbot (27 January 2026) and finally OpenClaw (30 January 2026), after Anthropic asked for a name change over trademark ([lore](https://docs.openclaw.ai/start/lore)). It's the only source I have: I report it as the project tells it.

---

## FAQ

### What is a pipeline?

The recipe of a job that repeats: the steps, who does them, the checks, and the points where a person's ok is needed. For example "from a call to a report": transcribe, extract, write, review, show a person, deliver. Writing it down saves you re-explaining it each time.

### How do I create one?

The kit has the package [`pacchetti/skill-pipeline-di-lavoro/`](../pacchetti/skill-pipeline-di-lavoro/) and the plugin skill `/second-brain:crea-pipeline`, which guides you through writing one for a job of yours. I don't describe their internals here: read their README.

### What's the difference between a pipeline and a skill?

A **pipeline** is the recipe of the job: steps, who, checks, where an ok is needed. A **skill** is the file Claude loads when needed. In this kit a pipeline that works becomes a skill: first you try it by hand, then you write it down.

### What is OpenClaw and how does it work?

An always-on open-source (MIT) gateway that connects your chat apps to agents, each with its own workspace, model and permissions, plus scheduled jobs. See [OpenClaw from scratch](#openclaw-from-scratch).

### Why OpenClaw and not Hermes or others?

I compare only what I could verify, and always from my point of view.

| Tool | In short | What it's good at |
|---|---|---|
| **OpenClaw** | Multi-channel, multi-agent gateway, MIT | Many channels (WhatsApp, Slack…), several agents with different models and permissions, always on |
| **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** (Nous Research) | MIT open-source agent that, per the project, creates and improves skills from experience | Learning from use, and memory. Also reachable from Telegram. I read its features only from mirrors and summaries, not the official site (not verified) |
| **[NanoClaw](https://github.com/qwibitai/nanoclaw)** | Lightweight assistant where each agent runs in its own container | Isolation: a single Node process, agents in containers. Details not verified on the official repo |
| **Claude Code alone** | Subagents, hooks, scheduled tasks | Zero maintenance, great on a PC. Not built to answer from WhatsApp with the PC off |
| **[n8n](https://n8n.io/)** | Workflows | Deterministic flows between services. Workflows, not agents that decide |

OpenClaw's docs have a [comparison with Hermes](https://docs.openclaw.ai/start/why-openclaw) and a page on [migrating from Hermes](https://docs.openclaw.ai/install/migrating-hermes): written by the project itself, so read it as such.

**My reasons for OpenClaw:** many channels (WhatsApp, Slack), several agents with their own model and permissions, always on, MIT licence.

**The cost I pay:** maintenance. Updates can break things: in December 2026, on my server, an update required moving to Node 24 and a state migration. If you don't need those advantages, a simpler tool is the right choice.

### Do I really need a server?

Probably not at the start. With Claude Code on your PC you have subagents, hooks and scheduled runs. A server is for work while the PC is off and for answering from chat. A home mini PC that stays on is a middle road.

### How much does it cost?

In my setup: the model subscriptions (Claude and ChatGPT) plus the server. I don't use pay-per-use APIs by default. The server and the maintenance time are the real costs; provider prices are to be checked on their sites.

### What else is out there?

- [OpenClaw](https://docs.openclaw.ai): multi-channel gateway, MIT.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent): agent that learns from sessions.
- [NanoClaw](https://github.com/qwibitai/nanoclaw): agents in containers.
- [Claude Code](https://code.claude.com/docs): subagents, hooks and scheduled tasks.
- [n8n](https://n8n.io/): workflow automation.

---

## Sources

OpenClaw documentation (installed version 2026.9.33, pages read from the package and matching docs.openclaw.ai):

- [Home](https://docs.openclaw.ai): gateway, channels, MIT licence, Node requirements.
- [Getting started](https://docs.openclaw.ai/start/getting-started), [Node](https://docs.openclaw.ai/install/node): Node 24.16+ or 26.1+, install commands.
- [Linux server](https://docs.openclaw.ai/vps), [Hetzner](https://docs.openclaw.ai/install/hetzner): firewall, tunnel, 6 GB RAM.
- [Security](https://docs.openclaw.ai/gateway/security), [Pairing](https://docs.openclaw.ai/channels/pairing), [Skills](https://docs.openclaw.ai/tools/skills), [Secrets](https://docs.openclaw.ai/gateway/secrets).
- [Multi-agent](https://docs.openclaw.ai/concepts/multi-agent), [Automations](https://docs.openclaw.ai/automation), [Lore](https://docs.openclaw.ai/start/lore), [Why OpenClaw](https://docs.openclaw.ai/start/why-openclaw), [Migrating from Hermes](https://docs.openclaw.ai/install/migrating-hermes).

Other sources: [faster-whisper](https://github.com/SYSTRAN/faster-whisper); [Hermes Agent](https://github.com/NousResearch/hermes-agent) and [NanoClaw](https://github.com/qwibitai/nanoclaw) (descriptions from search results, mostly mirrors and summaries); the Hetzner articles cited above.

**Not verified:**
- Prices: read on 5 December 2026, they may have changed. Netcup's net price is estimated; Contabo's prices changed between visits.
- Netcup, OVHcloud, Contabo: only prices checked, not quality or support.
- AVX2 being required by CTranslate2 for fast CPU inference.
- Whisper speed on CPU (no reliable source: measure it yourself).
- Hermes Agent and NanoClaw details from their official sites.
- The comparison with Claude Code and n8n is my general knowledge, not a page read today.
