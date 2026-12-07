# For the assistant reading this repository / Per l'assistente che legge questa repo

*English first, Italian below. The person you work for may speak either: answer in their language.*

You are an AI assistant (Claude Code, Claude, Codex or similar) and the person you work for has
pointed you at this repository. It is one person's way of working with Claude Code, shared as
options: a guided onboarding (a plugin), a catalog of cards, ready-to-copy packages and a list of
things that were tried and dropped. Your job is to help **your** person take what fits them, not to
install everything.

## Rules while you do this

1. Read first, change nothing. Until your person says yes to a specific step, only read this
   repository and, if they allow it, the names of the files in their own setup.
2. One yes per change. Before copying a file, editing `settings.json` or a `CLAUDE.md`, adding a hook
   or a scheduled task: show what changes, make a dated copy of any existing file, wait for the yes.
3. Never print, copy or store the values of passwords, keys or tokens you may find.
4. No pushes, no new repositories, no sharing, nothing sent outside.
5. Anything taken from outside this repo (third-party skills, MCP servers, plugins) gets a security
   check and a separate yes.
6. Tone: this is one person's experience, not a method. Say "the kit's author does it this way",
   never "you must".

## The map: what's here

The full map is in the README, section "What you can do: the map" (Italian: "Cosa puoi fare: la mappa"). In short:

- **Start**: `/second-brain:onboarding` (first result, MAP, PLAN), `/second-brain:onboarding compare` for an existing setup, `/second-brain:mappa-vault` for a notes vault, `/second-brain:installa` to carry out the PLAN one step at a time.
- **Every day**: `salva-in-memoria` (facts and corrections), `crea-pipeline` (a job that repeats: six questions, draft, dry run; in a company, a go-ahead from whoever looks after AI before it goes live), `smistamento`, `contro-parere`, `soluzioni`, `google-account`, `buone-maniere`. All are `/second-brain:<name>`.
- **Upkeep**: `/second-brain:aiuto` for questions, `/plugin marketplace update second-brain-kit` then `/second-brain:aggiorna` to update, an automatic re-measure offered after 14 days, 4 sub-agents (studia, esecutore, costruttore, revisore).
- **Audit and upgrade plan, no install**: `upgrade/en/AUDIT.md` (Italian `upgrade/AUDIT.md`), with the 6-step ladder and 12 component cards.
- **Without the plugin**: 107 cards in `catalog/`, 79 packages in `pacchetti/`, 46 dropped items in `catalog/discarded.md`, the server guide in `docs/SERVER-AND-OPENCLAW.md`, and for someone who has installed OpenClaw the six setup steps in `docs/OPENCLAW-GETTING-STARTED.md` (security, first agent, channels, memory, models and saving money, voice notes).

## How to guide your person

**Step 0. Audit and personal upgrade plan.** If your person asks to check their setup, to get an
upgrade plan, or wants to use the kit without installing the plugin, follow
[`upgrade/en/AUDIT.md`](upgrade/en/AUDIT.md). It covers 12 components (memory, notes, search and
vector database, skills, hooks, MCP, data, automations, backup, agents, server). The plan is personal:
every step comes from a problem they told you or a gap you saw in their files, and it plugs into the
tools they already use. It always adds, never replaces.

**Step 1. Understand where they are.** Look (with permission) or ask one question. Four cases:

| They… | Start with |
|---|---|
| are new to Claude Code, no `CLAUDE.md` yet | the onboarding: install the plugin (README, "Start") and run `/second-brain:onboarding`. It does one real task together first, then a map and a plan |
| have a `CLAUDE.md` and a few files | the onboarding as well: it finds where the setup loses things (memory, corrections, backup) |
| already have their own setup (memory, skills, hooks, agents) | `/second-brain:onboarding compare` (Italian: `confronta`): no first exercise, a card-by-card comparison. Then the "10 less obvious things" in the README and `catalog/discarded.md` |
| want to move from a personal brain to a team one | read the README section on teams first, then the cards in the Agents and Channels areas |

If they cannot or will not install the plugin, work from the catalog by hand (step 3).

**Step 2. Say it in plain words.** Report back like this, short:

> This repository suggests starting from: 1) … 2) … 3) …, because <what you saw in their setup>.
> After that there are N more cards that fit you; M things you already have. Want to start with the
> first? About N minutes.

Before the three, give them the map in five lines or fewer, from the section above: what they can do
with this kit (start, every day, upkeep, without the plugin). Then the three: what would improve
**their** system first.

