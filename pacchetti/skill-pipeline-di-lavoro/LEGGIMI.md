# Pipeline di lavoro

**Cosa fa.** Trasforma i lavori che si ripetono in **pipeline**: ricette scritte con passi, chi li fa, controlli e i 2-3 punti dove serve il tuo ok. Ogni pipeline è una **skill** che Claude carica da solo quando quel lavoro arriva, con accanto un **registro** di una riga per giro: dice se la pipeline migliora e quando puoi togliere un controllo. Comincia dalla [guida](GUIDA.md): come è fatto il sistema di chi ha scritto il kit, cosa ha cambiato strada facendo e l'esercizio «la tua prima pipeline».

**Cosa c'è.**
- `GUIDA.md` — la guida: parole, schema brief → lavoro → controllo → ok, regista e specialisti, regola delle tre volte, controlli automatici, esercizio.
- `crea-pipeline/` — la skill che crea le pipeline (sei domande, poi la skill scritta e la prova a secco), con il modello `SKILL-modello.md`, l'indice `INDICE.md` e lo script `registro_pipeline.py`.
- `pipeline-lavoro/SKILL.md` — il regista: a ogni richiesta capisce se è un'informazione o un lavoro, trova la pipeline, la segue, scrive le correzioni nel posto giusto.
- `esempi/pipeline-controllo-crm/` — un agente che legge il CRM ogni mattina in sola lettura e prepara un avviso (con un registro d'esempio).
- `esempi/pipeline-deck-scaletta/` — un deck con la scaletta di soli titoli approvata prima della grafica.

Con il plugin del kit non serve copiare niente: c'è già `/second-brain:crea-pipeline`. Questo pacchetto è per chi lavora senza plugin, o vuole leggere tutto prima.

**Dove si copia.**
1. `crea-pipeline/` in `~/.claude/skills/crea-pipeline/` (con tutti i suoi file).
2. `pipeline-lavoro/` in `~/.claude/skills/pipeline-lavoro/`. Facoltativo, per averlo sempre: nel `CLAUDE.md` della cartella di lavoro una riga «Ogni richiesta nuova passa dalla skill pipeline-lavoro».
3. Nella cartella di lavoro: crea `pipeline/` e copiaci `crea-pipeline/INDICE.md` e `crea-pipeline/registro_pipeline.py` (lo fa anche la skill la prima volta, chiedendo).
4. Gli esempi non si copiano: si leggono. Se uno ti serve, copialo in `<cartella-di-lavoro>/.claude/skills/` e adattalo con `crea-pipeline`.

**Come si prova.**
1. In una sessione nella cartella di lavoro scrivi: «trasforma in pipeline il report che faccio ogni lunedì».
2. Claude deve farti le sei domande (tre per volta, con le sue proposte), mostrarti la skill intera e aspettare il sì prima di scriverla in `.claude/skills/pipeline-<nome>/SKILL.md`.
3. Poi: `python3 pipeline/registro_pipeline.py indice .` deve mostrare la pipeline nuova; `python3 pipeline/registro_pipeline.py aggiungi .claude/skills/pipeline-<nome> --esito ok --minuti 10` scrive la prima riga del registro.
4. Sugli esempi: `python3 crea-pipeline/registro_pipeline.py stato esempi/pipeline-controllo-crm` deve dire «7 giri, 5 ok al primo colpo, 5 ok di fila» e proporre di togliere un punto di controllo.

**Provata dal vivo (dicembre 2026).** Una sessione Claude Code nuova, in una cartella vuota, con solo il plugin: alla richiesta «trasformalo in pipeline» per un report del lunedì ha chiesto prima di creare `pipeline/`, ha fatto le sei domande in due giri da tre con le sue proposte, ha mostrato la skill intera (con il controllo sulla domenica mancante che la persona aveva raccontato) e ha aspettato il sì. Claude Code chiede un permesso a parte per copiare i file del plugin e per scrivere in `.claude/skills/`: è normale, approvalo. In una sessione nuova, «prepara il report del lunedì» ha caricato da sola `pipeline-report-lunedi` e si è fermata al passo dei dati, senza mandare niente.

**Come si toglie.** Cancella `~/.claude/skills/crea-pipeline/`, `~/.claude/skills/pipeline-lavoro/` e la riga nel `CLAUDE.md`. Le pipeline che hai creato restano in `.claude/skills/pipeline-*/` della cartella di lavoro: sono tue, cancellale solo se non le vuoi più.

**Se usavi la versione di prima** (un documento unico `PIPELINE-LAVORO.md` con tutte le pipeline): scrivi «converti le mie pipeline». `crea-pipeline` le trasforma in skill una alla volta, partendo da quella che usi di più, e non cancella il documento. Perché è cambiata: lo racconta la guida, sezione 5.

## English

Turns jobs that repeat into **pipelines**: written recipes with steps, who does them, checks and the 2-3 points where your ok is needed. Each pipeline is a **skill** Claude loads when the job comes up, with a **log** of one line per run that shows whether it improves and when a check can go. Start from [GUIDA.md](GUIDA.md) (English summary at the end).

Contents: `crea-pipeline/` (the skill that creates pipelines: six questions, the written skill, a dry run; plus the template, the index and `registro_pipeline.py`), `pipeline-lavoro/` (the director: information or job, finds and follows the pipeline, files corrections), two examples (a read-only CRM check that prepares an alert; a deck with a titles-only outline approved before any design).

With the kit's plugin you already have `/second-brain:crea-pipeline`. Without it: copy `crea-pipeline/` and `pipeline-lavoro/` into `~/.claude/skills/`, create `pipeline/` in your work folder with `INDICE.md` and `registro_pipeline.py`. Test: ask "turn my Monday report into a pipeline"; Claude must ask the six questions, show the whole skill and wait for your yes. Remove: delete the two skill folders; the pipelines you created stay in your work folder.
