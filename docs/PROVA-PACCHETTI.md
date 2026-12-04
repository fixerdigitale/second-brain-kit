# Prova dei 64 pacchetti

- **Data:** 4 dicembre 2026
- **Ambiente:** Linux 6.8.0 x86_64; Python 3.12.3; home e cartella di lavoro separate sotto `prove/<pacchetto>/`.
- **Metodo:** installazione e rimozione in 64 ambienti isolati; hook con eventi JSON di Claude Code; script con dati finti; skill e agenti con controllo di frontmatter, file e percorsi; nessuna chiamata a Claude, Codex o alla rete.
- **Esiti della tabella:** 37 PASSA, 8 CORRETTO, 19 PARZIALE, 0 FALLISCE.
- **Pacchetti corretti:** 12 (8 CORRETTO; 4 restano PARZIALE perché una parte richiede un servizio o un sistema non disponibile).
- **Test automatici:** 118 prima della prova; 257 passati nel giro finale.

`PARZIALE` non significa che la parte locale è rotta: significa che installazione, dati finti e rimozione passano, ma resta una prova che richiede un account, la rete, un browser o un altro sistema operativo.

| pacchetto | installa | prova | toglie | esito | cosa hai trovato | cosa hai corretto | cosa resta non verificabile |
|---|---|---|---|---|---|---|---|
| agenti-esecutore-costruttore | OK | OK | OK | PASSA | Due agenti, frontmatter e modelli coerenti. | — | — |
| agenti-lavori-lunghi-codex | OK | OK | OK | PARZIALE | Skill e comando Codex coerenti. | — | Login ChatGPT e `codex exec`. |
| agenti-regia-e-smistamento | OK | OK | OK | PASSA | Due skill presenti e riferimenti coerenti. | — | — |
| agenti-revisore-prima-di-mandare | OK | OK | OK | PASSA | Frontmatter e strumenti validi. | — | Il secondo parere Codex è facoltativo e non provato. |
| agenti-sistemista-settimanale | OK | OK | OK | PARZIALE | Segnaposto sostituibili; istruzioni in sola lettura coerenti. | — | GitHub, Drive, `gh`, `gitleaks` e pianificatori Mac/Windows. |
| automazioni-ok-dal-telefono | OK | OK | OK | PARZIALE | Ciclo file completo: domanda, risposta ignorata, sì, Claude finto, stato. | — | ntfy, app telefono e Claude Code reale. |
| automazioni-pulizia-sessioni-ferme | OK | OK | OK | PARZIALE | Su Linux distingue sessione attiva, vecchia e con tool aperto; chiude solo la vecchia. | — | Mac e Windows con psutil. |
| automazioni-semaforo-consumi | OK | OK | OK | PARZIALE | `--tetto` senza valore causava eccezione. | Ora dà errore d'uso con codice 2; testati registra, semaforo e turno con Claude finto. | Dati reali dei limiti passati da Claude Code e pianificatori Mac/Windows. |
| canali-board-task | OK | OK | OK | CORRETTO | Il LEGGIMI indicava `hook-tempo-per-progetto`, che non esiste. | Corretto in `hook-tempo-per-task`; ciclo task completo provato. | — |
| canali-brief-mattino | OK | OK | OK | PASSA | Skill e percorso di uscita coerenti. | — | Connettore calendario facoltativo. |
| canali-catalogo-elementi | OK | OK | OK | PASSA | Modello e regola presenti; il file può restare come archivio. | — | — |
| canali-drive-cartelle-cliente | OK | OK | OK | PARZIALE | Un nome come `../fuori` poteva creare cartelle fuori dalla radice. | Rifiutati nomi vuoti, `.`/`..` e separatori; testate le cinque cartelle. | Sincronizzazione e sito Google Drive. |
| canali-lavori-in-background | OK | OK | OK | PARZIALE | `--permessi` accettava valori non supportati. | Limitato a `default`, `acceptEdits`, `plan`; provato con Claude finto. | Claude Code reale e notifiche desktop Mac/Windows. |
| canali-lavoro-notte | OK | OK | OK | PARZIALE | Coda e freno per chiave a consumo funzionano su dati finti. | — | Claude Code reale e pianificatori Mac/Windows. |
| canali-pannello-approvazioni | OK | OK | OK | PASSA | Modello e regola coerenti; rimozione completa. | — | — |
| canali-report-pagine | OK | OK | OK | PASSA | Skill, template e segnaposto coerenti. | — | — |
| hook-contesto-avviso-e-compressione | OK | OK | OK | PASSA | Evento UserPromptSubmit e soglie provati con transcript finto. | — | — |
| hook-domanda-breve | OK | OK | OK | PASSA | Domanda breve avvisa; ordine di lavoro non stampa. | — | — |
| hook-guardia-comandi | OK | OK | OK | CORRETTO | La rimozione lasciava script e regole. | LEGGIMI italiano e inglese ora rimuovono entrambi i file. | — |
| hook-guardia-email | OK | OK | OK | PASSA | WebFetch con email finta viene negato; input rotto non blocca. | — | — |
| hook-handoff-prima-compressione | OK | OK | OK | PASSA | PreCompact salva le richieste; SessionStart restituisce il percorso del backup. | — | — |
| hook-smistatore-procedure | OK | OK | OK | CORRETTO | La rimozione lasciava tre file e i segni temporanei. | LEGGIMI ora elenca tutti i file e `claude-smistatore`. | — |
| hook-stato-a-inizio-sessione | OK | OK | OK | PASSA | SessionStart restituisce data e file di stato finto. | — | — |
| hook-statusline-contesto | OK | OK | OK | PASSA | Payload statusLine rende modello, 84k/200k, percentuale e cartella. | — | — |
| hook-suono-fine-lavoro | OK | OK | OK | PARZIALE | Stop e input errato escono 0; su Linux cade sul campanello se manca paplay. | — | Suono e notifica percepibili su Mac e Windows. |
| hook-tempo-per-task | OK | OK | OK | CORRETTO | La rimozione dimenticava `registro_tempo.py`. | LEGGIMI italiano e inglese aggiornati; eventi scrivono task e registro. | — |
| impara-regole-base-uniche | OK | OK | OK | PASSA | Distribuzione, verifica e file fonte mancante provati. | — | — |
| impara-regole-proposte-con-ok | OK | OK | OK | PASSA | Proposta, approvazione, backup e storico provati. | — | — |
| impara-skill-migliorate-dalle-sessioni | OK | OK | OK | PARZIALE | Configurazione locale coerente. | — | Installazione ed esecuzione SkillOpt. |
| memoria-claude-md-a-sezioni | OK | OK | OK | PASSA | Modello copiabile, segnaposto dichiarati e rimozione chiara. | — | — |
| memoria-fatti-da-chat-e-vocali | OK | OK | OK | PASSA | Esportazione chat finta raccolta; nessuna origine dà errore d'uso. | — | Trascrizione faster-whisper facoltativa non provata. |
| memoria-fatti-vs-correzioni | OK | OK | OK | PASSA | Skill con frontmatter e destinazioni coerenti. | — | — |
| memoria-feedback-why-how | OK | OK | OK | PASSA | Modello e percorso memoria coerenti. | — | — |
| memoria-handoff-e-sistema | OK | OK | OK | PASSA | I due modelli si copiano e si rimuovono insieme. | — | — |
| memoria-indice-e-regole-doro | OK | OK | OK | PASSA | Modello MEMORY e tetto delle regole coerenti. | — | — |
| memoria-raccolta-sessioni | OK | OK | OK | PASSA | Sessione JSONL finta raccolta; timestamp e input errato provati. | — | — |
| memoria-revisore-notturno | OK | OK | OK | CORRETTO | La sezione di installazione si chiamava solo «File». | Allineata allo schema «Dove si copia». | — |
| memoria-riordino-handoff | OK | OK | OK | PASSA | HANDOFF grande archiviato, backup creato, righe conservate. | — | — |
| memoria-vault-etichette-alla-nascita | OK | OK | OK | CORRETTO | Una cartella inesistente risultava come vault vuoto riuscito. | Ora esce 2 e dice che il vault non esiste. | — |
| ricerca-archivio-soluzioni | OK | OK | OK | PASSA | Nuova scheda, ricerca e indice provati in archivio finto. | — | — |
| ricerca-call-trascritte | OK | OK | OK | PASSA | VTT finto convertito con data, parlante e testo; origine mancante rifiutata. | — | Connettori call facoltativi non provati. |
| ricerca-inventario-notturno | OK | OK | OK | CORRETTO | Un progetto inesistente veniva creato indirettamente dall'uscita. | Ora rifiuta la cartella mancante; inventario e soli nomi `.env` provati. | — |
| ricerca-qmd-sul-pc | OK | OK | OK | PARZIALE | File MCP e istruzioni coerenti. | — | Installazione, indicizzazione e server MCP QMD. |
| sicurezza-aggiornamenti-mensili | OK | OK | OK | PARZIALE | Nota locale e repository errato provati senza aggiornare. | — | `git fetch`, `npm outdated`, launchd e Utilità di pianificazione. |
| sicurezza-backup-notturno | OK | OK | OK | PARZIALE | Remote locale, chiave finta, zip e rotazione già coperti dai test. | — | GitHub/Drive reali e pianificatori Mac/Windows. |
| sicurezza-classificatore-permessi | OK | OK | OK | PASSA | Regola installabile e rimuovibile senza altri file. | — | — |
| sicurezza-controlli-salute | OK | OK | OK | PARZIALE | File recente, comando e tipo errato provati. | — | URL in rete e notifiche Mac/Windows. |
| sicurezza-copie-datate | OK | OK | OK | PASSA | Copia identica con data; file mancante rifiutato. | — | — |
| sicurezza-niente-password-in-chat | OK | OK | OK | PASSA | Chiavi finte trovate senza stampare valori; copia uguale al plugin. | — | PDF dichiarati non letti dallo script. |
| sicurezza-permessi-deny-ask | OK | OK | OK | PASSA | JSON valido, blocco installabile e rimovibile. | — | — |
| sicurezza-prova-ripristino | OK | OK | OK | PASSA | Checklist copiabile e storico dichiarato. | — | — |
| sicurezza-registro-modifiche | OK | OK | OK | PASSA | Registro e regola coerenti; il registro resta per scelta. | — | — |
| sicurezza-versioni-locali | OK | OK | OK | CORRETTO | `storia`/`recupera` con nome sconosciuto poteva causare KeyError. | Validazione di comando, numero argomenti e nome; commit locale provato. | Pianificatori Mac/Windows non eseguiti. |
| skill-cerca-strumento | OK | OK | OK | PASSA | Skill, archivio valutati e frontmatter coerenti. | — | La ricerca web è parte dell'uso, non dell'installazione. |
| skill-contro-parere | OK | OK | OK | PASSA | Skill e istruzione CLAUDE coerenti. | — | — |
| skill-copy-italiano | OK | OK | OK | PASSA | Nome cartella e frontmatter `copy-italia` coerenti. | — | Skill di copy citate sono facoltative. |
| skill-design-dodici | OK | OK | OK | PARZIALE | Modello locale e riferimenti coerenti. | — | Installazione delle 12 skill esterne. |
| skill-media | OK | OK | OK | PARZIALE | Mancava una sezione esplicita «Dove si copia». | Aggiunto il percorso consigliato; flusso provato con Codex finto. | Codex/ChatGPT reale e servizi media in rete. |
| skill-pagine-legali | OK | OK | OK | PARZIALE | Skill, modelli e scanner provati su HTML finto. | — | Browser/Playwright su un sito reale e revisione professionale. |
| skill-pipeline-di-lavoro | OK | OK | OK | PASSA | Skill e due modelli presenti; segnaposto coerenti. | — | — |
| skill-qa-percorso-utente | OK | OK | OK | PARZIALE | Frontmatter e percorso della procedura coerenti. | — | Browser, screenshot e flusso reale. |
| skill-roadmap-lavoro | OK | OK | OK | PASSA | Skill installabile e rimuovibile; riferimento board esiste. | — | — |
| skill-stile-risposte | OK | OK | OK | PASSA | Blocco CLAUDE presente e rimozione coerente. | — | Skill esterne citate sono facoltative. |
| skill-web-research | OK | OK | OK | PARZIALE | Skill e ordine degli strumenti coerenti. | — | Ricerca, pagine e video in rete. |

