---
componente: "10"
slug: sicurezza-e-backup
titolo: "Security and backup"
gradino: "1 · Don't lose"
---

# 10 · Security and backup

🇮🇹 [Italiano](../../componenti/10-sicurezza-e-backup.md)

**In one line.** Adds copies, limits and restore tests around the files you already use.

## What it is for

A **backup** is a separate copy from which you can restore a lost file.
Syncing also copies deletions and mistakes: on its own it is not a backup.
`git` keeps the history of the files; a private repository limits who can see it.
A **password manager** keeps encrypted credentials out of chats, notes and repositories.

## Signs you have it

Ask where the copies are and when the last restore was tested.

- **macOS.** Ask for the state of Time Machine and look only at the date of the last copy.
- **Windows.** Ask for the state of File History and look only at the date of the last copy.
- **Mac, Linux and Windows.** `git remote -v` shows the remote: don't report addresses with credentials.
- Count `deny` rules with the methods in [AUDIT.md](../AUDIT.md); don't read `settings.json`.
- Don't open `.env`, `~/.claude.json`, SSH, keychains or browser profiles.

| Level | Criterion |
|---|---|
| 0 | no copy |
| 1 | a manual copy now and then |
| 2 | automatic copy plus deny rules for keys and sensitive files |
| 3 | 2 plus a restore test done in the last 90 days |

## Prerequisites

- A medium or private repository chosen by the person.
- A list of the important files and of the files to leave out.
- Space for a separate copy.
- Access to the backup without depending on the computer being copied.

## When you don't need it

- Don't add another program if your current backup is automatic and already tested.
- A nightly backup is not useful on a computer that is off at that hour.
- A log is not useful for throwaway local files.
- Don't duplicate a reliable password manager with a file of secrets.

## If you already use…

| If you already use | What you add | What you don't touch |
|---|---|---|
| Time Machine or File History | A dated restore test and a copy outside the computer if missing | existing configuration |
| `git` with a private repository | Exclusions for secrets and a second, separate copy | repository and history |
| Dropbox or Drive synced | They are not a backup: add history or a separate copy and test recovery | syncing |
| An external disk, by hand | A schedule, a reminder and a test that it opens | disk and folders |
| A password manager | Keep yours; add only rules that keep keys out of work files | vault and accounts |
| A managed backup | Keep yours if the restore was tested | service and retention |
| Nothing | Start from the Steps below, at step 1 | — |

## Steps

**If you start from zero: a copy by hand on an external disk (30 minutes, 0 €).** The automatic
backup package is designed for a vault with a private repository. If you have neither, start here and
move to step 2 when you want the copy to run on its own.

- Ask your person where the disk shows up when it is plugged in (the folder path).
- List the folders to copy: the working folder and the files your person wrote in the Claude folder
  (`CLAUDE.md`, memory, skills). Leave out files with keys (`.env`, `~/.ssh/`) and session transcripts.
- Before copying, look for secrets with the kit's script
  [`cerca_segreti.py`](../../../plugin/second-brain/scripts/cerca_segreti.py): if it finds something,
  that file is not copied until your person decides.
- Copy into a dated folder on the disk (`<disk>/copies/YYYY-MM-DD/`): older copies stay.
- Test: open a file from the copy and compare it with the original.
- Write down in `CLAUDE.md` or in the plan when the last copy was made.

**Step 1: dated copies (5 minutes).**

1. Open the [copies LEGGIMI](../../../pacchetti/sicurezza-copie-datate/LEGGIMI.md).
2. Show the line for `CLAUDE.md` and, if needed, `<vault>/strumenti/copia_datata.py`.
3. For each existing file create `name.bak-YYYYMMDD`, show the difference and wait for the yes.
4. Test on a dummy file with the command in the LEGGIMI.

**Step 2: automatic backup (20 minutes).**

5. Open the [backup LEGGIMI](../../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md).
6. Show `backup_vault.py`, `cerca_segreti.py`, `ultimo-backup.txt` and the separate destination.
7. Create dated copies, show the differences and wait for the yes.
8. Test by hand and with the dummy secret named in the LEGGIMI before you schedule.

**Step 3: restore test (about 15 minutes a month).**

9. Open the [restore LEGGIMI](../../../pacchetti/sicurezza-prova-ripristino/LEGGIMI.md).
10. Show `<vault>/procedure/checklist-prova-ripristino.md` and
    `prova-ripristino-YYYYMMDD.md`.
11. Create dated copies, show the differences and wait for the yes.
12. Restore a test file into a separate folder and log the result.

## Test

- Create a test file, run the copy and restore it into a separate folder.
- The restored file must open and be identical.
- The report must not show secret values.
- The dated checklist must say what was recovered and from which copy.

## How to go back

- Stop only the job or check you added.
- Restore the dated copies of the configurations.
- Leave the existing copies untouched until the person decides.
- Revoke only the new permissions; don't widen the previous ones.

## Kit cards and packages

- [Nightly backup](../../../catalog/sicurezza/sicurezza-backup-notturno.md) · [package](../../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md)
- [Dated copies](../../../catalog/sicurezza/sicurezza-copie-datate.md) · [package](../../../pacchetti/sicurezza-copie-datate/LEGGIMI.md)
- [Restore test](../../../catalog/sicurezza/sicurezza-prova-ripristino.md) · [package](../../../pacchetti/sicurezza-prova-ripristino/LEGGIMI.md)
