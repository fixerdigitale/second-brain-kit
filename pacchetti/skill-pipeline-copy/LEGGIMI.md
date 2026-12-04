# Pipeline copy

**Cosa fa.** `pipeline-copy` tiene separati brief, bozza, filtro per il mercato italiano e pulizia dei tic da testo AI. Non include skill di terzi e non cambia un copy già approvato.

**Richiede.** Claude Code. Per il filtro italiano affianca il pacchetto `pacchetti/skill-copy-italiano/`. Per la bozza puoi usare una skill che hai già oppure installarne una dalla fonte, dopo averla controllata. Esempi: https://github.com/alexsmedile/hormozi-skills e https://github.com/rowantonkin-ai/copy-skills. Per la pulizia dell'italiano: https://github.com/mario-montanari/italiano-scrittura-anti-ai. Le licenze e il codice vanno verificati nella versione che installi.

**Dove si copia.** Copia `pipeline-copy/` in `~/.claude/skills/pipeline-copy/`.

**Come si prova.** Prepara un brief con pubblico, azione e due prove vere. Aggiungi un paragrafo segnato «copy approvato». Chiedi una landing con la pipeline. La consegna deve lasciare intatto quel paragrafo, distinguere le prove dai segnaposto e dichiarare quale filtro ha applicato.

**Come si toglie.** Cancella `~/.claude/skills/pipeline-copy/`. Le altre skill di copy restano installate.

**Attenzione.** Se il copy arriva dal cliente, si cambiano solo link e segnaposto richiesti. Un dettaglio plausibile ma non presente nel brief resta un segnaposto o una domanda.

## English

`pipeline-copy` separates the brief, draft, Italian-market filter and AI-writing-tic check. Copy it into `~/.claude/skills/pipeline-copy/`. It does not bundle third-party skills: use one you already trust or install one from its source after checking code and licence. Client-approved copy stays locked; only requested links and placeholders may change.
