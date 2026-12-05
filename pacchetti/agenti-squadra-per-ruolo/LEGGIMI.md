# Squadra di agenti per ruolo

Questo pacchetto pubblica la squadra usata da chi ha scritto il kit, riscritta senza dati personali o dipendenze private. L'idea centrale è semplice: ogni agente ha un mestiere e chi costruisce non approva il proprio lavoro.

Si può usare in due modi:

- **OpenClaw**, su un server sempre acceso: agenti persistenti, modelli e permessi separati;
- **Claude Code**, sul proprio computer: gli stessi ruoli diventano sotto-agenti, senza server.

## Cosa c'è

- `openclaw/agenti/<id>/`: identità, confini e istruzioni di ogni agente;
- `openclaw/openclaw.esempio.json`: solo il blocco `agents`, senza canali o credenziali;
- `claude-code/agents/`: versioni corte per i sotto-agenti di Claude Code;
- `skills/`: procedure originali, generali e ripulite;
- `SKILL-DI-TERZI.md`: strumenti esterni da installare dalla fonte;
- `tests/`: controllo automatico della struttura e dei riferimenti.

## I ruoli

| Ruolo | Cosa fa | Cosa NON fa | Modello consigliato | Skill principali | Chi lo rivede |
|---|---|---|---|---|---|
| Assistente principale / regista | parla con la persona, capisce e smista | non sostituisce gli specialisti | Claude Opus | review-gate, pm-playbook, brief-giornaliero | la persona |
| Copywriter di vendita | copy strategico e pagine di vendita | non decide prezzo o offerta | Claude Opus | copy-italia, ascolto, sequenza-lancio | Marketer |
| Copywriter | testi operativi per ads, email e landing | non impagina e non fa strategia | Claude Sonnet | copy-italia, pipeline-copy | Marketer |
| Designer frontend | progetta e costruisce interfacce | non riscrive il copy approvato | ChatGPT/Codex | metodo-design, git-workflow, checkpoint-workflow | Creativo e Sistemista |
| Curatore dell'ecosistema | cerca errori ricorrenti e attriti della squadra | non cambia permessi o produzione | Claude Haiku | business-growth-scout, review-gate | la persona |
| PM | scompone, assegna e segue lo stato | non produce il lavoro degli specialisti | Claude Sonnet | pm-playbook, roadmap-lavoro, review-gate | Assistente principale |
| Archivista | ritrova fonti e consolida conoscenza | non inventa stati e non cancella fonti | Claude Sonnet | soluzioni, whatsapp-digest | la persona tramite fonti |
| Marketer | decide offerta, messaggio e prove | non scrive il copy finale | Claude Sonnet | ascolto, ricerca-mercato, metodi-marketing | la persona |
| Creativo | identità visiva, asset e review visiva | non costruisce pagine né riscrive copy | Claude Sonnet | metodo-design, media, video-understanding | Marketer o persona |
| Tecnico | codice, automazioni e test | non fa brand, copy o deploy | ChatGPT/Codex | git-workflow, review-gate, soluzioni | Sistemista; Creativo per il visivo |
| Sistemista | server, sicurezza, deploy e review tecnica | non corregge il lavoro che sta rivedendo | Claude Sonnet | health-check, git-workflow, review-gate | la persona, con prove ripetibili |
| Ricercatore | fonti esterne e documentazione | non decide strategia né scrive codice | Claude Sonnet | web-research, ricerca-mercato, brief-ricerca | chi usa la ricerca |
| Analista | KPI, controlli e numeri ripetibili | non cambia i dati senza un brief | Claude Sonnet | soluzioni, commenti-doc | chi decide, tramite query e fonti |
| PM collaboratori | risponde da memoria filtrata con permessi minimi | non usa file, shell, web o altri agenti | Claude Sonnet | nessuna: solo ricerca filtrata | Assistente principale |

## Skill incluse

