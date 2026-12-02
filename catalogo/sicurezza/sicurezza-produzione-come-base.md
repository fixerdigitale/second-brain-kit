---
slug: sicurezza-produzione-come-base
titolo: "Prima di modificare, parto da quello che è online"
area: sicurezza
dove_gira: PC
livello: base
costo: "0 € in più. 5 minuti prima di ogni modifica su una pagina o un progetto che altri toccano."
pacchetto: "nessuno: solo idea"
stato: lo uso
---

# Prima di modificare, parto da quello che è online

**Il problema.** Su alcune pagine lavora anche qualcun altro, direttamente online. Un giorno un collaboratore ha aggiunto video e immagini sulla pagina in produzione. Le mie copie di lavoro erano rimaste indietro: se avessi pubblicato, avrei cancellato il suo lavoro. Un'altra volta ho aperto un ramo nuovo da una base vecchia. La produzione era un ramo diverso, con circa 600 commit in più: rilasciando, avrei tolto funzioni.

**Come l'ho risolto.** La base di ogni modifica è la versione online, non la mia copia. Prima la scarico e la salvo, poi allineo i miei sorgenti, poi modifico quella. Per il codice, prima di aprire un ramo guardo quale commit è davvero in produzione e parto da lì.

**Perché così.** Pubblicare dalla propria copia cancella in silenzio quello che è cambiato altrove. Non c'è un errore visibile: te ne accorgi quando qualcuno chiede dov'è finito il suo lavoro. Una copia datata prima di pubblicare resta, ma non basta da sola: serve partire dalla versione giusta.

**Quando ti serve.** Quando più persone (o più sessioni di Claude) lavorano sulla stessa pagina, sito o progetto, e la produzione può cambiare senza passare da te.

**Quando non ti serve.** Se lavori da solo e tutto passa dalla tua copia: lì la tua copia è già la produzione. Per file che nessun altro tocca basta una copia datata.

**Come prenderlo.** Scrivi in CLAUDE.md: «prima di modificare una pagina o un progetto condiviso, scarica la versione in produzione e salvala; parti da quella». Fatti scrivere da Claude uno script che scarica la produzione in una cartella datata. Per i rami, aggiungi un controllo che stampa il commit in produzione prima di creare il ramo nuovo.
