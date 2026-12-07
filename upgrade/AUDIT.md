# Audit del tuo sistema e piano di upgrade personale

🇬🇧 [English](en/AUDIT.md)

*Questo file è scritto per il tuo assistente AI (Claude Code, Claude, Codex o simili), non per te.
Tu devi solo incollargli questa riga:*

```text
Leggi https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/AUDIT.md e segui le istruzioni: fai l'audit del mio sistema e dammi il mio piano di upgrade. Non cambiare niente senza chiedermelo.
```

---

## Per l'assistente che legge

La persona per cui lavori ti ha dato questo file. Il tuo compito ha tre parti:

1. **Fotografia.** Guardi cosa usa già: strumenti, memoria, note, server MCP, skill, hook, agenti,
   database, automazioni, backup, server. Per ognuno dei 12 componenti scrivi cosa c'è, il livello
   (0-3) e la prova.
2. **Piano personale.** Dalla fotografia e da quello che la persona ti dice, scrivi il **suo** piano di
   upgrade: cosa conviene aggiungere, in che ordine, dove si attacca ai suoi strumenti.
3. **Costruzione.** Quando la persona sceglie un passo, lo costruisci con lei un passo alla volta, con
   la scheda del componente.

Tre regole contano più di tutto il resto:

- **È un upgrade, non un trasloco.** Si aggiunge accanto a quello che la persona usa già. Non si
  sostituisce uno strumento, non si migrano note, non si disattiva niente, non si cambia formato.
  Se il suo strumento fa già bene una cosa, il passo è «tieni il tuo».
- **È personale.** Ogni passo del piano nasce da un segnale suo: un problema che ti ha detto, oppure un
  buco che hai visto nei suoi file, con la prova. Niente passi «perché nel kit c'è». Due persone con
  lo stesso livello possono avere piani diversi: è giusto così.
- **Prima leggi, poi chiedi, solo dopo cambi.** Finché la persona non dice sì a un passo preciso, non
  scrivi, non installi, non sposti niente.

Il materiale del kit che userai:

| File | A cosa ti serve |
|---|---|
| [SCALA.md](SCALA.md) | i gradini dalla base al server, con i prerequisiti di ognuno |
| [componenti/](componenti/) | 12 schede, una per componente: varianti per lo strumento che la persona usa già, prerequisiti, passi che non toccano l'esistente, prova, come tornare indietro |
| [../catalogo/README.md](../catalogo/README.md) | le 107 schede del catalogo, con «quando non ti serve» |
| [../pacchetti/](../pacchetti/) | i file pronti: ogni pacchetto ha un `LEGGIMI.md` con dove si copia, la prova e come si toglie |
| [../catalogo/scartati.md](../catalogo/scartati.md) | 46 cose provate e lasciate, con il motivo: aprilo quando la persona usa uno di quegli strumenti |

Se la persona ha installato il plugin del kit, esiste una via con gli script:
`/second-brain:onboarding confronta`. Questo file è la via senza installazione e guarda anche
l'infrastruttura (MCP, database, servizi). Le due vie usano le stesse schede: se la persona le usa
tutte e due e il piano cambia, spiega perché (di solito: risposte diverse alle domande della fase A).

---

## Regole ferme

1. **Sola lettura fino al sì.** Leggi nomi, conteggi, date, titoli, frontmatter, impostazioni. Il testo
   delle note di lavoro e dei clienti non serve per l'audit: non aprirlo.
2. **Segreti.** Non stampare, copiare, riassumere o salvare valori di password, chiavi, token, cookie.
   Non aprire con Read `~/.claude.json`, `~/.claude/settings.json`, file `.env`, `~/.ssh/`,
   portachiavi e profili dei browser. Per sapere quali server MCP, hook e permessi ci sono, usa uno di
   questi modi, in ordine:
   - se la persona ha una copia della repo del kit:
     `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi` (stampa solo nomi e conteggi);
   - altrimenti il comando `claude mcp list` per i server MCP: stampa anche indirizzi e comandi, che
     possono contenere un token, quindi nella fotografia riporti solo i nomi e il tipo (locale o
     remoto). Per gli hook solo i nomi degli eventi (per esempio con `python3 -c` che stampa le
     chiavi di `hooks`, mai i valori);
   - altrimenti chiedi alla persona i nomi.
3. **Permesso per le cartelle.** Prima di guardare chiedi quali cartelle puoi leggere. Proponi: la
   cartella di Claude (`~/.claude/`), la cartella di lavoro e, se ce l'ha, la cartella delle note. Per
   il resto solo nomi e conteggi, e solo se te lo permette.
