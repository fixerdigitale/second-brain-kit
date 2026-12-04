# Prova dei controlli e degli hook

| Pezzo | Prova in HOME finta | Esito |
|---|---|---|
| `sicurezza-commit-senza-chiavi` | Copiato l'hook, attivato `core.hooksPath`, commit pulito, commit con chiave finta, rimosso `core.hooksPath`. | OK: il pulito passa, la chiave è bloccata senza mostrarla; 18 test verdi. |
