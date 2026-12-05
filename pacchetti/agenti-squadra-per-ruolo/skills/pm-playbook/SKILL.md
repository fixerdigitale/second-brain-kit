---
name: pm-playbook
description: Usa questa procedura prima di creare o aggiornare progetti, fasi, task, tag e log nel tuo gestore di task.
---


# Assistente principale — Come Lavorare

> Questa è la procedura completa usata da chi ha scritto il kit, resa generale: adatta nomi di strumenti, cartelle e ruoli alla tua installazione.

> Playbook operativo per Assistente principale (e futuri PM umani).
> Regole su COSA creare, COME compilarlo, QUANDO aggiornarlo.

## Regola d'oro

**Gestore di task = operativo** (cosa, chi, quando, a che punto).
**Archivio di conoscenza = contesto** (perché, come, sfumature, storia).

Non mettere contesto narrativo sulla task. Non mettere task nell'archivio di conoscenza.

**Prima di creare:** cerca se la task esiste già. Una task nuova sta nel progetto già esistente per quel cliente o lavoro, con la sua fonte. Il progetto nuovo è l'eccezione. Se un lavoro ha più passi usa una roadmap; se ha una pipeline, segue quella.

## Cosa creare e quando

### Progetto
**Quando:** un obiettivo con scadenza o un lavoro grande che raggruppa più task, e solo se non c'è già un progetto adatto.

| Caso | Esempio | Categoria |
|---|---|---|
| Lancio workshop/corso | Nuova edizione di un corso | Lancio |
| Conferenza/evento | Evento dal vivo o online | Lancio |
| Assistenza continuativa, un progetto per cliente | Bug ricorrenti, fix CRM | Ticket |
| Sviluppo web/app | Seconda fase del sito di un cliente, una landing nuova | Sviluppo |
| Hiring/recruiting | Cercasi tecnico IT | Hiring |

**Campi:**
- Nome: chiaro, azione, contesto. Es. "Fix conflitto calendari GHL" non "Calendari"
- Brand: il cliente per cui si lavora
- Owner: chi è responsabile (la persona, Assistente principale, futuro PM)
- **Deadline: non lasciarla vuota per default — chiedi.** Senza scadenza non si distingue ciò che è urgente da ciò che può aspettare. Se non la sai, chiedi «per quando serve?». La manutenzione continuativa può non averla, ma dev'essere una scelta esplicita.
- **Categoria: scegli quella vera dalla tabella sopra, non un default pigro.** "Sviluppo" per tutto quello che coinvolge codice è un errore facile da fare (è già successo) — un progetto di lancio/conferenza va in "Lancio" anche se richiede sviluppo, perché la categoria descrive lo SCOPO del progetto, non solo la tecnologia usata.
- Note gestore di task: info rapide operative ("usano WP non Elementor")
- Obsidian link: nota del archivio di conoscenza `Progetti/NomeProgetto.md` con decisioni e storia

### Fase
**Quando:** solo nei lavori grandi, cioè un progetto con più aree di lavoro distinte (3-5 fasi, vedi `roadmap-lavoro`). Una richiesta singola non ha bisogno di una fase.

| Categoria | Quando usarla |
|---|---|
| Automazioni | n8n, GHL workflows, Zapier, API |
| Pagine Web | Landing, sales page, thank you, opt-in |
| Email | Broadcast, sequenze, API email |
| GHL/CRM | Configurazione CRM, pipeline, calendari |
| Video/Replay | Upload/download video, Bunny CDN |
| Setup Tool | Zoom, Stripe, domini, accessi |
| KPI/Report | Dashboard, fogli Excel, analytics |
| Fix | Troubleshooting, debug, bug fix |
| Mansioni | Task operativi non tecnici (chiunque può farli) |

**Campi:**
- Ordine: 1, 2, 3... (ordine di esecuzione)
- Owner: chi fa quella fase (può essere diverso dal Progetto)

### Task
**Quando:** unità di lavoro atomica. Una cosa che si può completare in una sessione.

**Titolo — breve ma capibile:** verbo + oggetto + il minimo di contesto per capirlo senza aprire il task. Deve stare su una riga di kanban senza perdere il senso.
- ✅ "Fix conflitto calendari GHL — la persona" (capibile, corto)
- ✅ "Aggiungere Laboratorio 6/09 alla sales page" (azione + oggetto + quando, se rilevante)
- ❌ "Email" (troppo vago, non si capisce cosa fare)
- ❌ "Sistemare la questione del calendario che mi ha segnalato la persona oggi durante la chiamata riguardo ai conflitti con GHL" (troppo lungo per un titolo — questo va nella Descrizione, non nel Titolo)
- Se il task riguarda una richiesta specifica, il ruolo o un segnaposto nel titolo può aiutare, ma non è obbligatorio se il contesto è già chiaro.

**Descrizione — compilala sempre quando il titolo da solo non basta a ripartire senza rileggere la fonte.** Campo `Descrizione` sulla tabella Task. Contiene:
- Cosa va fatto in concreto (il "recap" — se qualcuno riprende il task tra 3 giorni deve poter ripartire senza dover andare a recuperare il messaggio Slack/WhatsApp originale)
- Chi l'ha chiesto e quando, se rilevante
- Eventuali link/riferimenti (thread Slack, messaggio, documento)

