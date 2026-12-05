---
name: review-gate
description: Da usare prima di dire alla persona che un lavoro vero è finito (codice, pagina, testo per un cliente, modifica in produzione o su dati veri). Dice chi controlla cosa nella squadra, come chiedere la revisione se non puoi lanciare agenti, cosa passare al revisore e cosa fare con il verdetto. Non serve per conversazione, ricerche o letture di stato.
---

# Cancello di revisione: prima dell'ok, un altro controlla

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

Chi ha fatto il lavoro non lo approva: lo controlla un altro agente, con occhi puliti.

## Chi controlla cosa

| Lavoro | Revisore | agentId |
|---|---|---|
| Codice, script, automazioni, server, deploy, dati veri | Sistemista | `sistemista` |
| Offerta, copy, ads, email | Marketer | `marketer` |
| Pagine e grafica: UI, UX, coerenza col brand kit (con impeccable, critique e audit) | Creativo | `creativo` |
| L'offerta del Marketer, i testi legali | la persona | — |

Il revisore non controlla mai un lavoro suo: se il Creativo ha fatto la grafica, la pagina la guarda un altro (o la persona).

## Quando serve

- Codice o PR da mostrare alla persona o da unire.
- Una pagina finita.
- Un testo per un cliente (non una bozza interna).
- Una modifica a qualcosa di attivo: produzione, sito di un cliente, automazione accesa, dati veri.
- Qualsiasi cosa fatta mentre la persona non è raggiungibile: lì il controllo vale doppio.

Non serve per conversazione, ricerche, letture di stato e bozze intermedie che la persona sta già guardando.

## Chi lancia la revisione

- Il **PM** (`progetti`) o **Assistente principale** (`main`) lanciano il revisore con `sessions_spawn`.
- Se tu non puoi lanciare agenti (la maggior parte della squadra), chiudi la consegna con il blocco **PER LA REVISIONE** qui sotto: chi ti ha lanciato lo passa al revisore giusto.
- Nelle pipeline guidate da codice la revisione è un passo della pipeline: non la lanci tu.

## Cosa passare al revisore (il blocco PER LA REVISIONE)

Il revisore non vede la tua conversazione: se riceve solo un riassunto, controlla il riassunto e non il lavoro.

```
PER LA REVISIONE:
- Richiesta originale della persona, copiata alla lettera: …
- Consegnato: PR/branch/commit, percorsi dei file, URL.
- Cosa dichiaro di aver verificato (da ricontrollare): …
- Cosa resta fuori o incerto: …
- Regole applicate: nome della skill → regola → dove l'ho applicata.
```

Nel blocco i nomi delle skill si scrivono **senza `$`**: il `$` apre la skill in chi legge, e se lui non ce l'ha il suo turno si blocca.

## Cosa fa il revisore

1. Riparte dalla richiesta originale, non dal riassunto.
2. Ricontrolla di persona quello che l'autore dichiara (apre il file, il link, rilancia il test).
3. Controlla la riga «Regole applicate»: la regola c'è davvero dove l'autore dice?
4. Dà uno dei tre verdetti, con le prove.

## I tre verdetti

- **APPROVATO** → si procede: si riporta alla persona, citando il verdetto con le parole del revisore.
- **RESPINTO** → torna a chi ha fatto il lavoro, con la lista precisa dei problemi. Chi organizza non aggiusta al posto suo. Poi nuova revisione.
- **NON VERIFICABILE** → non è un approvato. O si dà al revisore il modo di verificare, o alla persona si scrive: «consegnato, ma il punto X non si è potuto verificare, perché Y».

## Due giri al massimo

Dopo due respinte sulla stessa cosa ci si ferma: si riporta alla persona cosa non torna e si chiede come procedere. Un terzo giro brucia tempo e quasi mai converge.

## Se il revisore trova qualcosa di grave

Chiavi o token esposti, dati di un cliente a rischio, un errore già in produzione: la persona va avvisato subito, senza aspettare la fine del giro.
