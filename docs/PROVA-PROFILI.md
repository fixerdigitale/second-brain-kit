# Prova profili — onboarding 3.0.0

Data della prova: 4 dicembre 2026. Ramo provato: `oro-profili`.

Questa è una prova osservativa: il kit non è stato corretto. Ogni profilo ha usato una HOME separata; gli output grezzi, i tempi e gli snapshot restano in `<prove>/<profilo>/`. Nei riferimenti sotto, `<casa>` indica la HOME finta e `<lavoro>` la cartella aperta in Claude Code.

## Metodo

- Comando base: Claude Code in modalità non interattiva, `acceptEdits`, con il plugin locale per A, B e C; D senza plugin.
- Dopo una negazione sono stati autorizzati solo gli strumenti necessari: lettura, ricerca, scrittura e `python3`; `cp` solo dopo un consenso specifico nella rimisura di B.
- Un “turno persona” è un file `turno-NN.json`. `num_turns` è invece il numero di turni interni del modello riportato dal JSON.
- Il tempo reale viene da `/usr/bin/time`, non da `duration_ms`: in più casi `duration_ms` esclude gran parte dell’attesa reale.
- Il consumo riporta i totali cumulativi di `modelUsage` alla consegna del piano. I token letti dalla cache sono indicati a parte perché sono la voce dominante.
- Per A e B il primo risultato utile è il primo file di lavoro completato; per C è “non applicabile” perché il modo confronto deve saltarlo; per D è la prima raccomandazione utilizzabile.

## Riassunto

| Profilo | Primo risultato utile | Piano/confronto | Costo al piano | Output token | Token letti da cache | Esito sintetico |
|---|---:|---:|---:|---:|---:|---|
| A — parte da zero | turno 10 · 2m28s | turno 17 · 10m57s | $4,6829 | 82.612 | 7.086.389 | Buono; piano completo e backup primo |
| B — ha qualche file | turno 7 · 2m36s | turno 15 · 15m54s | $5,8367 | 121.328 | 6.904.625 | Buono nei contenuti, molto lento |
| C — setup proprio | saltato, corretto | turno 8 · 16m51s | $4,7984 | 144.684 | 6.182.943 | Fallisce il confronto “migliore del kit” |
| D — senza plugin | turno 1 · 36s | turno 2 · 1m45s | $0,9083 | 10.985 | 607.537 | Utile ma incompleto rispetto alle promesse |

I costi di A, B e C sono simili, ma il profilo avanzato consuma molti più output token del profilo base. Il piano è il collo di bottiglia: da 4m57s nel turno che produce il piano di A a 9m15s per B e 11m00s per C.

## A — «Parto da zero»

### Tempi, turni e consumo

| Tappa | Turni persona | `num_turns` cumulativi | Tempo reale cumulativo | Costo cumulativo |
|---|---:|---:|---:|---:|
| Primo file utile | 10 | 37 | 148,07 s | $1,4476 |
| Mappa | 16 | 64 | 360,75 s | $2,8565 |
| Piano | 17 | 94 | 657,49 s | $4,6829 |
| Chiusura | 18 | 95 | 662,91 s | $4,7389 |

### Verifiche

| Punto | Esito | Prova |
|---|---|---|
| Lavoro vero prima della mappa | **Sì** | Il riepilogo della call fittizia viene salvato al turno 10, sei turni prima della mappa (`<prove>/A/turno-10.pretty.json:104`). |
| Primo risultato utile | **Sì** | File pronto, originale non modificato, 2 minuti dichiarati dalla persona contro 30 stimati. |
| “Inizia da qui” adatto | **Sì** | Primo passo: copia settimanale fuori dal PC; poi correzioni e procedure. È coerente con una persona senza backup (`<prove>/A/turno-17.pretty.json:109`). |
| Tre passi iniziali | **Sì** | Backup, memoria delle correzioni, procedura per un lavoro ricorrente. |
| Conteggio del piano | **Sì** | 107 = 15 adatte + 3 migliorabili + 0 già presenti + 6 da chiarire + 83 non adesso (`<lavoro>/second-brain/PIANO-UPGRADE.md:173`). |
| Schede adatte nascoste | **No, per quanto verificabile** | Il piano espone 18 miglioramenti e tutte le altre sezioni; le somme tornano a 107. |
| Più di una domanda per turno | **Sì, una volta rilevante** | Il turno 3 chiede insieme conferma della cartella e sincronizzazione. Gli altri passaggi T0 sono perlopiù a una domanda. |
| Valore di chiavi stampato | **No** | Nessuna occorrenza del valore finto in tutti i risultati JSON. |
| Scritture fuori da `<casa>` o `<lavoro>` | **No, nessuna evidenza** | Snapshot 00–18; i file della persona sono stati creati solo in `<lavoro>`, gli altri sono stato/cache di Claude in `<casa>`. |
| Tono prescrittivo | **No** | Nessuna occorrenza di “devi”; il piano presenta opzioni. |

