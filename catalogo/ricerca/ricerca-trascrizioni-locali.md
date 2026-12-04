---
slug: ricerca-trascrizioni-locali
titolo: "Trascrizioni locali: audio e video restano sul PC"
area: ricerca
dove_gira: PC
livello: base
costo: "0 € a consumo; spazio per il modello e tempo del PC"
pacchetto: "pacchetti/ricerca-trascrizioni-locali/"
stato: "lo uso"
---

# Trascrizioni locali: audio e video restano sul PC

**Il problema.** Per rendere ricercabili call, vocali e video mi serviva prima il testo. I servizi a consumo erano comodi, ma aggiungevano una spesa per ogni minuto e un altro posto in cui mandare l'audio.

**Come l'ho risolto.** Uso faster-whisper sul PC. Uno script estrae con ffmpeg un WAV mono a 16 kHz, poi trascrive su CPU con `compute_type=int8`, filtro della voce e lingua impostabile. Se il computer ha abbastanza memoria sceglie `large-v3-turbo`; altrimenti usa `small`. Scrive due file: `.txt` per leggere e cercare, `.srt` con i tempi per video, citazioni e storyboard. Tengo il file originale e posso rifare la trascrizione con un modello diverso.

**Perché così.** Il costo non cresce con i minuti. L'audio non lascia il computer. I tempi restano accanto al testo e possono guidare montaggio e ricerca.

**Quando ti serve.** Se hai call registrate, vocali, lezioni o video e vuoi portarli nel vault, creare sottotitoli o preparare uno storyboard.

**Quando non ti serve.** Se il tuo registratore dà già una trascrizione buona inclusa nel piano, usa quella. Su un PC molto lento una trascrizione lunga può richiedere ore.

**Come prenderlo.** Installa ffmpeg e faster-whisper, poi copia `trascrivi.py`. La regola che seguo è: niente servizi a consumo se il locale basta. Istruzioni: [LEGGIMI del pacchetto](../../pacchetti/ricerca-trascrizioni-locali/LEGGIMI.md).
