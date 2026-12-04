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

## 1. Filtra le schede

Leggi da `stato.json`: `tono`, `ritmo`, `aree`, `saltati`, `missioni`, `primo_risultato`,
`pezzo_ripetibile`. Leggi da `MAPPA.md` le prove e «Dove si inceppa».

Per ogni scheda decidi una sola etichetta:

| Etichetta | Quando |
|---|---|
| **ce l'hai** | `studia` ha trovato i `segni_che_ce_l_hai`, completi |
| **ce l'hai, migliorabile** | segni trovati in parte, o la cosa c'è ma è ferma da più di 90 giorni |
| **non so se ce l'hai** | `segni_che_ce_l_hai` è vuoto: dai file non si può sapere. Non darla per mancante: vedi sotto |
| **adatta** | non ce l'ha (segni cercati e non trovati), il tono basta (`tono_minimo` ≤ tono), l'area non è «non serve adesso», e la sua situazione non è quella di `quando_non_serve` |
| **non adesso** | tutto il resto: tono troppo alto, `dove_gira: server` senza un computer sempre acceso, `PC acceso` se la persona spegne il PC (`pc_acceso_di_notte: false` nello stato; se non lo sai, chiedilo prima di scegliere), area che non le serve, già saltata da lei |

**Segni vuoti.** Molte schede non hanno ancora `segni_che_ce_l_hai`. Per quelle «non trovato» non
vuol dire «non ce l'hai». Prima di sceglierla come passo, oppure prima di elencarla fra le `adatta`,
fai una domanda sola, con il problema della scheda e non con il suo nome: «Ti capita già di <cosa fa
la scheda, dal campo `problema`>? Se sì, come lo fai oggi?» (EN: «Do you already <what the card
does>? If so, how do you do it today?»). Con la risposta l'etichetta diventa **ce l'hai**, **ce
l'hai, migliorabile** o **adatta**. Al massimo 5 domande così per piano, una per messaggio in T0-T1
(in T2-T3 anche tutte in un messaggio, numerate): se ne servirebbero di più, fai quelle delle schede
che entrerebbero fra i primi dieci miglioramenti e lascia le altre come «da chiarire» nel PIANO,
con la domanda già scritta. Se la persona non vuole rispondere, la scheda resta «da chiarire».

`dove_gira: server` si propone solo se la persona ha o vuole un computer sempre acceso; in quel
caso dillo chiaro: «ha senso solo con un computer sempre acceso; qui c'è solo l'idea, non un
pacchetto». Con `T0` proponi solo `livello: base`.

Chi non ha nessuna copia fuori dal PC ha sempre almeno un passo che la crea: `sicurezza-copia-settimanale`
(base, funziona anche a PC spento) oppure `sicurezza-backup-notturno` se il PC resta acceso (su Mac basta
che vada in stop invece di spegnersi: launchd fa al risveglio il giro saltato; a Mac spento no). `sicurezza-prova-ripristino` ha senso solo
quando una copia c'è già: senza copia è «non adesso».

## 2. Metti in ordine tutte le schede adatte

Tutte le schede **adatta** e **ce l'hai, migliorabile** entrano nell'elenco, nessuna esclusa. L'ordine
è per gruppi, in quest'ordine. Per i **primi tre** («inizia da qui») vale **al massimo 2 dallo stesso
gruppo**: il terzo viene dal gruppo dopo, così l'inizio non è fatto solo di sicurezza. Unica
eccezione, l'emergenza: una chiave già finita online **e** nessuna copia fuori dal PC; allora i primi
tre possono essere tutti «non perdere», e lo dici. Dal quarto in poi l'elenco segue l'ordine dei
gruppi senza tetti.

1. **Non perdere** (`1-non-perdere`: backup, segreti, permessi). Entra **sempre per primo** se
   l'area Sicurezza e ripristino è a 0-1, se c'è una chiave in chiaro, se il backup non si
   ripristina o se il repository del backup è pubblico.
2. **Non rispiegare** (`2-non-rispiegare`: contesto, memoria, correzioni, ricerca). Prima l'area con
   il voto più basso.
3. **Non rifare** (`3-non-rifare`: skill e procedure). Prima quella che rende ripetibile il primo
   risultato, se la fase 3 ha messo solo il pezzo minimo.
4. **Delegare** (`4-delegare`: agenti, canali, automazioni). Va in fondo all'elenco finché i primi
   tre gruppi non sono a posto (aree a 2 o più) o «non servono adesso»: si vede, ma con la nota
   «dopo i passi sopra».

