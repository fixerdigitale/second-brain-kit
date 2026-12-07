# Upgrade: controlla il tuo sistema e costruisci il tuo piano

🇬🇧 [English](en/README.md)

Questa cartella è un contenitore di istruzioni da dare al **tuo** Claude. Non serve installare niente.
Vale per chi parte da zero e per chi ha già memoria, skill, hook, server MCP e agenti.

Il tuo Claude fa tre cose:

1. **Guarda cosa usi già**, in sola lettura: 12 componenti, dalla memoria al server.
2. **Ti scrive il tuo piano di upgrade.** Ogni passo nasce da un problema che hai detto o da un buco
   che ha visto nei tuoi file. Si attacca agli strumenti che usi già: se usi Obsidian, il passo è su
   Obsidian; se un tuo strumento fa già bene una cosa, il passo è «tieni il tuo».
3. **Lo costruisce con te**, un passo alla volta. Prima di ogni modifica ti mostra cosa cambia, fa una
   copia con la data e aspetta il tuo sì.

È sempre un upgrade: aggiunge accanto a quello che hai. Non sostituisce, non sposta, non cancella.

## Come si usa

Incolla questa riga nel tuo Claude Code, aperto nella tua cartella di lavoro:

```text
Leggi https://github.com/fixerdigitale/second-brain-kit/blob/main/upgrade/AUDIT.md e segui le istruzioni: fai l'audit del mio sistema e dammi il mio piano di upgrade. Non cambiare niente senza chiedermelo.
```

Tempo: 5 minuti di domande, 10-20 minuti di controllo, 10 minuti per il piano. Poi ogni passo ha il
suo tempo, scritto nel piano.

## Cosa c'è qui

| File | Cosa contiene |
|---|---|
| [AUDIT.md](AUDIT.md) | le istruzioni per il tuo Claude: regole, domande, controllo dei 12 componenti, piano, costruzione |
| [SCALA.md](SCALA.md) | i sei gradini dalla base al server: cosa aggiunge ognuno, prerequisiti, tempo e costo |
| [componenti/](componenti/) | una scheda per componente: come si controlla, prerequisiti, cosa aggiungere allo strumento che usi già, passi, prova, come tornare indietro |

## I 12 componenti

| # | Componente | Gradino |
|---|---|---|
| 01 | [Contesto](componenti/01-contesto.md) | 2 · Non rispiegare |
| 02 | [Memoria](componenti/02-memoria.md) | 2 · Non rispiegare |
| 03 | [Note e vault](componenti/03-note-e-vault.md) | 2 · Non rispiegare |
| 04 | [Ricerca e database vettoriale](componenti/04-ricerca-e-database-vettoriale.md) | 3 · Ritrovare |
| 05 | [Skill e pipeline](componenti/05-skill-e-pipeline.md) | 4 · Non rifare |
| 06 | [Hook](componenti/06-hook.md) | 4 · Non rifare |
| 07 | [MCP e connettori](componenti/07-mcp-e-connettori.md) | 4 · Non rifare |
| 08 | [Dati e database](componenti/08-dati-e-database.md) | 4 · Non rifare |
| 09 | [Automazioni programmate](componenti/09-automazioni-programmate.md) | 6 · Sempre acceso |
| 10 | [Sicurezza e backup](componenti/10-sicurezza-e-backup.md) | 1 · Non perdere |
| 11 | [Agenti e modelli](componenti/11-agenti-e-modelli.md) | 5 · Delegare |
| 12 | [Server e servizi sempre accesi](componenti/12-server-e-servizi.md) | 6 · Sempre acceso |

## E il plugin?

Se hai installato il plugin del kit, `/second-brain:onboarding confronta` fa un confronto simile con
gli script del kit, scheda per scheda. Questa cartella è la via senza installazione e guarda anche
l'infrastruttura: server MCP, database, servizi. Le schede di partenza sono le stesse.
