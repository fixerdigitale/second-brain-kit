import json

from conftest import PACCHETTI, esegui


SCRIPT = PACCHETTI / "hook-piu-temi-un-elenco" / "piu_temi.py"


def test_messaggio_lungo_con_piu_temi_aggiunge_elenco():
    testo = ("Vorrei sistemare il riepilogo della settimana con date chiare e una conclusione breve. " * 3
             + "Poi un'altra cosa: controlla anche che la versione inglese abbia gli stessi punti e non perda le date.")
    r = esegui(SCRIPT, stdin=json.dumps({"prompt": testo}))
    assert r.returncode == 0
    assert "Ho capito" in json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]


def test_messaggio_corto_non_attiva_hook():
    r = esegui(SCRIPT, stdin=json.dumps({"prompt": "Poi controlla il titolo."}))
    assert r.returncode == 0 and r.stdout == ""
