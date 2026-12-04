---
slug: hook-a-che-punto
titolo: «A che punto siamo?» riceve sempre una risposta leggibile
area: automazioni
dove_gira: PC
livello: base
costo: 0 €. Cinque minuti.
pacchetto: pacchetti/hook-a-che-punto/
stato: lo uso ogni giorno
---
# «A che punto siamo?» riceve sempre una risposta leggibile

**Il problema.** Dopo un lavoro lungo chiedo «a che punto siamo?» e posso ricevere un diario della sessione, nomi di file e sigle. Le informazioni magari ci sono, ma devo ricostruire da solo cosa è finito e cosa tocca a me.

**Come l'ho risolto.** Un hook riconosce le richieste di stato e di chiarimento in italiano e inglese. Aggiunge una forma fissa alla risposta: cosa è fatto, cosa manca, prossimo passo, cosa serve da me. Chiede parole semplici e nessuna sigla non spiegata. Se voglio, gli indico un file di stato mio, come `TASK.md`; non legge una board privata.

**Perché così.** Le stesse quattro domande funzionano per una singola modifica e per una settimana di lavoro. Separare ciò che manca dal prossimo passo evita elenchi senza una direzione. La voce «cosa serve da te» mi dice subito se il lavoro è davvero bloccato.

**Quando ti serve.** Se riprendi sessioni lunghe, lavori in più momenti o ti capita di non capire una risposta tecnica.

**Quando non ti serve.** Se lavori sempre su una cosa breve e lo stato è già evidente. L'hook migliora la forma, ma non rende affidabile un file di stato vecchio: Claude deve dire quando un dato non è verificato.

**Come prenderlo.** Copia lo script e la configurazione. Il file di stato è facoltativo. Istruzioni: [LEGGIMI](../../pacchetti/hook-a-che-punto/LEGGIMI.md).
