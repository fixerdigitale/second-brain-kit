# Repository solo privati

## Cosa fa

Con la CLI `gh` legge il tuo utente e le organizzazioni a cui appartieni. Elenca i repository pubblici che non compaiono in `pubblici-ammessi.txt`. Di serie non cambia niente. Con `--applica` chiede ancora di scrivere `SI`, poi rende privati solo quelli trovati.

## Richiede

Python 3, git e [GitHub CLI](https://cli.github.com/) con il login fatto. Funziona su Windows, Mac e Linux. Gira a mano oppure mentre il PC è acceso.

## Dove si copia

Copia la cartella dove tieni i tuoi strumenti. Scrivi in `pubblici-ammessi.txt` i repository che devono restare pubblici, uno per riga nella forma `proprietario/nome`.

## Come si prova

`python3 repo_solo_private.py --ammessi pubblici-ammessi.txt` (Windows: `py ...`). Controlla l'elenco sul sito GitHub. Per applicare: aggiungi `--applica` e scrivi `SI` solo dopo aver letto tutti i nomi. Codici: 0 tutto a posto o modifiche riuscite; 1 trovati ma non modificati; 2 errore.

## Come si toglie

Se l'hai programmato, togli l'attività pianificata. Poi cancella la cartella. Lo script non crea configurazioni altrove.

## Attenzione

Rendere privato un repository pubblico cambia l'accesso di chi lo usa. Per questo non c'è una modalità automatica senza conferma.

## English

This script uses the authenticated `gh` CLI to list public repositories owned by your account and organizations, excluding entries in `pubblici-ammessi.txt`. It is read-only by default. `--applica` still asks you to type `SI` before changing visibility. Run it manually or schedule it while the PC is on. Delete the scheduled task and folder to remove it.
