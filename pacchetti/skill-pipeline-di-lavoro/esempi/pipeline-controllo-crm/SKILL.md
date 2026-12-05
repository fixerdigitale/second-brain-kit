---
name: pipeline-controllo-crm
description: >
  Controllo del CRM ogni mattina, in sola lettura: contatti nuovi senza un responsabile, contatti
  fermi da troppi giorni, appuntamenti senza esito. Prepara un avviso corto, non cambia niente nel
  CRM. Usala quando si parla del «controllo del CRM», dei «contatti fermi» o alle 8 di ogni giorno lavorativo.
---

# Controllo del CRM (sola lettura)

**Serve a:** sapere ogni mattina, in un messaggio di 5 righe, quali contatti rischiano di perdersi.
**Parte quando:** ogni giorno lavorativo alle 8, oppure quando la persona lo chiede.
**Fatto quando:** l'avviso è pronto nel canale scelto (o nel file `avvisi/AAAA-MM-GG.md`), con i numeri e i link ai contatti.
**Strumenti e account:** il CRM con un accesso **in sola lettura** (una chiave o un utente che non può modificare). Il nome dell'account è scritto nella nota del cliente; la chiave sta nel file dei segreti, mai qui.

## Passi

1. Leggere dal CRM i contatti creati o cambiati negli ultimi 7 giorni · agente o Claude · tabella con nome, data, responsabile, ultima attività · controllo: il totale coincide con il contatore del CRM
2. Trovare i tre casi: (a) contatti nuovi da più di 24 ore senza responsabile; (b) contatti senza attività da più di 5 giorni; (c) appuntamenti passati senza esito · agente · tre elenchi · controllo: ogni contatto ha il link e la data che lo fa rientrare nel caso
3. Scrivere l'avviso: in testa i numeri («3 senza responsabile, 7 fermi, 2 appuntamenti senza esito»), poi al massimo 5 contatti per caso, i più vecchi prima · agente · testo di 5-15 righe · controllo: nessun dato personale oltre al nome e al link
4. **OK della persona** sull'avviso, solo nelle prime due settimane: poi, se il registro mostra 5 giri di fila senza correzioni, si può proporre di mandarlo da solo nel canale interno
5. Mandare l'avviso nel canale **interno** scelto · agente · messaggio · controllo: il canale è quello interno, non uno con clienti
6. Una riga nel registro

## Regole di questo lavoro

- **Sola lettura**: l'agente non assegna, non sposta, non scrive note, non cambia stati. Se vede un errore, lo scrive nell'avviso.
- Mai messaggi ai contatti, mai email, mai esportazioni del CRM fuori dal sistema.
- Se il CRM non risponde o il totale non coincide: niente avviso con numeri sbagliati. Avviso «controllo non riuscito» con il motivo.

## Regole per un cliente (esempio)

- Cliente con venditori a turni: il caso (b) conta solo i giorni lavorativi.

## Cosa fa da solo · cosa chiede · cosa non fa mai

| Da solo | Chiede prima | Mai |
|---|---|---|
| leggere il CRM, contare, preparare l'avviso | mandare l'avviso nelle prime due settimane; cambiare le soglie (24 ore, 5 giorni) | scrivere nel CRM, scrivere ai contatti, mandare dati fuori |

## Correzioni già entrate

- (esempio) 12/11: gli appuntamenti cancellati non sono «senza esito» → escluderli al passo 2.

## Quando non usarla

- Per pulire o riassegnare i contatti: è un altro lavoro, con scritture nel CRM e un ok per ogni modifica.

## Alla fine di ogni giro

```
python3 pipeline/registro_pipeline.py aggiungi ".claude/skills/pipeline-controllo-crm" --esito ok --minuti 4
```
