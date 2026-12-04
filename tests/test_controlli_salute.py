import importlib.util
import json
import os
import sys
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


def test_sito_browser_ignora_terze_parti_e_segue_import_css(monkeypatch):
    risposte = {
        "https://sito.invalid/": (200, b'<link rel="stylesheet" href="/base.css"><script src="https://cdn.invalid/app.js"></script>'),
        "https://sito.invalid/base.css": (200, b'@import "tema.css"; .x{mask:url(#icona)}'),
        "https://sito.invalid/tema.css": (200, b'@font-face{src:url("font.woff2")}'),
        "https://sito.invalid/font.woff2": (200, b"font"),
    }
    chiamate = []
    monkeypatch.setattr(MOD, "leggi_url", lambda u, timeout=20: (chiamate.append(u), risposte[u])[1])
    ok, dettaglio = MOD.controllo_sito_browser({"url": "https://sito.invalid/"})
    assert ok, dettaglio
    assert "https://cdn.invalid/app.js" not in chiamate
    assert "https://sito.invalid/tema.css" in chiamate
    assert not any(u.endswith("#icona") for u in chiamate)


def test_un_controllo_rotto_non_ferma_il_giro_e_stato_corrotto_riparte(tmp_path, capsys, monkeypatch):
    stato = tmp_path / "stato.json"
    stato.write_text("{rotto", encoding="utf-8")
    (tmp_path / "x").write_text("esito", encoding="utf-8")
    config = tmp_path / "controlli.json"
    config.write_text(json.dumps({"file_stato": str(stato), "controlli": [
        {"nome": "config incompleta", "tipo": "lavoro_fermo", "percorso": str(tmp_path / "x")},
        {"nome": "continua", "tipo": "comando", "comando": [sys.executable, "-c", "pass"]},
    ]}), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["controlli.py", "--config", str(config)])
    assert MOD.main() == 1
    testo = capsys.readouterr().out
    assert "stato precedente illeggibile" in testo
    assert "errore: KeyError" in testo and "OK    continua" in testo
    salvato = json.loads(stato.read_text(encoding="utf-8"))
    assert set(salvato) == {"config incompleta", "continua"}


def test_controlli_utf8_con_stdio_cp1252(tmp_path):
    from conftest import env_pulito, esegui
    config = tmp_path / "controlli.json"
    config.write_text(json.dumps({"file_stato": str(tmp_path / "stato.json"), "controlli": [
        {"nome": "attività 🚀", "tipo": "comando", "comando": [sys.executable, "-c", "pass"]}
    ]}, ensure_ascii=False), encoding="utf-8")
    env = env_pulito(PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    r = esegui(SCRIPT, "--config", config, "--prova", env=env)
    assert r.returncode == 0 and "attività 🚀" in r.stdout


def test_solo_stesso_dominio_accetta_i_sottodomini_e_non_le_terze_parti(monkeypatch):
    html = (b'<script src="https://cdn.sito.it/a.js"></script><script src="https://static.sito.it/b.js"></script>'
            b'<script src="https://www.sito.it/c.js"></script><script src="https://altro.example/d.js"></script>')
    letti = []
    def finto(u, timeout=20):
        letti.append(u)
        return (200, html) if u == "https://sito.it/" else (200, b"ok")
    monkeypatch.setattr(MOD, "leggi_url", finto)
    ok, _ = MOD.controllo_sito_browser({"url": "https://sito.it/"})
    assert ok
    assert {"https://cdn.sito.it/a.js", "https://static.sito.it/b.js", "https://www.sito.it/c.js"} <= set(letti)
    assert "https://altro.example/d.js" not in letti
    assert MOD.stesso_sito("https://a.example.co.uk/", "https://www.example.co.uk/")
    assert not MOD.stesso_sito("https://a.altro.co.uk/", "https://www.example.co.uk/")


def test_config_illeggibile_o_rotta_da_codice_2_senza_traceback(tmp_path):
    from conftest import esegui, env_pulito
    env = env_pulito(home=tmp_path / "home")
    rotto = tmp_path / "rotto.json"
    rotto.write_text("{non json", encoding="utf-8")
    for config in (rotto, tmp_path / "manca.json"):
        r = esegui(SCRIPT, "--config", config, "--prova", env=env, cwd=tmp_path)
        assert r.returncode == 2 and "Config non utilizzabile" in r.stderr and "Traceback" not in r.stderr
