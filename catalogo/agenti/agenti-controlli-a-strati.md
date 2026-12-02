---
slug: agenti-controlli-a-strati
titolo: "I controlli a strati: prima, durante, dopo e di notte"
area: agenti
dove_gira: PC
livello: medio
costo: "0 € in più. Un'ora per il primo strato, poi uno strato alla volta."
pacchetto: "nessuno: solo idea"
stato: lo uso
---

# I controlli a strati: prima, durante, dopo e di notte

**Il problema.** Per molto tempo ho controllato tutto «alla fine», a occhio, quando il lavoro era già fatto. Gli errori si trovavano tardi: una mail partita con il testo sbagliato, un agente che aveva detto «fatto» senza aver guardato il risultato, un servizio toccato senza il mio ok.

**Come l'ho risolto.** Ho spostato i controlli in quattro momenti, e in ognuno ci sono pochi controlli semplici. Prima: una guardia ferma i comandi sbagliati e spiega quello giusto, e quando i permessi bloccano un'azione Claude si ferma e chiede. Durante: un avviso quando la sessione diventa troppo lunga e uno stop quando il consumo supera la soglia. Dopo: chi ha fatto il lavoro non lo giudica. Un revisore separato lo guarda con occhi puliti prima che esca, e io non dico «fatto» finché non ho guardato il risultato vero (la pagina aperta, il messaggio letto). Di notte e a settimana: controlli in sola lettura sullo stato del sistema, che avvisano solo quando qualcosa cambia. Sopra tutto vale una regola: per pubblicare o toccare la produzione serve il mio ok scritto nella sessione, non uno riportato da altri.

**Perché così.** Un controllo a fine lavoro trova gli errori quando costa di più sistemarli. Più strati leggeri, con ruoli diversi, ne fermano più di uno pesante, perché chi controlla non è chi ha scritto.

**Quando ti serve.** Se fai lavorare Claude o altri agenti mentre fai altro, o se quello che producono esce verso clienti.

**Quando non ti serve.** Se lavori davanti allo schermo e leggi tutto prima di usarlo, bastano la tua lettura e le conferme in chat. Mettere tutti e quattro gli strati per un lavoro piccolo rallenta e basta.

**Come prenderlo.** Parti dall'ultimo strato, il più economico: scrivi in CLAUDE.md «prima di dire fatto, guarda il risultato» e chiedi a un secondo Claude di rileggere ciò che sta per uscire. Poi aggiungi uno strato alla volta, partendo dall'errore che ti è costato di più. Le schede: [guardia dei comandi](../automazioni/hook-guardia-comandi.md), [permessi e blocchi](../sicurezza/sicurezza-classificatore-permessi.md), [avviso di contesto](../automazioni/hook-contesto-avviso-e-compressione.md), [revisore](agenti-revisore-prima-di-mandare.md), [regia con controllo](agenti-regia-e-smistamento.md), [controlli di salute](../sicurezza/sicurezza-controlli-salute.md).
