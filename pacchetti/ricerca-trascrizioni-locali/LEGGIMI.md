# Trascrizioni locali

**Cosa fa.** `trascrivi.py` estrae da audio o video un WAV mono a 16 kHz con ffmpeg. Poi usa faster-whisper su CPU, `compute_type=int8`, `vad_filter=True` e una lingua scelta da te. Scrive un `.txt` e un `.srt` con i tempi.

**Richiede.** Python 3, ffmpeg nel PATH e faster-whisper: `python -m pip install faster-whisper`. Al primo uso faster-whisper scarica il modello scelto; dopo può lavorare in locale. Serve spazio su disco. `large-v3-turbo` richiede più memoria; `small` è più leggero.

**Dove si copia.** Copia `trascrivi.py` dove tieni gli strumenti, per esempio `~/.claude/strumenti/trascrivi.py`.

**Come si usa.** `python trascrivi.py registrazione.mp4 --lingua it --uscita Trascrizioni`. Con `--modello auto` usa `large-v3-turbo` da circa 16 GB di RAM in su, altrimenti `small`. Puoi scegliere il modello esplicitamente.

**Come si prova.** Esegui `python trascrivi.py --help`. Poi prova un audio breve di cui conosci le parole. Controlla che esistano `.txt` e `.srt`, che i tempi crescano e che il testo non salti le frasi parlate.

**Come si toglie.** Cancella lo script e, se non lo usi altrove, disinstalla faster-whisper. I modelli scaricati stanno nella cache del tuo utente e vanno rimossi separatamente. Le trascrizioni restano.

**Attenzione.** Non serve un servizio a consumo se il locale basta. Chiedi il consenso prima di registrare o trascrivere altre persone. Il file WAV temporaneo viene cancellato a fine lavoro.

## English

`trascrivi.py` extracts mono 16 kHz audio with local ffmpeg and transcribes it with faster-whisper on CPU/int8, voice activity detection and a selectable language. It writes TXT and timestamped SRT. Install faster-whisper, copy the script anywhere and run `python trascrivi.py recording.mp4 --lingua en --uscita Transcripts`. Auto mode uses `large-v3-turbo` on machines with about 16 GB RAM or more and `small` otherwise.
