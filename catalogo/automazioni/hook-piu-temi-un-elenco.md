---
slug: hook-piu-temi-un-elenco
titolo: Nei messaggi con più temi, prima un elenco di ciò che ho chiesto
area: automazioni
dove_gira: PC
livello: base
costo: 0 €. Cinque minuti.
pacchetto: pacchetti/hook-piu-temi-un-elenco/
stato: lo uso ogni giorno
---
# Nei messaggi con più temi, prima un elenco di ciò che ho chiesto

**Il problema.** Quando detto un messaggio lungo, passo da un tema all'altro con «poi», «tra l'altro» o «un'altra cosa». La risposta può prendere bene il primo punto e perdere gli altri. Io me ne accorgo solo dopo.

**Come l'ho risolto.** Un hook guarda solo il testo del messaggio. Se è lungo e contiene segnali di più temi, aggiunge una piccola istruzione: Claude comincia la risposta con «Ho capito» e un elenco numerato. Poi deve trattare ogni voce e ricontrollarla prima di finire. Riconosce frasi italiane e inglesi, oltre agli elenchi scritti.

**Perché così.** Vedo subito se il messaggio è stato interpretato interamente. Posso correggere una lettura prima che parta il lavoro. L'hook non riscrive il mio testo e non blocca niente. Un falso positivo produce solo un elenco iniziale.

**Quando ti serve.** Se mandi messaggi lunghi, soprattutto dettati a voce, e mescoli spesso due o più richieste.

**Quando non ti serve.** Se scrivi una richiesta per messaggio o usi già brief con punti numerati. Non è un sistema per dividere task grandi: serve solo a non perdere temi nella risposta.

**Come prenderlo.** Copia lo script fra gli hook e unisci il blocco di configurazione. Prima provalo con un testo finto. Istruzioni: [LEGGIMI](../../pacchetti/hook-piu-temi-un-elenco/LEGGIMI.md).
