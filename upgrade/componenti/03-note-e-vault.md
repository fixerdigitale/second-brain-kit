---
componente: "03"
slug: note-e-vault
titolo: "Note e vault"
gradino: "2 · Non rispiegare"
---

# 03 · Note e vault

🇬🇧 [English](../en/componenti/03-note-e-vault.md)

**In una riga.** Aggiunge indice, struttura ed etichette alle note già usate,
senza migrare, rinominare o spostare quelle esistenti.

## A cosa serve

Un **vault** è una cartella di note collegate, spesso aperta con Obsidian o Logseq.
Il **frontmatter** è il blocco di campi all'inizio di una nota Markdown.
Un indice dice cosa esiste e dove; le cartelle fisse danno un posto alle note nuove.
Chat e vocali entrano solo con consenso e come proposta da approvare.

## Segni che ce l'hai

Chiedi quali cartelle puoi osservare. Guarda nomi, conteggi, frontmatter e date.

- **Mac e Linux.** `find <cartella-note> -type f -name '*.md' | wc -l`.
- **Windows.** `(Get-ChildItem <cartella-note> -Recurse -Filter *.md).Count`.
- Cerca in sola lettura `.obsidian/`, `logseq/`, un indice e cartelle stabili.
- Per Notion, Notes, Keep, Drive e OneDrive chiedi alla persona o usa un connettore autorizzato.

| Livello | Criterio |
|---|---|
| 0 | nessuna cartella di note |
| 1 | note sparse |
| 2 | cartelle fisse più un indice che copre almeno il 70% |
| 3 | 2 più etichette nel frontmatter o un riordino periodico |

## Prerequisiti

- Una copia delle note: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un contesto che dica dove vanno i fatti: [01 · Contesto](01-contesto.md).
- Consenso prima di conservare chat, vocali o call.
- Un percorso scelto per indice e note nuove.

## Quando non ti serve

- Se le note sono poche, cartelle e nomi chiari possono bastare.
- Le etichette non servono se c'è un solo lettore e la ricerca funziona.
- Non raccogliere chat o vocali senza consenso.
- Non aggiungere un vault se lo strumento attuale è già la fonte affidabile.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Obsidian | Un modello per note nuove e un controllo in sola lettura | plugin, cartelle, link e note |
| Logseq | Un indice e campi equivalenti solo per note nuove | grafo e blocchi |
| Notion | Tieni il tuo; aggiungi una vista o proprietà solo per un problema osservato | database e pagine |
| Apple Notes o Google Keep | Un indice Markdown separato solo per ciò che Claude deve trovare | note e raccolte |
| Documenti su Google Drive o OneDrive | Un indice dei percorsi o connettore in sola lettura | documenti e sincronizzazione |
| Cartelle di Markdown senza app | `CARTELLE.md`, `nota-modello.md` e un controllo | cartelle e file esistenti |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: mappa in sola lettura.**

1. Apri la [skill mappa-vault](../../plugin/second-brain/skills/mappa-vault/SKILL.md).
2. Mostra quali nomi, conteggi e frontmatter verranno letti.
3. Salva solo su richiesta in `<vault>/MAPPA-VAULT.md`.
4. Se esiste, crea `MAPPA-VAULT.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.

**Gradino 2: etichette alla nascita.**

5. Apri il [LEGGIMI del vault](../../pacchetti/memoria-vault-etichette-alla-nascita/LEGGIMI.md).
6. Mostra `<vault>/CARTELLE.md`, `<vault>/nota-modello.md`,
   `<progetto>/strumenti/controlla_etichette.py` e la riga per `CLAUDE.md`.
7. Per ogni file già presente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
8. Copia i file senza creare, rinominare o spostare note esistenti.
9. Esegui il controllo in sola lettura con il comando del LEGGIMI.

**Variante: fatti da chat e vocali (10 minuti per l'elenco delle chat di lavoro).**

10. Apri il [LEGGIMI dei fatti da chat](../../pacchetti/memoria-fatti-da-chat-e-vocali/LEGGIMI.md).
11. Mostra `~/.claude/strumenti/raccogli_chat.py`, `~/.claude/skills/fatti-del-giorno/`,
    l'elenco delle fonti e `<vault>/Fonti/chat/AAAA-MM-GG.md`.
12. Crea copie datate dei file esistenti, mostra le differenze e aspetta il sì.
13. Prova con un'esportazione finta e i comandi del LEGGIMI. Ogni fatto resta una proposta.

## Prova

- La mappa mostra conteggi e percorsi senza spostare file.
- Il controllo elenca note senza etichette e totale; non modifica niente.
- Una nota di test dal modello contiene i campi previsti e si apre nello strumento attuale.
- Una proposta rifiutata da una chat di test non cambia il vault.

## Come tornare indietro

- Togli solo modello, indice o script aggiunti; ripristina le copie datate.
- Il frontmatter già scritto può restare: è testo normale.
- Ferma l'eventuale raccolta programmata prima di togliere i file.
- Gli strumenti e le note precedenti restano invariati.

## Schede e pacchetti del kit

- [Vault ed etichette](../../catalogo/memoria/memoria-vault-etichette-alla-nascita.md) · [pacchetto](../../pacchetti/memoria-vault-etichette-alla-nascita/LEGGIMI.md)
- [Fatti da chat e vocali](../../catalogo/memoria/memoria-fatti-da-chat-e-vocali.md) · [pacchetto](../../pacchetti/memoria-fatti-da-chat-e-vocali/LEGGIMI.md)
- [Skill mappa-vault](../../plugin/second-brain/skills/mappa-vault/SKILL.md)
