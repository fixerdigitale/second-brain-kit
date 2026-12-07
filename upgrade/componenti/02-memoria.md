---
componente: "02"
slug: memoria
titolo: "Memoria"
gradino: "2 · Non rispiegare"
---

# 02 · Memoria

🇬🇧 [English](../en/componenti/02-memoria.md)

**In una riga.** Le correzioni restano in un posto fisso, con il motivo e un indice,
senza spostare i fatti conservati negli strumenti già usati.

## A cosa serve

La **memoria automatica di Claude Code** è una cartella per progetto consultata fra le sessioni.
`MEMORY.md` è il suo indice. Una correzione utile si perde se resta soltanto in chat.
Scrivere anche il **perché** evita che una regola venga applicata male nei casi vicini.
Un revisore periodico può proporre regole, ma non le rende fisse senza il sì della persona.

## Segni che ce l'hai

Chiedi il permesso di leggere solo nomi, conteggi, titoli e date.

- **Mac e Linux.** `find ~/.claude/projects -path '*/memory/*' -type f -name '*.md' 2>/dev/null`.
- **Windows.** `Get-ChildItem $HOME\.claude\projects -Recurse -Filter *.md`.
- Cerca `MEMORY.md`, `feedback_*.md` e un indice; non leggere note private.
- Per `settings.json` e `~/.claude.json` non usare Read: segui le
  [regole ferme di AUDIT.md](../AUDIT.md).

| Livello | Criterio |
|---|---|
| 0 | niente |
| 1 | note o correzioni sparse |
| 2 | un posto fisso con indice; correzioni con il perché |
| 3 | 2 più un controllo periodico (revisore, regole proposte e approvate) |

## Prerequisiti

- Un contesto chiaro: [01 · Contesto](01-contesto.md).
- Una copia automatica: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Una prima correzione reale da ricordare.
- Python 3 solo per i pacchetti che lo dichiarano.

## Quando non ti serve

- Con poche correzioni semplici basta una riga nel `CLAUDE.md`.
- Un altro sistema non serve se Basic Memory o Mem0 trova già le cose in modo affidabile.
- Un revisore periodico non serve se non ci sono nuove correzioni.
- I fatti restano nel vault o database scelto: la memoria non deve duplicarli.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Memoria automatica di Claude Code (`MEMORY.md`) | File `feedback_*.md` con Why e How; poi un indice compatto se serve | ricordi e cartella esistenti |
| Correzioni scritte dentro il `CLAUDE.md` | Motivo ed eccezioni in un file di dettaglio solo se servono | regole valide |
| Basic Memory o Mem0 | Tieni il tuo se ritrova le correzioni; aggiungi solo un indice leggibile senza il servizio | servizio e database |
| Un file di regole tuo | Data, perché ed eccezioni alle nuove correzioni | storico e formato |
| Obsidian o Logseq | Tieni lì i fatti; usa la memoria per il modo di lavorare | vault |
| Un controllo periodico | Tieni il tuo se propone cambiamenti e aspetta l'approvazione | programmazione |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: una correzione con il perché (2 minuti per correzione).**

1. Apri il [LEGGIMI Why/How](../../pacchetti/memoria-feedback-why-how/LEGGIMI.md).
2. Mostra `~/.claude/projects/<progetto>/memory/feedback_<nome>.md` e la riga per `MEMORY.md`.
3. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Copia il modello con cosa è successo, Why e How to apply.

**Gradino 2: indice compatto (60 minuti).**

5. Apri il [LEGGIMI dell'indice](../../pacchetti/memoria-indice-e-regole-doro/LEGGIMI.md).
6. Mostra la struttura proposta per `~/.claude/projects/<progetto>/memory/MEMORY.md`.
7. Crea `MEMORY.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
8. Riordina a mano con le sezioni del pacchetto. I file di memoria restano dove sono.

**Gradino 3: proposte periodiche (15 minuti).**

9. Apri il [LEGGIMI delle regole proposte](../../pacchetti/impara-regole-proposte-con-ok/LEGGIMI.md).
10. Mostra `~/.claude/strumenti/regole_doro.py`, i file di proposta e le attività previste.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Prova in una cartella vuota con file finti, usando solo i comandi del LEGGIMI.
13. Programma il controllo solo dopo la prova; una proposta resta proposta fino all'approvazione.

## Prova

- In una sessione nuova chiedi: «Quali sono le Regole d'oro e dove salvi una correzione?».
- Deve citare l'indice e, dopo il sì, un file con Why e How to apply.
- Una correzione ripetuta aggiorna il suo file, non crea un doppione.
- Il controllo periodico produce una proposta; `MEMORY.md` resta identico senza approvazione.

## Come tornare indietro

- Ferma solo l'attività programmata aggiunta.
- Togli i file del pacchetto scelto; non cancellare correzioni precedenti.
- Ripristina `MEMORY.md.bak-AAAAMMGG` se l'indice era cambiato.
- Basic Memory, Mem0, vault e regole personali restano invariati.

## Schede e pacchetti del kit

- [Feedback Why/How](../../catalogo/memoria/memoria-feedback-why-how.md) · [pacchetto](../../pacchetti/memoria-feedback-why-how/LEGGIMI.md)
- [Indice e Regole d'oro](../../catalogo/memoria/memoria-indice-e-regole-doro.md) · [pacchetto](../../pacchetti/memoria-indice-e-regole-doro/LEGGIMI.md)
- [Regole proposte con ok](../../catalogo/impara/impara-regole-proposte-con-ok.md) · [pacchetto](../../pacchetti/impara-regole-proposte-con-ok/LEGGIMI.md)

