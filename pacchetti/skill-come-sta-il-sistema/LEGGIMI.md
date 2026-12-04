# Come sta il sistema

## Cosa fa

È una skill in sola lettura. Riunisce gli esiti dei controlli del kit: salute, backup e prova di ripristino, contraddizioni, aggiornamenti, versioni locali e repository privati. Per ognuno dà verde, giallo, rosso oppure `non c'è`, con prova e data.

## Richiede

Claude Code. Funziona su Windows, Mac e Linux. È utile anche se hai installato solo alcuni controlli.

## Dove si copia

Copia la cartella in `~/.claude/skills/come-sta-il-sistema/`. Copia `fonti-esempio.json` come `fonti.json` nella stessa cartella e sostituisci solo i percorsi dei controlli che usi. Lascia assenti gli altri: la skill li dirà come `non c'è`.

Gli script di aggiornamenti, versioni locali e repository privati scrivono già i tre percorsi mostrati nell'esempio. Se li lancio con `--esito`, aggiorno anche `fonti.json`.

## Come si prova

Crea un `fonti.json` temporaneo con un esito verde, uno rosso e un percorso assente. Chiedi «come sta il mio sistema?». La risposta deve mostrare le tre condizioni, la prova e la data. Controlla che non abbia lanciato comandi che scrivono.

## Come si toglie

Cancella la cartella della skill. Non cancella né modifica gli esiti dei controlli.

## Attenzione

Un verde descrive l'ultimo esito disponibile, non garantisce il futuro. Una fonte vecchia diventa gialla. Un controllo non installato resta `non c'è`, non rosso.

## English

This read-only skill summarizes the kit's installed checks: health, backup and restore test, contradictions, updates, local versions and private repositories. Each row is green, yellow, red or “not installed”, with evidence and date. The last three package scripts write the example paths by default and accept `--esito` to move them. Copy the skill, rename `fonti-esempio.json` to `fonti.json`, and fill only the sources you have.
