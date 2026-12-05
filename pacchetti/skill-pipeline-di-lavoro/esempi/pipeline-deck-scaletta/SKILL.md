---
name: pipeline-deck-scaletta
description: >
  Un deck (presentazione, lezione, recap di un incontro) fatto partendo dalle fonti e da una scaletta
  di soli titoli approvata dalla persona, prima di qualsiasi grafica. Usala quando chiedono «fammi un
  deck», «le slide per…», «una presentazione su…», «il recap dell'incontro».
---

# Deck con la scaletta approvata prima

**Serve a:** un deck che contiene le informazioni giuste, in ordine, senza rifare la grafica tre volte.
**Parte quando:** arriva una richiesta di slide, con o senza materiale.
**Fatto quando:** la persona ha il link (o il file) del deck finito, ogni slide ha un titolo che afferma qualcosa e ogni fatto ha una fonte.
**Strumenti e account:** dove vivono le fonti (cartella, trascrizioni, documenti) e lo strumento delle slide scelto dalla persona.

## Passi

1. **Elenco delle fonti** · Claude · lista con percorso o link: trascrizioni intere, documenti, deck già mostrati, cosa resta fuori · controllo: chi usa una trascrizione la legge tutta, non un riassunto
2. **Per chi e per fare cosa** · Claude · una riga: chi guarda il deck, cosa deve saper fare o decidere dopo, cosa sa già · controllo: se non è chiaro, una domanda alla persona
3. **Mappa dei temi** · un sotto-agente per fonte · ogni tema con origine (minuto, pagina), tipo (spiegazione, proposta, decisione, dubbio, passo da fare) e importanza · controllo: i temi importanti hanno tutti una fonte
4. **Scaletta di soli titoli** · Claude · una frase che dice la tesi del deck, poi un titolo per slide, ognuno una frase intera che afferma (mai un'etichetta come «Introduzione»), con la fonte · controllo: un revisore separato legge i titoli in fila e controlla copertura, fatti e ordine
5. **OK della persona sulla scaletta**: i titoli nel testo del messaggio, con le domande aperte numerate. **Niente grafica prima del sì.**
6. **Impaginazione** · chi fa la grafica (Claude o un agente designer) · riceve la scaletta approvata **e le fonti intere**, non un riassunto; i testi si scrivono dalle fonti · controllo: nessun testo inventato
7. **Revisione di contenuto, separata da quella grafica** · un revisore diverso da chi ha impaginato · copertura, ripetizioni, fatti non verificati, ordine; poi tutte le slide guardate a schermo
8. **OK della persona** sul deck finito, prima di mandarlo o mostrarlo fuori
9. Una riga nel registro; ogni correzione della persona va nel passo a cui si riferisce

## Regole di questo lavoro

- Le proposte si scrivono come proposte, i dubbi come domande: mai come fatti.
- Un'idea per slide. Niente slide-divisorio vuote, niente doppioni.
- Il deck già mostrato si usa per i contenuti, non solo per lo stile.

## Cosa fa da solo · cosa chiede · cosa non fa mai

| Da solo | Chiede prima | Mai |
|---|---|---|
| leggere le fonti, mappa, scaletta, revisioni | la scaletta (passo 5), il deck finito (passo 8) | grafica prima del sì sulla scaletta; mandare il deck a terzi |

## Correzioni già entrate

- (esempio) Due deck bocciati perché «non sono state prese le info e sono disordinati»: da qui i passi 1, 4 e 5 obbligatori.

## Quando non usarla

- Per una proposta commerciale con prezzi: ha passi suoi (offerta, condizioni, approvazione dei prezzi).

## Alla fine di ogni giro

```
python3 pipeline/registro_pipeline.py aggiungi ".claude/skills/pipeline-deck-scaletta" --esito corretto --passi 4 --minuti 90 --nota "scaletta: due titoli da riformulare"
```
