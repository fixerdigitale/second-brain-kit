---
name: piano-upgrade
description: >
  Onboarding phase 5: labels every card of the catalog for this person and writes the full list of
  improvements that fit, in a fixed order (don't lose, don't re-explain, don't redo, delegate), with
  "start here" on the first three, plus what they already have, what they could improve and what is
  not for now, with the reason. Writes second-brain/PIANO-UPGRADE.md and .html with a today / in 14
  days table. Opened by the onboarding after the MAP and at the re-measure, or with /second-
  brain:piano-upgrade. — Fase 5 dell'onboarding: dà un'etichetta a ogni scheda del catalogo per
  questa persona e scrive l'elenco completo dei miglioramenti adatti, in ordine fisso (non perdere,
  non rispiegare, non rifare, delegare), con «inizia da qui» sui primi tre, più cosa ha già, cosa può
  migliorare e cosa non serve adesso, con il perché. Scrive second-brain/PIANO-UPGRADE.md e .html con
  la tabella oggi / fra 14 giorni. La apre l'onboarding dopo la MAPPA e alla rimisura, oppure
  /second-brain:piano-upgrade.
disable-model-invocation: true
---

# Piano di upgrade

Scopo: la persona deve vedere **tutto** quello che il catalogo può darle, non solo un assaggio. Ogni
scheda riceve un'etichetta; tutte le schede adatte entrano nel piano, in ordine fisso. Contro il
«biliardo» di possibilità non si taglia l'elenco: si mette in ordine e si indica da dove partire
(«inizia da qui», i primi tre). Decide lei quante farne e quando.

Perché l'elenco intero: chi ha già un buon setup, con solo 3 passi davanti, pensa di aver finito e
non vede il resto. Chi parte da zero invece non deve sentirsi sommerso: in chat vede il primo passo e
il numero degli altri (sezione 5); l'elenco intero sta nel PIANO, da leggere quando vuole.

## Dove sta il catalogo

1. **Indice** (sempre presente): `${CLAUDE_PLUGIN_ROOT}/catalogo-indice.json`. Per ogni scheda:
   `slug`, `titolo`, `area_onboarding`, `gruppo_piano`, `dove_gira`, `livello`, `tono_minimo`,
   `costo`, `stato_da_me`, `stato_tipo` (`uso` = chi ha scritto il kit la usa così, `pc` = versione
   per PC di una cosa che l'autore usa in un'altra forma, `proposta` = l'autore non la usa così),
   `pacchetto`, `scheda` (percorso nella repo), `scheda_en` e `titolo_en` (versione inglese),
   `problema`, `quando_non_serve`, `segni_che_ce_l_hai`. Con lingua `en` usa `titolo_en` e apri
   `scheda_en` (cartella `catalog/`); se manca, la scheda italiana. Quando proponi una scheda
   `proposta`, dillo: «chi ha scritto il kit non la usa così: è un'idea» (EN: «the kit's author
   doesn't use this one this way: it's an idea»).
   **Le frasi delle schede e di `stato_da_me` sono in prima persona dell'autore** («la uso ogni
   giorno», «non la uso più così, la facevo all'inizio»). Nel PIANO e in chat non le copi così: le
   riformuli in terza persona («chi ha scritto il kit la usa ogni giorno», «chi ha scritto il kit non
   la usa più così») oppure le togli. Tu non sei l'autore.
