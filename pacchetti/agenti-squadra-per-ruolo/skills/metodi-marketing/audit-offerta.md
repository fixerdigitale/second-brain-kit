# Audit dell'offerta: LTV, churn, scala di valore

La prima vendita raramente è tutto il ricavo di un cliente. Chi ha un solo prodotto a un solo prezzo deve trovare clienti nuovi ogni mese, perché quelli vecchi non hanno altro da comprare. Chi ha una scala di offerte può permettersi di spendere di più per acquisire lo stesso cliente.

## Passo 1: situazione attuale

1. Quali prodotti o servizi vende oggi, dal meno al più costoso, con prezzo e margine?
2. Chi compra il principale ha un passo naturale verso uno più costoso, o compra una volta e sparisce?
3. Quante volte ricompra in 12 mesi?
4. Il cliente ha mai calcolato il valore di un cliente nel tempo?

Con un solo prodotto: lo si dice chiaramente. Non è un difetto del cliente, è la prima leva su cui lavorare.

## Passo 2: calcolo del LTV (valore del cliente nel tempo)

Si usa il margine lordo, non il fatturato. Margine lordo = ricavi meno costi direttamente legati al prodotto (produzione, spedizione, ore, strumenti dedicati).

**Vendita singola o ripetuta**
```
LTV = margine lordo medio per acquisto x numero medio di acquisti nel ciclo di vita
```
Esempio illustrativo (cifre inventate): servizio da 1.000 € con 300 € di costi diretti, margine 700 €. Il cliente medio acquista 2 volte in 3 anni: LTV = 1.400 €.

**Abbonamento**
```
LTV = margine lordo mensile / churn mensile
Durata media (mesi) = 1 / churn mensile
```
Esempio illustrativo (cifre inventate): 200 € al mese, 80 € di costi diretti, margine 120 €, churn 5%. LTV = 2.400 €, durata media 20 mesi.

**Versione grezza per chi parte da zero**
- Fatturato annuo / clienti nuovi dell'anno = valore medio del cliente nell'anno.
- (Ricavi anno meno costi diretti anno) / clienti dell'anno = approssimazione del LTV annuale.
- Fatturato annuo / contatti totali = valore per contatto, per capire quanto si può spendere per averne uno.

Si ricalcola ogni anno e si segnala come dato stimato finché non ha base reale.

## Churn: la leva che pesa di più

Nell'esempio dell'abbonamento (margine 120 €):

| Churn mensile | LTV | Variazione |
|---|---|---|
| 5% | 2.400 € | base |
| 4% | 3.000 € | +25% |
| 2,5% | 4.800 € | +100% |

Un punto di churn in meno sposta molto. Cause da indagare: avvio poco chiaro (le prime ore e i primi giorni di uso contano: ipotesi, da verificare), nessuna abitudine d'uso, nessuna comunità o contatto, feedback non raccolto (`feedback-retention.md`).

## Passo 3: scala di valore

| Gradino | Fascia di prezzo (indicativa, da tarare) | Ruolo | Margine |
|---|---|---|---|
| Ingresso | basso (0-50 €) | far conoscere, poca frizione | basso o nullo |
| Principale | medio (100-500 €) | base del business | medio-alto |
| Premium | alto (500-2.000 €) | per chi vuole di più | alto |
| Top | oltre 2.000 € | massima personalizzazione | molto alto |

Per ogni gradino:

- Esiste o va creato?
- Quale trasformazione aggiunge rispetto al precedente?
- Chi è il cliente tipo?
- Quanto margine lordo produce?

Un gradino deve rispondere a un bisogno diverso e non essere uno sconto sullo stesso. I prezzi premium si giustificano con valore reale (specializzazione, esperienza documentata, un elemento esclusivo del cliente), non con promesse di risultato. Nessun gradino presenta risultati garantiti.

## Passo 4: le otto leve

| # | Leva | Domanda guida |
|---|---|---|
| 1 | Prezzo | Da quanto non cambia? Si può giustificare un aumento con valore aggiunto? |
| 2 | Costi di erogazione | Dove si spreca tempo o denaro senza toccare la qualità? |
| 3 | Frequenza d'acquisto | L'acquisto singolo può diventare ricorrente? |
| 4 | Gradini mancanti | Quale bisogno successivo oggi non è coperto? |
| 5 | Cross-sell | Che prodotto complementare si propone al momento dell'acquisto? |
| 6 | Upsell | Esiste una versione superiore per chi vuole di più? |
| 7 | Churn | Dove e perché se ne vanno? |
| 8 | Downsell | Cosa si offre a chi trova l'offerta principale troppo cara? |

Aritmetica del prezzo: con un margine del 10% su 100 € (10 € di utile), un aumento del 20% a parità di costi porta l'utile a 30 €, il triplo. Per questo un piccolo ritocco ben giustificato pesa più di una nuova campagna. Si testa su clienti nuovi, non su quelli esistenti, con aumenti graduali e tenendo d'occhio le vendite. Se le vendite calano troppo, si migliora prima la proposta.

Cross-sell e upsell si propongono solo se completano davvero ciò che il cliente ha comprato. Il downsell non deve diventare l'offerta principale.

Sul fatto che vendere a un cliente esistente costi molto meno che acquisirne uno nuovo c'è un ordine di grandezza spesso citato (anche «sette volte»): da verificare sui dati del cliente.

## Passo 5: proiezione e consegna

- LTV attuale e LTV con le leve attivate, ciascuno marcato come dato o stima.
- Effetto su 100 clienti: differenza di ricavo lordo e di margine.
- Tabella finale con le otto leve: attiva sì/no, potenziale (alto/medio/basso), azione concreta.
- Nota: se le leve attive sono meno di quattro, c'è margine inutilizzato. Il numero è una indicazione di lavoro, non una norma.

Fermarsi e dirlo se:

- Il prodotto ha problemi di soddisfazione: prima si sistema il prodotto, poi si spinge l'acquisizione (`feedback-retention.md`).
- Mancano margini reali: l'audit parte da lì, non dalle leve.
- Il cliente ha pochi clienti: il LTV conta ancora di più, perché ogni cliente pesa.
