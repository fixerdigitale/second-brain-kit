---
slug: sicurezza-classificatore-permessi
titolo: "Quando Claude viene bloccato, si ferma e chiede"
area: sicurezza
dove_gira: PC
livello: medio
costo: "0 € in più con l'abbonamento Claude. 10 minuti per scrivere la regola."
pacchetto: "pacchetti/sicurezza-classificatore-permessi/"
stato: lo uso
---

# Quando Claude viene bloccato, si ferma e chiede

**Il problema.** Nella modalità automatica Claude Code ha un controllo che a volte nega un'azione a rischio, per esempio un rilascio in produzione, un timer permanente, una scrittura su un altro server o dentro una skill installata, anche quando in chat ho già detto sì. Il blocco non è un errore e non è un mio rifiuto. La tentazione, per Claude, è trovare un'altra strada per fare la stessa cosa.

**Come l'ho risolto.** Ho una regola fissa in CLAUDE.md. Se un'azione viene negata, Claude si ferma e mi dice cosa voleva fare e perché. Se do l'ok scritto nominando l'azione precisa, non un «sì» generico, riprova una volta lo stesso comando identico. Se viene negato di nuovo, mi propone una regola di permesso o mi dà il comando da lanciare io. I permessi li cambio solo io. Niente giri: altro strumento, comando spezzato, file rinominato. In più tiene le azioni che cambiano qualcosa in un comando separato dalle letture, così se viene negato si capisce perché. Se un lavoro in autonomia finisce con una pubblicazione, la preparo in prova e scrivo «pubblica» a fine lavoro.

**Perché così.** Il blocco è un secondo paio d'occhi, e aggirarlo vuol dire spegnerlo. Ho visto che un ok che nomina l'azione esatta di solito passa, mentre un ok generico a una lista di consigli no. Lavorando con più sessioni ho scoperto altri dettagli. Un ok scritto in un'altra sessione non vale: il controllo vuole l'ok dato nella sessione che esegue. Se una sessione figlia è ferma, Claude non aggira il blocco: mi manda la frase esatta da scrivere lì. E un blocco dato a un sotto-agente non si rifà dalla sessione principale, perché sarebbe aggirarlo.

**Quando ti serve.** Se usi la modalità automatica o lasci lavorare Claude a lungo da solo su cose che toccano produzione o clienti, soprattutto con sessioni o sotto-agenti in parallelo.

**Quando non ti serve.** Se lavori sempre con le richieste di permesso manuali, approvi tu ogni passo e il controllo scatta quasi mai: la regola serve poco.

**Come prenderlo.** Incolla `regola-claude-md.md` in `~/.claude/CLAUDE.md`. Istruzioni: [LEGGIMI](../../pacchetti/sicurezza-classificatore-permessi/LEGGIMI.md). Se vuoi scriverla da te, metti in CLAUDE.md: «se un'azione viene negata, fermati, spiega cosa volevi fare, chiedi sì/no, riprova una sola volta lo stesso comando, mai varianti». Aggiungi: «per azioni in produzione, un ok vale solo se scritto nella sessione che agisce; preparale in prova e chiedi conferma a fine lavoro».
