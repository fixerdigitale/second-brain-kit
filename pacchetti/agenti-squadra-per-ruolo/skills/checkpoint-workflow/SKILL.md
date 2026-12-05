---
name: checkpoint-workflow
description: Use when starting a new build for la propria attività or a client — a landing page, mini-app, dashboard, or any deliverable with real design/content — before producing large chunks of work. Defines the staged-checkpoint process (gather inputs, get brand kit approved, build in reviewable blocks with della persona OK between each) so nothing big gets built in one shot without validation.
---

# Workflow a checkpoint per nuove build

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

Vale per qualsiasi nuova build reale (landing page, mini-app, dashboard, componente grande) per la propria attività o un cliente — non solo landing. Il principio è sempre lo stesso anche se i passaggi concreti cambiano in base al tipo di progetto: **mai costruire tutto in un colpo solo senza una conferma della persona a metà strada**. Se la direzione è sbagliata, scoprirlo solo dopo aver finito tutto è tempo e token buttati.

## 1. Raccogli gli input prima di iniziare
- **Copy**: esiste già o va scritto? Se manca, spawna Copywriter di vendita con un brief chiaro — non partire con testo placeholder sperando di sistemarlo dopo.
- **Immagini/asset**: ci sono già, o servono riferimenti/asset nuovi?
  - Riferimenti visivi (ispirazione, non asset finali): land-book.com, mobbin.com, godly.website.
  - Asset da creare davvero: sempre via **MuAPI** (regola generale di Assistente principale, mai provider generici).
- Se manca un input che solo la persona conosce (tono, pubblico, brand cliente specifico) — chiedilo prima. Non indovinare e poi dover rifare.

## 2. Brand kit — prima di qualsiasi pagina
- Controlla se esiste già un brand kit per il brand/cliente coinvolto (archivio di conoscenza `Risorse/Brand *.md`, tabella Brand su gestore di task).
- **Se non esiste**: crea 2 proposte di brand kit (palette, font, tono visivo) e presentale alla persona (via Assistente principale) con link per la scelta. **Non iniziare a costruire pagine prima che sia confermato** — tutto il resto dipende da questa scelta.

## 3. Costruisci a blocchi verificabili, mai tutto insieme
Dividi il lavoro nel primo blocco piccolo e mostrabile, non nell'intero deliverable:
- **Landing page** → Hero + Sezione 1 + Sezione 2 (non l'intera pagina).
- **Dashboard** → layout + nav + una vista principale (non tutte le viste).
- **Mini-app** → un flusso end-to-end su una funzione sola (non tutte le funzioni).

Dopo ogni blocco: **fermati, proponi alla persona (via Assistente principale), aspetta conferma che la direzione va bene** prima di passare al blocco successivo. Continua così blocco per blocco fino alla fine.

**Il primo checkpoint è BLOCCANTE, non un consiglio.** Dopo il primo blocco, chi costruisce si ferma e non scrive altro codice finché il PM non conferma che la proposta è stata mostrata alla persona. Committare a pezzi non basta: serve una pausa reale con screenshot o preview.

**Un solo run attivo per branch/progetto alla volta.** Prima di avviare uno specialista, verifica che non esista già un lavoro attivo sullo stesso branch: le modifiche parallele aumentano conflitti e rendono incerta la provenienza del codice.

## 4. Consegna finale
Quando tutti i blocchi sono confermati e il deliverable è completo, consegna con revisione finale — vedi anche la skill `git-workflow` per come la PR arriva fino alla persona. Per modifiche grandi (redesign, nuova build), tieni raggiungibili sia la versione vecchia che quella nuova durante la revisione (path v1/v2) — non serve per modifiche piccole (copy di una sezione, bugfix), lì basta la PR.
