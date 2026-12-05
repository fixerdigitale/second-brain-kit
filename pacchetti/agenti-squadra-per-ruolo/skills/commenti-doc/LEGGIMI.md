# commenti-doc

Crea commenti Google Docs agganciati a una frase precisa (richiesta `insertComment` della Docs API), li legge, ci risponde e li chiude.

- Script: `scripts/commenti-doc.py` (Python 3, solo libreria standard)
- Skill per gli agenti: `SKILL.md` in questa cartella
- Dipendenze: `gog` v0.35+ (`gog api call`) con un account Google autenticato. Imposta `GOOGLE_DOCS_ACCOUNT` e `GOG_KEYRING_PASSWORD` nell'ambiente; lo script non legge file di segreti.
- Gli indici dei Docs sono in UTF-16 (emoji contano 2); lo script mappa ogni carattere all'indice vero, anche con più textRun, tabelle e tab figlie. Non cerca in intestazioni, piè di pagina e note a piè di pagina.
- Menzioni/assegnazioni: controlla prima i permessi (`drive.permissions.list`); `--condividi` dà accesso da commentatore senza email.

## Come si prova

Usa un documento creato apposta per la prova e sostituisci `<ID>`.

```bash
python3 scripts/commenti-doc.py leggi <ID>
python3 scripts/commenti-doc.py commenta <ID> --frase "questa parte precisa" --nota "TEST: prova" --prova
```

Per cancellare un commento di prova: `drive.comments.delete` via `gog api call` (lo strumento non lo espone di proposito).
