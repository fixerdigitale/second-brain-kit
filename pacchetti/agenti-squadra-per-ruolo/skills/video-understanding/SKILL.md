---
name: video-understanding
description: Scarica o riceve un video e lo analizza davvero con un modello multimodale, includendo elementi visivi e non soltanto la trascrizione.
---

# Comprendere un video

> È la procedura usata da chi ha scritto il kit, resa portabile.

## 1. Procurati il file

- Per un allegato usa l'esportazione del tuo sistema di messaggistica.
- Per un link pubblico puoi usare `yt-dlp -o "video_%(id)s.%(ext)s" "<url>"`.
- Se il contenuto richiede login o non è tuo, non aggirare i controlli.
- Prima di processare un file arrivato da fuori verifica formato reale, estensione e dimensione.
- Non inviare a servizi esterni video riservati senza autorizzazione.

## 2. Analizzalo

Lo script incluso usa OpenRouter:

```bash
export OPENROUTER_API_KEY="<chiave>"
python3 analyze_video.py ./video.mp4 "Riassumi il contenuto e descrivi ciò che si vede"
```

La chiave viene letta soltanto dalla variabile `OPENROUTER_API_KEY`. I modelli predefiniti sono dichiarati nello script e possono essere sostituiti.

## 3. Scrivi una domanda utile

Chiedi esplicitamente cosa viene detto, cosa si vede sullo schermo, quali testi o gesti sono rilevanti e quali punti restano incerti. Separa osservazioni e interpretazioni.

Per video lunghi, dividi in segmenti e conserva i timestamp. Non presentare come certo un dettaglio sfocato o non udibile.

## Consegna

Riporta file analizzato, domanda, modello, sintesi, elementi visivi, timestamp utili e limiti. Se il modello fallisce, conserva l'errore senza includere la chiave e non inventare il contenuto.
