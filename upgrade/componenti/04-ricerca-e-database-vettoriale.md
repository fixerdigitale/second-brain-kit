---
componente: "04"
slug: ricerca-e-database-vettoriale
titolo: "Ricerca e database vettoriale"
gradino: "3 · Ritrovare"
---

# 04 · Ricerca e database vettoriale

🇬🇧 [English](../en/componenti/04-ricerca-e-database-vettoriale.md)

**In una riga.** Claude ritrova quello che hai già scritto, anche quando lo cerchi con parole diverse,
senza spostare né cambiare le tue note.

## A cosa serve

Claude Code cerca per parole esatte. Se hai scritto «preventivo» e chiedi «prezzo», non trova niente
e conclude che l'informazione non c'è.

Un **database vettoriale** risolve questo. Trasforma ogni pezzo di nota in una serie di numeri che
rappresenta il significato (un «vettore», calcolato da un modello di embedding). Due testi che parlano
della stessa cosa hanno numeri vicini, anche con parole diverse.

L'indice è una copia fatta per cercare. Le note restano dove sono e come sono. Se cancelli l'indice,
non perdi niente: lo rifai.

Prima del database vettoriale ci sono due gradini più semplici, spesso sufficienti: un archivio delle
soluzioni e un inventario di cosa c'è.

## Segni che ce l'hai

Tutto in sola lettura. Chiedi prima quali cartelle puoi guardare.

- **Server MCP di ricerca.** Nomi dei server con `config_claude.py nomi` o `claude mcp list` (solo i
  nomi: vedi le regole ferme di [AUDIT.md](../AUDIT.md)). Cerca nomi come `qmd`, `basic-memory` o
  simili.
- **Cartelle di indici.** Mac e Linux:
  `find ~ -maxdepth 4 \( -name '.qmd' -o -name 'chroma' -o -name '*.lance' -o -name 'qdrant_storage' -o -name '.smart-env' \) 2>/dev/null`.
  Windows (PowerShell): `Get-ChildItem $HOME -Recurse -Depth 4 -Force -Directory -Include .qmd,chroma,qdrant_storage,.smart-env`.
- **Plugin di Obsidian.** In `<vault>/.obsidian/community-plugins.json` cerca plugin di ricerca per
  significato (per esempio Smart Connections). Funzionano dentro Obsidian: Claude Code li usa solo se
  c'è un collegamento MCP.
- **Modelli locali.** `ollama list`, se Ollama c'è.
- **Archivio delle soluzioni o inventario.** Una cartella `soluzioni/` con un indice, un file
  `INVENTARIO.md` o simili.
- **Quante note.** `find <vault> -name '*.md' | wc -l` (Windows: `(Get-ChildItem <vault> -Recurse -Filter *.md).Count`).

| Livello | Criterio |
|---|---|
| 0 | solo ricerca a mano |
| 1 | ricerca per parole di Claude Code su note ordinate |
| 2 | archivio delle soluzioni o inventario di cosa c'è |
| 3 | ricerca per significato (vettoriale) collegata a Claude e aggiornata |

## Prerequisiti

- **Note in cassetti fissi**, con un indice: [03 · Note e vault](03-note-e-vault.md). Indicizzare il
  disordine dà risultati in disordine.
- **Una copia automatica delle note**: [10 · Sicurezza e backup](10-sicurezza-e-backup.md). Prima di
  far girare qualsiasi strumento sulle note, deve esserci una copia.
- **Per QMD sul PC**: Node.js e qualche GB liberi per i modelli locali (la dimensione dipende dalla
  versione: controlla il README ufficiale).
- **Per Basic Memory**: `uv` o Homebrew.
- **Per la ricerca sul server**: un server già acceso con i tuoi agenti, vedi
  [12 · Server e servizi](12-server-e-servizi.md).

## Quando non ti serve

- Le note sono poche e con titoli chiari: la ricerca per parole basta e non hai niente da mantenere.
  Le schede del kit indicano la soglia in «qualche centinaio di note».
