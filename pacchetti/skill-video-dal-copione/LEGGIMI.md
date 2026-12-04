# Video dal copione

**Cosa fa.** `video-director` trasforma un'idea o un copione in un trattamento, una timeline verificabile, fotogrammi di prova, un render e un rapporto di controllo. La skill include modelli per brief, suono e qualità. `check_timeline.py` controlla il piano. `qa_video.py` usa ffmpeg e ffprobe locali per controllare formato, durata e fotogrammi campione.

Per una storia illustrata uso anche questa sequenza: **audio → trascrizione con tempi → storyboard → disegni → montaggio**. I tempi della trascrizione guidano ciò che appare. Le pause vere dell'audio guidano i tagli. Prima approvo storyboard e stile, poi produco tutti i disegni.

**Richiede.** Python 3. Per i controlli del render: `ffmpeg` e `ffprobe` nel PATH. Il motore di render è una scelta separata.

**Costi.** 0 € in più se usi solo strumenti locali e abbonamenti che hai già. Possono costare musica, voci, immagini, video generativi o altri servizi esterni: scrivi il tetto prima di usarli.

**HyperFrames, facoltativo.** Non è copiato qui. È un progetto di terzi con licenza Apache 2.0: https://github.com/heygen-com/hyperframes. Prima di installarlo leggi `LICENSE`, `package.json`, gli script di installazione e il lockfile; controlla che la fonte sia quella ufficiale e che non chieda chiavi o permessi inattesi. Poi segui il README della versione scelta. Se non passa il controllo, usa HTML locale con cattura via browser e ffmpeg, oppure Remotion.

**Dove si copia.** Copia `video-director/` in `~/.claude/skills/video-director/`.

**Come si prova.** Esegui `python3 video-director/scripts/check_timeline.py --help` e `python3 video-director/scripts/qa_video.py --help`. Poi prepara un `timeline.json` dal modello in `references/briefs.md`: il primo controllo deve uscire con codice 0. Su un piccolo MP4 locale, `qa_video.py video.mp4 --out qa` deve creare `report.txt` e alcuni fotogrammi.

**Come si toglie.** Cancella `~/.claude/skills/video-director/`. I progetti video e i render restano dove li hai creati. Se avevi installato HyperFrames, rimuovilo con il gestore usato per installarlo.

**Attenzione.** Non inventare numeri, interfacce o testimonianze. I file in `references/sources.md` spiegano l'origine delle idee: il testo della skill è una sintesi originale e parafrasata; nessun file dei repository citati è incluso nel pacchetto.

## English

`video-director` turns an idea or script into a treatment, a checked timeline, look-proof frames, a render and an honest QA report. Copy `video-director/` into `~/.claude/skills/video-director/`. Python 3 is enough for the timeline check; render QA also needs local `ffmpeg` and `ffprobe`. An illustrated-story route is audio → timestamped transcript → storyboard → drawings → edit. Extra cost is €0 when you use local tools and subscriptions you already have. HyperFrames is optional, not bundled, and must be inspected and installed from its official Apache-2.0 source.
