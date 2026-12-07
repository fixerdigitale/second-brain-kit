# OpenClaw: da dove cominciare

🇬🇧 [English](OPENCLAW-GETTING-STARTED.md)

Questa pagina viene **dopo** l'installazione. Che cos'è OpenClaw, quale server prendere e come si installa sono in [Server e OpenClaw](SERVER-E-OPENCLAW.md). Qui ci sono le sei tappe che rifarei, nell'ordine in cui le rifarei, con come le ho impostate io e cosa ho lasciato per strada.

Sono opzioni, non istruzioni: prendi quello che ti somiglia. I comandi sono quelli di `openclaw --help` nella versione 2026.9 (dicembre 2026); se la tua è diversa, vale la [documentazione ufficiale](https://docs.openclaw.ai), che è più aggiornata di questa pagina.

## Le sei tappe

| # | Tappa | Fatto quando |
|---|---|---|
| 1 | [Prepara la casa](#1-prepara-la-casa) | gli agenti girano con un utente loro, le chiavi stanno in un file solo, `openclaw security audit` non segnala niente di grave |
| 2 | [Un agente, poi la squadra](#2-un-agente-poi-la-squadra) | l'agente principale risponde; aggiungi uno specialista solo quando un lavoro si ripete |
| 3 | [Un canale per parlargli](#3-un-canale-per-parlargli) | gli scrivi dal telefono e risponde solo a chi hai approvato tu |
| 4 | [La memoria](#4-la-memoria) | una cosa detta oggi la ritrova fra un mese, e una correzione arriva all'agente giusto |
| 5 | [Modelli e risparmio](#5-modelli-e-risparmio) | ogni agente ha il modello adatto al suo mestiere e nessun lavoro passa da un'API a consumo senza che tu lo sappia |
| 6 | [Vocali e trascrizioni](#6-vocali-e-trascrizioni) | un vocale diventa testo sul tuo server, senza crediti a pagamento |

In fondo: [Dopo le sei tappe](#dopo-le-sei-tappe) (lavori programmati e manutenzione) e [un prompt per farti guidare dalla tua AI](#fatti-guidare-dalla-tua-ai).

---

## 1. Prepara la casa

Prima di dare strumenti a un agente, decidi cosa può toccare.

- **Un utente del sistema solo per gli agenti**, con pochi permessi. Se un agente sbaglia, sbaglia dentro la sua casa: [scheda](../catalogo/sicurezza/sicurezza-utente-separato-agenti.md).
- **Le chiavi in un file solo**, caricate solo quando servono, mai incollate in chat: [scheda](../catalogo/sicurezza/sicurezza-segreti-file-unico.md) e [pacchetto](../pacchetti/sicurezza-segreti-file-unico/). OpenClaw ha anche i *SecretRef* per non lasciare le chiavi in file che l'agente può leggere ([Secrets](https://docs.openclaw.ai/gateway/secrets)).
- **Una copia datata della configurazione** prima di ogni modifica a `~/.openclaw/openclaw.json`: [scheda](../catalogo/sicurezza/sicurezza-copie-datate.md). OpenClaw ha anche `openclaw backup` per archivi completi.
- **Il controllo di sicurezza**: `openclaw security audit`. E `openclaw doctor` quando qualcosa non va.
- **La porta del gateway resta chiusa a internet**: ci arrivi con un tunnel SSH o Tailscale ([Linux server](https://docs.openclaw.ai/vps)).

## 2. Un agente, poi la squadra

Comincia con **un solo agente principale**: quello con cui parli e che smista. `openclaw onboard` lo crea; `openclaw agents list` mostra quelli che hai.

Ogni agente ha una cartella di lavoro (workspace) con dei file di testo: `AGENTS.md` (come lavora), `SOUL.md` (carattere e confini), `USER.md` (chi sei tu). Scrivili corti e veri: sono la prima cosa che legge.

Uno specialista nuovo lo aggiungo **solo quando un lavoro si ripete** e ha un mestiere suo (copy, pagine, codice, server). `openclaw agents add` lo crea, `openclaw agents bind` decide quali messaggi gli arrivano ([agenti multipli](https://docs.openclaw.ai/concepts/multi-agent)).

**Come l'ho impostato io.** Un agente principale che parla con me e smista, e specialisti per ruolo, non per persona. La regola che conta più di tutte: **chi costruisce non approva il proprio lavoro**, lo rivede un altro agente. La squadra intera, con istruzioni, skill e un esempio di configurazione senza i miei dati, è nel pacchetto [agenti-squadra-per-ruolo](../pacchetti/agenti-squadra-per-ruolo/LEGGIMI.md). L'idea della regia è in [Regia e smistamento](../catalogo/agenti/agenti-regia-e-smistamento.md) e quella del revisore in [Revisore prima di mandare](../catalogo/agenti/agenti-revisore-prima-di-mandare.md).

## 3. Un canale per parlargli

Un canale è da dove gli scrivi: WhatsApp, Slack, Telegram, Discord e altri.

- `openclaw channels list --all` mostra quelli disponibili.
- `openclaw channels add` apre la configurazione guidata.
- `openclaw channels status --probe` controlla che siano collegati davvero.

**Chi può scrivergli.** Di default chi non conosci riceve un codice e il suo messaggio non viene elaborato finché non lo approvi (`openclaw pairing`, [Pairing](https://docs.openclaw.ai/channels/pairing)). Per tenerlo chiuso del tutto c'è l'elenco dei numeri ammessi, `allowFrom`, e per i gruppi `groupAllowFrom` ([accessi](https://docs.openclaw.ai/gateway/security/access-control)). Io tengo gli elenchi chiusi: risponde solo a chi ho scritto io.

**WhatsApp: le due strade che ho provato.**

| Strada | Quando ha senso | Cosa sapere |
|---|---|---|
| Il canale WhatsApp di OpenClaw ([pagina](https://docs.openclaw.ai/channels/whatsapp)) | usi solo OpenClaw e vuoi la strada più semplice | è quella che ho usato all'inizio |
| Un ponte mio su **OpenWA**, che passa i messaggi a Claude Code | usi Claude Code come centro di tutto e vuoi parlargli da WhatsApp | è quella che uso oggi; la racconto in [WhatsApp con il mio assistente](../catalogo/canali/canali-whatsapp-assistente.md) e perché ho lasciato la prima è negli [scartati](../catalogo/scartati.md#il-canale-whatsapp-di-serie-del-motore-degli-agenti) |

In tutti e due i casi WhatsApp passa da strumenti **non ufficiali**: il numero può essere bloccato. Per questo uso un **numero dedicato**, mai il mio personale. OpenWA è un programma di terzi: prendilo dalla fonte e controllalo prima di installarlo ([scheda](../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md)). Se vuoi zero rischi di blocco, Telegram ha un'API ufficiale per i bot.

**Slack.** Lo uso per il lavoro di squadra. Una lezione: si segue **a eventi**, non controllando ogni tot minuti, e con una sola connessione per app ([Slack e WhatsApp a eventi](../catalogo/canali/canali-slack-tempo-reale.md)).

## 4. La memoria

Senza memoria ogni conversazione riparte da zero. La memoria che funziona per me ha tre piani.

1. **I file dell'agente**, sempre letti: `AGENTS.md`, `SOUL.md`, `USER.md`, e `MEMORY.md` per le cose che deve tenere a mente. `openclaw memory promote` propone cosa spostare lì dalle conversazioni.
2. **Un archivio di note in Markdown** (un *vault*, apribile anche con Obsidian), con cartelle fisse per clienti, progetti e risorse. In OpenClaw lo collego con il plugin [memory-wiki](https://docs.openclaw.ai/plugins/memory-wiki) e lo cerco per significato: `openclaw memory search "…"`, `openclaw memory status` per lo stato dell'indice. Se due agenti non devono vedere le stesse cose, ognuno può avere il suo vault ([vault per agente](https://docs.openclaw.ai/concepts/multi-agent)).
3. **Lo storico**, che non si legge ogni volta ma si cerca quando serve.

Le idee che reggono il tutto, ognuna con la sua scheda:

- [Memoria a livelli](../catalogo/memoria/memoria-a-livelli.md): cosa è sempre letto, cosa si cerca, cosa si archivia.
- [Fatti nel vault, correzioni nella memoria](../catalogo/memoria/memoria-fatti-vs-correzioni.md): un fatto su un cliente e un «non farlo più così» vanno in posti diversi.
- [L'archivista porta le correzioni agli agenti](../catalogo/memoria/memoria-archivista-correzioni-agli-agenti.md): di notte, una correzione che dai a un agente arriva anche agli altri a cui serve.
- [Vault con etichette alla nascita](../catalogo/memoria/memoria-vault-etichette-alla-nascita.md) e [HANDOFF e SISTEMA](../catalogo/memoria/memoria-handoff-e-sistema.md): come tengo in ordine clienti e lavori lunghi.
- [Ricerca filtrata per persona](../catalogo/ricerca/ricerca-filtrata-per-persona.md): un collaboratore vede solo la parte di memoria che lo riguarda.

**Claude Code e OpenClaw sulla stessa memoria.** Io uso Claude Code come regia e OpenClaw per gli agenti sempre accesi. `openclaw mcp` collega i due: da Claude Code vedo le sessioni degli agenti e cerco nella stessa memoria ([mcp](https://docs.openclaw.ai/cli/mcp)). Così non tengo due memorie che si contraddicono.

## 5. Modelli e risparmio

Qui si spende o si risparmia davvero.

**Come l'ho impostato io.**

- **Abbonamenti, non API a consumo.** Claude e ChatGPT in abbonamento; l'onboarding di OpenClaw può riusare un login di Claude Code o di Codex già fatto. Le API a consumo restano solo come ultima riserva.
- **Il modello giusto per il mestiere**, non il più forte per tutti. Nella mia squadra:
  - l'agente principale e il copy di vendita sul modello più forte;
  - la maggior parte degli specialisti sul modello medio;
  - il curatore che legge e segnala sul modello più piccolo;
  - chi costruisce pagine e codice lunghi su ChatGPT (Codex), per usare anche il secondo abbonamento.
  Il default per gli agenti nuovi è il modello più piccolo: se un agente serve più forte, lo alzo io. Comandi: `openclaw models status`, `openclaw models set`.
- **Le riserve**: se un modello non risponde o il piano è al limite, si passa al successivo della lista (`openclaw models fallbacks`, [failover](https://docs.openclaw.ai/concepts/model-failover)). Metto prima un altro modello dello stesso abbonamento, e solo in fondo uno a consumo.
- **Un elenco dei modelli ammessi** nella configurazione degli agenti, così nessuno sceglie per sbaglio un modello che costa ([configurazione agenti](https://docs.openclaw.ai/gateway/config-agents)).
- **Contesto snello**: la potatura dei vecchi risultati degli strumenti (`contextPruning`, modo `cache-ttl`) tiene corto quello che il modello rilegge a ogni turno ([session pruning](https://docs.openclaw.ai/concepts/session-pruning)).

Le stesse idee, lato Claude Code:

- [Esecutore e costruttore](../catalogo/agenti/agenti-esecutore-costruttore.md): due sotto-agenti economici per i lavori meccanici.
- [Claude decide, ChatGPT esegue i lavori lunghi](../catalogo/agenti/agenti-lavori-lunghi-codex.md).
- [Semaforo dei consumi](../catalogo/automazioni/automazioni-semaforo-consumi.md): i lavori lunghi si fermano da soli quando il piano è quasi finito.

## 6. Vocali e trascrizioni

Un vocale da WhatsApp, una call registrata, un video: li trascrivo **sul server**, con Whisper in locale. Niente crediti a pagamento e l'audio non esce dalla macchina.

- Come si fa e che server serve: [Whisper in locale](SERVER-E-OPENCLAW.md#whisper-in-locale).
- Lo script pronto: [ricerca-trascrizioni-locali](../pacchetti/ricerca-trascrizioni-locali/LEGGIMI.md).
- Dalle chat e dai vocali al vault: [fatti da chat e vocali](../catalogo/memoria/memoria-fatti-da-chat-e-vocali.md).

---

## Dopo le sei tappe

- **Lavori programmati.** `openclaw cron list` e `openclaw cron add` accendono un agente all'ora giusta ([automazioni](https://docs.openclaw.ai/automation)). I primi che aggiungerei: il [brief del mattino](../catalogo/canali/canali-brief-mattino.md) e il [lavoro della notte da rivedere al mattino](../catalogo/canali/canali-lavoro-notte.md).
- **Manutenzione.** `openclaw status` e `openclaw doctor` per lo stato; il [sistemista settimanale in sola lettura](../catalogo/agenti/agenti-sistemista-settimanale.md); gli [aggiornamenti mai automatici](../catalogo/sicurezza/sicurezza-aggiornamenti-mensili.md); il [backup notturno](../catalogo/sicurezza/sicurezza-backup-notturno.md) e la [prova di ripristino](../catalogo/sicurezza/sicurezza-prova-ripristino.md).
- **La mia giornata, per avere un'idea del risultato:** [La mia giornata con l'AI](../catalogo/canali/canali-giornata-con-ai.md).

## Fatti guidare dalla tua AI

Incolla questo nella tua AI (Claude Code, o l'agente principale di OpenClaw):

```text
Leggi la guida «OpenClaw: da dove cominciare» del Second Brain Kit (https://github.com/fixerdigitale/second-brain-kit/blob/main/docs/OPENCLAW-COME-INIZIARE.md). Guarda cosa ho già: agenti (openclaw agents list), canali (openclaw channels status), memoria (openclaw memory status), modelli (openclaw models status). Dimmi a quale delle sei tappe sono, cosa manca per chiuderla e qual è la prossima cosa da fare, in cinque righe. Non cambiare niente senza il mio sì.
```
