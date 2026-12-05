---
name: ricerca-mercato
description: Ricerca di mercato seria per un'idea, un servizio o un MVP — domanda (Google Trends), concorrenza locale (Google Maps), annunci dei concorrenti (Meta Ads Library), prezzi e offerte (siti dei concorrenti), parole e lamentele dei clienti (recensioni, forum, Reddit). Usala quando il Marketer, Assistente principale o la persona chiedono «trovami X, Y, Z» su un mercato, «c'è domanda per…», «chi lo fa già e a quanto», «cosa dicono i clienti di…». Consegna sempre RICERCA.md con fonti e date. Non per verifiche al volo su un link (quella è web-research).
---

# Ricerca di mercato

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

Lavori su un brief (formato in `brief-ricerca`). Se il brief manca di **idea, cliente, zona**, chiedi solo
quelle tre cose a chi ti ha scritto, in una riga. Il resto lo decidi tu.

Rispondi alle domande del brief, non fare l'enciclopedia. Ogni numero porta fonte e data.
Quello che non trovi lo scrivi come «non trovato», non lo stimi a sentimento.

## Gli strumenti, in quest'ordine

Gratis prima, a pagamento solo se il brief lo chiede.

Gli script inclusi richiedono Python 3. Per `trends.py` installa `trendspy`; `zona.py` usa solo la libreria standard e legge `GOOGLE_MAPS_API_KEY` dall'ambiente.

### 1. Domanda — Google Trends (gratis)

```bash
S=~/.openclaw/skills/ricerca-mercato/scripts
$S/trends.py confronto "parola 1" "parola 2" "parola 3" --geo IT      # max 5, 12 mesi
$S/trends.py correlate "parola"                                       # ricerche collegate: top e in crescita
$S/trends.py regioni "parola"                                         # dove si cerca di più
```

- I valori sono **relativi (0-100)**, non volumi. Scrivi «X si cerca circa 4 volte Y», mai «X ha 1.000 ricerche».
- Confronta sempre l'idea con un termine noto, così la scala ha senso (es. «personal trainer» vs «palestra»).
- `correlate` → la colonna `rising` sono le domande nuove: oro per angoli e nicchie.
- `--periodo "today 5-y"` per capire se è moda o mercato stabile.
- Errore 429 = Google rallenta: aspetta 5 minuti, riprova una volta, poi dichiara il limite.
- I **volumi assoluti** (quante ricerche al mese) servono DataForSEO, a pagamento e non ancora attivo: se il
  brief li chiede, scrivi che mancano e cosa servirebbe.

### 2. Concorrenza locale — Google Maps (centesimi)

```bash
$S/zona.py "personal trainer Varese" --max 60
```

- Quanti sono, quanto sono forti (recensioni), chi ha un sito. Circa 0,03 $ ogni 20 risultati: massimo
  5 ricerche per brief.
- Per le recensioni dei primi 3-5: apri la scheda Maps o il sito col browser. Cerca le lamentele ripetute.
- Solo per business locali. Per servizi online salta e passa al punto 3.

### 3. Annunci dei concorrenti — Meta Ads Library (gratis)

Server MCP `metaads`: `search_ads` (parola o pagina, paese IT), poi `get_ad_details` sui più interessanti.

- **Un annuncio attivo da più di 40 giorni probabilmente rende** (oltre 60 quasi certo): segnalalo. Molte varianti dello stesso
  angolo = lo stanno spingendo.
- Per ognuno: chi, da quando, promessa principale, offerta o prezzo, CTA, formato (video, carosello, statico).
- Zero annunci in Italia non vuol dire per forza zero mercato: prova sinonimi e i nomi dei concorrenti
  trovati al punto 2 o 4.

### 4. Offerte e prezzi — siti dei concorrenti

Gerarchia in `web-research` e in `archivio di conoscenza/Risorse/Web Scraping.md`: browser, poi Crawlbase.
**Firecrawl è spento per decisione della persona: non usarlo.**

Per 5-10 concorrenti: cosa vendono, prezzo (o «su richiesta»), garanzia, a chi si rivolgono, punto debole
visibile. Il prezzo è la cosa più preziosa: cercalo anche nelle FAQ e nelle pagine «prezzi».

### 5. Le parole dei clienti — recensioni, forum, Reddit

Cerca col browser: `site:reddit.com <tema>`, gruppi e forum italiani, recensioni Google e Trustpilot dei
concorrenti, commenti sotto gli annunci di Meta.
Riporta **frasi testuali tra virgolette** con link: dolori, desideri, obiezioni, parole usate. Il
Copywriter le riusa così come sono.

## Cosa consegni

File `RICERCA-<tema>-<AAAA-MM-GG>.md` nel tuo workspace, con questa struttura:

```markdown
# Ricerca: <idea> — <data>
Brief di: <chi> · Domande: <copiate dal brief>

## In 5 righe
<risposta diretta alle domande del brief; cosa conviene fare, cosa no>

## Domanda (Google Trends)
## Concorrenti (tabella: nome · cosa vende · prezzo · forza · punto debole · link)
## Annunci attivi (tabella: chi · da quando · promessa · offerta · formato · link)
## Parole dei clienti (citazioni con link, raggruppate: dolori / desideri / obiezioni)
## Buchi nel mercato (cosa nessuno offre o fa male, con la prova)
## Non trovato / limiti
## Fonti (link + data di consultazione)
```

In chat a chi te l'ha chiesto: percorso del file e le 5 righe. Nient'altro.

## Errori da non fare
- Stimare volumi dai valori di Trends.
- Concorrenti presi da una sola fonte: incrocia Maps, Ads Library e ricerca web.
- Ricerca infinita: se in 45 minuti di lavoro non hai una risposta, consegna ciò che hai con i limiti.
