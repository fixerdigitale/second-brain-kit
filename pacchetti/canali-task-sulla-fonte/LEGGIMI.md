# Task verificate sulla fonte

## Cosa fa

La skill contiene due procedure. La prima apre la fonte prima di dire che una task è ancora aperta, fatta o in attesa. La seconda fa il giro settimanale delle task ferme e porta ogni voce a una scelta: riprendo, parcheggio o chiudo con prova.

## Richiede

Claude Code e un `TASK.md` o una board. Il formato di serie è quello del pacchetto `canali-board-task`, che conserva una `fonte` per ogni task. Nessuno script e nessuna rete aggiuntiva.

## Dove si copia

Copia questa cartella in `~/.claude/skills/task-sulla-fonte/`, oppure copia `SKILL.md` nella cartella delle skill del progetto. Adatta solo il nome del file o della board: non togliere il passaggio sulla fonte.

## Come si prova

Crea tre task finte: una chiusa nella fonte ma ancora aperta nella board, una in attesa e una senza fonte accessibile. Chiedi alla skill un riepilogo. Deve distinguerle e non modificare niente senza il tuo sì. Poi prova il giro settimanale: una chiusura senza prova deve diventare una proposta di parcheggio.

## Come si toglie

Cancella la cartella della skill. Non modifica automaticamente il tuo `TASK.md` né la board.

## English

This skill has two procedures: verify a task against its source before reporting its status, and review stale tasks weekly with a forced choice to resume, park, or close with evidence. It works with `TASK.md` or your board; the kit's default is `canali-board-task`. It remains read-only until you approve the proposed board changes. Delete the skill folder to uninstall.
