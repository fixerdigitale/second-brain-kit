---
componente: "11"
slug: agenti-e-modelli
titolo: "Agenti e modelli"
gradino: "5 · Delegare"
---

# 11 · Agenti e modelli

🇬🇧 [English](../en/componenti/11-agenti-e-modelli.md)

**In una riga.** Aggiunge ruoli e controlli a lavori già descritti,
senza togliere la sessione principale o gli assistenti esistenti.

## A cosa serve

Un **sotto-agente** è una sessione separata che riceve un compito delimitato e restituisce il risultato.
Un **modello** è il motore AI scelto per costo, rischio e complessità.
Una **regia** dice chi fa il lavoro, chi lo controlla e quando decide una persona.
Separare autore e revisore evita che chi costruisce approvi il proprio risultato.

## Segni che ce l'hai

Chiedi il permesso di contare nomi e date dei file agente.

- **Mac e Linux.** `find ~/.claude/agents .claude/agents -type f -name '*.md' 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\agents,.claude\agents -Filter *.md`.
- Chiedi quali altri assistenti usa: Codex, Cursor, OpenClaw o simili.
- Non aprire file che contengono credenziali o dati personali.

| Livello | Criterio |
|---|---|
| 0 | solo la sessione principale |
| 1 | un sotto-agente |
| 2 | sotto-agenti per tipo di lavoro, con il modello scelto per costo |
| 3 | 2 più una regia che dice chi fa cosa e chi controlla |

## Prerequisiti

- Procedure scritte: [05 · Skill e pipeline](05-skill-e-pipeline.md).
- Dati e permessi delimitati: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un compito ripetibile con ingresso e uscita chiari.
- Una persona responsabile dell'approvazione finale.

## Quando non ti serve

- Un agente non serve per un compito breve che la sessione principale svolge bene.
- Più ruoli non servono senza procedure scritte.
- Un modello economico non decide lavori ad alto rischio senza revisione.
- Una squadra sempre accesa non serve se il lavoro avviene solo sul PC.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Sotto-agenti tuoi | Una regia e un revisore separato, solo se mancano | agenti e modelli |
| Codex, Cursor o altri assistenti | Una consegna con input, uscita e prova | strumenti e abbonamenti |
| Un solo modello per tutto | Un modello diverso solo per un compito provato e a rischio limitato | modello principale |
| OpenClaw o un altro sistema di agenti | Tieni il tuo; aggiungi ruoli del kit solo per un buco reale | gateway, workspace e canali |
| Agenti dell'editor | Mappa ruoli equivalenti prima di aggiungerne altri | configurazione dell'editor |
| Più modelli | Un registro dei consumi e criteri di scelta | scelte correnti |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: esecutore e costruttore (2 minuti).**

1. Apri il [LEGGIMI dei due agenti](../../pacchetti/agenti-esecutore-costruttore/LEGGIMI.md).
2. Mostra `~/.claude/agents/esecutore.md` e `~/.claude/agents/costruttore.md`.
3. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Copia e prova con il conteggio in sola lettura indicato nel LEGGIMI.

**Gradino 2: revisore separato.**

5. Apri il [LEGGIMI del revisore](../../pacchetti/agenti-revisore-prima-di-mandare/LEGGIMI.md).
6. Mostra `~/.claude/agents/revisore.md` e l'eventuale riga per `CLAUDE.md`.
7. Crea copie datate, mostra differenze e aspetta il sì.
8. Prova su un file finto con un errore noto; il revisore non deve modificarlo.

**Gradino 3: regia (10 minuti).**

9. Apri il [LEGGIMI della regia](../../pacchetti/agenti-regia-e-smistamento/LEGGIMI.md).
10. Mostra `~/.claude/skills/smistamento/`, `delega-con-controllo/` e la riga per `CLAUDE.md`.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Copia e usa le prove del LEGGIMI; la sessione principale resta responsabile.

## Prova

- Assegna un caso finto con uscita verificabile e strumenti limitati.
- L'agente deve consegnare nel formato richiesto e fermarsi fuori perimetro.
- Il revisore deve trovare l'errore noto e dare un verdetto senza cambiare file.
- La regia deve dichiarare chi lavora e chi controlla.

## Come tornare indietro

- Togli solo agenti e skill aggiunti o ripristina le copie datate.
- Rimuovi i richiami dalla regia.
- La sessione principale, OpenClaw, Codex, Cursor e gli altri assistenti restano invariati.
- Conserva i rapporti di prova finché la persona non decide.

## Schede e pacchetti del kit

- [Esecutore e costruttore](../../catalogo/agenti/agenti-esecutore-costruttore.md) · [pacchetto](../../pacchetti/agenti-esecutore-costruttore/LEGGIMI.md)
- [Revisore](../../catalogo/agenti/agenti-revisore-prima-di-mandare.md) · [pacchetto](../../pacchetti/agenti-revisore-prima-di-mandare/LEGGIMI.md)
- [Regia](../../catalogo/agenti/agenti-regia-e-smistamento.md) · [pacchetto](../../pacchetti/agenti-regia-e-smistamento/LEGGIMI.md)

