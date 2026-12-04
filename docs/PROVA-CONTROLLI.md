# Prova dei controlli e degli hook

| Pezzo | Prova in HOME finta | Esito |
|---|---|---|
| `sicurezza-commit-senza-chiavi` | Copiato l'hook, attivato `core.hooksPath`, commit pulito, commit con chiave finta, rimosso `core.hooksPath`. | OK: il pulito passa, la chiave è bloccata senza mostrarla; 18 test verdi. |
| `sicurezza-repo-solo-private` | Messo un `gh` finto nel PATH: un repo ammesso e uno inatteso; giro normale, `--applica` con NO, poi con SI. | OK: nessuna modifica nei primi due giri; modifica solo dopo SI; 1 test verde. |
| `sicurezza-controlli-salute` | Simulata una pagina 200 con script e CSS 200 ma font 404; creato un log vecchio e poi aggiornato. | OK: il font porta il sito in rosso; il log passa da rosso a verde; 2 test verdi. |
| `memoria-contraddizioni-notturne` | HOME con memoria e regola opposte, `claude` finto nel PATH, rapporto e hook SessionStart; poi rimossi i file di stato. | OK: rapporto e avviso creati senza cambiare la memoria; 1 test verde. |
| `hook-piu-temi-un-elenco` | Eseguito come hook su prompt lungo con due temi e prompt corto. | OK: il primo riceve l'elenco, il secondo resta vuoto; 2 test verdi. |
| `hook-a-che-punto` | Hook su «non ho capito, riassumi» con un TASK.md finto, poi su un messaggio normale. | OK: quattro parti e stato presenti; messaggio normale ignorato; 2 test verdi. |
| `hook-domanda-breve` e `hook-stato-a-inizio-sessione` | Domanda inglese, richiesta di stato esclusa; elenco file e limite righe passati da argomento. | OK: instradamento e limite corretti; 2 test verdi. |
| `sicurezza-segreti-file-unico` | Cartella temporanea con due chiavi finte e una sola ammessa; poi riga non valida. | OK: passa solo il nome ammesso, nessun valore stampato, riga rifiutata; 2 test verdi. |
| `canali-task-sulla-fonte` | Installazione della skill in HOME temporanea, controllo delle due procedure, delle tre scelte e del sì; poi rimozione. | OK: procedura completa e cartella rimossa; 1 test verde. |
| `skill-come-sta-il-sistema` | Installazione in HOME temporanea, controllo delle sei aree, di prova/data e di «non c'è»; poi rimozione. | OK: metodo completo, assente distinto dal rosso, cartella rimossa; 1 test verde. |

Tutte le 11 cartelle di pacchetto toccate da questi dieci pezzi vengono inoltre copiate e rimosse una per una in una HOME finta dal test `test_installazione_controlli.py`.
