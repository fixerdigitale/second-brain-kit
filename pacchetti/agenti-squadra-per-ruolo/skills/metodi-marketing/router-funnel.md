# Router del funnel e punti di rottura

Il funnel giusto dipende dallo stadio del cliente, dal prezzo e da quanta fiducia serve per comprare. Le soglie qui sotto sono punti di partenza, da tarare sui dati del cliente.

## Sei domande, una per volta

1. Cosa vende, a che prezzo, e il cliente compra con un clic o serve una relazione?
2. Esiste già un funnel? Descrivi il percorso dal traffico all'acquisto.
3. Ha già venduto questo prodotto? Quante volte, in quanto tempo?
4. Ha un team che regge marketing, assistenza e prodotto ogni giorno, o dipende da una persona?
5. Qual è la conversione attuale di ogni passaggio? Se non la conosce, è il dato mancante principale.
6. Dove perde più persone?

Senza risposta alla 5 e alla 6 non si costruisce niente di nuovo: prima si misura quello che c'è (`cruscotto-numeri.md`).

## Router prezzo e stadio

| Situazione | Funnel di partenza |
|---|---|
| Mai venduto | Vendita su una finestra limitata e vera, concordata col cliente, per validare in fretta e concentrare l'energia. L'evergreen viene dopo qualche vendita riuscita |
| Prezzo basso (sotto circa 500 €, da verificare), offerta già validata, acquisto senza relazione | Pagina di vendita con video o testo lungo e acquisto diretto |
| Prezzo medio (circa 500-2.000 €, da verificare), serve fiducia ma non una chiamata | Presentazione online (diretta o registrata) con apertura di vendita |
| Prezzo alto (sopra circa 1.500 €, da verificare), serve relazione uno a uno | Candidatura con domande di qualificazione e chiamata commerciale |
| Offerta validata, si vuole vendere ogni giorno | Evergreen: sequenza di mail educative e poi offerta, con eventuali periodi di promozione |
| Prodotto che richiede abitudine | Prova con pagamento, oppure prezzo piccolo di ingresso |

Le fasce si sovrappongono: tra 1.500 e 2.000 € decide quanta fiducia serve e quanto costa sbagliare. Per prove gratuite e freemium: se il prodotto richiede impegno attivo, il gratis può ridurre l'uso e quindi la soddisfazione (ipotesi, da verificare sul cliente). Un prezzo più alto tende a spingere a usare di più il prodotto: ipotesi da testare, non regola.

Evergreen e urgenza: una scadenza personalizzata per ogni persona è lecita solo se la scadenza è vera e viene rispettata. Se il prezzo non cambia davvero allo scadere, non usarla. Meglio un incentivo reale (bonus, accesso) con regole scritte, deciso dalla persona.

Sei blocchi dell'evergreen: traffico (un canale primario), cattura (sequenza o candidatura), nutrimento (6-12 mail che risolvono problemi concreti), offerta, chiamata se serve, eventuali promozioni stagionali sopra la base. Scegli un canale che rende molto più degli altri e concentra lì.

## Matematica del funnel

Catena tipica (adatta i passaggi al cliente):

```
spesa -> clic -> contatto -> (partecipante / prenotazione) -> trattativa -> cliente
CPC = spesa / clic
Conversione pagina = contatti / clic
CPL = spesa / contatti
Costo per prenotazione = spesa / prenotazioni
Tasso di presenza = incontri fatti / prenotati
Tasso di chiusura = clienti / incontri fatti
CAC = spesa totale / clienti
```

Esempio illustrativo (cifre inventate): 2.000 € di spesa, 1.000 clic, 200 contatti (conversione 20%), 10 prenotazioni (5%), 7 presenti (70%), 1 cliente (15%). CAC 2.000 €: regge solo se il valore del cliente è molto più alto.

## Punti di rottura

Ordini di grandezza di partenza, da verificare e da tarare sui dati del cliente. Non sono benchmark da citare al cliente.

| Passaggio | Metrica | Ordine di grandezza | Da guardare se |
|---|---|---|---|
| Annuncio a clic | CTR | circa 1-3% | molto sotto 1% |
| Clic a contatto | Conversione pagina | circa 20-40% | sotto 15% |
| Contatto a presenza (incontro online) | Presenza | circa 30-50% | sotto 25% |
| Presenza a fine incontro | Permanenza | circa 50-70% | sotto 40% |
| Offerta ad acquisto (incontro online) | Chiusura | circa 2-5% | sotto 1,5% |
| Offerta ad acquisto (video di vendita) | Chiusura | circa 0,5-2% | sotto 0,3% |
| Candidatura a risposta | Contatto | circa 50-70% | sotto 40% |
| Chiamata a vendita | Chiusura | circa 20-40% | sotto 15% |
| Mail di nutrimento | Apertura / clic | circa 25-40% / 2-5% | sotto 18% / 1,5% |

Dopo aver tarato i numeri sul cliente, il primo passaggio sotto il suo riferimento è il collo di bottiglia: si lavora solo lì prima di toccare altro.

Diagnosi tipiche:

- **CTR basso**: l'annuncio non ferma lo scroll. Cambia angolo e formato, non il pubblico.
- **Conversione pagina bassa**: promessa dell'annuncio e pagina non coincidono, oppure la pagina è troppo lunga senza una proposta chiara.
- **Presenza bassa**: troppo tempo tra iscrizione e incontro, promemoria mancanti.
- **Permanenza bassa**: i primi minuti non agganciano.
- **Chiusura bassa**: offerta mal costruita (vedi `audit-offerta.md`) o vendita in chiamata da migliorare.
- **Contatto basso**: rispondere in minuti, non in giorni; canale in cui il cliente risponde (messaggi o telefono).
- **Calo della curva del video**: crollo nei primi secondi = attacco debole; crollo a metà = contenuto noioso; arriva alla fine ma non clicca = invito debole.

## Regole d'uso

1. Non buttare via un funnel perché non rende: si seziona passaggio per passaggio.
2. Cambiare funnel ogni poche settimane impedisce ai dati di arrivare. Fissa prima un periodo di osservazione e una soglia minima di risultati.
3. Con meno di una manciata di risultati per passaggio i tassi sono rumore: segnala il campione prima di concludere.
4. Registra ogni modifica con data nel report, per sapere cosa ha cambiato cosa.
5. Se la conversione non è misurata, il lavoro prima è il tracciamento (CRM, pixel, moduli), poi la diagnosi.
