---
componente: "03"
slug: note-e-vault
titolo: "Notes and vault"
gradino: "2 · Don't re-explain"
---

# 03 · Notes and vault

🇮🇹 [Italiano](../../componenti/03-note-e-vault.md)

**In one line.** Adds an index, structure and labels to the notes you already use,
without migrating, renaming or moving the existing ones.

## What it is for

A **vault** is a folder of linked notes, often opened with Obsidian or Logseq.
The **frontmatter** is the block of fields at the start of a Markdown note.
An index says what exists and where; fixed folders give new notes a place.
Chats and voice notes come in only with consent and as a proposal to approve.

## Signs you have it

Ask which folders you may look at. Look at names, counts, frontmatter and dates.

- **Mac and Linux.** `find <notes-folder> -type f -name '*.md' | wc -l`.
- **Windows.** `(Get-ChildItem <notes-folder> -Recurse -Filter *.md).Count`.
- Look, read-only, for `.obsidian/`, `logseq/`, an index and stable folders.
- For Notion, Notes, Keep, Drive and OneDrive, ask the person or use an authorized connector.

| Level | Criterion |
|---|---|
| 0 | no notes folder |
| 1 | scattered notes |
| 2 | fixed folders plus an index that covers at least 70% |
| 3 | 2 plus labels in the frontmatter or a periodic tidy-up |

## Prerequisites

- A copy of the notes: [10 · Security and backup](10-sicurezza-e-backup.md).
- A context that says where facts go: [01 · Context](01-contesto.md).
- Consent before keeping chats, voice notes or calls.
- A chosen path for the index and new notes.

## When you don't need it

- If the notes are few, clear folders and names may be enough.
- Labels are not needed if there is only one reader and search works.
- Don't collect chats or voice notes without consent.
- Don't add a vault if your current tool is already the reliable source.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Obsidian | A model for new notes and a read-only check | plugins, folders, links and notes |
| Logseq | An index and equivalent fields only for new notes | graph and blocks |
| Notion | Keep yours; add a view or property only for a problem you observed | databases and pages |
| Apple Notes or Google Keep | A separate Markdown index only for what Claude must find | notes and collections |
| Documents on Google Drive or OneDrive | An index of the paths, or a read-only connector | documents and syncing |
| Markdown folders without an app | `CARTELLE.md`, `nota-modello.md` and a check | existing folders and files |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**Step 1: read-only map.**

1. Open the [mappa-vault skill](../../../plugin/second-brain/skills/mappa-vault/SKILL.md).
2. Show which names, counts and frontmatter will be read.
3. Save only on request, in `<vault>/MAPPA-VAULT.md`.
4. If it exists, create `MAPPA-VAULT.md.bak-YYYYMMDD`, show the difference and wait for the yes.

**Step 2: labels at birth.**

5. Open the [vault LEGGIMI](../../../pacchetti/memoria-vault-etichette-alla-nascita/LEGGIMI.md).
6. Show `<vault>/CARTELLE.md`, `<vault>/nota-modello.md`,
   `<project>/strumenti/controlla_etichette.py` and the line for `CLAUDE.md`.
7. For each file already there create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
8. Copy the files without creating, renaming or moving existing notes.
9. Run the read-only check with the command in the LEGGIMI.

**Variant: facts from chats and voice notes (10 minutes for the list of work chats).**

10. Open the [LEGGIMI for facts from chats](../../../pacchetti/memoria-fatti-da-chat-e-vocali/LEGGIMI.md).
11. Show `~/.claude/strumenti/raccogli_chat.py`, `~/.claude/skills/fatti-del-giorno/`,
    the list of sources and `<vault>/Fonti/chat/YYYY-MM-DD.md`.
12. Create dated copies of the existing files, show the differences and wait for the yes.
13. Test with a dummy export and the commands in the LEGGIMI. Every fact stays a proposal.

## Test

- The map shows counts and paths without moving files.
- The check lists notes without labels and the total; it changes nothing.
- A test note from the model has the expected fields and opens in your current tool.
- A proposal rejected from a test chat doesn't change the vault.

## How to go back

- Remove only the model, index or script you added; restore the dated copies.
- Frontmatter already written can stay: it is normal text.
- Stop any scheduled collection before you remove the files.
- The tools and notes you had before stay unchanged.

## Kit cards and packages

- [Vault and labels](../../../catalog/memoria/memoria-vault-etichette-alla-nascita.md) · [package](../../../pacchetti/memoria-vault-etichette-alla-nascita/LEGGIMI.md)
- [Facts from chats and voice notes](../../../catalog/memoria/memoria-fatti-da-chat-e-vocali.md) · [package](../../../pacchetti/memoria-fatti-da-chat-e-vocali/LEGGIMI.md)
- [mappa-vault skill](../../../plugin/second-brain/skills/mappa-vault/SKILL.md)
