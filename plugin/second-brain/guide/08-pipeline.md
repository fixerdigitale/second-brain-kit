# 08 · Le pipeline: i lavori che si ripetono

Una **pipeline** è la ricetta scritta di un lavoro che fai spesso: i passi in ordine, chi li fa, cosa consegna ogni passo, chi controlla e dove vuoi dare l'ok prima di andare avanti.

In questo kit **una pipeline è una skill**: un file in `.claude/skills/pipeline-<nome>/SKILL.md` che Claude carica da solo quando quel lavoro arriva. L'elenco sta in `pipeline/INDICE.md`. Accanto a ogni pipeline c'è `registro.md`: una riga per ogni volta che gira.

Serve a tre cose:

1. Claude non reinventa ogni volta come si fa un lavoro già fatto;
2. ogni tua correzione resta scritta nel passo giusto, e il lavoro migliora a ogni giro;
3. dal registro vedi se migliora davvero, e quando puoi lasciare più spazio a Claude.

## La regola delle tre volte

1. **La prima volta** fai il lavoro con Claude. Alla fine: «registra i passi». Claude scrive due righe in «Registrazioni» di `pipeline/INDICE.md`.
2. **La seconda volta**: «trasformalo in pipeline» (`/second-brain:crea-pipeline`). Claude ti fa sei domande, tre alla volta, con la sua proposta di risposta, e scrive la skill.
3. **Dalla terza volta** Claude la segue. A fine giro scrive una riga nel registro; ogni tua correzione entra nel passo a cui si riferisce.

## Pipeline o skill?

| | Pipeline | Skill qualsiasi |
|---|---|---|
| Cos'è | la ricetta di un **lavoro** con un risultato da consegnare | un **modo di fare** una cosa (scrivere in italiano, rivedere un design) |
| Dentro | passi, chi li fa, controlli, punti di ok, registro | istruzioni e esempi |
| Esempio | «il report del lunedì per il cliente Rossi» | «come scrivo i titoli» |

Una pipeline può usare altre skill nei suoi passi: «passo 3, il testo con la skill copy».

## Com'è fatta

```markdown
---
name: pipeline-report-lunedi
description: Report settimanale dei numeri pubblicitari per il cliente Rossi. Usala quando
  si parla del «report del lunedì» o il lunedì mattina.
---
# Report del lunedì
Serve a: dare al cliente i numeri della settimana nel suo foglio.
Fatto quando: la scheda «Settimana» ha i numeri da lunedì a domenica e il commento in cima.

1. Leggere spesa, clic e contatti dalla piattaforma (account «Rossi Srl») · Claude · tabella · controllo: i totali tornano
2. Scrivere i numeri nel foglio, scheda «Settimana» · Claude · celle B2:H8 · controllo: rilettura
3. Commento di due righe: cosa va, cosa no · Claude prepara
4. **OK della persona** su numeri e commento, prima di scrivere nel foglio del cliente
5. Messaggio al cliente · lo mandi tu · sempre manuale
6. Una riga nel registro
```

## Pochi ok, nei punti giusti

All'inizio viene voglia di approvare ogni passo. Chi ha scritto il kit l'ha fatto per settimane, e ha visto che rallenta senza proteggere di più. Meglio **2 o 3 punti di ok** per pipeline:

- sulla **direzione** (il piano, la scaletta, la bozza), prima del lavoro lungo;
- **prima di quello che non si annulla** o esce verso altri (invio, pubblicazione, scrittura nei dati veri).

Quando il registro mostra **5 giri di fila** senza correzioni, Claude può proporti di togliere un punto di ok. Decidi tu, uno alla volta.

**Mai** senza il tuo ok: invii a persone vere, spese e budget, pubblicazioni, cancellazioni, scritture sui dati di un cliente senza copia.

## Quando diventa automatica

Una pipeline che gira bene può diventare un **lavoro programmato**, che parte da solo a un'ora fissa (per esempio ogni lunedì alle 8), se il computer è acceso o se la fai girare su un server. Una regola che non deve mai essere violata si mette in un **hook**, un controllo automatico, invece che in una riga di testo.

Prima di automatizzare, chiediti: se sbaglia mentre non guardo, cosa succede? Se la risposta è «niente di grave e si rimedia», si può.

## In azienda: prima il via, poi si attiva

Se la pipeline lavora per un'azienda (dati o account aziendali, colleghi che la useranno, un server), appena scritta è una **bozza**: la usi a mano, con te davanti. Prima di attivarla la legge chi segue l'AI in azienda, l'IT o il responsabile delle regole per gli agenti: controlla gli accessi, i punti di ok e che non ci siano chiavi nel testo. Nella skill la riga **Via libera** dice chi l'ha letta e quando. Il percorso è sempre lo stesso: le sei domande, la bozza, il via, poi si attiva.

## Se hai pipeline nel formato vecchio

Fino alla 3.0 le pipeline stavano tutte in `pipeline/PIPELINE.md`. Scrivi «converti le mie pipeline»: `crea-pipeline` le trasforma in skill una alla volta e non cancella niente.

## Prova adesso (2 minuti)

Scrivi: «quale lavoro faccio più spesso? Registralo come prima volta, così la prossima volta facciamo la pipeline».
