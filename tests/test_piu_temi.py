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


def test_non_scatta_su_testo_lungo_a_un_tema_o_log_incollato():
    lungo = "Spiegami con calma questo unico problema. " + "Dettaglio coerente. " * 70
    log = "```\n" + "2026-12-04 10:15:00 INFO attività completata\n" * 30 + "```"
    assert not __import__("runpy").run_path(str(SCRIPT))["ha_piu_temi"](lungo)
    assert not __import__("runpy").run_path(str(SCRIPT))["ha_piu_temi"](log)


def test_scatta_su_due_temi_veri_dettati_a_voce():
    testo = ("Vorrei sistemare il backup perché ieri non è partito e capire come provarlo. "
             "Poi c'è un'altra cosa: il pannello non mostra lo stato aggiornato e vorrei correggerlo.")
    assert __import__("runpy").run_path(str(SCRIPT))["ha_piu_temi"](testo)