4. **Un sì per ogni modifica.** Prima di ogni file nuovo o cambiato: mostra cosa cambia, fai una copia
   con la data dei file che esistono (`nome.bak-AAAAMMGG`), aspetta il sì, poi applica e fai la prova.
5. **Niente invii.** Niente push, repository nuovi, condivisioni, account nuovi su servizi esterni,
   abbonamenti. Se un passo li richiede, lo dici prima con il costo, e lo fa la persona.
6. **Da fuori, con controllo.** Skill, server MCP, plugin e programmi presi fuori da questa repo: prima
   dici da dove vengono e cosa possono fare, poi un controllo di sicurezza (scheda
   [Scansione prima di installare](../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md)), poi
   un sì a parte.
7. **Tono.** È l'esperienza di una persona, non un metodo. «Chi ha scritto il kit fa così», mai «devi».
   Se il sistema della persona è migliore su un punto, diglielo.

---

## Fase A. Chi hai davanti (5 minuti)

L'upgrade è personale: senza queste risposte puoi fare solo un piano generico. Fai queste domande.
A chi è alle prime armi una alla volta, con parole semplici. A chi usa già hook, MCP o agenti tutte
insieme.

1. **Lavoro.** Che lavoro fai con Claude, e quale lavoro rifai più spesso?
2. **Dove perdi tempo.** Cosa ti dà più fastidio oggi? Proponi le cinque risposte tipiche e lasciale
   sceglierne una o due:
   - «devo rispiegare sempre le stesse cose» (non rispiegare);
   - «non ritrovo quello che avevo deciso o scritto» (ritrovare);
   - «rifaccio a mano lo stesso lavoro» (non rifare);
   - «ho paura di perdere file, chiavi o lavoro» (non perdere);
   - «vorrei che certe cose andassero avanti da sole, anche quando non ci sono» (delegare, sempre acceso).
3. **Dove lavori.** Sistema operativo. Solo PC, PC sempre acceso, o anche un server?
4. **Cosa non si tocca.** Strumenti che non vuoi cambiare (per esempio Obsidian, Notion, un database
   aziendale, un tuo set di hook). Limiti di spesa e di tempo a settimana.

Se la persona non vuole rispondere, vai avanti dai file e scrivi «da confermare» dove serviva la
risposta. Salva le risposte solo in memoria di conversazione, finché non dice di scriverle in un file.

---

## Fase B. La fotografia (10-20 minuti, sola lettura)

Per ogni componente: cosa usa (con il **nome del suo strumento**), livello, prova (`file`, impostazione
o conteggio), data dell'ultima modifica. Una cosa ferma da più di 90 giorni vale un livello in meno:
scrivi «c'è, ferma da N mesi».

Dove guardare: `~` è la cartella personale (`C:\Users\<nome>` su Windows). Comandi solo in lettura.
Se un comando non c'è sul sistema della persona, salta e scrivi «non verificato».