## Difetti non corretti

Nessun difetto locale noto è rimasto aperto. Le voci `PARZIALE` sopra richiedono account, rete,
browser, hardware audio o sistemi operativi che questa prova non poteva usare. Non sono state
modificate le copie di `cerca_segreti.py` perché devono restare identiche alla copia nel plugin.

Mac e Windows non sono stati eseguiti. Le istruzioni per launchd, cron, Utilità di pianificazione,
percorsi `%USERPROFILE%` e comandi `schtasks` sono state controllate come testo e percorsi, non avviate.

## Correzioni dopo la revisione

1. Il pre-commit conserva nome ed estensione dei file in stage, mostra solo i riferimenti sicuri dello scanner e ripiega dalle vecchie versioni di gitleaks; prova: `test_hook_senza_gitleaks_blocca_docx_e_nome_pem_in_stage`.
2. Gli hook, i controlli salute, la timeline e il controllo contraddizioni forzano UTF-8; prove: `test_hook_prompt_usa_utf8_anche_con_stdio_cp1252`, `test_stato_inizio_utf8_con_stdio_cp1252`, `test_controlli_utf8_con_stdio_cp1252`, `test_hook_contraddizioni_utf8_con_stdio_cp1252` e `test_timeline_calcola_la_battuta_con_il_denominatore`.
3. I tre hook UserPromptSubmit ignorano argomenti errati senza bloccare il prompt; prova: `test_hook_prompt_ignora_argomenti_sconosciuti`.
4. Ogni controllo salute isola le eccezioni, recupera uno stato corrotto e il controllo browser segue gli import CSS senza dipendere dai CDN esterni; prove: `test_un_controllo_rotto_non_ferma_il_giro_e_stato_corrotto_riparte` e `test_sito_browser_ignora_terze_parti_e_segue_import_css`.
5. La trascrizione conserva tutti i punti del nome e passa a ffmpeg un percorso assoluto; prova: `test_nome_con_punti_non_viene_tagliato_e_nome_con_trattino_e_assoluto`.
6. Il lettore `.env` accetta BOM ed `export`, tratta i commenti senza rompere i valori quotati, vieta le variabili di iniezione e su Windows restituisce il codice del figlio; prove: `test_bom_export_commenti_e_cancelletto_tra_virgolette` e `test_su_windows_restituisce_il_codice_del_figlio`.
7. Aggiornamenti, versioni locali e repository privati scrivono un esito datato nei percorsi letti dalla skill; prove: `test_controlla_aggiornamenti_scrive_esito_leggibile_dalla_skill`, `test_versioni_locali_scrive_esito_e_recupera_byte_identici` e `test_organizzazioni_su_due_pagine_ed_eof_senza_terminale`.
8. L'elenco delle organizzazioni GitHub appiattisce più pagine e l'applicazione senza terminale esce pulita; prova: `test_organizzazioni_su_due_pagine_ed_eof_senza_terminale`.
9. L'hook dei più temi richiede due segnali distinti e ignora testo lungo a un tema e log; prove: `test_non_scatta_su_testo_lungo_a_un_tema_o_log_incollato` e `test_scatta_su_due_temi_veri_dettati_a_voce`.
10. Il pannello limita ogni file a 200 KB e lo esclude se lo scanner o le forme minime trovano una chiave; prove: `test_taglia_file_oltre_200_kb_ed_esclude_forme_di_chiave` e `test_scanner_indicato_decide_se_escludere_senza_stampare_valori`.
11. I cinque dubbi erano veri: 6/8 richiede il denominatore (`test_timeline_calcola_la_battuta_con_il_denominatore`), il recupero conserva byte e separa revisioni che iniziano con `-` (`test_versioni_locali_scrive_esito_e_recupera_byte_identici`, `test_versioni_locali_separa_un_commit_che_inizia_con_trattino`), macOS usa `hw.memsize` (`test_memoria_macos_usa_sysctl_se_sysconf_non_disponibile`), i nomi cartella sono portabili (`test_cartella_cliente_rifiuta_separatori_e_nomi_riservati_windows`) e le contraddizioni cancellate spariscono (`test_file_di_memoria_cancellato_sparisce_dalle_aperte`).
