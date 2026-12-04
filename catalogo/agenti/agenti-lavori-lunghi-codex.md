---
slug: agenti-lavori-lunghi-codex
titolo: "Claude decide, ChatGPT (Codex) esegue i lavori lunghi"
area: agenti
dove_gira: PC
livello: medio
costo: "0 € in più se hai già ChatGPT; altrimenti l'abbonamento ChatGPT. Installazione di Codex CLI: circa 10 minuti."
pacchetto: "pacchetti/agenti-lavori-lunghi-codex/"
stato: "versione per PC del mio"
---

# Claude decide, ChatGPT (Codex) esegue i lavori lunghi

**Il problema.** Pago due abbonamenti, Claude e ChatGPT, ma usavo solo Claude. Le pagine e gli script lunghi consumavano la quota che mi serviva per decidere e rivedere.

**Come l'ho risolto.** Oltre circa 15 minuti o quando il lavoro tocca più file, provo prima ChatGPT con Codex. Claude decide la strada, scrive le parti difficili e prepara un brief verificabile. Codex esegue. Claude legge i file, prova il risultato e accetta la consegna solo dopo una checklist. Ogni giro di correzioni parte in una sessione Codex nuova, con i soli difetti da risolvere. Prima di dire «fatto» controllo anche il piano: stato di login ChatGPT prima del lancio e campo `plan_type` nel file della sessione dopo. Quel campo non è un'interfaccia pubblica stabile; se manca, scrivo «piano non verificato» invece di presumere che non ci sia stato consumo API.

**Perché così.** Usare tutti e due gli abbonamenti mi permette di fare più lavoro senza spendere di più. A me Claude torna più utile per decidere e controllare; il lavoro lungo e ripetitivo lo può fare l'altro. Il controllo resta a Claude, quindi la qualità non dipende solo dal modello che esegue.

**Quando ti serve.** Se hai già un abbonamento ChatGPT (Plus o superiore) e ti capita di finire la quota di Claude su lavori lunghi.

**Quando non ti serve.** Se non hai ChatGPT: comprarlo solo per questo ha senso solo se arrivi spesso al limite di Claude. Non serve per lavori brevi, dove brief e controllo costano più del lavoro. E non usarlo su dati di clienti che hai promesso di tenere presso un solo fornitore.

**Come prenderlo.** Installa Codex CLI (`npm install -g @openai/codex`), fai `codex login` con il tuo account ChatGPT e copia la skill in `~/.claude/skills/lavoro-lungo-codex/`. La checklist e il controllo del piano sono nel [LEGGIMI del pacchetto](../../pacchetti/agenti-lavori-lunghi-codex/LEGGIMI.md).