- Hai già una ricerca per significato che Claude usa e trova le cose: è un doppione.
- Il PC è vecchio o con poco spazio: la prima indicizzazione scarica modelli e impegna il processore.
- Lavori solo dal PC: la versione da server è eccessiva.
- Stai pensando a un sistema di memoria per agenti (Mem0, Letta e simili) al posto delle note: chi ha
  scritto il kit l'ha lasciato perché aggiunge una seconda fonte di verità. Il motivo e quando
  potrebbe servirti lo stesso sono in [scartati](../../catalogo/scartati.md#sistemi-di-memoria-per-agenti-alternativi-a-un-vault-di-note-mem0-letta-graphiti-cognee-lightrag-claude-mem-e-simili).

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Obsidian, solo la ricerca interna | QMD che indicizza la **stessa** cartella del vault, così Claude cerca per significato; il vault resta com'è | note, cartelle, plugin, impostazioni di Obsidian |
| Obsidian con un plugin di ricerca per significato (per esempio Smart Connections) | Tieni il plugin per quando lavori in Obsidian. Se il plugin offre già un collegamento MCP per Claude (controlla la sua documentazione), usa quello. Altrimenti aggiungi QMD sulla stessa cartella: ha un indice suo, separato da quello del plugin | il plugin, il suo indice, le note |
| Notion, Google Drive o altre note online | Prima verifica se Claude le raggiunge (MCP o connettore, vedi [07](07-mcp-e-connettori.md)). La ricerca per significato del kit lavora su file markdown locali: se le note restano online, il passo è il collegamento, non un indice | le pagine e i database online |
| Basic Memory | Tieni il tuo, se trova le cose. Aggiungi solo l'archivio delle soluzioni, se manca | memoria, formato, database di Basic Memory |
| Un database vettoriale tuo (Chroma, Qdrant, LanceDB, pgvector…) | Controlla due cose: che Claude lo raggiunga (uno strumento o un MCP) e che l'indice si aggiorni quando cambiano le note. Aggiungi solo quello che manca | il database e i suoi dati |
| Mem0, Letta o un'altra memoria per agenti | Tienila. Aggiungi l'archivio delle soluzioni in markdown, leggibile anche senza quel servizio | il servizio e i suoi dati |
| Una ricerca sul server | Il filtro per persona, se più persone leggono le stesse note; l'inventario, se manca | il servizio esistente |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

Il caso più comune: note in markdown su un PC, nessuna ricerca oltre a quella di Claude Code.

**Prima misura (5 minuti).**

1. Con la persona, scrivi 3 domande vere che oggi non trovano risposta («cosa avevo deciso sui prezzi
   con il cliente X?»). Salvale: servono per la prova.
2. Prova le 3 domande con la ricerca di Claude Code. Se le trova, fermati: il passo è «tieni la tua».

**Gradino 2: archivio delle soluzioni (15 minuti, nessun programma da installare).**

3. Apri il [LEGGIMI dell'archivio delle soluzioni](../../pacchetti/ricerca-archivio-soluzioni/LEGGIMI.md).
4. Mostra i file che nascono: la skill in `~/.claude/skills/soluzioni/` e la cartella
   `<vault>/soluzioni/`. Niente cambia nelle note che esistono. Aspetta il sì.
5. Copia e fai la prova scritta nel LEGGIMI («Come si prova»).

**Gradino 3: ricerca per significato sul PC con QMD (15-30 minuti più l'indicizzazione).**

6. Controlla il numero di note (vedi «Segni che ce l'hai») e lo spazio libero. Sotto qualche centinaio
   di note, proponi di aspettare.
7. Apri il [LEGGIMI di QMD](../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md) e il README ufficiale
   linkato lì. Installa solo da quella fonte: esistono progetti con lo stesso nome.
8. Fai il controllo di sicurezza di un programma preso da fuori
   ([scheda](../../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md)) e chiedi un sì a parte.
9. Installa e registra la cartella del vault come raccolta, con i comandi del LEGGIMI. QMD legge le
   note dove sono: non le copia, non le sposta, non le riscrive.
10. Crea l'indice. La prima volta scarica i modelli locali: avvisa la persona che ci vuole un po'.
11. Collega QMD a Claude Code: se `.mcp.json` esiste già, fai una copia con la data
    (`.mcp.json.bak-AAAAMMGG`), mostra la riga che aggiungi, aspetta il sì. Le voci che c'erano restano.
12. Aggiungi al `CLAUDE.md` le righe di `CLAUDE-riga.md` del pacchetto (copia con la data prima), così
    Claude cerca lì prima di dire «non c'è».
13. Decidi con la persona come tenere l'indice aggiornato: a mano, all'avvio di Claude Code (hook, vedi
    [06](06-hook.md)) o con un giro programmato (vedi [09](09-automazioni-programmate.md)).

**Alternativa: Basic Memory.** Se la persona parte quasi da zero e vuole che sia Claude a scrivere e
collegare le note, leggi con lei la [scheda](../../catalogo/ricerca/ricerca-basic-memory.md). Chi ha
scritto il kit non la usa: è un'idea. Organizza le note a modo suo, quindi non va messa sopra un vault
già avviato.

**Sul server.** Se la persona ha già un server con agenti, la ricerca per significato può girare lì
con un modello di embedding locale (Ollama), così le note non escono verso servizi esterni. È la
[scheda](../../catalogo/ricerca/ricerca-per-significato-server.md) di come la usa chi ha scritto il kit:
solo idea, senza pacchetto.

## Prova

- Rifai le 3 domande del passo 1, con parole diverse da quelle scritte nelle note. Esito atteso: Claude
  trova la nota giusta e dice il percorso del file.
- Archivio delle soluzioni: «questo errore l'abbiamo già visto?» apre la skill e cerca.
- QMD: `/mcp` in Claude Code mostra `qmd` collegato; la prova da terminale è nel LEGGIMI.
- Aggiungi una nota di prova, aggiorna l'indice, cercala con altre parole. Poi cancella la nota di prova.

## Come tornare indietro

- QMD: togli la sua voce da `.mcp.json` (o rimetti la copia con la data), togli le righe dal
  `CLAUDE.md`, disinstalla come dice il LEGGIMI. L'indice sta in una cartella di cache e si può
  cancellare.
- Archivio delle soluzioni: togli la cartella della skill; la cartella `soluzioni/` puoi tenerla, sono
  note normali.
- Se hai aggiunto un hook o un giro programmato per aggiornare l'indice, toglilo (vedi [06](06-hook.md)
  e [09](09-automazioni-programmate.md)).
- Le note originali non sono mai state toccate: non c'è niente da ripristinare lì.

## Schede e pacchetti del kit

- [Archivio delle soluzioni](../../catalogo/ricerca/ricerca-archivio-soluzioni.md) · [pacchetto](../../pacchetti/ricerca-archivio-soluzioni/LEGGIMI.md)
- [Inventario di cosa c'è davvero](../../catalogo/ricerca/ricerca-inventario-notturno.md) · [pacchetto](../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md)
- [Ricerca per significato sul PC con QMD](../../catalogo/ricerca/ricerca-qmd-sul-pc.md) · [pacchetto](../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md)
- [Alternativa: Basic Memory](../../catalogo/ricerca/ricerca-basic-memory.md)
- [Ricerca per significato sul server](../../catalogo/ricerca/ricerca-per-significato-server.md)
- [Ricerca filtrata per persona](../../catalogo/ricerca/ricerca-filtrata-per-persona.md)
- [Call trascritte](../../catalogo/ricerca/ricerca-call-trascritte.md) · [pacchetto](../../pacchetti/ricerca-call-trascritte/LEGGIMI.md)
- [Scartati: sistemi di memoria per agenti](../../catalogo/scartati.md#sistemi-di-memoria-per-agenti-alternativi-a-un-vault-di-note-mem0-letta-graphiti-cognee-lightrag-claude-mem-e-simili)
