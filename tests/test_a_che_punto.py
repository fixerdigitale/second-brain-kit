import json

from conftest import PACCHETTI, esegui


SCRIPT = PACCHETTI / "hook-a-che-punto" / "a_che_punto.py"


def test_richiesta_stato_usa_quattro_parti_e_file_facoltativo(tmp_path):
    stato = tmp_path / "TASK.md"
    stato.write_text("In corso: prova del pacchetto\n", encoding="utf-8")
    r = esegui(SCRIPT, "--stato", stato, stdin=json.dumps({"prompt": "Non ho capito, riassumi."}))
    contesto = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
    for titolo in ("Cosa è fatto", "Cosa manca", "Prossimo passo", "Cosa serve da te"):
        assert titolo in contesto
    assert "prova del pacchetto" in contesto


def test_messaggio_normale_non_attiva_hook():
    r = esegui(SCRIPT, stdin=json.dumps({"prompt": "Continua il lavoro."}))
    assert r.returncode == 0 and r.stdout == ""
