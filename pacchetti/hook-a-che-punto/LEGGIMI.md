# A che punto

## Cosa fa

È un hook `UserPromptSubmit`. Riconosce richieste di stato o di chiarimento in italiano e inglese: «a che punto siamo», «non ho capito», «riassumi», “what's the status”, “recap”. Chiede a Claude quattro parti fisse: cosa è fatto, cosa manca, prossimo passo, cosa serve da te. Chiede anche parole semplici e niente sigle non spiegate.

## Richiede

Python 3 e Claude Code. Windows, Mac e Linux.

## Dove si copia

Copia `a_che_punto.py` in `~/.claude/hooks/` e unisci `settings-esempio.json` in `~/.claude/settings.json`. Non legge board private. Se hai un `TASK.md` o un altro file affidabile, aggiungi al comando `--stato "<percorso>"`: ne legge al massimo 80 righe.

## Come si prova

`echo '{"prompt":"a che punto siamo?"}' | python3 a_che_punto.py`. Deve stampare un JSON con i quattro titoli. Con «continua il lavoro» non deve stampare niente. Prova anche `--stato` con un file finto.

## Come si toglie

Togli il blocco da `settings.json` e cancella lo script. Non crea altri file.

## English

This UserPromptSubmit hook detects Italian and English status or clarification requests and asks Claude to answer in four fixed parts: done, missing, next step, and what it needs from you. It uses plain words and no unexplained acronyms. An optional `--stato <file>` adds up to 80 lines from your own status file. Remove the settings block and script to uninstall.
