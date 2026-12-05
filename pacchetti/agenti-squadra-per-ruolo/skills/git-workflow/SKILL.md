---
name: git-workflow
description: Usa questa procedura prima di modificare codice in un repository esistente.
---
# Workflow Git

1. Entra nella cartella vera del progetto e leggi le istruzioni locali.
2. Controlla `git status --short --branch`; le modifiche già presenti appartengono a chi le ha fatte.
3. Aggiorna il ramo base solo se il brief lo consente. Crea o usa il ramo indicato, mai il ramo principale.
4. Fai la modifica più piccola, senza includere file estranei.
5. Esegui test proporzionati al rischio in un ambiente di prova, non dentro un processo live.
6. Controlla `git diff --check`, il diff e lo stato.
7. Committa con autore e messaggio richiesti dal progetto. Push e pull request solo se autorizzati.
8. Consegna repo, ramo, commit, test e punti non verificabili.

Non inserire dati personali, esportazioni, credenziali o segreti nel repository.
