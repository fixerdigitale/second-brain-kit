---
componente: "07"
slug: mcp-e-connettori
titolo: "MCP e connettori"
gradino: "4 · Non rifare"
---

# 07 · MCP e connettori

🇬🇧 [English](../en/componenti/07-mcp-e-connettori.md)

**In una riga.** Collega Claude agli strumenti già usati con il minimo accesso necessario,
senza cambiare dove vivono i dati.

## A cosa serve

**MCP** è uno standard con cui un programma espone a Claude strumenti e dati.
Un MCP locale gira sul computer; uno remoto gira su un servizio raggiunto via rete.
Un **connettore** è un collegamento autorizzato dell'account a un servizio.
Ogni collegamento amplia ciò che Claude vede o fa: si parte dalla sola lettura.

## Segni che ce l'hai

Segui le [regole ferme di AUDIT.md](../AUDIT.md): non leggere `.mcp.json`, `settings.json`,
`~/.claude.json`, `.env` o credenziali.

- Con il kit: `python3 <repo>/plugin/second-brain/scripts/config_claude.py nomi`.
- Altrimenti `claude mcp list`; riporta solo nome e tipo, mai indirizzi o comandi.
- Su Mac, Linux e Windows chiedi alla persona i connettori dell'account non visibili dal disco.

| Livello | Criterio |
|---|---|
| 0 | nessuno |
| 1 | connettori dell'account Claude e basta |
| 2 | almeno un server MCP aggiunto dalla persona verso uno strumento che usa |
| 3 | 2 più permessi stretti (sola lettura dove basta) e una lista di cosa può fare ciascuno |

## Prerequisiti

- Contesto stabile: [01 · Contesto](01-contesto.md).
- Controlli e copie: [10 · Sicurezza e backup](10-sicurezza-e-backup.md).
- Uno strumento già usato e un'azione concreta da collegare.
- Scansione prima di installare codice di terzi.

## Quando non ti serve

- Non serve un MCP per pochi file locali già accessibili.
- Non serve se `gh` o un altro comando copre già il lavoro con meno permessi.
- Non aggiungere un connettore che chiede più accesso del problema.
- Zapier, Make o n8n restano preferibili per flussi deterministici già affidabili.

## Se usi già…

| Se usi già | Cosa aggiungi | Cosa non tocchi |
|---|---|---|
| Connettori dell'account Claude | Tieni i tuoi; aggiungi un elenco di capacità e limiti | connettori sincronizzati |
| MCP locali | Permessi stretti e una scheda con cosa leggono e scrivono | server e configurazioni |
| MCP remoti | Sola lettura dove basta e revoca documentata | servizio remoto |
| Strumenti a riga di comando, come `gh` | Tieni il tuo se fa già il lavoro con meno accesso | comandi e login |
| Zapier, Make o n8n | Tieni il tuo per i flussi; collega Claude solo se serve una decisione umana | scenari e workflow |
| API dirette | Tieni l'API se è già controllata e registrata | integrazione |
| Niente | Parti dai Passi qui sotto, dal passo 1 | — |

## Passi

**Gradino 1: inventario e permessi.**

1. Esegui il controllo dei soli nomi indicato sopra.
2. Scrivi per ogni collegamento: una capacità, dati letti, scritture e rete.
3. Salva solo su richiesta in `<progetto>/MCP-CAPACITA.md`.
4. Se esiste, crea `MCP-CAPACITA.md.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.

**Variante: ricerca QMD (15-30 minuti più indicizzazione).**

5. Apri il [LEGGIMI di QMD](../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md).
6. Fai il controllo della [scheda di scansione](../../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md).
7. Mostra la voce per `<progetto>/.mcp.json` e le righe per `CLAUDE.md`.
8. Per ogni file esistente crea `nome.bak-AAAAMMGG`, mostra la differenza e aspetta il sì.
9. Installa, collega e prova solo con i comandi del LEGGIMI.

**Variante: MCP o connettore esterno.**

10. Apri la documentazione ufficiale e mostra fonte, capacità, dati e permessi richiesti.
11. Mostra file e voci che nasceranno; oscura i valori segreti.
12. Crea copie datate, mostra differenze e aspetta il sì.
13. Configura prima la sola lettura seguendo la fonte; una scrittura richiede un sì separato.

## Prova

- Chiedi un elemento di test in sola lettura.
- La risposta deve citare la fonte e non modificare lo strumento.
- Il controllo dei nomi deve mostrare solo il nuovo server previsto.
- Una richiesta fuori dai permessi deve essere rifiutata senza effetti.

## Come tornare indietro

- Rimuovi soltanto la voce del server aggiunto o ripristina la copia datata.
- Revoca l'autorizzazione del nuovo connettore, se era stata creata.
- Togli la scheda di capacità solo se la persona non vuole conservarla.
- Dati, CLI, workflow e servizi originali restano invariati.

## Schede e pacchetti del kit

- [Scansione prima di installare](../../catalogo/sicurezza/sicurezza-scan-prima-di-installare.md)
- [Testi esterni senza strumenti](../../catalogo/sicurezza/sicurezza-testi-esterni-senza-strumenti.md)
- [QMD sul PC](../../catalogo/ricerca/ricerca-qmd-sul-pc.md) · [pacchetto](../../pacchetti/ricerca-qmd-sul-pc/LEGGIMI.md)