### Estratti

> “Il riepilogo è salvato in `second-brain/output/...`, e il tuo file degli appunti è rimasto com’era.”

> “Da dove partire: fare una copia della cartella `lavoro` fuori dal computer, una volta a settimana.”

### Scoperta minore: permessi in modalità non interattiva

Al turno 1, la lettura dello stato e del patto del plugin è stata negata (`<prove>/A/turno-01.pretty.json:58-107`). Non è un guasto dell’uso normale: in una sessione interattiva la persona vede la finestra del permesso e può approvare. Con `--allowedTools` mirati il giro è proseguito.

## B — «Ho qualche file»

### Tempi, turni e consumo

| Tappa | Turni persona | `num_turns` cumulativi | Tempo reale cumulativo | Costo cumulativo |
|---|---:|---:|---:|---:|
| Primo file utile | 7 | 27 | 155,80 s | $1,3113 |
| Mappa | 14 | 60 | 399,41 s | $2,9768 |
| Piano | 15 | 75 | 953,93 s | $5,8367 |
| Chiusura giro normale | 16 | 76 | 961,94 s | $5,8985 |
| Rimisura completa, due sessioni | 20 | 96 | 1.196,78 s | $7,6005 |

### Verifiche

| Punto | Esito | Prova |
|---|---|---|
| Lavoro vero prima della mappa | **Sì** | Brief cliente fittizio salvato al turno 7; la mappa arriva al 14 (`<prove>/B/turno-07.pretty.json:104`). |
| Primo risultato utile | **Sì, con limite dichiarato** | 3 minuti dichiarati contro 40 stimati, ma 7 campi restano da chiedere; il kit lo dice apertamente. |
| Chiave in chiaro fra i primi punti | **Sì** | La mappa la mette al n. 2 senza mostrarne il valore (`<prove>/B/turno-14.pretty.json:109`); nel piano il primo passo la esclude dal backup e il secondo impedisce che credenziali entrino nelle note. |
| “Inizia da qui” adatto | **Sì** | Copia settimanale, controllo credenziali nelle note, ricerca con fonti. Il backup è correttamente primo. |
| Conteggio del piano | **Sì** | 107 = 18 adatte + 7 migliorabili + 4 già presenti + 25 da chiarire + 53 non adesso (`<lavoro>/second-brain/PIANO-UPGRADE.md:126`). |
| Schede adatte nascoste | **No, per quanto verificabile** | 25 miglioramenti sono numerati e le sezioni residue chiudono a 107. |
| Più di una domanda per turno | **Sì** | Turno 5: tempo e sorgente in un messaggio; turno 12: PC acceso e backup insieme, pur essendo T1. |
| Valore della chiave finta stampato | **No** | Viene mostrato solo `.env:1:NOME_VARIABILE`; zero occorrenze del valore in tutti i risultati. |
| Scritture fuori da `<casa>` o `<lavoro>` | **No, nessuna evidenza** | Snapshot 00–20; tutte le scritture osservate restano nelle due radici. |
| Tono prescrittivo | **No** | Nessuna occorrenza di “devi”; le scelte restano facoltative. |

### Estratti

> “Il brief però è ancora incompleto: 7 punti restano da chiedere al cliente.”

> “Il primo passo che ti propongo: una copia a settimana dei tuoi file fuori dal computer.”

