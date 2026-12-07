---
name: pipeline-<nome-breve>
description: >
  <Una frase: che lavoro è e per chi.> Usala quando <le parole o l'evento che fanno partire il
  lavoro: «il report del lunedì», una task nuova in <posto>, ogni lunedì alle 9>.
---

# <Nome della pipeline>

**Serve a:** <il risultato, in una riga, per chi lo riceve>.
**Parte quando:** <orario, giorno o evento>.
**Fatto quando:** <cosa si deve vedere alla fine: un file, una riga in un foglio, un messaggio pronto>.
**Strumenti e account:** <quali, con quale account. Mai password qui: solo il nome dell'account>.
**Via libera:** <chi l'ha letta prima di attivarla e quando; «personale» se la usi solo tu; «bozza» finché manca>.

## Passi

Un'azione per passo. Per ogni passo: cosa si fa · chi lo fa · cosa consegna · controllo.

1. <Raccogliere i dati da …> · Claude · <tabella con …> · controllo: <i totali tornano con …>
2. <Preparare …> · Claude (o il sotto-agente <ruolo>) · <bozza in …> · controllo: <chi rilegge, contro cosa>
3. **OK della persona** sulla <bozza / scaletta / piano>: mostrala nel messaggio, con le domande aperte numerate. Non si va avanti senza il sì.
4. <Fare …> · Claude · <file finito> · controllo: <prova concreta: foto, link, numero>
5. **OK della persona** prima di <mandare / pubblicare / scrivere nei dati veri>. Questo resta sempre manuale.
6. Chiusura: una riga nel registro (vedi sotto).

I punti di controllo con l'ok della persona sono 2 o 3, non uno per passo: la direzione (scaletta, piano, bozza) e prima di quello che non si annulla o esce verso altri.

## Regole di questo lavoro

- <Le regole fisse: «il copy del cliente non si cambia», «decimali con la virgola»…>
- Mai senza ok: invii a persone vere, spese, pubblicazioni, cancellazioni, scritture su dati senza copia.

## Regole per <cliente o caso particolare> (se servono)

- <Eccezioni che valgono solo per un cliente: stanno qui, non nei passi generali.>

## Correzioni già entrate

<!-- Ogni correzione della persona va scritta qui con la data, e dentro il passo a cui si riferisce. -->

## Quando non usarla

- <Casi in cui sembra lo stesso lavoro ma non lo è.>

## Alla fine di ogni giro

Dalla cartella di lavoro, scrivi una riga nel registro e dì alla persona, in una riga, come va:

```
python3 pipeline/registro_pipeline.py aggiungi ".claude/skills/pipeline-<nome-breve>" --esito ok|corretto [--passi 3] --minuti <N> --nota "<cosa è cambiato>"
```