| Skill | A cosa serve | Quando usarla | Cosa serve per farla girare |
|---|---|---|---|
| `checkpoint-workflow` | divide una build in blocchi approvabili | nuove pagine, app o deliverable grandi | brief, asset, preview e una persona che approvi i checkpoint |
| `git-workflow` | standardizza ramo, commit e pull request | ogni modifica a un repository esistente | Git; `gh` solo se si usa GitHub |
| `pm-playbook` | organizza progetti, fasi, task, stati e log | creazione o aggiornamento del lavoro operativo | un gestore di task e un archivio di conoscenza |
| `review-gate` | impedisce all'autore di approvare il proprio lavoro | prima di dichiarare finito un lavoro reale | un revisore diverso dall'autore; sessioni agenti opzionali |
| `ascolto` | prepara domande e analizza le parole dei clienti | prima di copy, ads, offerte e lanci | risposte anonimizzate in testo, CSV o foglio |
| `brief-ricerca` | trasforma una decisione in domande di ricerca | quando servono mercato, prezzi o concorrenti | un Ricercatore oppure accesso a fonti web |
| `business-growth-scout` | trova pattern ripetuti e opportunità concrete | revisione settimanale del lavoro | task, registro attività e messaggi autorizzati |
| `business-partner-advisor` | ragiona su clienti, servizi e margini | decisioni periodiche di crescita | dati su clienti, servizi, ore e finanza se autorizzati |
| `business-plan-mvp` | costruisce un piano snello con test e soglie | valutazione di una piccola idea o MVP | ricerca di mercato e dati di costo/prezzo |
| `commenti-doc` | gestisce commenti Google Docs agganciati al testo | review e collaborazione su documenti | Python 3, `gog`, `GOOGLE_DOCS_ACCOUNT`, `GOG_KEYRING_PASSWORD` |
| `metodi-marketing` | raccoglie otto metodi di diagnosi e pianificazione | strategia, funnel, retention, SOP e test MVP | i file Markdown inclusi; nessuna variabile |
| `prossime-10-ads` | prepara dieci annunci e il piano di prova | nuovo lotto Meta da pagina e ricerca clienti | pagina/offerta, dati di ascolto e ruoli Copywriter/Creativo/Analista |
| `ricerca-mercato` | cerca domanda, concorrenti, prezzi e linguaggio | validazione di idea, offerta o area | browser; `trendspy`; opzionale `GOOGLE_MAPS_API_KEY` |
| `sequenza-lancio` | costruisce calendario, segmenti e mail di lancio | vendite con apertura e chiusura vere | offerta approvata, segmenti, date e piattaforma email |
| `video-understanding` | analizza contenuto audio e visivo di un video | quando la trascrizione non basta | Python 3, file MP4, `OPENROUTER_API_KEY`; `yt-dlp` opzionale |
| `brief-giornaliero` | sintetizza priorità, attese e decisioni del giorno | giro quotidiano | raccolta di calendario, task, call, messaggi e fonti |
| `whatsapp-digest` | trasforma chat raccolte in task senza rispondere | digest periodico di chat autorizzate | esportatore WhatsApp e gestore di task; nessuna variabile imposta dalla skill |
| `segnalazioni` | prende in carico e chiude bug o domande con prova | ticket da pagine, app e fogli | un gestore di ticket con comandi equivalenti a lista/mostra/lavoro/chiudi |

Le skill `liaison`, `very-long-text-summarization`, `meeting-notes-to-action`, `convert-documents-to-markdown` e `context-management` non sono copiate perché risultano di terzi. Provenienza e motivazione sono in `SKILL-DI-TERZI.md`.

## Dove si copia

### OpenClaw

