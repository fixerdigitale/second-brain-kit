# Prova dei pacchetti di mestiere

Data: 4 dicembre 2026. Sistema della prova: Linux, Python 3. Ambiente pytest in `<cartella-prove>/.venv`, fuori dal repository.

Per la prova finale ho creato una HOME temporanea con `mktemp -d`. Ho copiato skill, script e modelli nelle stesse posizioni indicate dai LEGGIMI. Alla fine ho tolto l'intera HOME temporanea e verificato che non esistesse più.

## Esiti per pezzo

| Pezzo | Installazione e prova nella HOME finta | Come l'ho tolto | Esito |
|---|---|---|---|
| Deck | Copiati `deck-scaletta/`, modello della scaletta e HTML. Aperto l'HTML locale e catturato a desktop e mobile. Verificati comandi da tastiera presenti e file leggibile senza rete. | Cancellate skill e copie dei due modelli con la HOME temporanea. | OK. Nessuna libreria esterna. |
| Video | Copiato `video-director/`. Eseguiti `check_timeline.py --help` e `qa_video.py --help`. Test con timeline e strumenti finti. Poi generato un MP4 locale 640×360 di 2 secondi con ffmpeg: QA riuscita, rapporto e 3 fotogrammi creati. | Cancellata la skill con la HOME temporanea; prova MP4 rimossa. | OK: 3 test. HyperFrames non installato. |
| Copy | Copiata `pipeline-copy/` e verificata la presenza delle regole che bloccano il copy approvato. | Cancellata la skill con la HOME temporanea. | OK per installazione e contenuto. Nessuna chiamata a un modello. |
| Design | Copiato `modello-brief-design.md`; verificati i due formati dello screenshot, il ritardo di 3,5 secondi e il contrasto 4,5:1. | Cancellato il modello con la HOME temporanea. | OK. Il vecchio pacchetto non esiste più. |
| Delega | Copiata la skill `lavoro-lungo-codex`. Verificati nuova sessione per giro, checklist e regola «piano non verificato». Nelle sessioni Codex disponibili ho trovato `plan_type: "prolite"`; `codex login status` nella shell della prova diceva però `Not logged in`. | Cancellata la skill con la HOME temporanea. | OK per installazione e controllo documentale. Lancio Codex non eseguito. |
| Trascrizioni | Copiato `trascrivi.py` ed eseguito `--help`. Test con `faster_whisper` finto e ffmpeg finto: controllati CPU, int8, VAD, lingua, estrazione mono 16 kHz, TXT e SRT con tempi. | Cancellato lo script con la HOME temporanea. | OK: 3 test. Modello reale non scaricato. |
| Brain di squadra | Copiati CLAUDE condiviso e personale, regole base e checklist. Verificati campo di visibilità, confine personale/condiviso e cinque passi del passaggio. | Cancellati repository e profilo finti con la HOME temporanea. | OK per struttura e contenuto. Il filtro di ricerca dipende dallo strumento scelto dall'azienda. |
| Pannello | Copiato `pannello.py`. Creati TASK, approvazioni, elementi, brief, salute e consumi finti. Generato `pannello.html`, aperto da file locale e catturato a desktop e mobile. Verificato anche che un tag `script` nei file venga mostrato come testo e non eseguito. | Cancellati script, HTML e fonti finte con la HOME temporanea. | OK: 3 test. Nessun server e nessuna rete. |

## Comandi finali

```
python3 plugin/second-brain/scripts/genera_indice_catalogo.py --controlla
<cartella-prove>/.venv/bin/python -m pytest -q
```

Esito: `--controlla` codice 0, 100 schede aggiornate. Pytest: 127 test passati.

## Cosa non è verificato

- Un render con HyperFrames: il progetto di terzi non è incluso né installato.
- Una trascrizione con un modello faster-whisper reale: il test richiesto usa un modulo finto e non scarica modelli.
- Un giro Codex con l'abbonamento dalla shell corrente: il login non era attivo. Il campo `plan_type` è stato osservato nei file di sessione, ma non è un'interfaccia pubblica documentata.
- Il filtro per persona del brain condiviso: il pacchetto definisce il campo e la regola, mentre l'applicazione dipende dal motore di ricerca scelto.