Dentro un gruppo, a parità: prima la scheda legata a una frase della persona o a un numero di «Dove
si inceppa», poi `livello: base`, poi quella con il pacchetto (si installa davvero) prima di quella
«solo idea». Non riproporre niente che la persona ha saltato in passato (`saltati`), salvo alla
rimisura e una volta sola.

Con `T3`, prima di scegliere, una domanda: «Cosa hai già provato e lasciato perdere, e perché?»
(EN: «What have you already tried and dropped, and why?»). Quello che dice non si ripropone.

Per chi ha già un setup suo (T2-T3, oppure modo `confronta` dell'onboarding): per **ogni** scheda
«ce l'hai, migliorabile» e per ogni «adatta» scrivi il confronto «tu hai X (`file` o conteggio), la
scheda aggiunge Y, costa Z», e adatta la scheda alla sua struttura (i suoi cassetti, il formato delle
sue note, i suoi nomi). Per le «ce l'hai» una riga «tu hai X: equivale alla scheda», oppure «il tuo è
migliore su …» quando lo è: dirlo è utile anche a lei. Niente migrazioni.

## 3. Per i primi tre, tutti questi campi; per gli altri, la riga corta

**Riga corta** (dal quarto in poi, e per le «ce l'hai, migliorabile»): titolo con il link alla scheda,
la riga del perché in una frase, minuti, e «pacchetto» o «solo idea». Per chi ha un setup suo, al
posto del perché va il confronto «tu hai X, aggiunge Y».

**Primi tre, campi completi:**

- **La riga del perché**, prima degli altri campi: «**Non hai** <X>. **Significa che** <conseguenza,
  con un numero>. **Potresti** <azione> **perché** <beneficio misurabile>.» (EN: «**You don't have**
  … **It means** … **You could** … **because** …»). È la stessa forma della MAPPA.
- **Link alla scheda:** il link GitHub, mai un percorso sul disco (la copia del plugin sta in una
  cartella nascosta della cache che la persona non apre):
  `[<titolo della scheda>](https://github.com/fixerdigitale/second-brain-kit/blob/main/catalogo/<area>/<slug>.md)`.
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
   le basi», «hai detto che non ti serve»). In fondo il conteggio: «N schede in tutto: A adatte, B
   migliorabili, C che hai già, D da chiarire, E non adesso». Le somme devono tornare al numero di
   schede dell'indice.
5. Fai rileggere il testo al sotto-agente `revisore`. Gli passi il testo, le cartelle autorizzate,
   **l'elenco dei file esclusi** (quelli segnalati da `cerca-segreti` e quelli che la persona ha
   escluso, con la frase della regola ferma 14 di `onboarding`), il tono, la lingua e l'indice. Leggi
   la sua ultima riga «File della persona aperti» (regola ferma 15 di `onboarding`). Correggi. Poi scrivi
   `second-brain/PIANO-UPGRADE.md` e `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/pagina.py"
   second-brain/PIANO-UPGRADE.md --lingua <it|en>`.
6. Stato: `piano.data`, `piano.file`, `piano.rimisura_dal` in una chiamata `stato.py imposta-molti`;
   `piano.passi` con `imposta` a parte (lista di
   `{"scheda": "<slug>", "missione": "<id della missione di installa, se diverso>", "titolo":
   "<breve>", "minuti": N}`). Il campo `missione` serve alla riga di ripresa: per esempio
   `sicurezza-permessi-deny-ask` si fa con la missione `regole-deny`. In `piano.passi` vanno solo i
   primi tre (lo stato accetta al massimo 300 caratteri per valore): l'elenco intero vive nel PIANO.
   Quando i primi tre sono fatti o saltati e la persona vuole andare avanti, aggiungi il passo dopo
   dell'elenco con `stato.py aggiungi piano.passi '<oggetto JSON>'`, uno alla volta. Salva anche i
   numeri delle sezioni con `imposta-molti piano.totali.adatte=N piano.totali.migliorabili=N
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
- Più di 2 dallo stesso gruppo fra i primi tre (fuori dall'emergenza), o passi fuori dall'indice.
- Scaricare in chat l'elenco intero a chi è in T0-T1: in chat il primo passo e i numeri, il resto nel
  PIANO.
- Saltare l'ordine (per esempio un agente prima del backup quando il backup manca).
- Proporre una scheda che la persona ha già, solo con un altro nome: va fra «ce l'hai».
- Dare per mancante una scheda con `segni_che_ce_l_hai` vuoto senza aver chiesto.
- Scrivere «devi»: è un'opzione, la decide lei.
