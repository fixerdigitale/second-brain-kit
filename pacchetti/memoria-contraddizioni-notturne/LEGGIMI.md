# Contraddizioni notturne nella memoria

## Cosa fa

Confronta i Markdown in `~/.claude/projects/<progetto>/memory/` con `CLAUDE.md` e con le Regole d'oro di un indice. Usa `claude -p` senza strumenti, a lotti con un tetto di caratteri. Scrive `ultimo.md`, `aperte.json` e lo stato del giro. Legge soltanto memoria e regole: non le corregge.

Una memoria non viene controllata se contiene la frase `eccezione voluta rispetto alle regole`. La uso solo per una scelta consapevole e ne scrivo il motivo sulla stessa riga.

## Richiede

Python 3 e Claude Code autenticato. Mac, Windows e Linux. Il PC deve essere acceso all'ora del giro.

## Dove si copia

Copia la cartella nei tuoi strumenti. Programma ogni notte, adattando i percorsi:
`python3 contraddizioni.py --memoria <memory> --claude-md <CLAUDE.md> --indice <MEMORY.md> --stato ~/.controllo-contraddizioni`.

La CLI attuale accetta `--tools ""`. Se la tua versione non lo accetta, prova `--allowedTools ""`; verifica sempre con `claude --help` che nessuno strumento sia disponibile.

## Come si prova

Usa una cartella memory di prova con una regola opposta a `CLAUDE.md`, poi lancia il comando. `ultimo.md` deve citarla e nessun file originale deve cambiare. Codici: 0 nessuna contraddizione; 1 trovate; 2 errore.

L'hook opzionale copia `contraddizioni_sessione.py` in `~/.claude/hooks/` e aggiunge `settings-esempio.json`: mostra al massimo cinque aperte all'avvio.

## Come si toglie

Togli l'attività pianificata e il blocco SessionStart. Cancella gli script e `~/.controllo-contraddizioni/`.

## English

This nightly, read-only check compares Claude Code project memory Markdown files with `CLAUDE.md` and the golden rules in an index. It calls `claude -p` with no tools and a size cap, then writes a report and open findings. The optional SessionStart hook shows at most five findings. See `claude --help`: current versions support `--tools ""`; some older versions may use `--allowedTools ""`. Remove the scheduled task, hook block and state folder to uninstall.
