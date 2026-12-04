# Più temi, un elenco

## Cosa fa

È un hook `UserPromptSubmit`. Se un messaggio è lungo e contiene segnali di cambio tema in italiano o inglese (`poi`, `tra l'altro`, `inoltre`, `another thing`, `by the way`) oppure un elenco, ricorda a Claude di iniziare con `Ho capito: 1… 2… 3…`. Non cambia e non blocca il messaggio.

## Richiede

Python 3 e Claude Code. Funziona su Windows, Mac e Linux.

## Dove si copia

Copia `piu_temi.py` in `~/.claude/hooks/`. Unisci il blocco di `settings-esempio.json` dentro `~/.claude/settings.json`. Su Windows usa `python` o il percorso completo se `python3` non esiste.

## Come si prova

Invia allo script un JSON con un `prompt` lungo che contenga «poi un'altra cosa». Deve restituire un JSON con `additionalContext`. Un messaggio corto deve lasciare l'uscita vuota. Poi apri Claude Code e manda un messaggio di prova con tre temi finti.

## Come si toglie

Togli il blocco `UserPromptSubmit` da `settings.json` e cancella `piu_temi.py`.

## English

This UserPromptSubmit hook detects long Italian or English messages with topic-change phrases or list items. It asks Claude to begin with a numbered “I understood” list and to account for every topic. Copy the script to `~/.claude/hooks/`, merge the settings example, and remove both to uninstall. It never blocks or rewrites the prompt.