2. **Schede intere e pacchetti** stanno nella repo del kit, nelle cartelle `catalogo/` e
   `pacchetti/`. Per trovare la repo prova in quest'ordine, con Glob:
   - `${CLAUDE_PLUGIN_ROOT}/../../catalogo/` (plugin usato da una copia della repo);
   - `~/.claude/plugins/marketplaces/*/catalogo/memoria/memoria-claude-md-a-sezioni.md` (plugin
     installato dal marketplace: la repo è la cartella sopra `catalogo/`);
   - in `~/.claude/plugins/known_marketplaces.json` il campo `installLocation` del marketplace del
     kit (con l'installazione da cartella o da zip la repo sta lì, fuori da `marketplaces/`): cerca
     `catalogo/` dentro quel percorso. Leggi solo quel campo;
   - chiedi alla persona dove ha scaricato la repo del kit.
   Se non la trovi, lavora dall'indice e dillo: «la scheda intera non ce l'ho sul PC».
3. Le cose provate e lasciate, con il motivo, sono in `catalogo/scartati.md`: aprile se la persona
   chiede «e X? l'hai provato?».

## 1. Prepara classificazione, ordine e conteggi

Non riclassificare il catalogo nel modello. Usa i file già scritti dallo studio.

**Prima controlla che lo studio ci sia.** Se `<cartella>/second-brain/studio-segni.json` manca
(per esempio `/second-brain:piano-upgrade` lanciato da solo), lancia prima `studia` in modo
**completo**, come alla fase 4 di `onboarding`: gli passi l'elenco dei file esclusi (regola ferma 14),
il percorso di `${CLAUDE_PLUGIN_ROOT}/catalogo-indice.json` e il percorso esatto
`<cartella>/second-brain/studio-segni.json`. Poi:

```text
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/prepara_piano.py" --stato "<cartella>/second-brain/.onboarding/stato.json" --studio "<cartella>/second-brain/studio-segni.json"
```

Lo script legge `catalogo-indice.json`, lo stato su disco e gli esiti (`si`/`sì`/`yes`, `in parte`/
`partly`, `no`, `non so`/`unknown`; maiuscole e accenti non contano; un `si` o `in parte` senza prova
vale `non so`). Applica senza giudizio queste regole, documentate anche nel codice:
- server solo con `dove_puo_girare: server`, oppure, se lo stato non lo dice, con `ha_server: si` nello
  studio (file `~/.ssh/config` con `Host`, menzioni di VPS o server, script di deploy): nessuna domanda
  in più alla persona; `PC acceso` solo se lo stato lo permette;
- una scheda da server con `stato_tipo: pc` è la versione per PC: ha il requisito del PC, non del server;
- livello della scheda non oltre tono e livello dell'area;
- schede `proposta` in «Non adesso» per T0-T1 o area a 0-1;
- schede saltate (in `saltati`, forma `{"slug": "...", "data": "..."}`, o missioni con stato `saltata`) in
  «Non adesso» per questo giro;
- gruppi sempre nell'ordine non perdere, non rispiegare, non rifare, delegare;
- primi tre: `min(3, adatte)` voci, al massimo due dello stesso gruppo; se gli altri gruppi sono
  esauriti, il posto si riempie anche dallo stesso gruppo;
- conteggi presi dalle sezioni, mai fatti a mente.

**Primi tre.** Lo script li propone e stampa anche i «candidati per i primi tre» (le prime 6 adatte
nell'ordine). Tieni i suoi tre, salvo quando la prova della persona dice che uno non serve adesso (per
esempio la scheda stessa, in «quando non ti serve», esclude il suo caso): allora sostituiscilo con il
candidato successivo e scrivi il motivo in «Perché ora». Mai una scheda fuori dai candidati, mai più di due
dello stesso gruppo.

Esce 0 e stampa un **riassunto compatto**: conteggi, primi tre, e per ogni sezione l'elenco degli slug
con una parola (gruppo, esito o motivo). **Leggi quello, non l'intero `piano-preparato.json`** (circa
110 KB): apri il JSON solo per i campi di una scheda precisa (`prova`, `motivo`, `titolo`, `scheda`).
Gli avvisi (slug sconosciuti, voci del catalogo non valide) sono su stderr: leggili, non bloccano.
**Se esce 1** (mancano schede in `studio-segni.json`, esito non valido) → correggi `studio-segni.json`
(o rilancia `studia`) e rilancia lo script. Non correggere a mano `piano-preparato.json`.

`second-brain/.onboarding/piano-preparato.json` resta la fonte per sezioni, ordine, primi tre e
totali. Non rileggere tutte le schede o tutto il piano per rifare questi calcoli. Per le
voci «Non adesso» usa il `motivo` dello script, una riga per scheda. Per «Ce l'hai già» usa una riga
per scheda. Le voci «Da chiarire» restano l'unica classificazione da risolvere con una domanda: al
massimo 5, una per messaggio in T0-T1; le altre restano con la domanda già scritta.

