---
name: brief-ricerca
description: Come chiedere una ricerca di mercato al Ricercatore — formato fisso del brief «trovami X, Y, Z», cosa chiedere per ogni tipo di lavoro (validare un'idea, prezzi, offerta, annunci, business plan MVP) e come usare quello che torna. Usala ogni volta che ti servono dati di mercato, concorrenti, prezzi, annunci altrui o parole dei clienti prima di decidere un'offerta, un prezzo o un business plan.
---

# Brief di ricerca al Ricercatore

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

I dati di mercato non li cerchi tu: li chiedi al Ricercatore (`ricercatore`), che ha la skill
`ricerca-mercato` e gli strumenti (Google Trends, Google Maps, Meta Ads Library, browser e, se serve, un servizio anti-bot).
Tu decidi **cosa** serve sapere e cosa farne.

## Il formato (sempre questo)

```
BRIEF RICERCA
Idea: <una frase: cosa, per chi>
Cliente tipo: <chi paga, età/ruolo/settore, situazione>
Zona: <Italia | città/provincia | online>
Decisione che devo prendere: <es. «se lanciare», «a che prezzo», «quale angolo»>

Trovami:
1. <domanda precisa e verificabile>
2. ...
(max 7)

Parole da cercare: <termini, sinonimi, nomi di concorrenti già noti>
Già so: <cose da non ricercare>
Entro: <oggi | domani | data>
```

Regole:
- **Ogni «trovami» è una domanda con risposta**, non un tema. Male: «il mercato dei PT». Bene: «quanti
  personal trainer a Varese hanno più di 50 recensioni, e quanto chiedono a seduta».
- La **decisione** è la riga più importante: il Ricercatore taglia tutto ciò che non serve a quella.
- Non chiedere volumi mensili se hai solo Google Trends, che restituisce valori relativi. Per i volumi assoluti serve un servizio SEO a pagamento.

## Cosa chiedere, per tipo di lavoro

| Lavoro | Trovami tipici |
|---|---|
| Validare un'idea | interesse su Trends rispetto a un termine noto e tendenza 12 mesi; ricerche collegate in crescita; 5 concorrenti diretti con prezzo |
| Prezzo | listini di 5-10 concorrenti; cosa includono; garanzie; fascia bassa/media/alta |
| Offerta e angolo | annunci attivi da 40+ giorni nella Ads Library (promessa, offerta, formato); lamentele ripetute nelle recensioni |
| Copy | frasi testuali dei clienti (dolori, desideri, obiezioni) con link |
| Locale | quante attività in zona, quante forti (recensioni), chi non ha sito |
| Business plan MVP | tutto il blocco «Validare» + prezzi + costo del canale (annunci dei concorrenti, quanto durano) |

## Come lanciarlo

Con `sessions_spawn` verso `ricercatore`, in primo piano: aspetti il risultato nello stesso turno.
Un brief per volta. Se il Ricercatore chiede chiarimenti su idea, cliente o zona, rispondi tu se lo sai;
se no chiedi a chi ti ha dato il lavoro.

## Quando torna

1. Leggi `RICERCA-*.md`, non solo le 5 righe.
2. Controlla che ogni «trovami» abbia risposta o «non trovato». Se manca qualcosa di decisivo, un solo
   giro di completamento, con le domande mancanti.
3. Usa i dati citandoli («fonte: RICERCA-…md»). Mai numeri senza fonte nel tuo lavoro.
4. Le frasi dei clienti passano al Copywriter così come sono.
