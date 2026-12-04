---
slug: sicurezza-repo-solo-private
titolo: Un elenco mi avvisa se un repository è diventato pubblico
area: sicurezza
dove_gira: PC acceso
livello: medio
costo: 0 €. Quindici minuti.
pacchetto: pacchetti/sicurezza-repo-solo-private/
stato: versione per PC del mio
---
# Un elenco mi avvisa se un repository è diventato pubblico

**Il problema.** Un repository nuovo può nascere pubblico per una scelta sbagliata. Oppure può cambiare visibilità mesi dopo. Controllare a occhio ogni organizzazione non è una routine che riesco a mantenere.

**Come l'ho risolto.** Ho un controllo che chiede a GitHub quali repository pubblici appartengono al mio utente e alle mie organizzazioni. Li confronta con una lista corta di quelli pubblici per scelta. Tutto ciò che resta viene segnalato. La versione per PC non cambia niente di serie. Può rimettere privati i repository solo se lancio `--applica` e poi scrivo un secondo sì.

**Perché così.** La visibilità vera viene dalla fonte, non da una lista ricordata a mano. L'elenco delle eccezioni rende evidente ciò che ho scelto di pubblicare. Il doppio passaggio evita che un controllo programmato cambi l'accesso a un progetto senza che io abbia letto i nomi.

**Quando ti serve.** Se hai repository di lavoro che devono restare privati, soprattutto in più organizzazioni.

**Quando non ti serve.** Se usi GitHub solo per progetti pubblici. Se la tua organizzazione impone già la visibilità privata con una regola affidabile, questo controllo può essere solo una duplicazione. Il PC deve essere acceso all'ora scelta.

**Come prenderla.** Compila l'elenco degli ammessi, esegui il controllo senza `--applica` e confronta il risultato con GitHub. Istruzioni: [LEGGIMI](../../pacchetti/sicurezza-repo-solo-private/LEGGIMI.md).