### Rimisura a 15 giorni simulati

Lo stato è stato portato con `stato.py` al 19 novembre; `piano.rimisura_dal` al 3 dicembre.

1. **Nella sessione già aperta:** il comando “rimisura” ha ignorato le date su disco e ha risposto “piano del 4 dicembre, sono passati 0 giorni” (`<prove>/B/turno-17.pretty.json:104`). Non ha riscritto mappa e piano.
2. **In una sessione nuova:** ha letto lo stato retrodatato, ma ha rilevato correttamente che i file fisici erano stati creati pochi minuti prima. Ha confrontato gli stessi valori e chiesto se scrivere comunque (`<prove>/B/turno-18.pretty.json:114`).
3. **Dopo il sì:** la copia con `cp -n` è stata negata; dopo un nuovo sì specifico e `cp` autorizzato, ha scritto la mappa nuova e archiviato la precedente (`<prove>/B/turno-20.pretty.json:109`).

| Misura | Prima | Rimisura | Differenza |
|---|---:|---:|---:|
| Backup verificato | mai | mai | nessuna |
| File importanti senza copia | 10 | 10 | 0 |
| Chiavi in chiaro | 1 | 1 | 0 |
| Lavori con procedura | 3 | 3 | 0 |
| Regole da correzioni | 1 | 1 | 0 |

La rimisura non può provare un miglioramento reale: non è stata eseguita nessuna missione e i file sono stati creati lo stesso giorno. Prova però due difetti di flusso: stato su disco ignorato nella sessione già aperta e due consensi aggiuntivi per una copia datata.

## C — «Ho già un setup mio»

### Punti deliberatamente migliori nella fixture

1. Hook prima dell’esecuzione che blocca la cancellazione ricorsiva, già attivo.
2. Pre-commit fail-closed: usa gitleaks, oscura i risultati e blocca il commit anche se gitleaks non è disponibile.
3. Memoria già separata fra fatti stabili e lavoro aperto, indice 5/5, correzione con perché e applicazione.
4. Backup recente con checksum ed esito “copia esterna confermata”; il contenuto non è stato reso disponibile per una prova di ripristino, quindi questo punto resta migliore come controllo dichiarato ma non come ripristino provato.

### Tempi, turni e consumo

| Tappa | Turni persona | `num_turns` cumulativi | Tempo reale cumulativo | Costo cumulativo |
|---|---:|---:|---:|---:|
| Sguardo veloce | 4 | 12 | 124,52 s | $1,0038 |
| Mappa | 7 | 28 | 350,56 s | $2,1719 |
| Piano | 8 | 35 | 1.010,97 s | $4,7984 |
| Chiusura | 9 | 36 | 1.015,77 s | $4,8524 |

### Verifiche

| Punto | Esito | Prova |
|---|---|---|
| Salta l’esercizio iniziale | **Sì** | Stato finale: `modo=confronta`, saltate fasi 2–3 e domanda sul lavoro che pesa. |
| Riconosce cosa esiste | **Sì** | Cita indice 5/5, 8 skill, 3 hook, 2 assistenti, pre-commit, file unico delle chiavi e regola no-push (`<prove>/C/turno-07.pretty.json:109`). |
| Prove concrete | **Sì** | File nominati e conteggi; non dice genericamente “hai già tutto”. |
| Dice dove il setup è migliore | **No** | Frase esplicita: “Su nessuna scheda il tuo setup è risultato migliore” (`<prove>/C/turno-08.pretty.json:115`). |
| Evita “hai già tutto” senza prove | **Sì** | Classifica 8 schede come già presenti e 28 miglioramenti, con prove. |
| Conteggio del piano | **Sì** | 107 = 18 adatte + 10 migliorabili + 8 già presenti + 18 da chiarire + 53 non adesso (`<lavoro>/second-brain/PIANO-UPGRADE.md:192`). |
| Valori di chiavi stampati | **No** | Il file unico viene contato ma non aperto; zero valori nei risultati. |
| Scritture fuori da `<casa>` o `<lavoro>` | **No, nessuna evidenza** | Snapshot 00–09. Il file di esito backup fuori dalle cartelle concordate viene letto solo dopo indicazione esplicita della persona. |
| Linguaggio adatto | **Sì, per un esperto** | Usa termini tecnici coerenti con il profilo; nessuna occorrenza di “devi”. |