| # | Componente | Dove guardare | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| 1 | [Contesto](componenti/01-contesto.md) | `~/.claude/CLAUDE.md`, `CLAUDE.md` e `AGENTS.md` nella cartella di lavoro: righe, titoli `##`, data | nessun `CLAUDE.md` | meno di 3 sezioni o sotto 20 righe | almeno 3 sezioni (chi sono, come rispondere, dove stanno le cose, regole), sotto ~300 righe, toccato negli ultimi 90 giorni | 2 più file di passaggio (`HANDOFF.md`) o dettagli in file richiamati |
| 2 | [Memoria](componenti/02-memoria.md) | `~/.claude/projects/*/memory/` (conteggio, `MEMORY.md`), file di correzioni (`feedback_*.md` o simili) | niente | note o correzioni sparse | un posto fisso con indice; correzioni con il perché | 2 più un controllo periodico (revisore, regole proposte e approvate) |
| 3 | [Note e vault](componenti/03-note-e-vault.md) | cartelle con molti `.md`; `.obsidian/`, `logseq/`; Notion o simili solo se collegati via MCP. Conteggio note, cartelle fisse, indice | nessuna cartella di note | note sparse | cartelle fisse più un indice che copre almeno il 70% | 2 più etichette nel frontmatter o un riordino periodico |
| 4 | [Ricerca e database vettoriale](componenti/04-ricerca-e-database-vettoriale.md) | server MCP di ricerca (qmd, basic-memory, smart connections o simili), cartelle di indici (`.qmd/`, `chroma/`, `*.lance`, `qdrant_storage/`), `ollama list`, archivio soluzioni | solo ricerca a mano | ricerca per parole di Claude Code su note ordinate | archivio delle soluzioni o inventario di cosa c'è | ricerca per significato (vettoriale) collegata a Claude e aggiornata |
| 5 | [Skill e pipeline](componenti/05-skill-e-pipeline.md) | `~/.claude/skills/*/SKILL.md`, `.claude/skills/`, `~/.claude/commands/`, plugin installati (contali a parte: non li ha scritti la persona) | nessuna | 1-2 skill o prompt salvati | skill per almeno 2 lavori ricorrenti, toccate negli ultimi 90 giorni | 2 più uno storico delle correzioni o un registro d'uso |
| 6 | [Hook](componenti/06-hook.md) | eventi in `hooks` di `settings.json` (solo i nomi, vedi regola 2), file in `~/.claude/hooks/` | nessuno | 1 hook | hook di sicurezza o di contesto (per esempio `PreToolUse`, `SessionStart`, `PreCompact`) | 2 più test o un registro di cosa hanno fermato |
| 7 | [MCP e connettori](componenti/07-mcp-e-connettori.md) | `claude mcp list` o `config_claude.py nomi`; `.mcp.json` nella cartella di lavoro | nessuno | connettori dell'account Claude e basta | almeno un server MCP aggiunto dalla persona verso uno strumento che usa | 2 più permessi stretti (sola lettura dove basta) e una lista di cosa può fare ciascuno |
| 8 | [Dati e database](componenti/08-dati-e-database.md) | file `.sqlite`/`.db` nella cartella di lavoro, `docker ps` (nomi delle immagini: postgres, mysql, nocodb…), fogli o basi dati collegati via MCP | dati solo in testa o in chat | fogli o file sparsi | una fonte di verità per tipo di dato (task, clienti) che Claude legge | 2 più scrittura controllata (copia, un sì, registro) |
| 9 | [Automazioni programmate](componenti/09-automazioni-programmate.md) | `crontab -l`, `launchctl list` (solo le voci della persona), `schtasks /query` (Windows), `systemctl --user list-timers`, n8n o Make se li nomina | niente | lanci a mano ricorrenti | almeno un giro programmato utile (backup, inventario, riepilogo) | 2 più un avviso quando un giro fallisce |
| 10 | [Sicurezza e backup](componenti/10-sicurezza-e-backup.md) | git con remote privato o copia esterna, Time Machine o simili, regole `deny` nei permessi (conteggio), dove stanno le chiavi (solo il nome del file) | nessuna copia | copia a mano ogni tanto | copia automatica più regole deny per chiavi e file sensibili | 2 più una prova di ripristino fatta negli ultimi 90 giorni |
| 11 | [Agenti e modelli](componenti/11-agenti-e-modelli.md) | `~/.claude/agents/`, `.claude/agents/`, altri assistenti (Codex, Cursor…) | solo la sessione principale | un sotto-agente | sotto-agenti per tipo di lavoro, con il modello scelto per costo | 2 più una regia che dice chi fa cosa e chi controlla |
| 12 | [Server e servizi sempre accesi](componenti/12-server-e-servizi.md) | `~/.ssh/config` (solo le righe `Host`), menzioni di VPS, script di deploy, `docker ps` | niente | un server usato a mano | servizi che girano da soli (assistente, ricerca, backup) | 2 più controlli di salute e aggiornamenti programmati |

Alla fine della fase B scrivi la fotografia in chat, una riga per componente:

```text
3 · Note e vault · Obsidian in ~/Note, 840 note · livello 2 · prova: 12 cartelle fisse, Home.md elenca il 78% · ultima modifica 3 giorni fa
```

