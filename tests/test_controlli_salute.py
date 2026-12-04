import importlib.util
import os
import time

from conftest import PACCHETTI


SCRIPT = PACCHETTI / "sicurezza-controlli-salute" / "controlli.py"
SPEC = importlib.util.spec_from_file_location("controlli_salute", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


def test_sito_browser_controlla_script_css_e_font(monkeypatch):
    risposte = {
        "https://sito.invalid/": (200, b'<script src="/app.js"></script><link rel="stylesheet" href="/stile.css">'),
        "https://sito.invalid/app.js": (200, b"ok"),
        "https://sito.invalid/stile.css": (200, b"@font-face{src:url('/font.woff2')}"),
        "https://sito.invalid/font.woff2": (404, b""),
    }
    monkeypatch.setattr(MOD, "leggi_url", lambda u, timeout=20: risposte[u])
    ok, dettaglio = MOD.controllo_sito_browser({"url": "https://sito.invalid/"})
    assert not ok and "font.woff2" in dettaglio and "404" in dettaglio


def test_lavoro_fermo_guarda_la_modifica_del_file(tmp_path):
    esito = tmp_path / "esito.log"
    esito.write_text("ok", encoding="utf-8")
    vecchio = time.time() - 12 * 3600
    os.utime(esito, (vecchio, vecchio))
    ok, dettaglio = MOD.controllo_lavoro_fermo({"percorso": str(esito), "ore_max": 3})
    assert not ok and "nessun aggiornamento" in dettaglio
    os.utime(esito, None)
    assert MOD.controllo_lavoro_fermo({"percorso": str(esito), "ore_max": 3})[0]