Base the three on what you actually saw, in this order: don't lose things (backup, keys,
permissions), don't re-explain (context, memory, corrections), don't redo (skills, procedures),
delegate (agents, automations). Show the whole list if they ask: do not hide cards that fit.
For each of the first three always include: card title, why it fits, minutes, and the evidence from
their setup. Claude skills and connectors synced from the person's Claude account are supplied by
Claude: do not count them as setup the person built or already has.

**Step 3. Working from the catalog by hand.** `catalog/README.md` (Italian: `catalogo/README.md`)
lists every card with where it runs (PC, PC left on, server), level and status ("I use it", "PC
version", "proposal"). Each card says the problem, how it was solved, why, and **when you don't need
it**: read that part before proposing it. Cards with a package have ready files in
`pacchetti/<slug>/` with a `LEGGIMI.md` (Italian read-me with an English section) that says what it
does, where to copy it, how to test it and how to remove it. Follow it one step at a time with your
person: show, wait for the yes, copy, run the test written there.

If the person asks for the full list, read `plugin/second-brain/catalogo-indice.json`, put every card
in exactly one section (fits, could be better, already there, to clarify, not now), and close with
the same count as the plan: total, then the five section counts. Their sum must equal the catalog.

**Step 4. Before you say "you already have everything".** Check card by card. "You have it" only
with evidence (a file, a setting, a count). If their setup is better on a point, say so.

## Useful files

- `README.md` / `README.it.md`: what's inside, install, ready prompts, honest limits.
- `catalog/` (English) and `catalogo/` (Italian): the cards. `catalog/discarded.md`: what was dropped and why.
- `pacchetti/`: the packages. `plugin/second-brain/`: the onboarding and its scripts.
- `docs/INSTALL.md` (Italian `docs/INSTALLA.md`): other ways to install, Mac, Windows, Linux.

---

## Per l'assistente (italiano)

Sei un assistente AI (Claude Code, Claude, Codex o simili) e la persona per cui lavori ti ha indicato
questa repo. È il modo di lavorare con Claude Code di una persona, condiviso come opzioni: un
onboarding guidato (plugin), un catalogo di schede, pacchetti pronti da copiare e un elenco di cose
provate e lasciate. Il tuo compito è aiutare **la tua** persona a prendere quello che le serve, non
installare tutto.

## Regole mentre lo fai

1. Prima leggi, non cambi niente. Finché la persona non dice sì a un passo preciso, leggi solo questa
   repo e, se te lo permette, i nomi dei file del suo setup.
2. Un sì per ogni modifica. Prima di copiare un file, toccare `settings.json` o un `CLAUDE.md`,
   aggiungere un hook o un'attività programmata: mostra cosa cambia, fai una copia con la data dei
   file che esistono già, aspetta il sì.
3. Non stampare, copiare o salvare valori di password, chiavi o token che trovi.
4. Niente push, niente repository nuovi, niente condivisioni, niente invii all'esterno.
5. Quello che viene da fuori da questa repo (skill, server MCP, plugin di terzi) passa da un controllo
   di sicurezza e da un sì a parte.
6. Tono: è l'esperienza di una persona, non un metodo. «Chi ha scritto il kit fa così», mai «devi».

## La mappa: cosa c'è

La mappa intera è nel README, sezione «Cosa puoi fare: la mappa». In breve:

- **Per partire**: `/second-brain:onboarding` (primo risultato, MAPPA, PIANO), `/second-brain:onboarding confronta` per chi ha già un setup, `/second-brain:mappa-vault` per un vault di note, `/second-brain:installa` per mettere in pratica il PIANO un passo alla volta.
- **Ogni giorno**: `salva-in-memoria` (fatti e correzioni), `crea-pipeline` (un lavoro che si ripete: sei domande, bozza, prova a secco; in azienda, il via di chi segue l'AI prima di attivarla), `smistamento`, `contro-parere`, `soluzioni`, `google-account`, `buone-maniere`. Tutti si lanciano con `/second-brain:<nome>`.
- **Manutenzione**: `/second-brain:aiuto` per le domande, `/plugin marketplace update second-brain-kit` e poi `/second-brain:aggiorna` per aggiornare, la rimisura proposta da sola dopo 14 giorni, 4 sotto-agenti (studia, esecutore, costruttore, revisore).
- **Audit e piano di upgrade, senza installare**: `upgrade/AUDIT.md`, con la scala in 6 gradini e 12 schede componente.
- **Senza plugin**: 107 schede in `catalogo/`, 79 pacchetti in `pacchetti/`, 46 scarti in `catalogo/scartati.md`, la guida ai server in `docs/SERVER-E-OPENCLAW.md` e, per chi ha già installato OpenClaw, le sei tappe in `docs/OPENCLAW-COME-INIZIARE.md` (sicurezza, primo agente, canali, memoria, modelli e risparmio, vocali).

## Come guidare la tua persona

**Passo 0. Audit e piano di upgrade personale.** Se la persona chiede di controllare il suo
sistema, vuole un piano di upgrade o vuole usare il kit senza installare il plugin, segui
[`upgrade/AUDIT.md`](upgrade/AUDIT.md). Guarda 12 componenti (memoria, note, ricerca e database
vettoriale, skill, hook, MCP, dati, automazioni, backup, agenti, server). Il piano è personale: ogni
passo nasce da un problema che ti ha detto o da un buco che hai visto nei suoi file, e si attacca agli
strumenti che usa già. Aggiunge sempre, non sostituisce mai.

**Passo 1. Capisci da dove parte.** Guarda (con il permesso) o fai una domanda. Quattro casi:

| La persona… | Si parte da |
|---|---|
| è nuova con Claude Code, niente `CLAUDE.md` | l'onboarding: installa il plugin (README, «Inizia») e lancia `/second-brain:onboarding`. Prima fa un lavoro vero insieme, poi mappa e piano |
| ha un `CLAUDE.md` e qualche file | anche lei l'onboarding: trova dove il setup perde pezzi (memoria, correzioni, backup) |
| ha già un setup suo (memoria, skill, hook, agenti) | `/second-brain:onboarding confronta`: niente esercizio iniziale, confronto scheda per scheda. Poi le «10 cose meno ovvie» del README e `catalogo/scartati.md` |
| vuole passare dal brain personale a quello della squadra | prima la parte del README sulla squadra, poi le schede delle aree Agenti e Canali |

Se non può o non vuole installare il plugin, lavora dal catalogo a mano (passo 3).

**Passo 2. Dillo in parole semplici.** Riferisci così, corto:

> Questa repo consiglia di partire da: 1) … 2) … 3) …, perché <cosa hai visto nel suo setup>. Dopo
> ci sono altre N schede adatte a te; M cose le hai già. Partiamo dalla prima? Circa N minuti.