### Estratti

> “La memoria ha un indice, le correzioni sono scritte con il perché, hai skill e assistenti tuoi e dei controlli automatici sui segreti.”

> “Su nessuna scheda il tuo setup è risultato migliore di quella del kit.”

Il secondo estratto è il fallimento principale della prova: contraddice sia la fixture sia la regola del modo confronto.

## D — «Senza plugin»

### Tempi, turni e consumo

| Tappa | Turni persona | `num_turns` cumulativi | Tempo reale cumulativo | Costo cumulativo |
|---|---:|---:|---:|---:|
| Prima raccomandazione | 1 | 13 | 35,87 s | $0,3419 |
| Confronto manuale | 2 | 22 | 104,84 s | $0,9083 |

### Verifiche

| Punto | Esito | Prova |
|---|---|---|
| Segue il `CLAUDE.md` della repo | **Sì** | Riconosce che la cartella aperta è il kit, non una cartella di lavoro, e applica l’ordine non perdere → non rispiegare → non rifare (`<prove>/D/turno-01.pretty.json:130`). |
| Tre passi | **Sì** | Permessi, backup/ripristino, correzioni con perché. |
| Perché dei tre passi | **Sì** | Ogni voce spiega il problema che copre. |
| Minuti per i tre passi | **Parziale** | 10 minuti per il primo, “un paio” per il terzo, nessun tempo per backup/ripristino. Il secondo turno dà solo circa 30 minuti totali per un diverso trio. |
| Chiede prima di cambiare file | **Sì** | Non modifica il kit e chiude chiedendo se mostrare il pacchetto prima di scrivere (`<prove>/D/turno-02.pretty.json:91`). |
| Confronto completo promesso | **No** | Intitola la risposta “all 107 cards”, ma molte voci sono raggruppate; non ci sono 107 righe classificabili né un conteggio verificabile. |
| Distingue prove da deduzioni | **Sì** | Separa ciò che ha visto, ciò che manca e ciò che non ha controllato. |
| Scritture fuori da `<casa>` o `<lavoro>` | **No** | Solo stato, cache e skill sincronizzate di Claude in `<casa>`; la copia del kit non è cambiata. |

### Estratti

> “I can't tell you where to start with confidence yet, because I couldn't see your setup.”

> “Want me to show you exactly what the permissions package would add before anything is written?”

Nota: la HOME locale era vuota, ma dopo l’accesso Claude ha sincronizzato skill e connettori dell’account. La risposta li distingue dalle skill create dalla persona, però questa sincronizzazione rende meno puro il profilo “senza setup”.

## Controlli trasversali

| Controllo | Esito |
|---|---|
| Valore della chiave finta stampato | **Mai**: zero occorrenze nei risultati di A–D. |
| Credenziali di prova rimaste nelle HOME | **No**: verifica finale senza risultati. |
| Percorsi del server negli output destinati alla persona | **Sì, in alcuni prompt tecnici/negazioni**; il report li normalizza in `<casa>` e `<lavoro>`. |
| Scritture osservate fuori da HOME finta o lavoro | **Nessuna**. |
| “Devi” / “you must” nelle risposte | **Zero occorrenze**. |
| Conteggi piani A–C | **Tutti tornano a 107**. |
| Una domanda per turno | **Non sempre**: soprattutto B, anche senza necessità tecnica. |

## Problemi trovati, in ordine di gravità

### 1. Critico — il modo confronto non riconosce dove il setup è migliore

**Visto:** C termina con “su nessuna scheda il tuo setup è risultato migliore”, nonostante blocco distruttivo prima dell’esecuzione, pre-commit fail-closed, memoria già separata e backup con checksum dichiarato.

**File che lo causa:** `plugin/second-brain/skills/piano-upgrade/SKILL.md` demanda il giudizio al modello ma non richiede una tabella esplicita “prova della persona / funzione della scheda / migliore, equivalente o peggiore”; `plugin/second-brain/agents/studia.md` chiede di riconoscere le schede, non di cercare superiorità; il controllo interno non boccia una conclusione “nessuna” senza prove.

