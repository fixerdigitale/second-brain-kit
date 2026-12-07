---
componente: "01"
slug: contesto
titolo: "Contesto"
gradino: "2 · Non rispiegare"
---

# 01 · Contesto

🇬🇧 [English](../en/componenti/01-contesto.md)

**In una riga.** Claude trova istruzioni, stato e prossimo passo accanto ai file già usati,
senza sostituire le regole che funzionano.

## A cosa serve

Il **contesto** è ciò che Claude deve sapere prima di lavorare: chi sta aiutando, come rispondere,
dove sono i file e cosa non va toccato.
`CLAUDE.md` è il file di istruzioni letto da Claude Code; `AGENTS.md` svolge un ruolo simile per Codex.
`HANDOFF.md` è un passaggio di consegne: conserva stato, decisioni e prossimo passo di un lavoro aperto.
`SISTEMA.md` tiene invece i fatti stabili del progetto.

## Segni che ce l'hai

Chiedi prima quali cartelle puoi guardare. Tutto qui è in sola lettura.

- **Mac e Linux.** `find ~/.claude -maxdepth 2 \( -name 'CLAUDE.md' -o -name 'HANDOFF.md' -o -name 'SISTEMA.md' \) 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude -Recurse -Depth 2 -Include CLAUDE.md,HANDOFF.md,SISTEMA.md`.
- Nella cartella di lavoro cerca `CLAUDE.md`, `AGENTS.md`, `HANDOFF.md` e `SISTEMA.md`;
  conta righe, titoli `##` e data.
- Per `settings.json` e `~/.claude.json` non usare Read: segui le
  [regole ferme di AUDIT.md](../AUDIT.md).

| Livello | Criterio |
|---|---|
| 0 | nessun `CLAUDE.md` |
| 1 | meno di 3 sezioni o sotto 20 righe |
| 2 | almeno 3 sezioni (chi sono, come rispondere, dove stanno le cose, regole), sotto ~300 righe, toccato negli ultimi 90 giorni |
| 3 | 2 più file di passaggio (`HANDOFF.md`) o dettagli in file richiamati |

## Prerequisiti

- Claude Code o l'assistente già usato dalla persona.
- Una copia automatica: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un progetto lungo prima di aggiungere `HANDOFF.md` e `SISTEMA.md`.
- Un solo punto dichiarato per le regole comuni.

## Quando non ti serve

- Per un compito occasionale bastano poche istruzioni nella richiesta.
- `HANDOFF.md` e `SISTEMA.md` non aiutano un lavoro che finisce in una o due sessioni.
- Un file nuovo non serve se il Progetto claude.ai o l'editor copre già tutto.
- Se più file si contraddicono, prima si mostra il conflitto; non si aggiunge un'altra regola.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Un `CLAUDE.md` molto lungo | Tieni il tuo; sposta solo i dettagli concordati in file richiamati | regole valide e ordine |
| `AGENTS.md` di Codex o regole di Cursor | Un richiamo coerente nel `CLAUDE.md`, solo se usi anche Claude Code | file dell'altro assistente |
| Istruzioni di un Progetto in claude.ai | File locali solo per percorsi e stato che vivono sul computer | istruzioni del Progetto |
| Più `CLAUDE.md` che si contraddicono | Un elenco dei conflitti con origine e precedenza | tutti i file finché la persona non sceglie |
| `HANDOFF.md` o un diario | `SISTEMA.md` solo se i fatti stabili sono mescolati al lavoro aperto | storico esistente |
| Regole dentro Obsidian o Notion | Un richiamo al file preciso, se Claude può raggiungerlo | note e database |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: istruzioni corte (30 minuti).**

1. Apri il [LEGGIMI del modello](../../pacchetti/memoria-claude-md-a-sezioni/LEGGIMI.md).
2. Scegli `~/.claude/CLAUDE.md` oppure `<progetto>/CLAUDE.md`.
3. Se esiste, crea `CLAUDE.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Copia solo le sezioni utili. Non cambiare `AGENTS.md`, Cursor o claude.ai.

**Gradino 2: progetto lungo (20-40 minuti).**

5. Apri il [LEGGIMI di HANDOFF e SISTEMA](../../pacchetti/memoria-handoff-e-sistema/LEGGIMI.md).
6. Mostra `<progetto>/HANDOFF.md`, `<progetto>/SISTEMA.md` e le righe per `CLAUDE.md`.
7. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
8. Copia i modelli: nel primo lavoro aperto, nel secondo fatti stabili.

**Variante: stato a inizio sessione (10 minuti).**

9. Apri il [LEGGIMI dello stato iniziale](../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md).
10. Mostra `~/.claude/hooks/stato_inizio.py`, `stato_file.txt` e il blocco per `settings.json`.
11. Crea le copie datate, mostra le differenze e aspetta il sì; non leggere `settings.json`.
12. Copia e prova solo con i comandi del LEGGIMI. Gli hook presenti restano invariati.

## Prova

- Apri una sessione nuova: «Come rispondi, dove guardi lo stato e qual è il prossimo passo?».
- Deve citare i file scelti e il prossimo passo scritto, senza inventare dettagli.
- Cambia il prossimo passo in `HANDOFF.md`: la sessione nuova deve riportare quello nuovo.
- Per lo stato iniziale usa la prova del LEGGIMI e verifica l'uscita indicata.

## Come tornare indietro

- Ripristina la copia datata del solo file modificato o togli il blocco aggiunto.
- Togli i richiami a `HANDOFF.md` e `SISTEMA.md`; i file possono restare come note.
- Per lo stato iniziale togli blocco e file indicati nel LEGGIMI.
- Gli altri assistenti e le loro regole restano invariati.

## Schede e pacchetti del kit

- [CLAUDE.md a sezioni](../../catalogo/memoria/memoria-claude-md-a-sezioni.md) · [pacchetto](../../pacchetti/memoria-claude-md-a-sezioni/LEGGIMI.md)
- [HANDOFF e SISTEMA](../../catalogo/memoria/memoria-handoff-e-sistema.md) · [pacchetto](../../pacchetti/memoria-handoff-e-sistema/LEGGIMI.md)
- [Memoria a livelli](../../catalogo/memoria/memoria-a-livelli.md)
- [Stato a inizio sessione](../../catalogo/automazioni/hook-stato-a-inizio-sessione.md) · [pacchetto](../../pacchetti/hook-stato-a-inizio-sessione/LEGGIMI.md)