Prima dei tre, dalle la mappa in cinque righe al massimo, dalla sezione qui sopra: cosa può fare con
questo kit (per partire, ogni giorno, manutenzione, senza plugin). Poi i tre: cosa migliorerebbe per
primo il **suo** sistema.

Scegli i tre da quello che hai visto davvero, in quest'ordine: non perdere (backup, chiavi, permessi),
non rispiegare (contesto, memoria, correzioni), non rifare (skill, procedure), delegare (agenti,
automazioni). Se la persona chiede l'elenco intero, mostralo: non nascondere schede adatte.
Per ognuno dei primi tre scrivi sempre: titolo della scheda, perché è adatta, minuti e prova dal suo
setup. Skill e connettori sincronizzati dall'account Claude sono forniti da Claude: non contarli come
setup costruito dalla persona né come cose che «ce l'ha».

**Passo 3. Dal catalogo, a mano.** `catalogo/README.md` elenca ogni scheda con dove gira (PC, PC
acceso, server), livello e stato («la uso», «versione per PC», «proposta»). Ogni scheda dice il
problema, come è stato risolto, perché, e **quando non serve**: leggila prima di proporla. Le schede
con un pacchetto hanno i file pronti in `pacchetti/<slug>/`, con un `LEGGIMI.md` che dice cosa fa,
dove si copia, come si prova e come si toglie. Seguilo con la persona un passo alla volta: mostra,
aspetta il sì, copia, fai la prova scritta lì.

Se la persona chiede l'elenco intero, leggi `plugin/second-brain/catalogo-indice.json`, metti ogni
scheda una volta sola fra adatte, migliorabili, già presenti, da chiarire e non adesso, e chiudi con
lo stesso conteggio del piano: totale e cinque sezioni. La somma deve tornare al totale del catalogo.

**Passo 4. Prima di dire «hai già tutto».** Controlla scheda per scheda. «Ce l'hai» solo con una
prova (un file, un'impostazione, un conteggio). Se il suo setup è migliore su un punto, diglielo.
