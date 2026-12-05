---
name: business-plan-mvp
description: Business plan snello per un MVP o un progetto piccolo della persona (non roba da grandi aziende) — problema, cliente, offerta, canale, numeri semplici (costi, prezzo, margine, break-even), test di 30 giorni con soglie per continuare o mollare. Usala quando la persona dice «valutami questa idea», «fammi un business plan», «ha senso lanciare…», «quanto ci posso fare con…», o porta un'idea base da migliorare.
---

# Business plan MVP

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

Obiettivo: decidere in fretta **se e come testare** un'idea spendendo poco. Massimo 2 pagine.
Niente proiezioni a 3 anni, niente TAM/SAM/SOM da slide, niente analisi SWOT.

## Passi

1. **Capisci l'idea base.** Riscrivila in una frase: «Vendo <cosa> a <chi> che ha <problema>, a <prezzo>,
   trovandoli con <canale>». Se una parte manca, segnala il buco e proponi 2 opzioni: non inventare.
2. **Dati di mercato dal Ricercatore.** Brief con la skill `brief-ricerca`, blocco «Business plan MVP».
   Non scrivere numeri di mercato prima che tornino.
3. **Migliora l'offerta.** Usa `hormozi-offer` e `hormozi-pricing-strategy`; se il modello non è chiaro
   (servizio, prodotto, abbonamento) `hormozi-business-model` e `hormozi-dfy-dwy-diy`; per ridurre il
   lavoro di consegna `hormozi-productize`. Dalle skill prendi le decisioni, non i paragrafi.
4. **Fai i conti** (sotto).
5. **Scrivi il test di 30 giorni** con soglie numeriche.
6. **Controllo** con `review-gate` prima di consegnare.

## I conti (solo questi)

Tabella con fonte o «ipotesi» accanto a ogni numero:

| Voce | Valore | Fonte |
|---|---|---|
| Prezzo di vendita | | concorrenti in RICERCA / scelta |
| Costo diretto per cliente (tempo × costo orario, strumenti, fornitori) | | |
| Margine per cliente | prezzo − costo diretto | |
| Costi fissi al mese (software, dominio, ads minime) | | |
| Clienti al mese per pareggiare | fissi ÷ margine | |
| Costo per acquisire un cliente (stima) | | ipotesi dichiarata |
| Investimento iniziale (soldi + ore della persona) | | |
| Mesi per rientrare | | |

- Le **ore della persona** contano come costo: chiedi o usa 50 €/ora come ipotesi dichiarata.
- Tre scenari soli: prudente, medio, buono. Cambia solo clienti al mese e costo per acquisire.
- Se il break-even richiede più clienti di quanti il mercato ne mostra (Maps, Trends, annunci), dillo
  chiaro: è il risultato più utile del documento.

## Il test di 30 giorni

- Cosa si mette online (la versione più piccola vendibile: landing, offerta, 1 canale).
- Budget massimo in euro e ore.
- **Soglie**: «continua se ≥ N contatti / N vendite; cambia offerta se tra A e B; molla se < A».
- Cosa si misura e dove.

## Struttura del documento

```markdown
# <Nome idea> — business plan MVP (<data>)

## Decisione consigliata
<lancia il test | cambia prima X | lascia stare> + perché in 3 righe

## L'idea migliorata
Frase unica · cosa cambia rispetto all'idea base e perché

## Mercato (dalla ricerca)
Domanda · concorrenti e prezzi · buco da occupare · fonte: RICERCA-…md

## Offerta
Cosa riceve il cliente · prezzo · garanzia · bonus · perché è diversa

## Canale
Come arrivano i primi 10 clienti, concretamente

## Numeri
<tabella conti + 3 scenari>

## Test di 30 giorni
<cosa, budget, soglie>

## Rischi veri (max 3) e ipotesi da verificare
```

Lingua italiana, tono da socio: diretto, numeri prima delle opinioni. Prima di consegnare alla persona passa
dal Copywriter solo se il documento va a terzi; per la persona basta questo.
