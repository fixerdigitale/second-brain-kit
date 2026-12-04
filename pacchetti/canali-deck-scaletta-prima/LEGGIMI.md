# Deck: scaletta prima, grafica dopo

**Cosa fa.** La skill `deck-scaletta` porta un deck dalle fonti alla consegna senza saltare subito alla grafica. Prima legge le fonti intere. Poi chiarisce per chi è il deck e cosa dovrebbe permettere di fare. Costruisce la mappa dei temi e un ghost deck di soli titoli-tesi, con una fonte per ogni titolo. Tre controlli separati verificano copertura, fatti e ordine. La grafica parte solo dopo l'ok della persona. Il pacchetto include un modello di scaletta e un HTML locale neutro, 1920×1080.

**Richiede.** Claude Code e un browser. Non richiede rete, server o librerie esterne.

**Dove si copia.** Copia `deck-scaletta/` in `~/.claude/skills/deck-scaletta/`. Copia `modello-scaletta.md` e `modello-deck.html` nella cartella in cui prepari i deck.

**Come si prova.** Crea due brevi file di fonte. Chiedi a Claude: «Prepara la scaletta di un deck da queste fonti usando deck-scaletta». Deve fermarsi dopo il ghost deck, con una fonte per titolo e i tre controlli separati. Dopo il tuo ok, duplica una sezione di `modello-deck.html`, apri il file nel browser a schermo intero e prova frecce e tasti Page Up/Page Down.

**Come si toglie.** Cancella `~/.claude/skills/deck-scaletta/` e i due modelli copiati. I deck già creati restano file HTML normali.

**Attenzione.** Le fonti possono contenere dati riservati. Il modello non li invia in rete, ma il file HTML finito va condiviso solo con chi può leggere quei dati.

## English

`deck-scaletta` takes a deck from full sources to delivery without jumping straight into design. It creates a theme map and a title-only ghost deck with one source per title, then runs separate coverage, fact and order checks. Layout starts only after the person's approval. The package also contains a neutral 1920×1080 local HTML template. Copy the skill into `~/.claude/skills/deck-scaletta/`, copy the templates into your work folder, and open the HTML directly in a browser.
