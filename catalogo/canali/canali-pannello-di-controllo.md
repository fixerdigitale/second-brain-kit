---
slug: canali-pannello-di-controllo
titolo: "Il mio pannello di controllo: cinque domande, un posto solo"
area: canali
dove_gira: server
livello: avanzato
costo: "Per il mio: settimane di lavoro, sul server che pago comunque. Per una versione su file: un'ora."
pacchetto: "pacchetti/canali-pannello-di-controllo/"
stato: versione per PC del mio
---

# Il mio pannello di controllo: cinque domande, un posto solo

**Il problema.** Quello che succedeva nel mio lavoro con l'AI era in dieci posti: task in una board, richieste di ok in chat, report in cartelle, immagini sul server, costi nelle fatture dei servizi. Per sapere «a che punto siamo» dovevo chiedere a Claude di andare a vedere.

**Come l'ho risolto.** Ho costruito un pannello solo, con un login unico, che risponde a cinque domande. Cosa aspetta me? Una pagina di approvazioni con una card per richiesta. Cosa sta succedendo? Una board delle task, con commenti e un posto per ogni lavoro. Cosa è stato prodotto? Un catalogo di report, pagine, immagini e video, ognuno legato a cliente, progetto e task. Quanto costa? I consumi dei servizi, separati per fonte. Chi può vedere cosa? Permessi per ruolo, dove quello che non è concesso è chiuso di default, e un accesso con codice che apre una finestra di pochi minuti per le azioni delicate. Il pannello mostra anche servizi, cron e log, in sola lettura. Funziona anche dal telefono.

**Perché così.** Un posto solo vuol dire che non devo ricordare dove guardare. E ogni pezzo nasce da un problema vero: il pannello è cresciuto un pezzo alla volta, non è stato progettato in blocco.

**Quando ti serve.** Se più persone e più agenti lavorano insieme, e sai già quali due o tre domande ti costano più tempo.

**Quando non ti serve.** Se lavori da solo o con pochi progetti: una board che già usi, più il vault, bastano. Costruire e tenere sicuro un pannello è un lavoro vero, non un gadget.

**Come prenderlo.** Non serve copiare il mio software. `pannello.py` legge i file locali che hai già e genera una sola pagina HTML da aprire con un doppio clic. Le parti restano separate: [board delle task](canali-board-task.md), [approvazioni](canali-pannello-approvazioni.md), [catalogo di tutto](canali-catalogo-elementi.md), [report come pagine](canali-report-pagine.md). Istruzioni: [LEGGIMI del pacchetto](../../pacchetti/canali-pannello-di-controllo/LEGGIMI.md).
