---
slug: memoria-contraddizioni-notturne
titolo: La memoria vecchia non vince in silenzio sulle regole nuove
area: memoria
dove_gira: PC acceso
livello: medio
costo: Il consumo di una chiamata Claude per lotto. Circa 20 minuti per prepararlo.
pacchetto: pacchetti/memoria-contraddizioni-notturne/
stato: versione per PC del mio
---
# La memoria vecchia non vince in silenzio sulle regole nuove

**Il problema.** Una memoria di Claude Code può restare vera per mesi. Poi cambio una regola in `CLAUDE.md`, ma la memoria continua a dire il contrario. Nella sessione successiva entrambe sembrano istruzioni valide, e quella vecchia può guidare il lavoro.

**Come l'ho risolto.** Ogni notte confronto i file della memoria del progetto con `CLAUDE.md` e con le Regole d'oro dell'indice. Claude gira in modalità non interattiva, senza strumenti. Riceve solo un lotto entro un tetto di dimensione. Scrive un rapporto e un elenco di contraddizioni aperte. Non modifica memoria né regole. Un hook opzionale mostra le prime cinque all'avvio della sessione.

**Perché così.** Il modello serve a capire se due frasi si negano davvero. La decisione su quale correggere resta mia. Il tetto rende il costo prevedibile. La frase di eccezione lascia visibile una differenza voluta senza riproporla ogni notte.

**Quando ti serve.** Se la memoria automatica contiene regole operative e il tuo `CLAUDE.md` cambia nel tempo.

**Quando non ti serve.** Se non usi la memoria di Claude Code, oppure vi tieni solo fatti che non possono contraddire regole. Il controllo usa il tuo piano Claude e gira solo a PC acceso.

**Come prenderla.** Indica memoria, `CLAUDE.md`, indice e cartella del rapporto. Prova prima con file finti. Istruzioni: [LEGGIMI](../../pacchetti/memoria-contraddizioni-notturne/LEGGIMI.md).