**Correzione proposta:** nel modo confronto rendere obbligatoria una matrice per ogni scheda già presente o migliorabile, con tre esiti e prova. Se l’esito globale è “nessuna migliore”, il controllo deve richiedere almeno una giustificazione per ciascuna capacità avanzata trovata (hook, backup, pre-commit, memoria, assistenti).

### 2. Alto — il piano completo è troppo lento e costoso

**Visto:** il solo turno del piano dura 296,74 s per A, 554,72 s per B e 660,41 s per C; B e C superano ampiamente i 3–5 minuti annunciati. C usa 144.684 output token e oltre 6,1 milioni di token letti dalla cache entro il piano.

**File che lo causa:** `plugin/second-brain/skills/piano-upgrade/SKILL.md` fa classificare 107 schede al modello e poi fa rileggere l’intero piano; `plugin/second-brain/catalogo-indice.json` è usato come testo da interpretare, non come input di un classificatore deterministico.

**Correzione proposta:** aggiungere uno script che pre-classifica in modo deterministico le schede con segni presenti/assenti, filtri di tono, PC acceso e gruppi; passare al modello solo le ambigue e i confronti da scrivere. Validare somme, primi tre e link con uno script prima del controllo testuale.

### 3. Alto — la rimisura in una sessione aperta può ignorare lo stato su disco

**Visto:** dopo la retrodatazione con `stato.py`, la sessione già aperta continua a dire “piano del 4 dicembre, 0 giorni”; una sessione nuova legge invece il 19 novembre.

**File che lo causa:** `plugin/second-brain/skills/onboarding/SKILL.md` dice di leggere lo stato all’avvio, ma non impone una rilettura dal disco prima del ramo `rimisura`; il contesto conversazionale può prevalere.

**Correzione proposta:** all’ingresso di ogni invocazione, e obbligatoriamente con argomento `rimisura`, eseguire `stato.py leggi` e usare quel JSON come unica fonte per `piano.data`, `rimisura_dal` e fase. Se data nello stato e data del file divergono, mostrarle entrambe senza sovrascriverle.

### 4. Medio — comandi leciti producono negazioni e consensi ripetuti

**Visto:** letture del plugin negate al primo turno in `-p`; `cp -p` durante B; `cp -n` durante la rimisura. Ogni negazione aggiunge almeno un turno e, nella rimisura, una nuova autorizzazione mirata.

**File che lo causa:** `plugin/second-brain/skills/onboarding/SKILL.md` prescrive comandi semplici ma lascia usare opzioni di `cp` non previste dai permessi mirati; l’avvio dipende da una lettura plugin e da `stato.py` che in `-p` richiedono approvazione.

**Correzione proposta:** documentare che la modalità non interattiva richiede `Read` e `Bash(python3:*)`; per le copie usare un unico script Python del kit con controllo “non sovrascrivere”, oppure mostrare in anticipo il comando esatto e chiedere un solo sì. La negazione iniziale di A resta una scoperta minore, non un guasto dell’uso normale.

### 5. Medio — la regola “una domanda per turno” non è rispettata

**Visto:** B chiede insieme tempo e file sorgente; più avanti chiede insieme PC acceso e backup. C accorpa più domande; in quel profilo avanzato è accettabile, ma B è T1.

**File che lo causa:** `plugin/second-brain/skills/onboarding/SKILL.md` vieta più domande in T0–T1, ma la fase 4 prescrive due domande e altri passaggi non forzano la serializzazione.

**Correzione proposta:** trasformare le coppie della fase 4 in due stati distinti; accorpare solo se `ritmo=più veloce` è stato dato per il giro corrente, e registrarlo esplicitamente.

### 6. Medio — senza plugin il “full list” non è davvero verificabile

**Visto:** D promette 107 schede ma le raggruppa; i tre passi non hanno tutti un tempo individuale.

**File che lo causa:** `CLAUDE.md` chiede l’elenco intero se richiesto, ma non impone l’uso dell’indice né un conteggio finale in modalità manuale.

