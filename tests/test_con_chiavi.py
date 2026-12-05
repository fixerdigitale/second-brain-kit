import sys

import importlib.util
import pytest

from conftest import PACCHETTI, env_pulito, esegui, solo_posix


SCRIPT = PACCHETTI / "sicurezza-segreti-file-unico" / "con_chiavi.py"


def test_passa_solo_nomi_ammessi_senza_stampare_valori(tmp_path):
    env_file = tmp_path / "chiavi.env"
    valore = "ValoreFinto987654321"
    env_file.write_text("SERVIZIO_CHIAVE=" + valore + "\nALTRA_CHIAVE=NonPassare987654\n", encoding="utf-8")
    nomi = tmp_path / "nomi.txt"
    nomi.write_text("SERVIZIO_CHIAVE\n", encoding="utf-8")
    figlio = tmp_path / "figlio.py"
    figlio.write_text("import os; print('SI' if 'SERVIZIO_CHIAVE' in os.environ else 'NO'); print('SI' if 'ALTRA_CHIAVE' not in os.environ else 'NO')", encoding="utf-8")
    r = esegui(SCRIPT, "--env", env_file, "--nomi", nomi, "--", sys.executable, figlio,
               env=env_pulito())
    assert r.returncode == 0 and r.stdout.splitlines() == ["SI", "SI"]
    assert valore not in r.stdout + r.stderr


def test_rifiuta_riga_che_non_e_nome_valore(tmp_path):
    env_file = tmp_path / "chiavi.env"
    env_file.write_text("comando da non eseguire\n", encoding="utf-8")
    nomi = tmp_path / "nomi.txt"
    nomi.write_text("SERVIZIO_CHIAVE\n", encoding="utf-8")
    r = esegui(SCRIPT, "--env", env_file, "--nomi", nomi, "--", sys.executable, "-c", "print('PARTITO')")
    assert r.returncode == 2 and "PARTITO" not in r.stdout


def test_bom_export_commenti_e_cancelletto_tra_virgolette(tmp_path):
    spec = importlib.util.spec_from_file_location("con_chiavi_test", SCRIPT)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    env_file = tmp_path / "chiavi.env"
    env_file.write_text('\ufeffexport PRIMA=valore123 # nota\nSECONDA="valore # conservato"\n', encoding="utf-8")
    assert modulo.leggi_env(env_file, {"PRIMA", "SECONDA"}) == {
        "PRIMA": "valore123", "SECONDA": "valore # conservato"}


@pytest.mark.parametrize("nome", ["NODE_OPTIONS", "BASH_ENV", "PERL5OPT", "RUBYOPT", "JAVA_TOOL_OPTIONS"])
def test_rifiuta_variabili_che_possono_iniettare_codice(tmp_path, nome):
    spec = importlib.util.spec_from_file_location("con_chiavi_vietati_" + nome, SCRIPT)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    p = tmp_path / "nomi.txt"; p.write_text(nome + "\n", encoding="utf-8")
    with pytest.raises(ValueError):
        modulo.leggi_nomi(p)


def test_su_windows_restituisce_il_codice_del_figlio(monkeypatch):
    spec = importlib.util.spec_from_file_location("con_chiavi_windows", SCRIPT)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    monkeypatch.setattr(modulo, "WINDOWS", True, raising=False)
    monkeypatch.setattr(modulo.subprocess, "run", lambda *a, **k: type("R", (), {"returncode": 7})())
    assert modulo.esegui_comando(["programma"], {}) == 7


def _carica(nome):
    spec = importlib.util.spec_from_file_location(nome, SCRIPT)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    return modulo


def test_valore_tra_virgolette_seguito_da_commento(tmp_path):
    modulo = _carica("con_chiavi_commento")
    env_file = tmp_path / "chiavi.env"
    env_file.write_text('BB="x # y" # com\nDD=\'q\' # c\nEE="solo"\n', encoding="utf-8")
    assert modulo.leggi_env(env_file, {"BB", "DD", "EE"}) == {"BB": "x # y", "DD": "q", "EE": "solo"}


def test_su_windows_risolve_il_comando_con_which(monkeypatch):
    modulo = _carica("con_chiavi_which")
    monkeypatch.setattr(modulo, "WINDOWS", True, raising=False)
    visto = {}
    monkeypatch.setattr(modulo.shutil, "which", lambda c, path=None: "C:\\bin\\npx.cmd")
    def run(comando, **k):
        visto["comando"] = comando
        return type("R", (), {"returncode": 0})()
    monkeypatch.setattr(modulo.subprocess, "run", run)
    assert modulo.esegui_comando(["npx", "-v"], {"PATH": "x"}) == 0
    assert visto["comando"] == ["C:\\bin\\npx.cmd", "-v"]


@solo_posix
def test_comando_non_eseguibile_da_126_senza_traceback(tmp_path):
    env_file = tmp_path / "chiavi.env"; env_file.write_text("A=1\n", encoding="utf-8")
    nomi = tmp_path / "nomi.txt"; nomi.write_text("A\n", encoding="utf-8")
    non_eseguibile = tmp_path / "non-eseguibile.sh"
    non_eseguibile.write_text("#!/bin/sh\necho ciao\n", encoding="utf-8")
    non_eseguibile.chmod(0o644)
    r = esegui(SCRIPT, "--env", env_file, "--nomi", nomi, "--", non_eseguibile)
    assert r.returncode == 126
    assert "permesso negato" in r.stderr and "Traceback" not in r.stderr
