---
name: come-sta-il-sistema
description: Controllo in sola lettura degli esiti installati dal Second Brain Kit, con verde, giallo, rosso, prova e data.
---

# Come sta il sistema

Rispondi in sola lettura. Non avviare backup, ripristini, aggiornamenti o correzioni. Non trasformare un controllo assente in un guasto.

## Fonti

Leggi `fonti.json` accanto a questa skill. Ogni voce può indicare un file di esito o un comando esplicitamente in sola lettura. Espandi `~`. Se la voce manca, il percorso non esiste o il pacchetto non è installato, segna **non c'è**.

Controlla queste sei aree:

1. **Salute:** stato o registro di `sicurezza-controlli-salute`. Riporta quanti controlli sono rotti.
2. **Backup e prova di ripristino:** ultimo esito del backup e data dell'ultima prova reale. Sono due prove separate nella stessa riga.
3. **Contraddizioni:** rapporto e `aperte.json` di `memoria-contraddizioni-notturne`.
4. **Aggiornamenti:** ultimo rapporto di `sicurezza-aggiornamenti-mensili`; non installare niente.
5. **Versioni locali:** ultimo commit o esito di `sicurezza-versioni-locali`; non creare un commit.
6. **Repository privati:** ultimo esito salvato oppure esegui `sicurezza-repo-solo-private` senza `--applica`.

I percorsi di serie degli ultimi tre esiti sono `~/.controllo-aggiornamenti/ultimo.md`, `~/.versioni-locali/ultimo.json` e `~/.repo-solo-private/ultimo.txt`. I rispettivi script accettano `--esito` se voglio spostarli.

## Semaforo

- **verde:** l'ultimo esito è esplicitamente riuscito ed è abbastanza recente per la frequenza dichiarata;
- **giallo:** esito vecchio, incompleto, non verificabile o con un avviso non bloccante;
- **rosso:** l'ultimo esito dichiara un guasto, un controllo rotto o un repository pubblico inatteso;
- **non c'è:** controllo o prova non installati. Non chiamarlo rosso.

## Risposta

Prima una riga: `Sistema: verde / giallo / rosso`, usando il colore peggiore fra i controlli presenti. Poi una tabella con `Controllo | Stato | Prova | Data`. La prova deve essere una frase breve presa dall'esito; la data è quella dell'esito o della modifica del file, con l'origine dichiarata. Chiudi con un solo prossimo passo, rivolto prima ai rossi, poi ai gialli. Se tutto ciò che esiste è verde, dillo in una riga. Non mostrare valori di chiavi né interi file di log.