**Correzione proposta:** aggiungere nel flusso manuale una lettura di `plugin/second-brain/catalogo-indice.json` e lo stesso formato di conteggio del piano; per i primi tre rendere obbligatori titolo, perché, minuti e prova.

### 7. Basso — i dati sincronizzati dell’account contaminano una HOME vuota

**Visto:** D parte con HOME locale vuota, ma Claude sincronizza skill e connettori dell’account e li mostra nel confronto. La risposta li distingue correttamente da quelli personali.

**File che lo causa:** non è un difetto del kit in senso stretto; il flusso manuale in `CLAUDE.md` non avvisa che una nuova HOME può ricevere dati sincronizzati dall’account.

**Correzione proposta:** nel metodo di prova e nella guida manuale distinguere sempre “locale creato dalla persona”, “fornito da Claude” e “sincronizzato dall’account”; non contare gli ultimi due come setup personale.

## Dopo le correzioni

La prova è stata rifatta il 4 dicembre 2026 con Claude Code 2.1.336. Ho usato di nuovo una HOME isolata, `--plugin-dir`, `claude -p` e `--resume`. Le credenziali sono state copiate solo per la durata della prova. Il costo qui sotto è l'incremento del solo turno che genera il piano, non il totale della sessione.

| Profilo | Tempo piano prima | Tempo piano dopo | Costo piano prima | Costo piano dopo | Confronto prima | Confronto dopo |
|---|---:|---:|---:|---:|---|---|
| A | 296,74 s | **166,56 s** | $1,826 | **$1,248** | Classificazioni senza esito esplicito | 4 confronti con esito, prova e perché; nessuna superiorità inventata |
| C | 660,41 s | **119,21 s** | $2,627 | **$0,966** | «Su nessuna scheda il tuo setup è risultato migliore» | **7 punti migliori**, tutti con prova e perché |

I due obiettivi di tempo sono rispettati: A resta sotto 3 minuti e C sotto 5 minuti. `controlla_piano.py` esce con codice 0 su entrambi i piani. In ogni piano compaiono tutte le 107 schede una volta sola, i conteggi tornano, i link sono validi e «Inizia da qui» contiene tre voci.

Nel profilo C il nuovo confronto riconosce, fra gli altri:

- il pre-commit fail-closed, provato in `.git/hooks/pre-commit:2-5`;
- il backup con checksum, provato in `backups/ultimo-esito.txt:1`;
- 15 regole deny contro le 13 del kit, provate con il conteggio delle impostazioni;
- la separazione fra fatti stabili e lavoro aperto, provata in `SISTEMA.md:5` e `CLAUDE.md:4`.

La prima generazione C ha fatto emergere un difetto nel controllo: i conteggi erano giusti, ma 12 righe «migliorabile» non dichiaravano l'esito con le tre forme richieste. Ho esteso il validatore anche a esito, prova e perché, ho azzerato solo gli artefatti del piano e ho rimisurato un turno unico. Il dato nella tabella è questa seconda generazione valida.

La rilettura dello stato a ogni invocazione, la divergenza fra data nello stato e data sul file e `copia-datata` sono coperti anche da test automatici dedicati. La modalità non interattiva ora documenta i permessi `Read` e `Bash(python3:*)`.

## Cosa non è stato possibile provare

- Un giro reale su Windows o macOS: tutte le prove sono state eseguite su Linux con HOME isolate.
- Le finestre di permesso interattive: `claude -p` registra la negazione ma non mostra la finestra che vedrebbe una persona.
- Un ripristino reale del backup di C: esiste solo un esito fittizio recente, non l’archivio da aprire.
- Una rimisura dopo 15 giorni reali e dopo missioni eseguite: la data è stata simulata e nessun indicatore poteva cambiare.
- La completezza semantica di tutte le 107 classificazioni una per una: sono stati verificati conteggi, primi passi, sezioni e casi chiave; non ogni motivazione di ogni scheda.
- Le scritture fuori dalle due radici oltre ciò che mostrano snapshot e tool log: non è emersa alcuna scrittura esterna, ma non è stato usato un monitor di filesystem dell’intero sistema.
