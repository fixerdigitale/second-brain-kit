---
componente: "08"
slug: dati-e-database
titolo: "Dati e database"
gradino: "4 · Non rifare"
---

# 08 · Dati e database

🇬🇧 [English](../en/componenti/08-dati-e-database.md)

**In una riga.** Dichiara una fonte di verità e aggiunge scritture controllate
accanto a fogli, board, CRM e database già usati.

## A cosa serve

Una **fonte di verità** è il posto dichiarato da cui leggere il dato corrente.
Un **database** conserva dati strutturati in tabelle e relazioni; SQLite è un file, Postgres un servizio.
Un **CRM** è il sistema che tiene contatti e attività commerciali.
Le scritture controllate mostrano prima e dopo, chiedono un sì e lasciano un registro.

## Segni che ce l'hai

Chiedi quali cartelle e strumenti puoi osservare.

- **Mac e Linux.** `find <cartella-lavoro> -maxdepth 3 \( -name '*.sqlite' -o -name '*.db' \)`.
- **Windows.** `Get-ChildItem <cartella-lavoro> -Depth 3 -Include *.sqlite,*.db`.
- Se Docker è già presente, `docker ps`; nella fotografia riporta solo i nomi delle immagini.
- Per servizi collegati guarda nomi e conteggi, non credenziali o record personali.

| Livello | Criterio |
|---|---|
| 0 | dati solo in testa o in chat |
| 1 | fogli o file sparsi |
| 2 | una fonte di verità per tipo di dato (task, clienti) che Claude legge |
| 3 | 2 più scrittura controllata (copia, un sì, registro) |

## Prerequisiti

- Contesto stabile: [01 · Contesto](01-contesto.md).
- Copie e registro: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Un proprietario del dato e una fonte già usata.
- Un connettore in sola lettura, se serve: [07 · MCP e connettori](07-mcp-e-connettori.md).

## Quando non ti serve

- Una board non serve se le attività correnti sono già chiare.
- Un catalogo non serve se gli elementi sono pochi e facili da trovare.
- Un nuovo database non serve quando il foglio o CRM attuale è già la fonte affidabile.
- Il registro è eccessivo per dati locali usa e getta.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Fogli Google o Excel | Dichiara quale foglio e scheda sono la fonte | formule, schede e permessi |
| Database di Notion | Una vista o un registro solo se manca | database e pagine |
| Airtable | Sola lettura per l'audit e registro per le scritture | base, viste e automazioni |
| NocoDB o Baserow | Permessi stretti e una fonte dichiarata per tabella | tabelle e API |
| SQLite o Postgres | Backup, utente in sola lettura e registro | schema e dati |
| Un CRM | Tieni il tuo; documenta oggetto, proprietario e azioni consentite | contatti, pipeline e workflow |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: dichiarare le fonti.**

1. Elenca in sola lettura i tipi di dato e lo strumento che li governa.
2. Mostra `<progetto>/FONTI-DATI.md` con tipo, fonte, proprietario e accesso.
3. Se esiste, crea `FONTI-DATI.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
4. Scrivi il file senza copiare record o dati personali.

**Variante: board su file (10 minuti).**

5. Apri il [LEGGIMI della board](../../pacchetti/canali-board-task/LEGGIMI.md).
6. Mostra `<vault>/strumenti/board.py`, `<vault>/task/task.json`, `TASK.md` e la riga per `CLAUDE.md`.
7. Crea copie datate, mostra differenze e aspetta il sì.
8. Prova in una cartella vuota con i comandi del LEGGIMI.

**Gradino 3: scrittura controllata (due minuti a modifica).**

9. Apri il [LEGGIMI del registro](../../pacchetti/sicurezza-registro-modifiche/LEGGIMI.md).
10. Mostra i file del registro e il punto di aggancio allo strumento esistente.
11. Crea copie datate, mostra differenze e aspetta il sì.
12. Prova su un record finto: mostra prima/dopo, chiedi il sì e registra l'esito.

## Prova

- Chiedi: «Qual è la fonte della task di test e quando è stata aggiornata?».
- La risposta deve citare un solo strumento e una prova verificabile.
- La board di test deve produrre `task.json` e `TASK.md` come dice il LEGGIMI.
- Una scrittura finta deve comparire nel registro e poter essere annullata.

## Come tornare indietro

- Disattiva solo la nuova integrazione o vista.
- Ripristina la copia datata dei file cambiati.
- Rimuovi solo i dati di test identificati dal LEGGIMI.
- Non eliminare fogli, database, CRM, board o cartelle preesistenti.

## Schede e pacchetti del kit

- [Board task](../../catalogo/canali/canali-board-task.md) · [pacchetto](../../pacchetti/canali-board-task/LEGGIMI.md)
- [Copie datate](../../catalogo/sicurezza/sicurezza-copie-datate.md) · [pacchetto](../../pacchetti/sicurezza-copie-datate/LEGGIMI.md)
- [Registro modifiche](../../catalogo/sicurezza/sicurezza-registro-modifiche.md) · [pacchetto](../../pacchetti/sicurezza-registro-modifiche/LEGGIMI.md)
