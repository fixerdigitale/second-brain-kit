---
componente: "09"
slug: automazioni-programmate
titolo: "Automazioni programmate"
gradino: "6 · Sempre acceso"
---

# 09 · Automazioni programmate

🇬🇧 [English](../en/componenti/09-automazioni-programmate.md)

**In una riga.** Programma un lavoro già provato sul sistema che la persona usa,
con un esito leggibile e un avviso quando fallisce.

## A cosa serve

`cron` è il pianificatore tradizionale di Linux e macOS: avvia comandi a orari stabiliti.
`launchd` è il sistema equivalente di macOS; Utilità di pianificazione è quello di Windows.
Un **timer systemd** avvia un servizio a intervalli su Linux.
n8n, Make e Zapier sono strumenti visuali per collegare applicazioni e passaggi.

## Segni che ce l'hai

Chiedi il permesso di vedere solo nomi, orari e ultimo esito.

- **Linux.** `crontab -l` e `systemctl --user list-timers`.
- **macOS.** `crontab -l` e `launchctl list`, limitandosi alle voci della persona.
- **Windows.** `schtasks /query`.
- Per n8n, Make, Zapier e GitHub Actions chiedi solo nomi e ultimo stato; non aprire credenziali.

| Livello | Criterio |
|---|---|
| 0 | niente |
| 1 | lanci a mano ricorrenti |
| 2 | almeno un giro programmato utile (backup, inventario, riepilogo) |
| 3 | 2 più un avviso quando un giro fallisce |

## Prerequisiti

- Una procedura provata a mano: [05 · Skill e pipeline](05-skill-e-pipeline.md).
- Backup affidabile: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un PC acceso all'ora prevista oppure [12 · Server e servizi](12-server-e-servizi.md).
- Un canale di avviso già usato.

## Quando non ti serve

- Non programmare un lavoro che non ha superato una prova manuale.
- Un giro non parte se il computer è spento, salvo recupero previsto dal pianificatore.
- Un brief non serve se task e calendario sono già letti bene.
- Non duplicare un workflow affidabile che avvisa già quando fallisce.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| `cron` | Una voce separata con file di esito e avviso | crontab esistente |
| `launchd` | Un plist separato e la prova al risveglio | agenti esistenti |
| Utilità di pianificazione di Windows | Una sola attività provata a mano | attività esistenti |
| Timer di `systemd` | Un timer utente separato con stato leggibile | servizi e timer esistenti |
| n8n, Make o Zapier | Tieni il tuo; aggiungi esito e ramo di errore se mancano | workflow attivi |
| GitHub Actions | Tieni il tuo se il lavoro appartiene al repository; aggiungi avviso sul fallimento | workflow e segreti |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: inventario aggiornato (10 minuti).**

1. Apri il [LEGGIMI dell'inventario](../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md).
2. Mostra `~/.claude/strumenti/genera_inventario.py`, `<progetto>/INVENTARIO.md` e il pianificatore.
3. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Prova a mano con il comando del LEGGIMI; programma solo dopo l'esito corretto.

**Variante: backup del vault (20 minuti).**

5. Apri il [LEGGIMI del backup](../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md).
6. Mostra `<vault>/strumenti/backup_vault.py`, `cerca_segreti.py`, `ultimo-backup.txt`
   e il file o attività del pianificatore scelto.
7. Crea copie datate, mostra differenze e aspetta il sì.
8. Esegui la prova manuale e quella con segreto finto del LEGGIMI; poi programma.

**Variante: brief del mattino (pochi minuti).**

9. Apri il [LEGGIMI del brief](../../pacchetti/canali-brief-mattino/LEGGIMI.md).
10. Mostra `~/.claude/skills/brief-mattino/` e l'attività prevista.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Prova `/brief-mattino` a mano; programma solo se usa fonti reali e non duplica dati.

## Prova

- Lancia a mano lo stesso comando previsto dal pianificatore.
- Deve nascere l'output datato descritto nel LEGGIMI e il comando deve riuscire.
- Simula l'errore previsto su dati finti: deve arrivare l'avviso.
- Osserva un giro del pianificatore prima di aggiungerne un altro.

## Come tornare indietro

- Disattiva o rimuovi solo l'attività aggiunta.
- Togli i file del pacchetto come indica il LEGGIMI.
- Ripristina la copia datata di ogni configurazione cambiata.
- Conserva gli output già prodotti finché la persona non decide.

## Schede e pacchetti del kit

- [Backup notturno](../../catalogo/sicurezza/sicurezza-backup-notturno.md) · [pacchetto](../../pacchetti/sicurezza-backup-notturno/LEGGIMI.md)
- [Inventario](../../catalogo/ricerca/ricerca-inventario-notturno.md) · [pacchetto](../../pacchetti/ricerca-inventario-notturno/LEGGIMI.md)
- [Brief mattino](../../catalogo/canali/canali-brief-mattino.md) · [pacchetto](../../pacchetti/canali-brief-mattino/LEGGIMI.md)

