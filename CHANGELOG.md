# Changelog

*English below.*

## 3.0.0 (in preparazione)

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

### 3.0.0 (in preparation)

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
