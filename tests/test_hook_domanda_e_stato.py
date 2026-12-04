import json

from conftest import PACCHETTI, esegui


DOMANDA = PACCHETTI / "hook-domanda-breve" / "domanda_breve.py"
STATO = PACCHETTI / "hook-stato-a-inizio-sessione" / "stato_inizio.py"


def test_domanda_breve_inglese_e_stato_escluso():
    breve = esegui(DOMANDA, stdin=json.dumps({"prompt": "How does the backup work?"}))
    assert "DOMANDA BREVE" in json.loads(breve.stdout)["hookSpecificOutput"]["additionalContext"]
    riepilogo = esegui(DOMANDA, stdin=json.dumps({"prompt": "Where are we?"}))
    assert riepilogo.stdout == ""


def test_stato_usa_elenco_e_limite_passati(tmp_path):
    stato = tmp_path / "STATO.md"
    stato.write_text("prima\nseconda\nterza\n", encoding="utf-8")
    elenco = tmp_path / "file.txt"
    elenco.write_text(str(stato) + "\n", encoding="utf-8")
    r = esegui(STATO, "--elenco", elenco, "--righe", "2", stdin="{}")
    contesto = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "prima" in contesto and "seconda" in contesto and "terza" not in contesto
