# Server e OpenClaw

🇬🇧 [English](SERVER-AND-OPENCLAW.md)

Questa pagina racconta come ragiono io su due cose: quando serve un server e che cos'è OpenClaw. Sono opzioni, non istruzioni: prendi quello che ti somiglia.

## Indice

- [In una riga](#in-una-riga)
- [Il server: dove e cosa comprare](#il-server-dove-e-cosa-comprare)
- [OpenClaw spiegato da zero](#openclaw-spiegato-da-zero)
- [Domande frequenti](#domande-frequenti)
- [Fonti](#fonti)

---

## In una riga

Quasi tutti conviene che comincino dal proprio PC con Claude Code: niente da mantenere, e ci fai già gran parte delle cose del kit. Un server serve quando vuoi **agenti che lavorano a PC spento**, che **rispondono da WhatsApp o Slack**, o che fanno girare **lavori di notte**. Se non hai questa esigenza, per me puoi saltare questa pagina.

---

## Il server: dove e cosa comprare

### Come scegliere

I prezzi cambiano e invecchiano in fretta: più sotto c'è una tabella con la data in cui li ho letti, ma prima vengono le domande che mi faccio io.

| Cosa guardare | Perché, secondo me |
|---|---|
| **RAM** | È il limite che si sente per primo: gli agenti, Docker e Whisper la usano tutti. Meglio abbondare. |
| **vCPU dedicate o condivise** | Con vCPU condivise le prestazioni oscillano se i vicini lavorano. Per agenti che aspettano risposte va bene; per trascrizioni locali preferisco le dedicate. |
| **CPU con AVX2** | Serve se vuoi Whisper locale veloce su CPU: la libreria sotto (CTranslate2) sfrutta quelle istruzioni (non verificato su fonte: controlla nella sua documentazione). Lo vedi con `lscpu \| grep -o avx2`. |
| **Disco NVMe, quanto** | Sessioni, log, immagini Docker e modelli crescono. Parti largo: ampliare dopo è spesso più scomodo. |
| **Sede nell'UE** | Se tratti dati di persone, la sede europea semplifica il discorso GDPR. Non lo risolve da sola. |
| **Snapshot e backup** | Un server si rompe o lo rompi tu. Uno snapshot a pagamento costa poco rispetto a rifare tutto. |
| **IPv4** | Alcuni piani danno solo IPv6 o fanno pagare l'IPv4 a parte. Controlla, se ti serve raggiungerlo da reti che non hanno IPv6. |
| **Fatturazione al mese o all'ora** | All'ora puoi provare e buttare via. Al mese costa meno se lo tieni. |
| **Piano esaurito** | Alcuni piani economici risultano «non disponibili» per settimane. Guarda la disponibilità prima di innamorartene, e tieni pronta un'alternativa. |

### Quanto, in tre righe

Sono stime mie: misura sul tuo carico.

| Uso | RAM | vCPU | Disco | Perché |
|---|---|---|---|---|
| Solo agenti (gateway + qualche agente, modelli via abbonamento) | 4-8 GB | 2-4 | 40-80 GB | Il gateway è un processo Node leggero; il lavoro pesante lo fa il modello, che sta fuori. |
| Agenti + Docker + qualche servizio | 8-16 GB | 4-8 | 160-320 GB | I container e i loro dati sono ciò che riempie memoria e disco. |
| Agenti + Whisper locale | 16-24 GB | 8-12, dedicate, con AVX2 | 320 GB e più | Sul mio server la trascrizione in CPU è il carico che tiene i core più occupati. |

La documentazione ufficiale di OpenClaw dice, per la build da sorgente su un VPS, «almeno 6 GB di RAM»; sotto quella soglia consiglia l'immagine già pronta ([guida Hetzner](https://docs.openclaw.ai/install/hetzner)).

### Il mio server, come esempio

A dicembre 2026: 12 vCPU AMD EPYC Milan con AVX2, 23 GB di RAM, disco da 698 GB, usato al 77%. Ci girano il gateway degli agenti, una dozzina di agenti, vari container Docker e Whisper in locale. Non è un consiglio di acquisto: è il quadro di cosa succede quando le cose si accumulano. Il disco è la cosa che ho riempito più in fretta di quanto pensassi.

### Dove comprarlo

Elenco quello che conosco o che ho potuto verificare, senza classifiche.

| Fornitore | Cosa offre | Nota |
|---|---|---|
| [Hetzner](https://www.hetzner.com/cloud/) | Cloud (CPX per le vCPU condivise, CCX per le dedicate) e [Server Auction](https://www.hetzner.com/sb/) per dedicati usati | OpenClaw ha [una guida apposta](https://docs.openclaw.ai/install/hetzner). |
| [Netcup](https://www.netcup.com/) | VPS e server dedicati, Germania | Prezzo nella tabella qui sotto; il resto non l'ho verificato in dettaglio. |
| [OVHcloud](https://www.ovhcloud.com/) | VPS e dedicati, sedi UE | Prezzo nella tabella qui sotto; il resto non l'ho verificato in dettaglio. |
| [Contabo](https://contabo.com/) | VPS con molta RAM per euro | Prezzo nella tabella qui sotto; il resto non l'ho verificato in dettaglio. |

**Prezzi, letti sulle pagine ufficiali il 5 dicembre 2026** (al mese, IVA esclusa; cambiano spesso: riaprili prima di decidere).

| Piano | CPU e RAM | Prezzo | Nota |
|---|---|---|---|
| [Hetzner CX43](https://www.hetzner.com/cloud/cost-optimized) | 8 vCPU condivise, 16 GB | 16,49 € | Tutta la linea CX era segnata «non disponibile» |
| [Hetzner CPX42](https://www.hetzner.com/cloud/regular-performance) | 8 vCPU AMD condivise, 16 GB | 59,49 € | Ordinabile |
| [Hetzner CCX33](https://www.hetzner.com/cloud/general-purpose) | 8 vCPU dedicate, 32 GB | 117,99 € | Ordinabile |
| [Hetzner AX42](https://www.hetzner.com/dedicated-rootserver/ax42/) | server dedicato, 8 core, 64 GB ECC, 2 dischi NVMe da 512 GB | 99,00 € + 49 € di attivazione | |
| [Netcup RS 2000](https://www.netcup.com/) | 8 core dedicati, 16 GB, 256 GB NVMe | circa 34 € | Con contratto di 12 mesi; il netto è una mia stima dal prezzo con IVA |
| [OVHcloud VPS-4](https://www.ovhcloud.com/it/vps/) | 8 vCore, 24 GB, 200 GB NVMe | 19,96 € | Backup giornaliero incluso; non dice se i vCore sono dedicati |
| [Contabo Cloud VPS 8](https://contabo.com/en/vps/) | 8 vCPU, 24 GB | 11,20 € | Prezzo con impegno di 24 mesi; la pagina mostrava prezzi diversi a ogni visita |

Per confronto, il mio server ha 12 vCPU AMD EPYC Milan (con AVX2) e 23 GB di RAM. Fra vCPU condivise e dedicate la differenza di prezzo è grande: per gli agenti bastano spesso le condivise, per trascrivere molto in locale le dedicate si sentono.

### PC di casa o server in affitto

| | PC di casa | Server in affitto |
|---|---|---|
| Sempre acceso | Solo se non lo spegni e non va in standby | Sì, di norma |
| Corrente | La paghi tu | Dentro il prezzo |
| IP pubblico | Di solito dinamico, dietro il router | Fisso |
| Sicurezza | Sei nella tua rete di casa, con gli altri dispositivi | Isolato, ma esposto a internet: va messo in sicurezza |
| Backup | Ci pensi tu | Snapshot del fornitore, più i tuoi |
| Rumore | Sì | No |

Per provare OpenClaw, per me un PC o un mini PC che resta acceso basta. Il server in affitto ha senso quando vuoi che non dipenda dalla tua casa.

### Whisper in locale

**Perché locale.** Gratis e privato: l'audio dei clienti non esce dal server. Le API a pagamento costano a minuto e l'audio passa da un terzo.

**Cosa uso io.** [faster-whisper](https://github.com/SYSTRAN/faster-whisper), modello `large-v3-turbo`, su CPU, con `compute_type="int8"`.

```bash
# 1. converti in WAV mono a 16 kHz
ffmpeg -i audio.m4a -vn -ac 1 -ar 16000 audio.wav

# 2. trascrivi (Python con faster-whisper installato)
python - <<'PY'
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, _ = m.transcribe("audio.wav", language="it", vad_filter=True)
print("\n".join(s.text.strip() for s in segs))
PY
```

**Quanto è veloce?** Non ho una fonte affidabile da citarti, e dipende dalla CPU. Fai una prova da 1 minuto di audio sul tuo server, cronometra, e moltiplica.

---

## OpenClaw spiegato da zero

### Che cos'è

OpenClaw è un **gateway personale per agenti**, open source con licenza MIT. Lo dice la sua [documentazione](https://docs.openclaw.ai): un unico processo che tieni acceso sul tuo computer o su un server e che collega le app di chat (WhatsApp, Telegram, Slack, Discord, Signal e altre, tramite plugin) a degli agenti. I modelli sono quelli che scegli tu.

### Come funziona, in breve

```text
App di chat  ->  Gateway (sempre acceso)  ->  Agente
(WhatsApp,        |                           con workspace, skill,
 Slack...)        |                           modello e permessi suoi
                  +-> lavori programmati, interfaccia web, CLI
```

- **Gateway.** Il processo che resta acceso e smista i messaggi.
- **Canali.** Da dove ti scrivono: WhatsApp, Slack, Telegram e così via.
- **Agente.** Una persona-ruolo con la sua cartella di lavoro (workspace): file come `AGENTS.md`, `SOUL.md`, `USER.md` con le istruzioni e il carattere, le sue skill, il suo modello e i suoi permessi sugli strumenti ([agenti multipli](https://docs.openclaw.ai/concepts/multi-agent)).
- **Lavori programmati.** Lo scheduler integrato accende l'agente all'ora giusta ([automazioni](https://docs.openclaw.ai/automation)).

**Come si collega alle idee del kit.**

| Idea del kit | In OpenClaw |
|---|---|
| Un agente è un ruolo con degli strumenti | Un agente con workspace, skill, modello e permessi propri |
| Direttore e specialisti | Un agente principale che smista, specialisti dietro, istradati con i *binding* |
| Brief, lavoro, controllo, ok di una persona | Lo costruisci tu con istruzioni e revisori: il software ti dà i pezzi, non il processo |

Per un esempio di squadra per ruolo vedi [Una squadra di agenti per ruolo](../catalogo/agenti/agenti-squadra-per-ruolo.md); i file pronti (agenti per OpenClaw e per Claude Code, con le loro skill) sono nel [pacchetto](../pacchetti/agenti-squadra-per-ruolo/LEGGIMI.md).

### Installare: sul tuo computer o su un server

Il percorso è lo stesso; cambia dove lo fai girare. Dalla [guida di partenza](https://docs.openclaw.ai/start/getting-started):

1. **Node.js.** Serve Node 24.16 o più recente, oppure 26.1 o più recente; la 26 è quella consigliata. Node 22, 23 e 25 non sono supportati ([pagina Node](https://docs.openclaw.ai/install/node)). Controlla con `node --version`.
2. **Installa.** Su macOS e Linux: `curl -fsSL https://openclaw.ai/install.sh | bash`. Su Windows c'è un installatore PowerShell, e l'app. Come per ogni script scaricato da internet, leggilo prima.
3. **Onboarding.** Parte da solo dopo l'installazione; lo rilanci con `openclaw onboard`. Può riusare un login di Claude Code o Codex già fatto, oppure una chiave API.
4. **Servizio in background.** `openclaw gateway install`, poi `openclaw gateway status`. Il gateway ascolta di default sulla porta 18789.
5. **Apri la dashboard.** `openclaw dashboard`.

Su un VPS, la [pagina Linux server](https://docs.openclaw.ai/vps) e la [guida Hetzner](https://docs.openclaw.ai/install/hetzner) coprono firewall, accesso e Docker. Per i dettagli di ogni passo, la documentazione ufficiale è più aggiornata di questa pagina.

**Dopo l'installazione:** le sei tappe con cui lo imposterei di nuovo (sicurezza, primo agente, canali, memoria, modelli e risparmio, vocali) sono in [OpenClaw: da dove cominciare](OPENCLAW-COME-INIZIARE.md).

### Sicurezza, corta

Le regole qui sotto vengono dalla documentazione di OpenClaw (versione 2026.9, dicembre 2026), tranne dove dico che è una mia abitudine.

- **Non esporre la porta del gateway a internet.** Il default è l'ascolto solo locale (loopback); la guida su VPS consiglia di raggiungerlo con un tunnel SSH o Tailscale e di non aprire la porta 18789 nel firewall ([Linux server](https://docs.openclaw.ai/vps), [Hetzner](https://docs.openclaw.ai/install/hetzner)).
- **Controlla la configurazione:** `openclaw security audit` dice se ti sei allontanato dai default sicuri ([Security](https://docs.openclaw.ai/gateway/security)).
- **Le skill di terzi sono codice.** La documentazione le chiama «codice non fidato»: leggile prima di abilitarle ([Skills](https://docs.openclaw.ai/tools/skills)). Io le passo anche da uno scanner prima di installarle.
- **Pairing e allowlist.** Con la politica `pairing`, chi non conosci riceve un codice e il suo messaggio **non viene elaborato** finché non lo approvi; il codice scade dopo un'ora ([Pairing](https://docs.openclaw.ai/channels/pairing)).
- **Chiavi in un posto solo, mai in chat.** Un unico file di segreti, e mai incollato in una conversazione: finirebbe nelle trascrizioni. La documentazione avverte che le credenziali in chiaro restano leggibili dall'agente se stanno in file che può aprire, e offre i *SecretRef* per evitarlo ([Secrets](https://docs.openclaw.ai/gateway/secrets)).
- **Un confine di fiducia per gateway.** OpenClaw non è pensato per utenti che si fidano poco l'uno dell'altro sullo stesso gateway: in quel caso gateway e credenziali separati ([Security](https://docs.openclaw.ai/gateway/security)).

### Il nome

Per curiosità: la pagina «lore» della documentazione racconta che il progetto si chiamò prima Clawd/Clawdbot, poi Moltbot (27 gennaio 2026) e infine OpenClaw (30 gennaio 2026), dopo che Anthropic chiese un cambio di nome per questioni di marchio ([lore](https://docs.openclaw.ai/start/lore)). È la sola fonte che ho: la riporto come la racconta il progetto.

---

## Domande frequenti

### Cos'è una pipeline?

È la ricetta di un lavoro che si ripete: i passi, chi li fa, i controlli, e i punti dove serve l'ok di una persona. Per esempio «da una call a un report»: trascrivi, estrai, scrivi, fai rivedere, mostra a una persona, consegna. Scriverla evita di rispiegarla ogni volta.

### Come si crea una pipeline?

Nel kit c'è il pacchetto [`pacchetti/skill-pipeline-di-lavoro/`](../pacchetti/skill-pipeline-di-lavoro/) e la skill del plugin `/second-brain:crea-pipeline`, che ti guida a scriverne una per un tuo lavoro. Non ne descrivo qui il funzionamento: leggi il loro LEGGIMI.

### Che differenza c'è fra pipeline e skill?

Una **pipeline** è la ricetta del lavoro: passi, chi, controlli, dove serve un ok. Una **skill** è il file che Claude carica quando serve. Nel kit una pipeline che funziona diventa una skill: prima la provi a mano, poi la scrivi.

### Cos'è OpenClaw e come funziona?

Un gateway open source (MIT) sempre acceso che collega le tue app di chat a degli agenti, ognuno con workspace, modello e permessi suoi, più lavori programmati. Vedi [OpenClaw spiegato da zero](#openclaw-spiegato-da-zero).

### Perché OpenClaw e non Hermes o altri?

Confronto solo quello che ho potuto verificare, e sempre dal mio punto di vista.

| Strumento | In breve | Dove è bravo |
|---|---|---|
| **OpenClaw** | Gateway multi-canale e multi-agente, MIT | Molti canali (WhatsApp, Slack…), più agenti con modello e permessi diversi, sempre acceso |
| **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** (Nous Research) | Agente open source MIT che, dice il progetto, crea e migliora skill dall'esperienza | Apprendimento dall'uso e memoria. Si raggiunge anche da Telegram. Le sue caratteristiche le ho lette solo da copie e riassunti, non dal sito ufficiale (non verificato) |
| **[NanoClaw](https://github.com/qwibitai/nanoclaw)** | Assistente leggero in cui ogni agente gira in un suo container | Isolamento: un solo processo Node, agenti in container. Dettagli non verificati sul repo ufficiale |
| **Claude Code da solo** | Sotto-agenti, hook, attività programmate | Zero manutenzione, ottimo su un PC. Non è pensato per rispondere da WhatsApp a PC spento |
| **[n8n](https://n8n.io/)** | Flussi di lavoro | Flussi deterministici fra servizi. Sono workflow, non agenti che decidono |

La documentazione di OpenClaw ha una pagina di [confronto con Hermes](https://docs.openclaw.ai/start/why-openclaw) e una per [migrare da Hermes](https://docs.openclaw.ai/install/migrating-hermes): è scritta dal progetto stesso, quindi leggila come tale.

**Le mie ragioni per OpenClaw:** molti canali (WhatsApp, Slack), più agenti con modello e permessi propri, sempre acceso, licenza MIT.

**Il prezzo che pago:** manutenzione. Gli aggiornamenti possono rompere qualcosa: a dicembre 2026, sul mio server, un aggiornamento ha richiesto di passare a Node 24 e una migrazione dello stato. Se non ti servono questi vantaggi, uno strumento più semplice è la scelta giusta.

### Mi serve davvero un server?

Probabilmente no, all'inizio. Con Claude Code sul PC hai sotto-agenti, hook e giri programmati. Il server serve per il lavoro a PC spento e per rispondere da chat. Un mini PC di casa sempre acceso è una via di mezzo.

### Quanto costa?

Nella mia configurazione: gli abbonamenti ai modelli (Claude e ChatGPT) più il server. Non uso le API a consumo di default. Il server e il tempo di manutenzione sono i costi veri; i prezzi dei fornitori, da controllare sul sito.

### Cosa c'è in giro?

- [OpenClaw](https://docs.openclaw.ai): gateway multi-canale, MIT.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent): agente con apprendimento dalle sessioni.
- [NanoClaw](https://github.com/qwibitai/nanoclaw): agenti in container.
- [Claude Code](https://code.claude.com/docs): sotto-agenti, hook e attività programmate.
- [n8n](https://n8n.io/): automazioni a flussi.

---

## Fonti

Documentazione di OpenClaw (versione 2026.9.33 installata, pagine lette dal pacchetto e corrispondenti a docs.openclaw.ai):

- [Home](https://docs.openclaw.ai): gateway, canali, licenza MIT, requisiti Node.
- [Getting started](https://docs.openclaw.ai/start/getting-started), [Node](https://docs.openclaw.ai/install/node): Node 24.16+ o 26.1+, comandi di installazione.
- [Linux server](https://docs.openclaw.ai/vps), [Hetzner](https://docs.openclaw.ai/install/hetzner): firewall, tunnel, 6 GB di RAM.
- [Security](https://docs.openclaw.ai/gateway/security), [Pairing](https://docs.openclaw.ai/channels/pairing), [Skills](https://docs.openclaw.ai/tools/skills), [Secrets](https://docs.openclaw.ai/gateway/secrets).
- [Multi-agent](https://docs.openclaw.ai/concepts/multi-agent), [Automazioni](https://docs.openclaw.ai/automation), [Lore](https://docs.openclaw.ai/start/lore), [Why OpenClaw](https://docs.openclaw.ai/start/why-openclaw), [Migrare da Hermes](https://docs.openclaw.ai/install/migrating-hermes).

Altre fonti: [faster-whisper](https://github.com/SYSTRAN/faster-whisper); [Hermes Agent](https://github.com/NousResearch/hermes-agent) e [NanoClaw](https://github.com/qwibitai/nanoclaw) (descrizioni da risultati di ricerca, per lo più copie e riassunti); articoli su Hetzner citati sopra.

**Non verificato:**
- Prezzi: letti il 5 dicembre 2026, possono essere cambiati. Il netto di Netcup è stimato; i prezzi di Contabo cambiavano fra una visita e l'altra.
- Netcup, OVHcloud, Contabo: controllati solo i prezzi, non qualità e assistenza.
- AVX2 richiesto da CTranslate2 per la CPU veloce.
- Velocità di Whisper su CPU (nessuna fonte affidabile: misura tu).
- Dettagli di Hermes Agent e NanoClaw dai siti ufficiali.
- Il confronto con Claude Code e n8n è la mia conoscenza generale, non una pagina letta oggi.
