# Pipeline di lavoro: la guida

*English summary at the end.*

Questa guida racconta come chi ha scritto il kit fa lavorare l'AI sui lavori che si ripetono: da solo con Claude Code sul PC, e con una squadra di agenti su un server. Non è un metodo da seguire alla lettera: è quello che ha funzionato, con quello che ha cambiato strada facendo.

## 1. Le parole, in breve

| Parola | Cosa vuol dire qui |
|---|---|
| **Pipeline** | la ricetta di un lavoro che si ripete: passi in ordine, chi li fa, cosa consegna ogni passo, chi controlla, dove serve l'ok di una persona |
| **Skill** | un file di istruzioni che Claude carica da solo quando serve. Qui **ogni pipeline è una skill**, ma ci sono skill che non sono pipeline (per esempio «come scrivo i titoli») |
| **Agente** | un ruolo con i suoi attrezzi: cosa fa e cosa non fa, un modello, delle skill, una cartella, delle regole |
| **Regista** | chi riceve la richiesta, sceglie la pipeline e lo specialista, e controlla la consegna |
| **Registro** | una riga per ogni volta che la pipeline gira: data, se è andata bene al primo colpo, cosa è stato corretto, quanto ci è voluto |
| **Hook** | un controllo automatico che gira sempre, senza dipendere da cosa «ricorda» il modello |

## 2. Lo schema di ogni lavoro

```
richiesta → brief → lavoro → consegna → controllo → OK della persona
                       ↑                     │
                       └──── se non va ──────┘
```

1. **Brief scritto**: cosa serve, per chi, dove sta il materiale, quali regole valgono, cosa vuol dire «fatto».
2. **Lavoro**: lo fa Claude, un sotto-agente o un agente specialista, nella sua cartella.
3. **Consegna con le prove**: il file, il link, la foto, il numero. Non «ho fatto».
4. **Controllo**: lo fa qualcuno diverso da chi ha fatto il lavoro. Chi costruisce non rivede il proprio lavoro.
5. **OK della persona**: sulla direzione all'inizio e prima di quello che non si annulla. L'ok finale resta di una persona.

## 3. Regista e specialisti

Con Claude Code sul PC il regista è la sessione principale; gli specialisti sono i **sotto-agenti** (un esecutore economico per il lavoro meccanico, un costruttore per le modifiche già decise, un revisore che controlla). Su un server sempre acceso (per esempio con OpenClaw) gli specialisti diventano **agenti** veri, ognuno con il suo modello e i suoi permessi: Designer e Tecnico per pagine e codice, Copywriter, Ricercatore, Analista, un Sistemista che rivede il codice, un Archivista per la memoria.

La regola che chi ha scritto il kit si è dato: **un ruolo diventa un agente solo se serve** un permesso diverso, un modello diverso, occhi puliti per controllare o lavoro in parallelo. Il resto si fa con le skill.

**Modello per ruolo**: il modello più capace decide, scrive le parti difficili e rivede; i lavori lunghi e meccanici vanno a modelli più economici o all'altro abbonamento (per esempio ChatGPT per pagine e codice lunghi, un modello piccolo per cercare e contare). Così si usano gli abbonamenti, non le chiavi a consumo.

## 4. Da un lavoro a una pipeline: la regola delle tre volte

1. **Prima volta: registra.** Fai il lavoro e alla fine scrivi due righe: passi fatti, dove è servito l'ok, cosa ricordare. Niente pipeline: non si sa ancora come va davvero.
2. **Seconda volta: nasce la pipeline.** Dalla registrazione e da quello che hai rifatto, sei domande e la skill è scritta (vedi sotto).
3. **Dalla terza volta: si ottimizza con i numeri.** Il registro dice quali passi si correggono, se ci vuole meno tempo, quando un controllo si può togliere.

