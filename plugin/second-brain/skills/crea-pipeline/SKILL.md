---
name: crea-pipeline
description: >
  Turns a job that repeats into a pipeline: a skill in .claude/skills/pipeline-<name>/ with steps,
  who does them, checks and the 2-3 points where the person's ok is needed, plus a one-line-per-run
  log that shows whether it improves. Use it when the person says "make it a pipeline", "registra i
  passi", "crea la pipeline", or with /second-brain:crea-pipeline. — Trasforma un lavoro che si ripete
  in una pipeline: una skill con passi, chi li fa, controlli e i 2-3 punti dove serve l'ok, più un
  registro di una riga per giro che dice se migliora. Usala quando la persona dice «trasformalo in
  pipeline», «registra i passi», «crea la pipeline», o con /second-brain:crea-pipeline.
---

# Crea una pipeline

Una **pipeline** è la ricetta di un lavoro che si ripete: i passi in ordine, chi li fa, cosa consegna ogni passo, chi controlla e dove serve l'ok della persona. In questo kit **una pipeline è una skill**: un file che Claude carica da solo quando quel lavoro arriva, e che si può dare a un collega così com'è.

Parla semplice, **una domanda per volta** (al massimo tre insieme durante l'intervista), sempre con la risposta che proporresti tu.

## 0. Prima di tutto

Lavora nella cartella di lavoro della persona (quella con il suo `CLAUDE.md`).

1. Se manca `pipeline/INDICE.md`, proponi di crearlo copiando `${CLAUDE_PLUGIN_ROOT}/modelli/pipeline/INDICE.md`. Un sì, poi copia.
2. Se manca `pipeline/registro_pipeline.py`, copialo da `${CLAUDE_PLUGIN_ROOT}/scripts/registro_pipeline.py`: le pipeline lo usano per scrivere il registro anche senza plugin.
3. Se c'è un `pipeline/PIPELINE.md` del formato vecchio (tutte le pipeline in un file solo), dillo: «Hai N pipeline nel formato vecchio. Le converto in skill una alla volta, partendo da quella che usi di più?». Non cancellare il file vecchio: a conversione finita proponi di spostarlo in `_da-cancellare/`.

## 1. Quale lavoro, e a che punto è

Scegli il lavoro con la persona. Fonti, in ordine: quello che avete appena fatto in questa sessione, le «Registrazioni» in `pipeline/INDICE.md`, `memoria/lavori-ricorrenti.md` se c'è.

La regola delle tre volte:

| Quante volte è stato fatto | Cosa fai |
|---|---|
| mai | Non scrivere una pipeline immaginata. Proponi di farlo una volta insieme adesso, e alla fine **registralo** |
| una volta | **Registra** i passi in `pipeline/INDICE.md`, sezione «Registrazioni»: cosa, passi fatti, dove è servito l'ok, cosa ricordare. Due righe bastano. Se la persona dice che lo rifà ogni settimana, puoi già passare al punto 2 |
| due volte o più | Nasce la pipeline: punto 2 |
| esiste già la skill | Ottimizzala: punto 5 |

Eccezione: se la persona arriva dall'onboarding con «il lavoro che pesa», quel lavoro è ricorrente per definizione. Vai al punto 2.

## 2. L'intervista: sei domande

Fai le domande in due giri da tre, ognuna con la tua proposta presa da quello che sai (la registrazione, la sessione, le note del cliente). La persona risponde anche solo «sì» o corregge.

1. **Risultato e «fatto»**: cosa deve esserci alla fine, per chi? Come si vede che è finito?
2. **Quando parte**: un giorno e un'ora, un messaggio, una task nuova?
3. **Da dove arrivano i dati**: quali file, piattaforme, **con quale account**? (Solo il nome dell'account, mai password.)
4. **I passi e chi li fa**: uno per riga. Chi: Claude, un sotto-agente (esecutore per il lavoro meccanico, costruttore per i ritocchi, revisore per controllare), un agente su server, la persona, un collega. Regola: chi costruisce non rivede il proprio lavoro.
5. **Dove vuoi dare l'ok**: proponi tu **2 o 3 punti**, non uno per passo. Di solito: sulla direzione (piano, scaletta, bozza) e prima di quello che non si annulla o esce verso altri (invio, pubblicazione, scrittura nei dati veri).
6. **Cosa può andare storto**: errori già successi, regole fisse, eccezioni di un cliente.

## 3. Scrivi la skill della pipeline

1. Scegli un nome breve con la persona: `pipeline-report-lunedi`, `pipeline-preventivo`.
2. Parti da `${CLAUDE_PLUGIN_ROOT}/modelli/pipeline/SKILL-modello.md`. Riempilo con le risposte. Massimo una pagina: se serve materiale lungo (esempi, testi fissi), mettilo in un file accanto e scrivi nella skill quando leggerlo.
3. La `description` è la parte più importante: dice a Claude **quando** caricarla. Scrivi le parole che la persona usa davvero per chiedere quel lavoro.
4. **Mostra la skill intera nel messaggio** e aspetta il sì. Poi scrivila in `.claude/skills/pipeline-<nome>/SKILL.md` dentro la cartella di lavoro. Claude Code chiede un permesso a parte per scrivere dentro `.claude/`: avvisa la persona che è normale e che deve approvare quel file. Se il permesso non arriva, non scrivere il file per altre strade: dillo e aspetta.
5. Aggiorna l'indice: `python3 pipeline/registro_pipeline.py indice . --scrivi`.
6. Dillo in tre righe: come si chiama, quando parte da sola, dove sono i punti di ok.

## 4. Prova a secco (5 minuti)

Ripercorri la pipeline sul caso di oggi o dell'ultima volta, senza fare niente di irreversibile: per ogni passo dì cosa faresti e cosa consegneresti. Se la persona corregge una frase, correggi la skill subito. Una pipeline che non regge la prova a secco non regge il lavoro vero.

## 5. Ogni volta che gira, e come migliora

A fine giro la pipeline stessa chiede di scrivere una riga nel registro (`registro_pipeline.py aggiungi`). Quando la persona chiede di migliorarla, o dopo 3 giri:

1. `python3 pipeline/registro_pipeline.py stato .claude/skills/pipeline-<nome>` e leggi i consigli.
2. Un passo corretto spesso: rivedi il passo con la persona e scrivi la correzione **dentro il passo** e in «Correzioni già entrate», con la data.
3. Cinque ok di fila: proponi di togliere **un** punto di controllo, dicendo quale e cosa rischia. Decide la persona. Mai per invii a persone vere, spese, pubblicazioni, cancellazioni.
4. Una regola che non deve mai essere violata (per esempio «mai inviare senza ok»): proponi un controllo automatico (hook) invece di una riga di testo. Vedi le schede hook del catalogo.
5. Un lavoro stabile e a orario fisso: proponi un lavoro programmato, solo se la persona sa cosa succede se sbaglia mentre non guarda.

## Regole

- Si scrive su quello che si è fatto davvero, non su quello che si immagina.
- Un sì per ogni file scritto. Prima di sovrascrivere una skill esistente: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/stato.py" copia-datata "<file>"`.
- Mai password, chiavi o token nelle skill o nel registro.
- Tono: «chi ha scritto il kit fa così», mai «devi».
