---
slug: sicurezza-commit-senza-chiavi
titolo: Un commit si ferma prima di portarsi dietro una chiave
area: sicurezza
dove_gira: PC
livello: base
costo: 0 €. Dieci minuti per provarlo.
pacchetto: pacchetti/sicurezza-commit-senza-chiavi/
stato: lo uso ogni giorno
---
# Un commit si ferma prima di portarsi dietro una chiave

**Il problema.** Una chiave può finire in un file per pochi minuti. Basta aggiungerlo al commit e quella chiave entra nella storia di git. Toglierla dal file dopo non basta più. Io posso ricordarmi di fare una scansione, ma proprio i passaggi ripetuti sono quelli che dimentico.

**Come l'ho risolto.** Uso un hook `pre-commit` globale. Controlla quello che sta davvero per entrare nel commit, non la cartella com'è in quel momento. Se trova una possibile chiave blocca il commit e non stampa il valore. Se sul PC c'è gitleaks usa quello. Altrimenti usa lo scanner del kit. Ho lasciato anche un'uscita consapevole per un falso allarme: `--no-verify` vale per un solo commit.

**Perché così.** Il controllo sta nel punto in cui l'errore diventa storia. Un hook globale copre anche il repository nuovo che ho appena creato. La riserva evita che l'assenza di un programma renda il controllo invisibile.

**Quando ti serve.** Se usi git e lavori con file `.env`, API o configurazioni che possono contenere credenziali.

**Quando non ti serve.** Se non usi git. Se hai già un hook globale che fa la stessa scansione, tengo quello e provo che blocchi davvero un caso finto. Un hook riduce il rischio, ma una chiave già pubblicata va comunque revocata.

**Come prenderla.** Copia il pacchetto, attiva `core.hooksPath` e fai i due commit di prova. Istruzioni: [LEGGIMI](../../pacchetti/sicurezza-commit-senza-chiavi/LEGGIMI.md).