**Le sei domande** (sono le stesse per un lavoro tecnico, un preventivo o un'assunzione):

1. Cosa deve esserci alla fine, per chi? Come si vede che è finito?
2. Quando parte: un orario, un messaggio, una task?
3. Da dove arrivano i dati, con quale account?
4. Quali passi, e chi fa cosa?
5. Dove serve l'ok di una persona? (2 o 3 punti)
6. Cosa può andare storto? Regole fisse, eccezioni di un cliente?

## 5. Cosa ha cambiato strada facendo (l'esperienza, con i numeri)

Chi ha scritto il kit ha tenuto per sette settimane tutte le pipeline in **un documento unico**: tipi di lavoro, pezzi comuni, regole per cliente, pipeline. A un certo punto ha contato:

- **40 pipeline scritte, 7 usate davvero.** Le altre erano scritte in anticipo, per lavori immaginati.
- Le pipeline che vivevano erano quelle diventate **skill**, o quelle usate ogni mese.
- La regola «dopo 5 ok di fila il passo diventa automatico» era scritta ma **nessuno la contava**: in sette settimane nessun passo era diventato automatico.
- L'ok **prima e dopo ogni passo** rallentava: le pipeline più usate avevano già solo 2-3 punti di ok.

Da qui i quattro cambi che trovi in questo pacchetto:

| Prima | Adesso |
|---|---|
| un documento di centinaia di righe | **una skill per pipeline**, al massimo una pagina, che si carica solo quando serve e si passa a un collega così com'è |
| pipeline scritte in anticipo | si scrive solo dopo averlo fatto: **registra, poi pipeline** |
| ok a ogni passo | **2-3 punti di ok** nei punti giusti |
| «5 ok di fila» scritto e mai contato | un **registro** di una riga per giro e uno script che fa i conti e lo propone |

Quello che è rimasto uguale perché funziona: le correzioni scritte nel passo a cui si riferiscono (così valgono per sempre), le regole di un cliente separate dai passi generali, il controllo fatto da qualcuno diverso da chi ha fatto il lavoro.

## 6. I controlli automatici

Le regole che non si devono mai sbagliare non stanno solo in una pipeline: diventano **hook**, controlli che girano da soli. Esempi dal catalogo del kit: un hook che ferma i comandi pericolosi, uno che ricorda la pipeline giusta quando un messaggio parla di un lavoro, uno che salva il lavoro aperto prima che la conversazione si comprima. Di notte, su un server: copia di sicurezza, riordino della memoria, un resoconto al mattino di cosa è da rivedere.

## 7. Prima le regole, poi l'autonomia

Prima di lasciare un lavoro a un agente, scrivi tre liste nella sua pipeline o nelle sue regole:

- **cosa fa da solo** (leggere, preparare bozze, controllare);
- **cosa chiede prima** (scrivere nei dati veri, cambiare impostazioni);
- **cosa non fa mai** (inviare a clienti, spendere, cancellare, pubblicare).

Le credenziali stanno in un posto solo, mai nei messaggi o nelle skill.

## 8. Esercizio: la tua prima pipeline (20-30 minuti)

1. Scegli un lavoro che fai **ogni settimana** e che hai già fatto almeno una volta con l'AI.
2. Se usi il plugin: `/second-brain:crea-pipeline`. Senza plugin: installa la skill `crea-pipeline` di questo pacchetto e scrivi «trasforma <il lavoro> in pipeline».
3. Rispondi alle sei domande: Claude ti propone le risposte, tu correggi.
4. Leggi la skill che ti mostra. Controlla tre cose: la `description` usa le tue parole; i punti di ok sono 2 o 3; c'è «cosa non fa mai».
5. Fai la **prova a secco**: Claude ripercorre la pipeline sull'ultima volta che l'hai fatto, senza fare niente di irreversibile.
6. La prossima volta che arriva quel lavoro, usala e scrivi la riga nel registro.

Due esempi pronti, da leggere prima: `esempi/pipeline-controllo-crm/` (un agente che legge il CRM in sola lettura e avvisa) e `esempi/pipeline-deck-scaletta/` (un deck con la scaletta approvata prima della grafica).

---

## English summary

A **pipeline** is the written recipe of a job that repeats: steps, who does each, what each step delivers, who checks, and where a person's ok is needed. Here **every pipeline is a skill** (one file Claude loads when the job comes up), with a one-line-per-run log next to it.

The shape of every job: brief → work → delivery with evidence → check by someone else → a person's ok. A director (your main session, or a lead agent on a server) routes the job to specialists (subagents on your PC, or agents with their own model and permissions on a server). A role becomes an agent only if it needs different permissions, a different model, fresh eyes or parallel work.

The rule of three: the first time you **log** the steps, the second time the **pipeline** is born (six questions), from the third time you **improve** it with numbers from the log.

What the kit's author changed after seven weeks: one long document with 40 pipelines, of which 7 were really used, became one skill per pipeline; an ok at every step became 2-3 ok points; the "5 approvals in a row → automatic" rule, never counted, became a log plus a script that counts and suggests. Rules that must never be broken go into hooks, not text. Before giving an agent autonomy: what it does alone, what it asks first, what it never does.

Exercise: pick a weekly job you have done once with AI, run `crea-pipeline`, answer the six questions, check the skill (your words in the description, 2-3 ok points, "never does" list), dry-run it on the last real case, then use it and log the run.
