---
componente: "12"
slug: server-e-servizi
titolo: "Server e servizi sempre accesi"
gradino: "6 · Sempre acceso"
---

# 12 · Server e servizi sempre accesi

🇬🇧 [English](../en/componenti/12-server-e-servizi.md)

**In una riga.** Aggiunge un servizio sempre acceso solo quando il PC non basta,
senza sostituire server, NAS, container o servizi gestiti già usati.

## A cosa serve

Un **VPS** è un computer virtuale affittato in un centro dati e raggiungibile via rete.
Un **NAS** è un dispositivo acceso in casa o ufficio che conserva file e può eseguire servizi.
**Docker** avvia applicazioni isolate in container con dipendenze dichiarate.
Un servizio sempre acceso mantiene attivi agenti, ricerca, backup e avvisi anche a PC spento.

## Segni che ce l'hai

Chiedi se esiste un server e quali servizi sono attesi.

- **Mac e Linux.** In `~/.ssh/config` guarda solo le righe `Host`, con il metodo di
  [AUDIT.md](../AUDIT.md); non aprire chiavi o altri valori.
- **Windows.** Chiedi i nomi delle connessioni e dei servizi gestiti.
- Se Docker è già presente: `docker ps`; riporta solo nomi e immagini.
- Non aprire chiavi SSH, file di segreti, configurazioni complete o log personali.

| Livello | Criterio |
|---|---|
| 0 | niente |
| 1 | un server usato a mano |
| 2 | servizi che girano da soli (assistente, ricerca, backup) |
| 3 | 2 più controlli di salute e aggiornamenti programmati |

## Prerequisiti

- Backup, segreti e permessi: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Contesto e procedure: [01 · Contesto](01-contesto.md) e [05 · Skill](05-skill-e-pipeline.md).
- Capacità di usare SSH o una persona che gestisca il server.
- Un bisogno reale di lavoro a PC spento.

## Quando non ti serve

- Quasi tutti possono iniziare dal proprio PC.
- Un server non serve se il computer è acceso quando occorre.
- I canali chat non servono se si lavora bene dall'editor.
- Una squadra di agenti non serve senza pipeline e responsabilità definite.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Un VPS usato a mano | Un solo servizio utente, backup e controllo di salute | fornitore e server |
| Un NAS o PC sempre acceso | Un servizio separato e una copia fuori dal dispositivo | hardware e condivisioni |
| Docker | Healthcheck e copia dei dati persistenti | container e immagini |
| OpenClaw | Tieni il tuo; aggiungi solo un ruolo o canale richiesto | gateway, agenti e canali |
| Servizi gestiti | Tieni il tuo se offre backup e avvisi affidabili | account e configurazione |
| n8n o Make | Tienili per flussi deterministici | workflow e credenziali |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: scegliere dove gira.**

1. Apri la [guida server](../../docs/SERVER-E-OPENCLAW.md).
2. Scrivi il bisogno che richiede il PC spento e confronta le opzioni della guida.
3. Mostra `<progetto>/PIANO-SERVIZIO.md` con servizio, dati, backup, controllo e ritorno indietro.
4. Se esiste, crea `PIANO-SERVIZIO.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.

**Gradino 2: controllo di salute (20 minuti).**

5. Apri il [LEGGIMI dei controlli](../../pacchetti/sicurezza-controlli-salute/LEGGIMI.md).
6. Mostra `<strumenti>/controlli-salute/controlli.py`, `controlli.json`,
   `~/.controlli-salute/` e il pianificatore.
7. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
8. Prova con `--prova` e il caso rotto/ripristinato del LEGGIMI.

**Gradino 3: aggiornamenti controllati (10 minuti per configurare).**

9. Apri il [LEGGIMI degli aggiornamenti](../../pacchetti/sicurezza-aggiornamenti-mensili/LEGGIMI.md).
10. Mostra `controlla_aggiornamenti.py`, la cartella note,
    `~/.controllo-aggiornamenti/ultimo.md` e il pianificatore.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Prova in sola lettura; il controllo non deve aggiornare i programmi.

## Prova

- Il servizio scelto deve rispondere alla richiesta di test prevista dalla guida.
- Ferma il servizio di test: il controllo deve passare a ROTTO; riavvialo e deve tornare OK.
- La copia di test deve potersi aprire fuori dal server.
- Il controllo aggiornamenti deve scrivere la nota senza cambiare i file installati.

## Come tornare indietro

- Disattiva solo servizio, controllo o canale aggiunto.
- Ripristina le copie datate delle configurazioni.
- Revoca pairing e permessi creati per la prova.
- Server, NAS, Docker, OpenClaw e servizi gestiti precedenti restano utilizzabili.

## Schede e pacchetti del kit

- [Guida server e servizi](../../docs/SERVER-E-OPENCLAW.md)
- [Controlli salute](../../catalogo/sicurezza/sicurezza-controlli-salute.md) · [pacchetto](../../pacchetti/sicurezza-controlli-salute/LEGGIMI.md)
- [Aggiornamenti mensili](../../catalogo/sicurezza/sicurezza-aggiornamenti-mensili.md) · [pacchetto](../../pacchetti/sicurezza-aggiornamenti-mensili/LEGGIMI.md)
