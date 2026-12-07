# Changelog

*English below.*

## 3.2.0 (2026-12-07)

- **Audit del tuo sistema e piano di upgrade personale, senza installare niente.** Nuova cartella `upgrade/`: dai al tuo Claude `upgrade/AUDIT.md` e lui guarda cosa usi già in 12 componenti (contesto, memoria, note, ricerca e database vettoriale, skill, hook, MCP, dati, automazioni, backup, agenti, server), con livello 0-3 e una prova per ognuno. Poi scrive il **tuo** piano: ogni passo nasce da un problema che hai detto o da un buco visto nei tuoi file, e si attacca agli strumenti che usi già. Aggiunge, non sostituisce.
- **La scala dell'upgrade** (`upgrade/SCALA.md`): sei gradini dalla base al server (non perdere, non rispiegare, ritrovare, non rifare, delegare, sempre acceso), con prerequisiti, tempo e costo.
- **Una scheda per ogni componente** (`upgrade/componenti/`): come si controlla, prerequisiti, quando non ti serve, cosa aggiungere allo strumento che usi già, passi che non toccano quello che hai, prova, come tornare indietro.
- La mappa del README sale in cima, con il prompt dell'audit da incollare. `CLAUDE.md` ha il passo 0 per l'assistente.

## 3.1.1 (2026-12-07)

