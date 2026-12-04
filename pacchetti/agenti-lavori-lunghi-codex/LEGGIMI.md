# Lavori lunghi su Codex

**Cosa fa.** Oltre circa 15 minuti o quando un lavoro tocca più file, Claude prova prima a passarlo a Codex con l'abbonamento ChatGPT. Claude decide, scrive le parti difficili e rivede. Codex esegue il lavoro lungo. La consegna non viene accettata sulla parola.

**Richiede.** Codex CLI installata (`npm install -g @openai/codex`) e collegata al tuo account ChatGPT (`codex login`). Funziona su Windows, Mac e Linux.

**Dove si copia.** Copia `.claude/skills/lavoro-lungo-codex/` in `~/.claude/skills/lavoro-lungo-codex/`.

**Come si prova.** In un repository di prova chiedi: «passa a Codex: crea una pagina HTML che elenca i file Markdown». Devono comparire brief, consegna, diff controllato e prova della pagina. Chiedi poi una correzione: deve partire un nuovo `codex exec`, non la ripresa della sessione precedente.

**Controllo del piano.** Prima del lancio, `codex login status` dovrebbe indicare un accesso con ChatGPT. Dopo il lancio, cerca il file `rollout-*.jsonl` più recente in `$CODEX_HOME/sessions/` oppure `~/.codex/sessions/` e leggi soltanto il campo `plan_type`. Nelle sessioni osservate durante la preparazione di questo pacchetto il valore dell'abbonamento era `prolite`. Non è un'interfaccia pubblica documentata: un valore diverso o assente significa **piano non verificato**, non prova di consumo o di assenza di consumo. Non stampare token o altri campi della sessione.

**Checklist prima di accettare.** File toccati uguali al brief; diff letto; ogni criterio spuntato con una prova; test eseguiti davvero; pagina o uscita guardata; nessun dato inatteso; piano controllato o dichiarato non verificato; limiti e parti incomplete scritti.

**Come si toglie.** Cancella la cartella della skill. Codex resta installato finché non esegui `npm uninstall -g @openai/codex`.

**Attenzione.** `--sandbox workspace-write` limita la scrittura alla cartella di lavoro. Non usare opzioni che saltano sandbox e approvazioni. Non passare dati riservati a un altro fornitore senza averlo deciso.

## English

For jobs longer than about 15 minutes or touching several files, Claude tries Codex first through the ChatGPT subscription. Claude decides, writes hard parts and reviews; Codex executes. Every correction uses a fresh `codex exec`. Before accepting delivery, check the diff, every acceptance criterion, tests, visible output and the plan evidence. `plan_type` in the latest Codex session is the closest observed check, but it is not a documented stable interface: if it is absent or unfamiliar, report “plan not verified”.
