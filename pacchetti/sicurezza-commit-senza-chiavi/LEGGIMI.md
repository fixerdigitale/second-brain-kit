# Commit senza chiavi

## Cosa fa

Installa un hook git globale. Prima di ogni commit controlla **la versione in stage** dei file. Se trova una possibile chiave, blocca il commit senza stampare il valore. Usa `gitleaks` quando è installato; altrimenti usa la copia inclusa di `cerca_segreti.py`.

## Richiede

Python 3 e git. Funziona su Mac, Linux e Windows con Git per Windows. `gitleaks` è facoltativo.

Su Windows provo prima `python3 --version`. Se quel nome non esiste ma funziona `python --version`, cambio la prima riga di `pre-commit` in `#!/usr/bin/env python`. Se ho solo il launcher `py`, uso `#!/usr/bin/env py`. Provo poi `python pre-commit --help` oppure `py pre-commit --help` dalla cartella dell'hook.

## Dove si copia

1. Copia questa cartella in `~/.config/second-brain-kit/git-hooks/` (su Windows puoi usare `%USERPROFILE%\.config\second-brain-kit\git-hooks`).
2. Rendi eseguibile `pre-commit` su Mac/Linux: `chmod +x ~/.config/second-brain-kit/git-hooks/pre-commit`.
3. Attiva la cartella: `git config --global core.hooksPath ~/.config/second-brain-kit/git-hooks`.

`core.hooksPath` è uno solo. Se ne usi già uno, unisci questo hook al tuo invece di sostituirlo.

## Come si prova

In un repository di prova aggiungi un file pulito e fai commit: deve passare. Poi aggiungi una chiave finta riconoscibile: il commit deve essere bloccato. Il test automatico del kit fa entrambi i commit in una HOME finta.

Le versioni di gitleaks precedenti alla 8.19 non hanno il comando `git`. In quel caso l'hook riconosce l'errore e usa lo scanner incluso. Le righe mostrate contengono solo file, numero di riga e nome del tipo trovato; non il valore.

## Come si salta una volta

Se hai letto il file e sai perché è un falso allarme: `git commit --no-verify`. Salta tutti gli hook di quel commit, quindi lo uso solo consapevolmente e una volta.

## Come si toglie

Esegui `git config --global --unset core.hooksPath`, poi cancella la cartella copiata. Se prima avevi un altro `core.hooksPath`, rimettilo al posto di cancellarlo.

## English

This global git pre-commit hook scans staged contents without printing secret values. It uses `gitleaks` when available and the bundled `cerca_segreti.py` otherwise, including when an older gitleaks does not support `git`. On Windows, change the shebang to `python` or `py` if `python3` is not available. Copy the folder, make `pre-commit` executable on Mac/Linux, then run `git config --global core.hooksPath ~/.config/second-brain-kit/git-hooks`. A reviewed false positive can be bypassed once with `git commit --no-verify`.