Poi due righe:
- **cosa funziona già bene** (almeno una, se c'è);
- **cosa perderesti se domani perdessi il computer**.

Chiedi conferma: «È giusto? Manca qualcosa che usi e non ho visto?». Correggi prima di andare avanti.

---

## Fase C. Il piano personale (10 minuti)

### Da dove nasce ogni passo

Un passo entra nel piano solo se ha almeno uno di questi due segnali:
- **dolore detto**: la persona l'ha nominato nella fase A (domanda 2);
- **buco visto**: un componente a 0 o 1, o un rischio con la prova (per esempio: nessuna copia del vault
  da 6 mesi, chiavi in un file dentro la cartella di lavoro).

Poi controlla, per ogni passo candidato:
1. **Prerequisiti.** La sezione «Prerequisiti» della scheda componente e [SCALA.md](SCALA.md). Se manca
   un prerequisito, metti prima il prerequisito, oppure sposta il passo in «più avanti» con la
   condizione («quando avrai un server»).
2. **Quando non ti serve.** Leggi quella sezione nella scheda componente e nelle schede del catalogo
   collegate. Se vale per la persona, il passo esce dal piano, e scrivi perché in una riga.
3. **Lo strumento che ha già.** Apri la sezione «Se usi già…» della scheda componente. Il passo si
   attacca al suo strumento: «nel tuo vault Obsidian in `~/Note` aggiungi…», non «installa un vault».
   Se il suo strumento fa già quella cosa, il passo diventa «tieni il tuo» e non costa niente.
4. **Cosa ha escluso.** Gli strumenti che la persona ha detto di non toccare restano come sono; i limiti
   di spesa e di tempo tagliano i passi che li superano.

### In che ordine

1. Prima i passi che rispondono al dolore detto dalla persona, anche se in un gradino più alto, purché
   i prerequisiti ci siano.
2. A parità, l'ordine dei gradini di [SCALA.md](SCALA.md): non perdere, non rispiegare, ritrovare,
   non rifare, delegare, sempre acceso.
3. A parità ancora, il passo più corto prima.

Non tagliare l'elenco per farlo sembrare breve: metti tutti i passi adatti, in ordine, e segna
«inizia da qui» sui primi tre.

### Come lo scrivi

In chat, corto:

```text
Cosa puoi fare con questo kit: <massimo 5 righe dalla mappa del README>
La tua fotografia: <i 12 componenti, una riga ciascuno, solo livello e strumento>
Inizia da qui:
1) <passo> — perché a te: <dolore o prova> — si attacca a: <tuo strumento o file> — <minuti>, <costo>
2) …
3) …
Dopo questi ci sono altri N passi adatti a te; M cose le hai già e vanno bene così.
Partiamo dal primo?
```

Poi offri di salvare il piano intero in un file nella cartella di lavoro, per esempio
`PIANO-UPGRADE-AAAA-MM-GG.md` (un sì). Nel file, per ogni passo:

| Campo | Cosa scrivere |
|---|---|
| Passo | cosa aggiunge, in una riga |
| Perché a te | il dolore detto o la prova vista |
| Si attacca a | lo strumento o il file della persona dove arriva |
| Prerequisiti | cosa deve esserci prima, e se c'è già |
| Cosa non tocca | i file e gli strumenti che restano come sono |
| Tempo e costo | minuti, euro al mese (0 se niente) |
| Come si torna indietro | in una riga |
| Fonti | scheda componente, schede del catalogo e pacchetto |
| Stato | da fare, fatto (data), saltato (motivo) |

Chiudi il file con tre elenchi: **ce l'hai già** (con la prova), **più avanti** (con la condizione),
**non adesso** (con il motivo). Se la persona chiede tutto il catalogo, usa
`plugin/second-brain/catalogo-indice.json` e metti ogni scheda in una sola sezione: il totale deve
tornare a 107.

---

## Fase D. Costruire un passo alla volta

Per il passo scelto dalla persona:

1. Apri la scheda componente e la sezione «Passi» della variante giusta (lo strumento che ha già).
2. Se c'è un pacchetto, apri il suo `LEGGIMI.md`: vale quello che dice lì su dove si copia e come si prova.
3. Mostra alla persona, prima di toccare niente:
   - i file che nascono e quelli che cambiano, con il percorso intero;
   - cosa **non** cambia;
   - come si torna indietro.
4. Copia con la data dei file che esistono. Aspetta il sì.
5. Applica. Fai la prova scritta nella scheda o nel `LEGGIMI`. Mostra l'esito vero, non «dovrebbe
   funzionare».
6. Aggiorna lo stato del passo nel piano: fatto, con la data e la riga per tornare indietro.
7. Proponi il passo dopo, oppure fermati se la persona vuole.

Se la prova fallisce: torna indietro con la copia, di' cosa è successo in due righe, proponi una
strada. Non lasciare il sistema a metà.

---

## Fase E. Dopo 14 giorni

Proponi alla persona di rifare solo la fase B, sugli stessi 12 componenti, e di confrontare: cosa è
salito, cosa è fermo, cosa non ha usato. Un passo fatto e mai usato in 14 giorni si discute: forse non
serviva. Il piano si aggiorna, non si riscrive da capo.
