---
slug: automazioni-autore-del-commento
titolo: "Un automatismo che legge commenti deve sapere chi li ha scritti"
area: automazioni
dove_gira: PC acceso
livello: avanzato
costo: "0 € in più con l'abbonamento Claude. Circa mezz'ora per aggiungere l'autore e il controllo."
pacchetto: "nessuno: solo idea"
stato: lo uso
---

# Un automatismo che legge commenti deve sapere chi li ha scritti

**Il problema.** Ho un automatismo che guarda le task aperte, legge i commenti e chiude da solo quelle già fatte, scrivendo la prova. Una volta ha chiuso una task con la motivazione «Daniel ha scritto che il check è fatto». Il commento era di un collaboratore. Altre due task rischiavano lo stesso. La modifica era arrivata anche su un altro strumento, a nome mio.

**Come l'ho risolto.** Al modello arrivava solo il testo del commento, non l'autore. Ora l'autore è scritto dentro la fonte della prova («scritto da X, NON è Daniel»). Nel prompt ci sono due regole: una prova vale solo se viene da me, e i commenti di altri sono contesto. In più c'è un controllo nel codice: se un «fatto» poggia su un commento di altri, non chiude e diventa una domanda per me.

**Perché così.** Una regola nel prompt può essere ignorata. Un controllo nel codice no. Ho provato i due casi veri e dei «fatto» finti con citazioni di un collaboratore: tutti fermati. Quelli con una mia prova passano.

**Quando ti serve.** Quando un automatismo decide da commenti sincronizzati da altri strumenti, e le conseguenze (chiudere, approvare, inviare) pesano.

**Quando non ti serve.** Se lavori solo tu su quelle task, o se l'automatismo propone e basta, senza chiudere niente da solo. Il mio controllo copre solo i commenti sulle task: non i messaggi di altri citati da chat o dalle note.

**Come prenderlo.** Chiedi a Claude Code di passare sempre l'autore insieme al testo, in ogni punto dove l'automatismo legge commenti. Poi di aggiungere una funzione che confronta l'autore della citazione con la persona che deve dare l'ok. Se non coincide, l'esito diventa una domanda.
