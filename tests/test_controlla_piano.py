"""controlla_piano.py verifica tutte le schede, le sezioni, i link e i conteggi."""
import json

from conftest import SCRIPTS, esegui


SCRIPT = SCRIPTS / "controlla_piano.py"


def prepara(tmp_path):
    catalogo = tmp_path / "catalogo.json"
    schede = [{"slug": "s%d" % n, "scheda": "catalogo/x/s%d.md" % n,
               "scheda_en": "catalog/x/s%d.md" % n} for n in range(1, 9)]
    catalogo.write_text(json.dumps({"schede": schede}), encoding="utf-8")
    return catalogo


def link(n, percorso=None):
    percorso = percorso or "catalogo/x/s%d.md" % n
    return "[Scheda %d](https://github.com/fixerdigitale/second-brain-kit/blob/main/%s)" % (n, percorso)


def piano_valido():
    return """# Il tuo piano
## Inizia da qui (i primi 3)
### 1. %s
### 2. %s
### 3. %s
## Tutti gli altri miglioramenti adatti a te
### Non perdere
4. %s
## Ce l'hai, migliorabile
- %s: Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.
## Ce l'hai già
- %s: Equivalente. Prova: file:3. Perché: copre lo stesso caso.
## Dove il tuo setup è migliore
- Freno più sicuro. Prova: hook. Perché: blocca prima.
## Da chiarire
- %s
## Non adesso
- %s
**In tutto 8 schede:** 4 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 1 non adesso.
""" % tuple(link(n) for n in range(1, 9))


def test_piano_valido(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    piano.write_text(piano_valido(), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr
    assert "8 schede" in r.stdout


def test_elenca_doppi_mancanti_conteggi_e_link_rotti(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace(link(8), link(1)).replace("4 adatte", "5 adatte")
    testo += "\n- " + link(2, "catalogo/x/non-esiste.md") + "\n"
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 1
    assert "schede mancanti" in r.stderr
    assert "più di una volta" in r.stderr
    assert "non punta" in r.stderr
    assert "conteggio adatte" in r.stderr


def test_rifiuta_confronto_senza_prova_e_perche(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    piano.write_text(piano_valido().replace(
        "Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.",
        "tu hai qualcosa, il kit aggiunge altro"), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 1
    assert "confronto incompleto" in r.stderr


def test_accetta_confronti_in_inglese(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace(
        "Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.",
        "The kit adds a check. Evidence: file:2. Why: it is missing today.").replace(
        "Equivalente. Prova: file:3. Perché: copre lo stesso caso.",
        "Yours is better. Evidence: file:3. Why: it covers one extra case.").replace(
        "## Inizia da qui (i primi 3)", "## Start here (the first 3)").replace(
        "## Tutti gli altri miglioramenti adatti a te", "## All the other improvements").replace(
        "## Ce l'hai, migliorabile", "## You have it, could be better").replace(
        "## Ce l'hai già", "## You already have it").replace(
        "## Da chiarire", "## To clarify").replace(
        "## Non adesso", "## Not now").replace(
        "**In tutto 8 schede:** 4 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 1 non adesso.",
        "**8 cards in all:** 4 fit, 1 could be better, 1 you already have, 1 to clarify, 1 not now.")
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr


def test_controlla_help():
    r = esegui(SCRIPT, "--help")
    assert r.returncode == 0 and "PIANO-UPGRADE" in r.stdout
