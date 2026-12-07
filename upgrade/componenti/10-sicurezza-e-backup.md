---
componente: "10"
slug: sicurezza-e-backup
titolo: "Sicurezza e backup"
gradino: "1 · Non perdere"
---

# 10 · Sicurezza e backup

🇬🇧 [English](../en/componenti/10-sicurezza-e-backup.md)

**In una riga.** Aggiunge copie, limiti e prove di ripristino attorno ai file già usati.

## A cosa serve

Un **backup** è una copia separata da cui si può ripristinare un file perso.
La sincronizzazione copia anche cancellazioni ed errori: da sola non è un backup.
`git` conserva la storia dei file; un repository privato limita chi può vederla.
Un **password manager** conserva credenziali cifrate fuori da chat, note e repository.

## Segni che ce l'hai

Chiedi dove sono le copie e quando è stato provato l'ultimo ripristino.

- **macOS.** Chiedi lo stato di Time Machine e guarda solo data dell'ultima copia.
- **Windows.** Chiedi lo stato di Cronologia file e guarda solo data dell'ultima copia.
- **Mac, Linux e Windows.** `git remote -v` mostra il remoto: non riportare indirizzi con credenziali.
- Conta regole `deny` con i metodi di [AUDIT.md](../AUDIT.md); non leggere `settings.json`.
- Non aprire `.env`, `~/.claude.json`, SSH, portachiavi o profili browser.

| Livello | Criterio |
|---|---|
| 0 | nessuna copia |
| 1 | copia a mano ogni tanto |
| 2 | copia automatica più regole deny per chiavi e file sensibili |
| 3 | 2 più una prova di ripristino fatta negli ultimi 90 giorni |

## Prerequisiti

- Un supporto o repository privato scelto dalla persona.
- Un elenco dei file importanti e dei file da escludere.
- Spazio per una copia separata.
- Accesso al backup senza dipendere dal computer che viene copiato.

## Quando non ti serve

- Non aggiungere un altro programma se il backup attuale è automatico e già provato.
- Un backup notturno non serve su un computer spento a quell'ora.
- Un registro non serve a file locali usa e getta.
- Non duplicare un password manager affidabile con un file di segreti.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Time Machine o Cronologia file | Una prova di ripristino datata e una copia fuori dal computer se manca | configurazione esistente |
| `git` con repository privato | Esclusioni per segreti e una seconda copia separata | repository e storia |
| Dropbox o Drive sincronizzati | Non sono un backup: aggiungi storia o copia separata e prova il recupero | sincronizzazione |
| Disco esterno a mano | Una cadenza, un promemoria e una prova di apertura | disco e cartelle |
| Password manager | Tieni il tuo; aggiungi solo regole che tengono le chiavi fuori dai file di lavoro | cassaforte e account |
| Backup gestito | Tieni il tuo se il ripristino è stato provato | servizio e conservazione |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Se parti da zero: una copia a mano su un disco esterno (30 minuti, 0 €).** Il pacchetto del backup
automatico è pensato per un vault con un repository privato. Se non hai né l'uno né l'altro, parti da
qui e passa al gradino 2 quando vuoi che la copia parta da sola.

- Chiedi alla persona dove sta il disco quando è collegato (il percorso della cartella).
- Elenca le cartelle da copiare: la cartella di lavoro e i file della cartella di Claude scritti dalla
  persona (`CLAUDE.md`, memoria, skill). Escludi i file con chiavi (`.env`, `~/.ssh/`) e le
  trascrizioni delle sessioni.
- Prima di copiare, cerca i segreti con lo script del kit
  [`cerca_segreti.py`](../../plugin/second-brain/scripts/cerca_segreti.py): se trova qualcosa, quel
  file non si copia finché la persona non decide.
- Copia in una cartella con la data sul disco (`<disco>/copie/AAAA-MM-GG/`): le copie vecchie restano.
- Prova: apri un file dalla copia e confrontalo con l'originale.
- Scrivi nel `CLAUDE.md` o nel piano quando è stata fatta l'ultima copia.

**Gradino 1: copie datate (5 minuti).**

1. Apri il [LEGGIMI delle copie](../../pacchetti/sicurezza-copie-datate/LEGGIMI.md).
2. Mostra la riga per `CLAUDE.md` e, se serve, `<vault>/strumenti/copia_datata.py`.
3. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Prova su un file finto con il comando del LEGGIMI.

**Gradino 2: backup automatico (20 minuti).**

5. Apri il [LEGGIMI del backup](../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md).
6. Mostra `backup_vault.py`, `cerca_segreti.py`, `ultimo-backup.txt` e la destinazione separata.
7. Crea copie datate, mostra differenze e aspetta il sì.
8. Prova a mano e con il segreto finto indicato nel LEGGIMI prima di programmare.

**Gradino 3: prova di ripristino (circa 15 minuti al mese).**

9. Apri il [LEGGIMI del ripristino](../../pacchetti/sicurezza-prova-ripristino/LEGGIMI.md).
10. Mostra `<vault>/procedure/checklist-prova-ripristino.md` e
    `prova-ripristino-AAAAMMGG.md`.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Ripristina un file di test in una cartella separata e registra l'esito.

## Prova

- Crea un file di test, esegui la copia e ripristinalo in una cartella separata.
- Il file ripristinato deve aprirsi ed essere identico.
- Il rapporto non deve mostrare valori segreti.
- La checklist datata deve dire cosa è stato recuperato e da quale copia.

## Come tornare indietro

- Ferma solo l'attività o il controllo aggiunto.
- Ripristina le copie datate delle configurazioni.
- Lascia intatte le copie esistenti finché la persona non decide.
- Revoca solo i permessi nuovi; non allargare quelli precedenti.

## Schede e pacchetti del kit

- [Backup notturno](../../catalogo/sicurezza/sicurezza-backup-notturno.md) · [pacchetto](../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md)
- [Copie datate](../../catalogo/sicurezza/sicurezza-copie-datate.md) · [pacchetto](../../pacchetti/sicurezza-copie-datate/LEGGIMI.md)
- [Prova ripristino](../../catalogo/sicurezza/sicurezza-prova-ripristino.md) · [pacchetto](../../pacchetti/sicurezza-prova-ripristino/LEGGIMI.md)