## 2. Scrivi i confronti che richiedono giudizio

**A ogni tono** (T0-T3, con o senza il modo `confronta`), ogni scheda «ce l'hai» e «ce l'hai,
migliorabile» deve avere **uno** di questi tre esiti espliciti. Cambia solo il linguaggio: in T0-T1 le
parole sono semplici, la riga resta con esito, `Prova:` e `Perché:`. Il punto elenco può andare a capo:
le righe di continuazione contano come la stessa voce.

| Esito | Quando | Riga obbligatoria |
|---|---|---|
| **Il tuo è migliore** | copre un caso che la scheda non copre, oppure lo copre in modo più sicuro | `Il tuo è migliore: <X>. Prova: <file/impostazione/conteggio>. Perché: <caso in più o freno più sicuro>.` |
| **Equivalente** | copre gli stessi casi con la stessa forza | `Equivalente. Prova: <file/impostazione/conteggio>. Perché: <stesso caso e stesso freno>.` |
| **Il kit aggiunge X** | manca un caso concreto presente nella scheda | `Il kit aggiunge <X>. Prova: <file/impostazione/conteggio>. Perché: <cosa oggi resta scoperto>.` |

La prova non può essere «sembra»: serve un file, un'impostazione o un conteggio. «Migliore» vale
quando la persona copre un caso in più o lo copre in modo più sicuro, anche se usa nomi diversi.
Per ogni scheda `adatta` il modello scrive solo una riga di perché, usando la prova della mappa.
Niente migrazioni: il passo si adatta ai suoi cassetti, formati e nomi.

Prima di scrivere «su nessuna scheda il tuo setup è migliore», controlla l'elenco
`capacita_avanzate` di `piano-preparato.json`. Per **ogni** capacità deve esserci una riga interna con
scheda vicina, esito, prova e perché. Se anche una non è giustificata, la frase è vietata. Se c'è
almeno un esito «Il tuo è migliore», crea nel PIANO la sezione autonoma «Dove il tuo setup è
migliore» (EN: «Where your setup is better»), senza ripetere il link alla scheda: capacità, prova e
perché in una riga. La stessa sezione va nella MAPPA.

## 3. Per i primi tre, tutti questi campi; per gli altri, la riga corta

**Riga corta** (dal quarto in poi): titolo con il link alla scheda, la riga del perché in una frase,
minuti, e «pacchetto» o «solo idea». Per ogni «ce l'hai, migliorabile» (e «ce l'hai già») usa la matrice completa
del punto 2: esito esplicito, `Prova:` e `Perché:`, a ogni tono. `controlla_piano.py` la rifiuta se manca uno dei tre.

**Primi tre, campi completi:**

- **La riga del perché**, prima degli altri campi: «**Non hai** <X>. **Significa che** <conseguenza,
  con un numero>. **Potresti** <azione> **perché** <beneficio misurabile>.» (EN: «**You don't have**
  … **It means** … **You could** … **because** …»). È la stessa forma della MAPPA.
- **Link alla scheda:** il link GitHub, mai un percorso sul disco (la copia del plugin sta in una
  cartella nascosta della cache che la persona non apre):
  `[<titolo della scheda>](https://github.com/fixerdigitale/second-brain-kit/blob/main/catalogo/<famiglia>/<slug>.md)`.
  In inglese `catalog/` e `titolo_en`. Il pezzo dopo `blob/main/` è il campo `scheda` (o
  `scheda_en`) dell'indice, così com'è.
  In T0 nel testo va il titolo della scheda; lo slug solo fra parentesi.
- **Tempo:** minuti per metterlo, dal campo `costo` della scheda o dal LEGGIMI del pacchetto. Se è
  una tua stima, scrivi «stima».
- **Costo abbonamento:** `basso` se sono file, script o regole che non chiamano un modello da soli;
  `medio` se c'è un giro programmato o un agente che consuma (revisore notturno, coda della notte,
  agenti). Il costo in euro, se la scheda lo dice, accanto.
