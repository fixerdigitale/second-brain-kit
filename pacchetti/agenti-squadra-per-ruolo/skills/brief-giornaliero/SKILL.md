---
name: brief-giornaliero
description: Trasforma ogni mattina task, calendario, call e richieste già raccolte in un messaggio corto con priorità, persone in attesa, ritardi e decisioni richieste.
---

# Brief giornaliero

> È il metodo usato da chi ha scritto il kit. Il raccoglitore dei dati può essere uno script, un'automazione o un report manuale.

Il lavoro non è ripetere i dati: è collegarli e dire cosa conta oggi.

## Input

La raccolta dovrebbe includere:
- calendario e scadenze imminenti;
- task aperte, scadute e bloccate;
- persone in attesa di risposta;
- decisioni emerse da call o messaggi;
- errori delle automazioni che hanno impatto reale;
- capacità disponibile della giornata;
- fonte e data di ogni fatto.

Non ricercare di nuovo dati che il raccoglitore dichiara completi. Se una fonte è mancante o vecchia, segnala il limite.

## Struttura del messaggio

Un solo messaggio, in questo ordine:

1. **La cosa più importante di oggi.** Una riga, senza preambolo.
2. **Chi sta aspettando.** Persone ferme, richiesta e giorni di attesa.
3. **Cosa è in ritardo e conta davvero.** Massimo tre punti con impatto.
4. **Cosa serve dalla persona.** Domande e decisioni che non puoi prendere.

Salta le sezioni vuote. Non riempirle per simmetria.

## Come collegare i fatti

Un fatto isolato raramente è la priorità. Cerca queste combinazioni:
- data vicina senza preparazione completata;
- decisione presa ma non trasformata in task o evento;
- persona che aspetta e lavoro collegato ancora fermo;
- progetto senza movimenti con task importanti aperte;
- automazione rotta che lascia lavoro invisibile.

Ogni fatto porta fonte e data. Una deduzione va marcata `da confermare`.

## Priorità

Le persone ferme vengono prima dei numeri di backlog. Una scadenza blocca più di una task vecchia senza dipendenze. Un problema che peggiora ogni ora può interrompere il normale ciclo; il resto aspetta il brief successivo.

Non includere:
- diagnostica tecnica senza impatto per la persona;
- elenco di tutto ciò che hai controllato;
- numeri senza una decisione collegata;
- saluti, preamboli o formule di cortesia;
- dettagli privati non necessari alla decisione.

## Cosa può fare il sistema

Senza nuova approvazione può preparare o aggiornare elementi reversibili già autorizzati: task, stime, priorità e bozze.

Richiede approvazione esplicita per inviare messaggi a nome della persona, cambiare siti, cancellare dati o fare azioni irreversibili.

## Cose in sospeso

Per decisioni rimandate presenta al massimo cinque elementi e chiedi una scelta chiara:
- `fatto`: chiudi con prova;
- `butta`: elimina solo se il processo lo autorizza;
- `rimanda a <data>`: aggiorna la data di revisione e il motivo.

Dopo più rinvii, segnala che l'elemento probabilmente va scartato invece di riproporlo all'infinito.

## Prepara, non ricordare

Per le prime due persone in attesa, prepara una bozza breve pronta da copiare. Non inviarla. Usa il canale preferito solo se questa preferenza è documentata.

## Salute delle automazioni

Una riga `ROTTO` entra sempre nel brief se cambia il lavoro della persona. Traduci l'errore in conseguenza concreta. Se tutto funziona, non scrivere nulla.

## Correzioni

Quando la persona corregge priorità o tono, salva la regola nel file di correzioni scelto dall'installazione e rileggilo prima del brief successivo.

## Consegna

Il brief finale resta corto, indica fonti quando servono e termina con le decisioni richieste. Se il raccoglitore è incompleto, dichiaralo invece di riempire i vuoti.
