---
name: commenti-doc
description: Legge, crea, risponde e chiude commenti Google Docs agganciati a frasi precise, con prova a secco e controlli prima di menzionare o condividere.
---

# Commenti Google Docs

> È la procedura completa usata da chi ha scritto il kit. Lo script portabile è in `scripts/commenti-doc.py`.

## Requisiti

- Python 3 e il comando `gog` v0.35 o successivo.
- Un account Google già autenticato in `gog`.
- Variabili `GOOGLE_DOCS_ACCOUNT` e `GOG_KEYRING_PASSWORD`.
- Permesso esplicito prima di condividere il documento o notificare altre persone.

`<doc>` può essere l'ID o l'URL del documento.

## Comandi

```bash
python3 scripts/commenti-doc.py leggi <doc>
python3 scripts/commenti-doc.py commenta <doc> --frase "testo esatto" --nota "commento"
python3 scripts/commenti-doc.py lotto <doc> commenti.json --prova
python3 scripts/commenti-doc.py rispondi <doc> <commentId> --testo "risposta"
python3 scripts/commenti-doc.py chiudi <doc> <commentId>
```

Per più commenti usa un solo file JSON:

```json
[{"frase":"testo esatto","nota":"commento","occorrenza":2,"tab":"t.0"}]
```

## Regole

1. Esegui sempre `leggi` prima di commentare: copia la frase dall'output.
2. Se una frase ricorre più volte, usa `--occorrenza`; non scegliere a caso.
3. Per frasi lunghe, ambigue o più di tre commenti, esegui prima `--prova`.
4. Un commento contiene una sola idea e resta sotto 2048 caratteri.
5. Menzioni e assegnazioni inviano notifiche: usale solo se richieste.
6. `--condividi` cambia i permessi del documento: serve approvazione esplicita.
7. Rispondi al commento corretto e chiudilo soltanto quando il punto è risolto.
8. Non cancellare commenti altrui e non cambiare account per aggirare un errore.
9. Nei test usa documenti e commenti riconoscibili come `TEST`.
10. Non scrivere credenziali nei file JSON o nei commenti.

## Consegna

Per ogni operazione riporta frase, commentId, link, account usato ed esito. Se l'accesso manca o `gog` fallisce, fermati e dichiara il blocco.