1. Fai una copia datata di `~/.openclaw/openclaw.json` e delle cartelle workspace esistenti.
2. Copia ogni cartella di `openclaw/agenti/` in `~/.openclaw/workspaces/<id>/`. Per `main`, se la tua installazione usa `~/.openclaw/workspace/`, copia lì i quattro file.
3. Copia le cartelle in `skills/` dentro la directory delle skill della tua installazione. Installa separatamente i pacchetti del kit e le skill esterne che scegli.
4. **Unisci** il blocco `agents` di `openclaw/openclaw.esempio.json` al tuo JSON: non sostituire l'intero file. Conserva provider, canali e impostazioni che hai già. I nomi dei modelli sono esempi: usa quelli disponibili nel tuo abbonamento.
5. Crea `USER.md` da `USER.esempio.md`, sostituendo i segnaposto. Non pubblicarlo.
6. Valida il JSON e riavvia OpenClaw secondo la documentazione della tua versione.

Alcuni `AGENTS.md` hanno parti in inglese (heartbeat, chat di gruppo, memoria): sono il testo predefinito che OpenClaw crea con ogni agente, lasciato com'è.

I `tools.deny` sono una base prudente, non una garanzia di isolamento. Prima di aprire un agente a collaboratori, prova davvero i permessi con un account senza privilegi.

### Claude Code

1. Copia i file di `claude-code/agents/` in `.claude/agents/` del progetto oppure in `~/.claude/agents/`.
2. Copia le skill originali in `~/.claude/skills/` e i pacchetti del kit indicati sotto.
3. Nella sessione principale chiedi di affidare il lavoro al ruolo giusto e di usare un revisore diverso dall'autore. In Claude Code un sotto-agente non può lanciarne altri: la delega la fa sempre la sessione principale, quindi `assistente-principale` e `pm` qui preparano brief e piani, non smistano da soli.

Claude Code esegue questi ruoli come sotto-agenti sul PC: quando la sessione finisce non resta un servizio acceso.

## Skill già nel kit

Questo pacchetto rimanda, senza duplicarle, a: `agenti-regia-e-smistamento`, `agenti-revisore-prima-di-mandare`, `agenti-esecutore-costruttore`, `agenti-sistemista-settimanale`, `agenti-lavori-lunghi-codex`, `skill-cerca-strumento`, `skill-copy-italiano` (`copy-italia`), `skill-media`, `skill-metodo-design`, `skill-pagine-legali`, `skill-pipeline-copy`, `skill-qa-percorso-utente`, `skill-roadmap-lavoro`, `skill-web-research`, `skill-video-dal-copione`, `skill-contro-parere`, `ricerca-archivio-soluzioni` (`soluzioni`) e `skill-come-sta-il-sistema` (`health-check`).

Esistono anche skill dell'autore legate a clienti e sistemi privati: non sono incluse.

## Come si prova

Dalla cartella principale della repo (se non hai pytest: `python3 -m pip install pytest`):

```bash
python3 -m pytest -q pacchetti/agenti-squadra-per-ruolo/tests
```

Poi prova un flusso piccolo: chiedi al PM di preparare un brief per una pagina, fallo passare a Copywriter e Tecnico, quindi chiedi a Creativo e Sistemista due revisioni separate. Nessun autore deve approvare il proprio pezzo.

## Come si toglie

Ripristina la copia datata di `openclaw.json`, elimina solo i workspace e le skill copiati da questo pacchetto, quindi riavvia OpenClaw. Su Claude Code elimina i file aggiunti in `.claude/agents/` e le skill corrispondenti. Non cancellare cartelle preesistenti con lo stesso nome senza confrontarle.

## English

This package shares the role-based agent team used by the kit's author, rewritten without personal data or private infrastructure. It works either as persistent OpenClaw agents on an always-on server or as Claude Code sub-agents on a local computer.

For OpenClaw, back up your configuration, copy each workspace, merge only the `agents` block from `openclaw/openclaw.esempio.json`, create private `USER.md` files from the examples, install the selected skills, validate the JSON and restart. For Claude Code, copy `claude-code/agents/*.md` to `.claude/agents/` and install the referenced skills. Model IDs are recommendations, not requirements.

Test with `python3 -m pytest -q pacchetti/agenti-squadra-per-ruolo/tests`. Remove it by restoring the dated configuration backup and deleting only the files you added. The core rule is unchanged: the author of a deliverable does not review it.
