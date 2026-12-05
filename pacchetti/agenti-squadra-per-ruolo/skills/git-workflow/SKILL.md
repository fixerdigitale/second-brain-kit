---
name: git-workflow
description: Procedura completa per modificare codice in un repository esistente usando ramo dedicato, commit, push e pull request senza lavorare direttamente sul ramo principale.
---

# Flusso Git per progetti esistenti

> È il metodo usato da chi ha scritto il kit. Sostituisci organizzazione, repository e regole di pubblicazione con quelle della tua attività.

## Prima di scrivere

- Lavora nella cartella vera del progetto, non in una copia scollegata.
- Controlla `git status`: modifiche già presenti appartengono a chi le ha fatte.
- Verifica remoto, ramo principale e account autenticato.
- Se il repository contiene dati di clienti, fermati: export, credenziali e dati personali non vanno versionati.

## Sequenza

```bash
cd <cartella-progetto>
git checkout <ramo-principale>
git pull --ff-only
git checkout -b <tipo>/<descrizione-breve>
# modifica e prova
git status --short
git diff --check
git add <file-esatti>
git commit -m "<messaggio chiaro>"
git push -u origin <tipo>/<descrizione-breve>
gh pr create --title "<titolo>" --body "<prove, rischi, limiti>"
```

Non usare `git add .` senza aver letto lo stato. Non riscrivere o scartare modifiche altrui. Non unire la pull request senza l'approvazione prevista dal progetto.

## Cosa versionare

- Codice che gira, configurazioni senza segreti, test e documentazione necessaria al progetto.
- Non versionare chiavi, token, export, elenchi di contatti, allegati privati o file generati.
- Report e documenti singoli possono restare nella loro cartella di consegna se la politica del progetto non li vuole nel repository.
- I repository nuovi partono privati, salvo decisione esplicita diversa.

## Consegna

Riporta repository, ramo, commit, pull request, test eseguiti ed esito vero. Se non hai potuto fare push o aprire la pull request, scrivilo senza sostituire quel passaggio con scorciatoie.
