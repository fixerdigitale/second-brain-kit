---
componente: "12"
slug: server-e-servizi
titolo: "Servers and always-on services"
gradino: "6 · Always on"
---

# 12 · Servers and always-on services

🇮🇹 [Italiano](../../componenti/12-server-e-servizi.md)

**In one line.** Adds an always-on service only when the PC is not enough,
without replacing the servers, NAS, containers or managed services you already use.

## What it is for

A **VPS** is a virtual computer rented in a data center and reachable over the network.
A **NAS** is a device that stays on at home or in the office and keeps files and can run services.
**Docker** starts isolated applications in containers with declared dependencies.
An always-on service keeps agents, search, backups and alerts running even when the PC is off.

## Signs you have it

Ask whether a server exists and which services are expected.

- **Mac and Linux.** In `~/.ssh/config` look only at the `Host` lines, with the method in
  [AUDIT.md](../AUDIT.md); don't open keys or other values.
- **Windows.** Ask for the names of the connections and managed services.
- If Docker is already there: `docker ps`; report only names and images.
- Don't open SSH keys, secrets files, full configurations or personal logs.

| Level | Criterion |
|---|---|
| 0 | nothing |
| 1 | a server used by hand |
| 2 | services that run on their own (assistant, search, backup) |
| 3 | 2 plus health checks and scheduled updates |

## Prerequisites

- Backup, secrets and permissions: [10 · Security and backup](10-sicurezza-e-backup.md).
- Context and procedures: [01 · Context](01-contesto.md) and [05 · Skills](05-skill-e-pipeline.md).
- Ability to use SSH, or a person who manages the server.
- A real need to work while the PC is off.

## When you don't need it

- Almost everyone can start from their own PC.
- A server is not needed if the computer is on when you need it.
- Chat channels are not needed if you work well from the editor.
- A team of agents is not needed without defined pipelines and responsibilities.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| A VPS used by hand | A single user service, a backup and a health check | provider and server |
| A NAS or an always-on PC | A separate service and a copy outside the device | hardware and shares |
| Docker | A healthcheck and a copy of the persistent data | containers and images |
| OpenClaw | Keep yours; add only a requested role or channel | gateway, agents and channels |
| Managed services | Keep yours if it offers reliable backups and alerts | account and configuration |
| n8n or Make | Keep them for deterministic flows | workflows and credentials |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: choose where it runs.**

1. Open the [server guide](../../../docs/SERVER-AND-OPENCLAW.md).
2. Write down the need that requires the PC to be off and compare the options in the guide.
3. Show `<project>/PIANO-SERVIZIO.md` with service, data, backup, check and way back.
4. If it exists, create `PIANO-SERVIZIO.md.bak-YYYYMMDD`, show the difference and wait for the yes.

**Step 2: health check (20 minutes).**

5. Open the [checks LEGGIMI](../../../pacchetti/sicurezza-controlli-salute/LEGGIMI.md).
6. Show `<strumenti>/controlli-salute/controlli.py`, `controlli.json`,
   `~/.controlli-salute/` and the scheduler.
7. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
8. Test with `--prova` and the broken/restored case in the LEGGIMI.

**Step 3: controlled updates (10 minutes to set up).**

9. Open the [updates LEGGIMI](../../../pacchetti/sicurezza-aggiornamenti-mensili/LEGGIMI.md).
10. Show `controlla_aggiornamenti.py`, the notes folder,
    `~/.controllo-aggiornamenti/ultimo.md` and the scheduler.
11. Create dated copies, show the differences and wait for the yes.
12. Test read-only; the check must not update the programs.

## Test

- The chosen service must answer the test request described in the guide.
- Stop the test service: the check must switch to ROTTO (broken); restart it and it must go back to OK.
- The test copy must be possible to open outside the server.
- The updates check must write the note without changing the installed files.

## How to go back

- Switch off only the service, check or channel you added.
- Restore the dated copies of the configurations.
- Revoke the pairing and permissions created for the test.
- Previous servers, NAS, Docker, OpenClaw and managed services stay usable.

## Kit cards and packages

- [Server and services guide](../../../docs/SERVER-AND-OPENCLAW.md)
- [Health checks](../../../catalog/sicurezza/sicurezza-controlli-salute.md) · [package](../../../pacchetti/sicurezza-controlli-salute/LEGGIMI.md)
- [Monthly updates](../../../catalog/sicurezza/sicurezza-aggiornamenti-mensili.md) · [package](../../../pacchetti/sicurezza-aggiornamenti-mensili/LEGGIMI.md)
