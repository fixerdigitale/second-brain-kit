---
slug: skill-come-sta-il-sistema
titolo: «Come sta il mio sistema?» con prove, date e controlli assenti
area: skill
dove_gira: PC
livello: base
costo: 0 €. Dieci minuti per indicare i percorsi.
pacchetto: pacchetti/skill-come-sta-il-sistema/
stato: lo uso ogni giorno
---
# «Come sta il mio sistema?» con prove, date e controlli assenti

**Il problema.** Posso avere backup, controlli di salute e rapporti diversi, ma nessun posto che risponda alla domanda semplice: «va tutto bene?». Se guardo soltanto ciò che esiste, rischio anche di chiamare guasto un controllo che non ho mai installato.

**Come l'ho risolto.** Una skill legge in sola lettura gli ultimi esiti dei controlli del kit: salute, backup e prova di ripristino, contraddizioni, aggiornamenti, versioni locali e repository privati. Per ciascuno dà verde, giallo o rosso, insieme alla prova e alla data. Se una fonte non è configurata, scrive «non c'è» e non la conta come rossa.

**Perché così.** Il colore da solo non basta. La prova mi dice cosa ha visto il controllo e la data mi dice se posso ancora fidarmi. Separare «non installato» da «rotto» evita un pannello sempre rosso e rende visibili i pezzi che ho scelto di non usare.

**Quando ti serve.** Quando hai installato almeno due controlli e vuoi un riepilogo unico prima di iniziare una diagnosi.

**Quando non ti serve.** Se non hai ancora controlli automatici: la skill avrebbe solo righe «non c'è». Non ripara niente e non avvia backup o aggiornamenti. Un verde racconta l'ultimo esito, non promette il futuro.

**Come prenderla.** Copia la skill e compila `fonti.json` con i soli esiti che hai davvero. Istruzioni: [LEGGIMI](../../pacchetti/skill-come-sta-il-sistema/LEGGIMI.md).