- **Una pipeline in azienda passa dal via prima di attivarsi.** `/second-brain:crea-pipeline` ha un passo nuovo: appena scritta la pipeline è una bozza e si usa a mano; se lavora per un'azienda (dati o account aziendali, colleghi, un server, un lavoro programmato) la legge chi segue l'AI in azienda, che controlla accessi, punti di ok e chiavi, prima di attivarla. Il modello della skill ha la riga «Via libera». Stesso passo nel pacchetto `skill-pipeline-di-lavoro` e nella guida 08.
- **La mappa di cosa puoi fare**, in cima al README: ogni comando del plugin, il catalogo, i pacchetti, gli scarti e la guida ai server, ognuno con a cosa serve. Anche `CLAUDE.md` ha la mappa in breve: un assistente che legge la repo ti dice prima cosa puoi fare, poi cosa migliorerebbe per primo il tuo sistema.
- **OpenClaw: da dove cominciare** (`docs/OPENCLAW-COME-INIZIARE.md`, in inglese `OPENCLAW-GETTING-STARTED.md`): per chi l'ha già installato, sei tappe nell'ordine in cui le rifarei. Sicurezza, primo agente e squadra, canali (WhatsApp di serie o un ponte su OpenWA, Slack a eventi), memoria (file dell'agente, vault, correzioni portate agli agenti), modelli e risparmio (abbonamenti, modello per mestiere, riserve, contesto snello), vocali trascritti in locale. Ogni tappa ha il suo «fatto quando», i comandi di OpenClaw 2026.9 e i rimandi alle schede e ai pacchetti.

## 3.1.0 (2026-12-06)

- **Le pipeline diventano skill.** Ogni lavoro che si ripete diventa una skill `pipeline-<nome>` che Claude carica da solo quando quel lavoro arriva, con 2-3 punti di ok invece di uno per passo e un registro di una riga per giro. `/second-brain:crea-pipeline` prende il posto di `definisci-pipeline`: sei domande, la skill mostrata intera prima di scriverla, una prova a secco. Il file unico `PIPELINE.md` e lo `STORICO.md` non ci sono più: chi li usava scrive «converti le mie pipeline».
- **Registro delle pipeline** (`registro_pipeline.py`): conta giri, ok al primo colpo e ok di fila, dice quale passo viene corretto più spesso e, dopo cinque ok di fila, propone di togliere un punto di controllo. Mai per invii a persone vere, spese, pubblicazioni e cancellazioni.
- **Guida alle pipeline** nel pacchetto `skill-pipeline-di-lavoro`: come è fatto il mio sistema (regista e specialisti, brief → lavoro → controllo → ok), cosa ho cambiato strada facendo e l'esercizio «la tua prima pipeline». Provata con una sessione vera di Claude Code partita da una cartella vuota.
- **La mia squadra di agenti, con le skill**: il pacchetto `agenti-squadra-per-ruolo` ha i ruoli per OpenClaw e per Claude Code, le skill scritte da me ripulite dai miei dati e l'elenco delle skill di terzi con la fonte.
- **Server e OpenClaw** (`docs/SERVER-E-OPENCLAW.md`): come scegliere un server, PC o server, trascrizioni in locale, OpenClaw spiegato a chi parte da zero e le domande frequenti (cos'è una pipeline, pipeline o skill, perché OpenClaw, le alternative).
- Due prompt nuovi nel README: la prima pipeline, server e squadra di agenti.
- **79 pacchetti** (erano 78).

## 3.0.0 (2026-12-05)

- **Il piano non si ferma a 3 passi.** L'onboarding mette nel piano ogni scheda che ti serve, in ordine: prima non perdere, poi non rispiegare, poi non rifare, poi delegare. I primi 3 sono «Inizia da qui», gli altri sono numerati e li fai quando vuoi. Ogni scheda ha un'etichetta: ti serve, ce l'hai ma si può migliorare, ce l'hai già, da chiarire, non adesso.
- **Modo confronto.** `/second-brain:onboarding confronta` (in inglese `compare`) è per chi ha già un setup suo: niente esercizio iniziale, confronto scheda per scheda, e se il tuo setup è migliore su un punto te lo dice.
- **Riconosce cosa hai già.** Tutte le 107 schede hanno i «segni» che l'onboarding cerca sul disco (prima 36 su 96).
- **Prompt da incollare nel README** e un `CLAUDE.md` per l'assistente che legge la repo: un Claude che apre il kit sa da dove consigliarti di partire.
- **Tutti i pacchetti provati davvero.** Ognuno installato, provato e tolto in una cartella utente finta; 12 correzioni, fra cui un percorso che poteva uscire dalla cartella del cliente. Gli esiti sono in `docs/PROVA-*.md`.
- **Schede nuove**: commit senza chiavi, repo solo private, contraddizioni nella memoria di notte, più temi in un elenco, «a che punto siamo», task verificate sulla fonte, come sta il sistema, trascrizioni in locale, brain di squadra, metodo di design, pipeline del copy, video dal copione.
- **78 pacchetti** (erano 64): i nuovi coprono le schede sopra, più il deck con la scaletta prima, il pannello di controllo locale e il file unico delle chiavi.
- **Dal brain personale a quello della squadra**: una sezione nuova nel README e un pacchetto con i file di partenza.
- Tolta: le 12 skill di design sempre accese. Ora c'è il metodo di design (prima l'idea, poche skill per fase); il perché è in `catalogo/scartati.md`.
- `skill-media` provata con il Codex vero su Linux.
- **Dopo una revisione del codice**, corretti 15 difetti dei pacchetti: accenti su Windows negli hook, un hook non blocca più il messaggio se riceve un'opzione sbagliata, il controllo prima del commit vede anche le chiavi nei `.docx` e i file `.pem`, i controlli di salute non si fermano più su un errore, il pannello esclude i file che sembrano contenere una chiave. Elenco in `docs/PROVA-PACCHETTI.md`.

## 2.2.0 (2026-12-02)

- Nuova: la memoria a livelli (cosa è sempre letto, cosa si cerca, cosa si archivia).
- Nuova: i controlli a strati: prima, durante, dopo e di notte.
- Nuova: deck e slide, prima la scaletta approvata e poi la grafica.
- Nuova: demo e prototipi in un posto privato, con la copia pubblica solo su mia decisione.
- Nuova: il mio pannello di controllo, in cinque domande.

## 2.1.0 (2026-12-02)

- Nuova: testi di altri letti da un Claude senza strumenti, con risposta in JSON validato.
- Nuova: prima di modificare, parto da quello che è online (pagine e rami condivisi).
- Nuova: un automatismo che legge commenti deve sapere chi li ha scritti.
- Aggiornata: quando Claude viene bloccato, l'ok vale solo nella sessione che agisce.

## 2.0.0 (2026-11-27)

Prima versione pubblica su GitHub.

- **Onboarding nuovo.** Prima studia il sistema che hai già (con il tuo permesso; il primo sguardo è in sola lettura), poi ti dà un primo risultato concreto, una mappa e un piano di al massimo 3 passi. Il livello si legge area per area, non si chiede. Dopo 14 giorni rifà le stesse misure.
- **Catalogo.** 88 schede in 8 aree (memoria, ricerca, impara, automazioni, agenti, canali, skill, sicurezza), ognuna con «quando non ti serve». Indice in `catalogo/README.md`.
- **Cosa ho scartato.** 45 voci provate o valutate e lasciate, con il motivo: `catalogo/scartati.md`.
- **Pacchetti.** 64 pacchetti pronti da copiare in `pacchetti/`, ognuno con un LEGGIMI che dice cosa fa, dove si copia e come si toglie.
- **Installazione.** Marketplace alla radice della repo (`/plugin marketplace add fixerdigitale/second-brain-kit`), zip, oppure solo catalogo. Guida in `docs/INSTALL.md` (in italiano `docs/INSTALLA.md`).
- **Skill del plugin.** Tutte tranne `onboarding` e `aiuto` si aprono solo a mano o dall'onboarding, così non stanno nel contesto di ogni sessione.
- Schede e README in italiano e in inglese.

## 1.0.0

Kit distribuito solo come zip, con onboarding a otto tappe pensato per chi inizia.

---

## English

### 3.2.0 (2026-12-07)

- **Audit your setup and get a personal upgrade plan, with nothing to install.** New `upgrade/` folder: give your Claude `upgrade/en/AUDIT.md` and it looks at what you already use across 12 components (context, memory, notes, search and vector database, skills, hooks, MCP, data, automations, backup, agents, server), with a 0-3 level and evidence for each. Then it writes **your** plan: every step comes from a problem you told it or a gap it saw in your files, and plugs into the tools you already use. It adds, never replaces.
- **The upgrade ladder** (`upgrade/en/SCALA.md`): six steps from the basics to a server (don't lose, don't re-explain, find again, don't redo, delegate, always on), with prerequisites, time and cost.
- **One card per component** (`upgrade/en/componenti/`): how to check, prerequisites, when you don't need it, what to add to the tool you already use, steps that leave what you have untouched, test, how to go back.
- The README map moves to the top, with the audit prompt to paste. `CLAUDE.md` has a step 0 for the assistant.

### 3.1.1 (2026-12-07)

- **A company pipeline gets a go-ahead before it goes live.** `/second-brain:crea-pipeline` has a new step: once written, a pipeline is a draft used by hand; if it works for a company (company data or accounts, colleagues, a server, a scheduled job), whoever looks after AI in the company reads it (access, ok points, no keys) before it goes live. The skill template has a "Via libera" (go-ahead) line. Same step in the `skill-pipeline-di-lavoro` package and in guide 08.
- **The map of what you can do**, at the top of the README: every plugin command, the catalog, the packages, the dropped items and the server guide, each with what it's for. `CLAUDE.md` has the short map too: an assistant reading the repository first tells you what you can do, then what would improve your setup first.
- **OpenClaw: where to start** (`docs/OPENCLAW-GETTING-STARTED.md`, Italian `OPENCLAW-COME-INIZIARE.md`): for people who have already installed it, six steps in the order I would take them again. Security, first agent and team, channels (built-in WhatsApp or an OpenWA bridge, Slack by events), memory (agent files, vault, corrections carried to agents), models and saving money (subscriptions, model per job, fallbacks, lean context), voice notes transcribed locally. Each step has its own "done when", OpenClaw 2026.9 commands and links to the cards and packages.

### 3.1.0 (2026-12-06)

- **Pipelines become skills.** Each job that repeats becomes a `pipeline-<name>` skill that Claude loads when that job comes up, with 2-3 ok points instead of one per step and a one-line-per-run log. `/second-brain:crea-pipeline` replaces `definisci-pipeline`: six questions, the whole skill shown before it is written, a dry run. The single `PIPELINE.md` file and `STORICO.md` are gone: if you used them, say "convert my pipelines".
- **Pipeline log** (`registro_pipeline.py`): counts runs, first-time oks and oks in a row, says which step gets corrected most and, after five oks in a row, suggests removing one check. Never for messages to real people, spending, publishing or deleting.
- **Pipeline guide** in the `skill-pipeline-di-lavoro` package: how my setup works (director and specialists, brief → work → check → ok), what I changed along the way and the "your first pipeline" exercise. Tested with a real Claude Code session started from an empty folder.
- **My agent team, with its skills**: the `agenti-squadra-per-ruolo` package has the roles for OpenClaw and for Claude Code, the skills I wrote with my data removed and the list of third-party skills with their source.
- **Server and OpenClaw** (`docs/SERVER-AND-OPENCLAW.md`): how to choose a server, PC or server, local transcription, OpenClaw for beginners and the FAQ (what a pipeline is, pipeline or skill, why OpenClaw, the alternatives).
- Two new prompts in the README: your first pipeline, server and agent team.
- **79 packages** (78 before).

### 3.0.0 (2026-12-05)

- **The plan no longer stops at 3 steps.** The onboarding puts every card that fits you into the plan, in order: don't lose, don't re-explain, don't redo, delegate. The first 3 are "Start here", the others are numbered and you do them when you like. Every card gets a label: fits you, you have it but it could be better, you already have it, to clarify, not now.
- **Compare mode.** `/second-brain:onboarding compare` (Italian `confronta`) is for people who already have their own setup: no first exercise, a card-by-card comparison, and it tells you where your setup is better.
- **It recognises what you already have.** All 107 cards now carry the "signs" the onboarding looks for on disk (36 of 96 before).
- **Prompts to paste in the README** and a `CLAUDE.md` for the assistant reading the repo: a Claude that opens the kit knows where to suggest you start.
- **Every package really tested.** Each one installed, tried and removed in a fake user folder; 12 fixes, including a path that could leave the client folder. Results in `docs/PROVA-*.md`.
- **New cards**: commits without keys, private-only repos, nightly memory contradictions, several topics in one list, "where are we", tasks checked at the source, how the system is doing, local transcripts, team brain, design method, copy pipeline, video from the script.
- **78 packages** (64 before): the new ones cover the cards above, plus the deck with the outline first, the local control panel and the single keys file.
- **From a personal brain to a team one**: a new README section and a package with starter files.
- Removed: the 12 design skills always on. Replaced by the design method (idea first, few skills per phase); the reason is in `catalog/discarded.md`.
- `skill-media` tested with the real Codex on Linux.
- **After a code review**, 15 package defects fixed: accents on Windows in the hooks, a hook no longer blocks your message when it gets a wrong option, the pre-commit check also sees keys in `.docx` files and `.pem` files, health checks no longer stop on an error, the panel leaves out files that look like they hold a key. List in `docs/PROVA-PACCHETTI.md`.

### 2.2.0 (2026-12-02)

- New: memory in levels (what is always read, what is searched, what is archived).
- New: checks in layers: before, during, after and overnight.
- New: decks and slides, approved outline first and graphics after.
- New: demos and prototypes in a private place, with the public copy only on my decision.
- New: my control panel, in five questions.

### 2.1.0 (2026-12-02)

- New: other people's text read by a Claude with no tools, answering in validated JSON.
- New: before editing, I start from what is live (shared pages and branches).
- New: an automation that reads comments must know who wrote them.
- Updated: when Claude is blocked, an ok only counts in the session that acts.

### 2.0.0 (2026-11-27)

First public release on GitHub.

- **New onboarding.** First it studies the setup you already have (with your permission; the first look is read-only), then gives you a first concrete result, a map and a plan of at most 3 steps. Your level is read area by area, not asked. After 14 days it takes the same measurements again.
- **Catalog.** 88 cards in 8 areas (memory, search, learning, automations, agents, channels, skills, security), each with "when you don't need it". Index in `catalog/README.md`.
- **What I dropped.** 45 entries tried or evaluated and set aside, with the reason: `catalog/discarded.md`.
- **Packages.** 64 ready-to-copy packages in `pacchetti/`, each with a LEGGIMI (read-me) saying what it does, where it goes and how to remove it.
- **Install.** Marketplace at the repo root (`/plugin marketplace add fixerdigitale/second-brain-kit`), zip, or catalog only. Guide in `docs/INSTALL.md` (Italian: `docs/INSTALLA.md`).
- **Plugin skills.** All of them except `onboarding` and `aiuto` open only by hand or from the onboarding, so they don't sit in the context of every session.
- Cards and README in Italian and English.

### 1.0.0

Kit shared as a zip only, with an eight-stage onboarding aimed at beginners.
