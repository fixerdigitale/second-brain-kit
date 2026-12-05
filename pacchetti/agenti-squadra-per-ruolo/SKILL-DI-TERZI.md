# Skill di terzi

Queste skill non sono copiate nel pacchetto. Prima di installarle, controlla sorgente, licenza, dipendenze, comandi e accessi richiesti con il metodo di `pacchetti/skill-cerca-strumento/`. Una licenza permissiva non sostituisce il controllo di sicurezza.

| Nome | A cosa serve | Agenti | Fonte originale | Licenza |
|---|---|---|---|---|
| `impeccable` | progettazione e audit di interfacce | Designer frontend, Creativo, Tecnico | https://github.com/pbakaus/impeccable | MIT |
| `design-taste-frontend` | direzione visiva frontend | Designer frontend, Creativo, Tecnico | https://github.com/Leonxlnx/taste-skill | fonte da verificare per la variante installata |
| `gstack-design-review`, `gstack-qa`, `gstack-plan-eng-review` | review di design, QA e piano tecnico | Designer frontend, Creativo, Tecnico | https://github.com/garrytan/gstack | fonte da verificare |
| `animate`, `animation-performance`, `animation-vocabulary`, `emil-design-eng` | motion design e micro-interazioni | Designer frontend, Creativo, Tecnico | fonte da cercare | fonte da cercare |
| `gsap-core`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger` | animazioni web con GSAP | Designer frontend, Tecnico | https://gsap.com/ | licenza GSAP; verificare i plugin scelti |
| `shadcn-ui` | componenti e pattern React | Designer frontend, Tecnico | https://ui.shadcn.com/ | MIT |
| `github` | operazioni GitHub da CLI | Designer frontend, Tecnico, Sistemista | https://cli.github.com/ | MIT |
| `very-long-text-summarization` | sintesi gerarchica di documenti molto lunghi | Assistente, Archivista, Ricercatore | fonte da cercare | fonte da cercare |
| `liaison` | traduce attività multi-agente in aggiornamenti e richieste di decisione | Assistente principale, Curatore dell'ecosistema | fonte da cercare | fonte da cercare |
| `meeting-notes-to-action` | trasforma note di riunione in decisioni e azioni | Curatore dell'ecosistema, PM | https://clawhub.ai/voronindenis5/skills/meeting-notes-to-action | MIT |
| `convert-documents-to-markdown` | converte documenti in Markdown | Assistente, Archivista, Ricercatore, Analista | https://github.com/firecrawl/anydoc | MIT |
| `context-management` | gestisce pressione del contesto e handoff | Assistente principale | https://clawhub.ai/marcus-daemon/context-management | fonte da cercare |
| `copywriting`, `b2b-paid-social`, `boron-letters`, `cashvertising`, `copy-strategist`, `copywriting-awareness`, `dan-kennedy-copy`, `ogilvy-advertising`, `persuasion-principles`, `scientific-advertising` | metodi e controlli di copy | Copywriter di vendita, Copywriter | fonte da cercare per ciascuna variante | fonte da cercare |
| `hormozi-audit-offer`, `hormozi-bonus-stack`, `hormozi-business-model`, `hormozi-dfy-dwy-diy`, `hormozi-effort-reduction`, `hormozi-hooks`, `hormozi-idea-to-product`, `hormozi-landing-page-copy`, `hormozi-market-research`, `hormozi-objection-destroyer`, `hormozi-offer`, `hormozi-offer-angles`, `hormozi-pitch`, `hormozi-pricing-strategy`, `hormozi-productize`, `hormozi-value-accelerator`, `hormozi-value-perception` | framework per offerta e copy | Copywriter di vendita, Copywriter, Marketer | fonte da cercare | fonte da cercare |
| `brand-context`, `brand-guidelines`, `brand-identity`, `brand-strategy`, `brand-voice`, `brand-naming`, `brandkit`, `logo-design` | strategia e sistema di marca | Designer frontend, Copywriter, Creativo | fonte da cercare per ciascuna variante | fonte da cercare |
| `premium-web-ui-designer`, `landing-page-converter`, `landing-page-roast`, `design-critic`, `critique-visual-hierarchy`, `refactoring-ui`, `ui-ux-pro-max`, `hallmark-riferimenti` | progettazione e critica di interfacce | Designer frontend, Creativo, Tecnico | le fonti note sono raccolte in `pacchetti/skill-metodo-design/LEGGIMI.md`; per le altre, fonte da cercare | verificare per ogni fonte |
| `better-colors`, `better-interface`, `better-layout`, `better-typography`, `better-ui`, `apple-design`, `choreograph`, `ponytail`, `ponytail-review` | rifinitura di UI, codice e motion | Designer frontend, Creativo, Tecnico | fonte da cercare | fonte da cercare |
| `stitch-extract-design-md`, `stitch-generate-design`, `stitch-manage-design-system`, `stitch-upload-to-stitch`, `stitch-enhance-prompt`, `stitch-taste-design`, `stitch-design-md` | flussi di design con Stitch | Designer frontend, Creativo | fonte da cercare | fonte da cercare |
| `hyperframes-video` | video generati in codice | Curatore dell'ecosistema, Creativo | https://github.com/heygen-com/hyperframes | Apache-2.0 |
| `clawhub`, `browser-automation`, `node-connect`, `node-inspect-debugger`, `python-debugpy`, `slack`, `spike`, `taskflow`, `taskflow-inbox-triage`, `tmux`, `wiki-maintainer`, `obsidian-vault-maintainer` | strumenti operativi dell'ecosistema | Curatore dell'ecosistema | fonte da cercare per ciascuna variante | fonte da cercare |
| `graphify`, `security-audit`, `security-scanner` | analisi tecnica e sicurezza | Sistemista | fonte da cercare | fonte da cercare |
| `i-have-adhd`, `grilling`, `diagram-maker` | interazione, domande e schemi | Assistente principale, Analista | fonte da cercare | fonte da cercare |

Queste estensioni non sono necessarie per far funzionare il pacchetto base. I nomi uguali possono indicare repository diversi: se la fonte della variante non è documentata qui, non dedurla dal nome. Cercala prima dell'installazione.

## Perché cinque candidate non sono copiate

- `liaison` e `very-long-text-summarization` hanno frontmatter, tassonomie, riferimenti a skill assenti e stile da raccolta pubblica in inglese; la copia locale non conserva autore o origine verificabile, quindi la fonte resta da cercare.
- `meeting-notes-to-action` dichiara autore Denis Voronin e licenza MIT; i metadati locali indicano il pacchetto ClawHub `voronindenis5/meeting-notes-to-action`.
- `convert-documents-to-markdown` dichiara licenza MIT e autore Firecrawl; rimanda al progetto `@firecrawl/anydoc`.
- `context-management` proviene da ClawHub, owner `marcus-daemon`, versione 1.0.0; la licenza non è dichiarata nella copia installata.

Per questo sono documentate qui e non duplicate in `skills/`.
