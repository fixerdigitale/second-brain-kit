# La scala dell'upgrade: dalla base al server

🇬🇧 [English](en/SCALA.md)

Sei gradini. Ognuno **aggiunge** qualcosa a quello che c'è già: nessun gradino chiede di togliere o
cambiare uno strumento che usi.

La scala non è un percorso obbligato. Il tuo piano prende solo i gradini che ti servono, partendo dal
problema che hai adesso (vedi [AUDIT.md](AUDIT.md), fase C). Una regola però vale sempre: un gradino
non si costruisce senza i suoi prerequisiti. Una ricerca per significato senza copia delle note, per
esempio, indicizza una cosa che puoi perdere domani.

Puoi essere al gradino 4 sulle skill e al gradino 0 sul backup: è normale, e il piano lo dice.

| Gradino | Cosa aggiunge | Componenti | Prerequisiti | Tempo | Costo in più |
|---|---|---|---|---|---|
| 0 · Base | Claude Code che funziona nella tua cartella di lavoro | — | un piano Claude a pagamento | 10 minuti | 0 € |
| 1 · Non perdere | copie automatiche, regole che tengono Claude lontano dalle chiavi, segreti fuori dalla chat | [10](componenti/10-sicurezza-e-backup.md) | gradino 0 | 30-60 minuti | 0 € con un disco o un repository privato che hai già |
| 2 · Non rispiegare | un `CLAUDE.md` a sezioni, una memoria con le correzioni e il loro perché, i file di passaggio per i lavori lunghi, le note in cassetti fissi | [01](componenti/01-contesto.md) · [02](componenti/02-memoria.md) · [03](componenti/03-note-e-vault.md) | gradino 1 per le note che contano | 1-2 ore, anche in più volte | 0 € |
| 3 · Ritrovare | un archivio delle soluzioni, un inventario di cosa c'è, poi la ricerca per significato (database vettoriale) quando le note crescono | [04](componenti/04-ricerca-e-database-vettoriale.md) | gradino 2 (note ordinate), gradino 1 (copia delle note) | 30 minuti per l'archivio, 15-30 minuti più l'indicizzazione per la ricerca vettoriale | 0 € con modelli locali |
| 4 · Non rifare | skill e pipeline per i lavori che si ripetono, hook leggeri, server MCP verso gli strumenti che usi, una fonte di verità per i dati | [05](componenti/05-skill-e-pipeline.md) · [06](componenti/06-hook.md) · [07](componenti/07-mcp-e-connettori.md) · [08](componenti/08-dati-e-database.md) | gradino 2 (Claude sa chi sei e come lavori) | 20-40 minuti per ogni skill o collegamento | 0 €, salvo servizi che hai già a pagamento |
| 5 · Delegare | sotto-agenti per tipo di lavoro, il modello giusto per costo, un revisore prima di mandare | [11](componenti/11-agenti-e-modelli.md) | gradino 4 (procedure scritte da dare agli agenti) | 30-60 minuti | 0 € nell'abbonamento; di più solo se aggiungi altri abbonamenti |
| 6 · Sempre acceso | giri programmati (backup, inventario, riepiloghi), un server con servizi e agenti che lavorano anche a PC spento, avvisi sul telefono | [09](componenti/09-automazioni-programmate.md) · [12](componenti/12-server-e-servizi.md) | gradini 1, 2 e 4; per il server, saper usare SSH o avere qualcuno che lo fa | da 1 ora (un giro sul PC) a qualche giorno (server con agenti) | 0 € sul PC; da qualche euro al mese per un server ([prezzi e scelta](../docs/SERVER-E-OPENCLAW.md)) |

## Come leggere un gradino

- **Segnale che ti serve.** Il problema della fase A dell'audit che il gradino risolve: rispiegare,
  non ritrovare, rifare, paura di perdere, voler delegare o avere cose che vanno da sole.
- **Segnale che puoi saltarlo.** La sezione «Quando non ti serve» di ogni scheda componente. Saltare
  un gradino va bene; costruire sopra un prerequisito mancante no.
- **Dove si attacca.** Ogni scheda componente ha una tabella «Se usi già…»: il gradino si costruisce
  sullo strumento che hai (Obsidian, Notion, un database, i tuoi hook), non al suo posto.

## Gli strumenti, gradino per gradino

Quello che usa chi ha scritto il kit, e le alternative descritte nelle schede. Sono esempi: se hai già
uno strumento che fa la stessa cosa, tieni il tuo.

| Gradino | Strumenti di esempio |
|---|---|
| 1 · Non perdere | git con un repository privato o una copia su disco esterno; regole `deny` nei permessi di Claude Code; un solo file per le chiavi, fuori dalla cartella di lavoro |
| 2 · Non rispiegare | `CLAUDE.md`, la memoria automatica di Claude Code (`MEMORY.md`), `HANDOFF.md` e `SISTEMA.md`; per le note un vault di file markdown (con Obsidian o anche senza) |
| 3 · Ritrovare | archivio delle soluzioni in markdown; ricerca per significato sul PC con QMD, oppure Basic Memory; sul server un indice con modello di embedding locale (Ollama) |
| 4 · Non rifare | skill di Claude Code (`SKILL.md`), hook in `settings.json`, server MCP (`.mcp.json`), un database o una board per task e dati |
| 5 · Delegare | sotto-agenti in `.claude/agents/`, modelli diversi per lavori diversi, altri assistenti per i lavori lunghi |
| 6 · Sempre acceso | cron, launchd o l'Utilità di pianificazione di Windows; un VPS; OpenClaw per gli agenti; canali verso il telefono |
