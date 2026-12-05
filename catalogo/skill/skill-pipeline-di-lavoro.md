---
slug: skill-pipeline-di-lavoro
titolo: "Pipeline di lavoro: le correzioni non si perdono più"
area: skill
dove_gira: PC
livello: medio
costo: "0 € in più; circa 20-30 minuti per la prima pipeline"
pacchetto: "pacchetti/skill-pipeline-di-lavoro/"
stato: "lo uso"
---
# Pipeline di lavoro: le correzioni non si perdono più

**Il problema.** Ripetevo le stesse correzioni a ogni landing e a ogni preventivo. Finita la sessione, Claude se ne dimenticava. E non distinguevo le regole che valgono per tutti da quelle di un cliente solo.

**Come l'ho risolto.** Per sette settimane ho tenuto tutte le pipeline in un documento unico: tipi di lavoro, pezzi comuni, regole per cliente, pipeline, con l'ok prima e dopo ogni passo. Poi ho contato: 40 pipeline scritte, 7 usate davvero, e la regola «dopo 5 ok di fila diventa automatico» mai contata da nessuno. Adesso ogni pipeline è una **skill** di una pagina (passi, chi li fa, controlli, 2-3 punti di ok, cosa non fa mai), creata con la skill `crea-pipeline` dopo che il lavoro è stato fatto almeno una volta. Accanto c'è un registro di una riga per giro, e uno script che dice quali passi si correggono e quando si può togliere un controllo. Il passaggio al formato a skill è di dicembre 2026: le pipeline che usavo di più erano già diventate skill, le altre le sto convertendo.

**Perché così.** La regola delle tre volte (la prima registro, la seconda nasce la pipeline, la terza la ottimizzo) evita le pipeline immaginate. Una skill si carica solo quando serve e si passa a un collega così com'è; un documento lungo non lo apriva più nessuno. Le correzioni restano scritte dentro il passo a cui si riferiscono, e valgono per sempre.

**Quando ti serve.** Se fai lavori simili più volte al mese (report, preventivi, pagine, controlli) e ogni volta rispieghi come si fanno. O se vuoi passare un lavoro a un collega o a un agente.

**Quando non ti serve.** Se fai un lavoro diverso ogni volta, o un lavoro da 10 minuti con poche regole: ti basta il `CLAUDE.md`.

**Come prenderlo.** Con il plugin del kit: `/second-brain:crea-pipeline`. Senza plugin: copia `crea-pipeline/` e `pipeline-lavoro/` in `~/.claude/skills/`. Prima leggi la [guida](../../pacchetti/skill-pipeline-di-lavoro/GUIDA.md), con l'esercizio «la tua prima pipeline» e due esempi. Istruzioni passo passo: [LEGGIMI del pacchetto](../../pacchetti/skill-pipeline-di-lavoro/LEGGIMI.md).
