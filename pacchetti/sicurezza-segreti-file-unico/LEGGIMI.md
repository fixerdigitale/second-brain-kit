# Un file di chiavi, solo i nomi necessari

## Cosa fa

`con_chiavi.py` legge un file `.env` come testo, prende solo le variabili elencate in `nomi-ammessi.txt` e lancia un comando con quelle variabili. Non stampa mai i valori. Non usa `source` e rifiuta ogni riga che non sia `NOME=valore` o `export NOME=valore`. Accetta il BOM scritto dal Blocco note. Toglie un commento in coda solo da un valore non tra virgolette e solo quando prima di `#` c'è uno spazio. Rifiuta anche nomi di ambiente delicati come `PATH`, `HOME`, `NODE_OPTIONS` e `BASH_ENV`.

## Richiede

Python 3. Lo script Python funziona su Windows, Mac e Linux. `con-chiavi.sh` è un involucro per Mac/Linux; `con-chiavi.ps1` per PowerShell.

## Dove si copia

Copia la cartella fra i tuoi strumenti. Tieni il file `.env` fuori dal vault e dai repository. In `nomi-ammessi.txt` scrivi un nome per riga. Il file `.env` può contenere più chiavi: ogni comando riceve solo quelle nell'elenco che gli passi.

## Come si prova

`python3 con_chiavi.py --env <chiavi.env> --nomi nomi-ammessi.txt -- <comando>`. Usa un comando di prova che dica solo se il nome esiste, senza stamparne il valore. Aggiungi una riga senza `=`: deve rifiutarla con codice 2 e non avviare il comando. Un comando mancante esce 127.

## Come si toglie

Rimuovi `con-chiavi` dalle attività o dagli script che lo chiamano, poi cancella questa cartella. Il tuo `.env` resta dov'è: cancellalo solo se hai già spostato o revocato le chiavi.

## Attenzione

Il comando figlio può leggere le variabili che riceve. Questo strumento riduce quali chiavi gli arrivano; non rende affidabile un programma sconosciuto.

## English

`con_chiavi.py` parses a `.env` file as data, never as code. It accepts a Notepad BOM and an optional `export` prefix. A trailing comment is removed only from an unquoted value when whitespace precedes `#`. It passes only allowlisted names and rejects dangerous loader options. On Windows it waits for the child and returns its exit code. Thin shell and PowerShell launchers are included.