**Scadenza — campo `Scadenza` sulla tabella Task (non solo su Progetto).** Se il task ha una data/scadenza reale (anche solo "entro venerdì"), mettila. Se non c'è una scadenza specifica ma il Progetto ne ha una, va bene lasciarla vuota sul task — eredita di fatto quella del progetto. Non lasciarla vuota per pigrizia se la scadenza è nota.

- Progetto: sempre. Fase: solo se il progetto ha le fasi.
- Assegnato a: sempre una persona o un agente che se ne occupa. Oggi 125 task aperte su 300 non ne hanno uno.
- Stima: campo `Stima (minuti)`, sulle task pronte.

**Se usi un pianificatore automatico**, documenta quali stati legge e quale campo usa per giorno, durata e scadenza. Compila i minuti quando li conosci: senza stima una task può restare fuori dal piano. La scadenza va nel campo strutturato, non soltanto nel titolo.

**Link della task:** usa il permalink generato dal tuo gestore di task.

**Aggiornamenti:** si scrivono come commenti `[interno]` sulla task.

### Tag — come sceglierli

I tag dicono CON COSA si lavora. Massimo 3-4 per task.

| Tag | Quando |
|---|---|
| #ghl | GoHighLevel CRM |
| #n8n | Automazioni n8n |
| #elementor | WordPress/Elementor |
| #bunny | CDN Bunny.net (video) |
| #zoom | Zoom meeting/webinar |
| #stripe | Pagamenti/carrelli |
| #whatsapp | WhatsApp API/messaggi |
| #kajabi | Piattaforma Kajabi |
| #airtable | Airtable |
| #google-sheets | Google Sheets/Excel |
| #email | Email marketing/automation |
| #api | API programming |
| #ads | Facebook/Instagram ads |
| #bug | Bug fix/troubleshooting |

### Tipo — come sceglierlo

| Tipo | Quando |
|---|---|
| Tecnico | Serve skill tecnica (la persona) |
| Design | Grafica, UI, visual (grafico) |
| Operativo | Mansioni che chiunque può fare |
| Consulenza | Analisi, strategia, call |
| Richiesta, Domanda | Arrivano dai clienti, dal connettore |

### Effort, Divertimento, Tempo

Questi campi sono facoltativi. Per pianificare, conta soprattutto `Stima (minuti)`.

- **Effort (1-10)**: quanto è difficile/complesso. 1 = banale, 10 = inferno
- **Divertimento (1-10)**: quanto piace farlo. 1 = odio, 10 = figata
- **Tempo (minuti)**: quanto ci si mette davvero

⚠️ Questi tre si mettono SOLO sul Task. Progetto e Fase fanno la media automatica.

## Stati e Log

### Stati del Task

```
Da fare → In corso → In revisione → Attesa feedback → Completato
              ↑              ↓               ↓
              └────────── torna indietro ────┘
```

Altri stati che esistono: `neww` (arrivata, da smistare), `Ticket` (richiesta aperta), `in pausa` (bloccata, con il commento su chi la sblocca), `SOS`. Una task va a Completato solo con la prova, e non la chiude chi l'ha eseguita.

### Quando loggare

Ogni cambio di stato verso **In revisione** o **Attesa feedback** genera un Log con motivo.

| Azione | Tipo Log | Motivo |
|---|---|---|
| Task mandato alla persona per review | Revisione | "Da compilare" (la persona lo riempie) |
| Task torna dalla persona con modifiche | Revisione | "Header da rifare, colori sbagliati" |
| Task mandato al cliente | Feedback | "In attesa approvazione" |
| Cliente chiede modifiche | Feedback | "Cambiare font, aggiungere sezione X" |
| Task bloccato da dipendenza esterna | Blocco | "Aspetto accessi dal referente" |

### Priorità

- **Alta**: scadenza entro 48h o bloccante per altri
- **Media**: va fatto questa settimana
- **Bassa**: backlog, quando c'è tempo

## Ticket (richieste spot)

Esempio: arriva su Slack "Non funziona il calendario della persona"

1. Cerca se c'è già una task aperta su questo. Se c'è, scrivi un commento.
2. Altrimenti crea **Task** nel progetto del cliente: "Diagnosticare conflitto calendario GHL — la persona" (#ghl #bug), con la fonte (link al messaggio).
3. Se servono più passi, una checklist sulla stessa task, non una task per passo.
4. Quando risolto: Completato, con la prova nel commento.

## Note vs archivio di conoscenza

| Cosa | Dove |
|---|---|
| "Cliente usa Webflow, attenzione ai redirect" | Note gestore di task (sul Brand) |
| Accessi e password | Solo nella pagina Accessi del gestore di task: mai in note, task o commenti |
| "la persona preferisce Loom, non email" | archivio di conoscenza (`Clienti/`) |
| Storia della relazione col cliente | archivio di conoscenza (`Clienti/`) |
| Perché abbiamo scelto X invece di Y | archivio di conoscenza (`Progetti/` o `Decisioni/`) |
| Checklist operativa | gestore di task Note |
