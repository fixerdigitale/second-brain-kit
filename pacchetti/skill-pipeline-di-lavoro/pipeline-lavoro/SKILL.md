---
name: pipeline-lavoro
description: Primo passo su ogni richiesta nuova. Capisce se è un'informazione o un lavoro; per un lavoro cerca la pipeline in pipeline/INDICE.md (ogni pipeline è una skill pipeline-<nome>), la dice in una riga e la segue con i suoi controlli e i suoi punti di ok. Senza pipeline registra i passi; alla seconda volta propone crea-pipeline. Usala quando l'utente dice «partiamo con…», «fammi…», «sistemami…», e quando corregge un passo.
---

# Pipeline di lavoro: il regista

Le pipeline sono skill in `<cartella-di-lavoro>/.claude/skills/pipeline-<nome>/`. L'elenco, con come vanno, è in `<cartella-di-lavoro>/pipeline/INDICE.md`. Rispondi breve, **una domanda per volta**.

## 1. Informazione o lavoro?

| È un'informazione se… | È un lavoro se… |
|---|---|
| chiede un link, un file, dove sta una cosa | chiede di produrre o cambiare qualcosa |
| chiede una cosa detta o fatta tempo fa | c'è un risultato da consegnare |
| si chiude con una risposta | si chiude con una consegna |

Informazione: cerca nella fonte (note, HANDOFF, registri), prima riga = la risposta o il link, poi da dove viene. Non trovata: dillo, con dove hai cercato.

## 2. Lavoro: c'è una pipeline?

1. Capisci **cosa** e **per chi**. Se il cliente non è chiaro, chiedi: mai indovinare da un lavoro simile fatto per un altro.
2. Guarda `pipeline/INDICE.md`.
   - **C'è**: dillo in una riga («Seguo pipeline-report-lunedi») e segui la skill: i suoi passi, i suoi controlli, l'ok della persona **nei punti che la skill indica**. Non aggiungere ok a ogni passo e non toglierne.
   - **C'è una registrazione** dello stesso lavoro: è la seconda volta. Seguila e alla fine proponi `crea-pipeline`.
   - **Non c'è niente**: dillo («Per questo non c'è ancora una pipeline: registro i passi»), lavora con le regole fisse (copia prima di modificare, messaggi a terzi solo in bozza, ok prima di scrivere nei dati veri) e alla fine scrivi due righe in «Registrazioni» di `pipeline/INDICE.md`.

## 3. Correzioni

Ogni no o correzione della persona su un passo:

1. Vale per tutti i casi → scrivila **dentro il passo** della skill e in «Correzioni già entrate», con la data.
2. Vale solo per un cliente → nella sezione «Regole per <cliente>» della skill.
3. Dubbio → «Vale sempre o solo per <cliente>?».
4. Dillo in una riga: «Segnato nel passo 3 di pipeline-report-lunedi.»

## 4. A fine giro

Scrivi la riga nel registro come dice la pipeline (`python3 pipeline/registro_pipeline.py aggiungi …`) e riporta in una riga come va (giri, ok al primo colpo, ok di fila). Se lo script consiglia qualcosa (un passo corretto spesso, un controllo che si può togliere), proponilo: decide la persona.

Mai senza chiedere: invii a persone vere, spese, pubblicazioni, cancellazioni, scritture nei dati dei clienti senza copia.