- **Numero che sposta:** una delle misure della mappa, da oggi all'atteso, per esempio «giorni
  dall'ultimo backup verificato: da mai a 0».
- **Come si annulla:** il «come si toglie» del pacchetto (file da cancellare, riga da togliere) e il
  link [tornare indietro](https://github.com/fixerdigitale/second-brain-kit/blob/main/plugin/second-brain/guide/05-tornare-indietro.md),
  anche in inglese (la guida c'è solo in italiano: dillo). Niente percorsi della cartella del plugin.
- **Perché ora:** una riga, con la prova («2 chiavi in chiaro in `appunti/api.md:3`»).

## 4. Scrivi il PIANO

1. Usa `modelli/PIANO-UPGRADE.md` (o `modelli/en/PIANO-UPGRADE.md`). Data di oggi; «Rimisura dal»
   = oggi + 14 giorni.
2. «I tuoi output di oggi»: i file in `second-brain/output/`, il pezzo della fase 3, i minuti del
   primo risultato.
3. «Tabella oggi / fra 14 giorni»: le misure della mappa; nella colonna «fra 14 giorni» il valore
   atteso se si fanno i primi tre, scritto come atteso.
4. Le sezioni dell'elenco, tutte, in quest'ordine: «Inizia da qui» (i primi tre, campi completi),
   «Tutti gli altri miglioramenti adatti a te» (riga corta, numerati di seguito, divisi per gruppo),
   «Ce l'hai, migliorabile», «Ce l'hai già», «Da chiarire» (ogni scheda con la sua domanda già
   scritta: «dai file non si capisce: rispondi e la metto al posto giusto»), «Non adesso» (ogni
   scheda con il motivo in poche parole: «serve un computer sempre acceso», «livello avanzato: dopo
   le basi», «hai detto che non ti serve»). In fondo il conteggio, copiato **identico** dal modello (cambia solo il numero). Italiano:

   `**In tutto <N> schede:** <A> adatte, <B> migliorabili, <C> che hai già, <D> da chiarire, <E> non adesso.`

   Inglese:

   `**<N> cards in all:** <A> fit, <B> could be better, <C> you already have, <D> to clarify, <E> not now.`

   Le somme devono tornare al numero di schede dell'indice.
5. Fai rileggere al sotto-agente `revisore` solo: domande «Da chiarire», righe del perché e matrice
   dei confronti. Non gli chiedere di riclassificare, riordinare o ricontare. Gli passi anche le cartelle autorizzate,
   **l'elenco dei file esclusi** (quelli segnalati da `cerca-segreti` e quelli che la persona ha
   escluso, con la frase della regola ferma 14 di `onboarding`), il tono, la lingua e l'indice. Leggi
   la sua ultima riga «File della persona aperti» (regola ferma 15 di `onboarding`). Correggi. Poi scrivi
   `second-brain/PIANO-UPGRADE.md`. L'ordine è questo: prima la revisione, poi il piano scritto, poi il
   controllo del passo 6, una volta sola. Non controllare prima della revisione: rifaresti il lavoro due volte.
6. Esegui `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/controlla_piano.py"
   "<cartella>/second-brain/PIANO-UPGRADE.md" --preparato "<cartella>/second-brain/.onboarding/piano-preparato.json"`.
   Con `--preparato` controlla anche che ogni scheda stia nella sezione decisa dallo script e che i
   primi tre vengano dai candidati; le sole schede che puoi spostare sono le «Da chiarire», dopo la
   risposta della persona. Se un confronto dice «il tuo è migliore», la sezione «Dove il tuo setup è migliore» deve
   esistere. Se esce 1, correggi l'elenco degli errori e rilancialo;
   non mostrare il piano finché non esce 0. Solo allora genera l'HTML con `pagina.py`.
7. Stato: `piano.data`, `piano.file`, `piano.rimisura_dal` in una chiamata `stato.py imposta-molti`;
   `piano.passi` con `stato.py aggiungi piano.passi '<oggetto JSON>'`, una chiamata per passo (oggetto
   `{"scheda": "<slug>", "missione": "<id della missione di installa, se diverso>", "titolo":
   "<breve, massimo 40 caratteri>", "minuti": N}`); se la lista c'era già da un giro precedente, prima
   `stato.py imposta piano.passi '[]'`. Il campo `missione` serve alla riga di ripresa: per esempio
   `sicurezza-permessi-deny-ask` si fa con la missione `regole-deny`. In `piano.passi` vanno solo i
   primi tre (lo stato accetta al massimo 300 caratteri per valore): l'elenco intero vive nel PIANO.
   Quando i primi tre sono fatti o saltati e la persona vuole andare avanti, aggiungi il passo dopo
   dell'elenco con `stato.py aggiungi piano.passi '<oggetto JSON>'`, uno alla volta. Salva anche i
   numeri già prodotti da `prepara_piano.py` con `imposta-molti piano.totali.adatte=N piano.totali.migliorabili=N
   piano.totali.ce_l_hai=N piano.totali.da_chiarire=N piano.totali.non_adesso=N`.

## 5. In chat

Nel tono giusto:
- **T0-T1:** il primo passo a parole, una riga, senza slug né percorsi. Poi una riga con i numeri:
  «Nel piano ce ne sono altri N adatti a te, in ordine, e M cose che hai già. Li trovi tutti in
  `second-brain/PIANO-UPGRADE.html`: li facciamo uno alla volta, quando vuoi.» (EN: «The plan has N
  more that fit you, in order, and M things you already have. They're all in
  `second-brain/PIANO-UPGRADE.html`: we'll do them one at a time, whenever you like.»)
- **T2-T3:** una tabella con **tutti** i miglioramenti adatti e i migliorabili (numero, titolo,
  gruppo, minuti, confronto in una riga), poi il conteggio delle altre sezioni.
Riassumi in parole tue: niente note di lavoro, niente resoconto del `revisore` così com'è. Poi una
domanda: «Partiamo dal primo? Ci vogliono circa N minuti.» / «Shall we start with the first? About N
minutes.» Se la persona dice di no, va bene: il piano resta lì. Se sceglie un altro numero
dell'elenco, si parte da quello.

## Regole fisse quando si applicano i passi

Il piano porta alle missioni (fase 6, skill `installa`): valgono le regole ferme 12-18 di
`onboarding`, in particolare:
- se Claude Code nega un comando o una scrittura, ti fermi e lo dici (cosa volevi fare, che è stato
  bloccato, le strade possibili); non rifai la stessa operazione con un altro strumento (python3,
  Write, un'altra shell) senza un sì esplicito su quella strada;
- mai spostare o cancellare un file prima di aver scritto e riletto quello nuovo: prima la copia,
  poi la scrittura, poi la rilettura;
- un comando per chiamata Bash, percorsi interi, niente `;`, `&&`, variabili o cicli;
- in T0-T1 niente file nascosti o JSON da aprire a mano: se una scrittura in `.claude/settings.json`
  viene negata, la strada è la finestra del permesso o `/permissions`.

Quando un passo del piano tocca le impostazioni, scrivilo già nel PIANO: «Claude Code ti chiederà il
permesso di cambiare il file delle impostazioni: puoi dire sì, oppure no se preferisci lasciarlo com'è.»

## Errori da evitare

- Link alle schede con percorsi sul disco, o frasi in prima persona dell'autore copiate dalla scheda.
- Tagliare l'elenco: una scheda adatta che non compare nel PIANO, o somme che non tornano al numero
  di schede dell'indice.
- Più di 2 dallo stesso gruppo fra i primi tre (salvo che gli altri gruppi siano esauriti), meno di
  `min(3, adatte)` voci, o passi fuori dall'indice.
- Scaricare in chat l'elenco intero a chi è in T0-T1: in chat il primo passo e i numeri, il resto nel
  PIANO.
- Saltare l'ordine (per esempio un agente prima del backup quando il backup manca).
- Proporre una scheda che la persona ha già, solo con un altro nome: va fra «ce l'hai».
- Dare per mancante una scheda con `segni_che_ce_l_hai` vuoto senza aver chiesto.
- Scrivere «devi»: è un'opzione, la decide lei.
