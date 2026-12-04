"""Script di sicurezza e skill su file finti, senza rete o servizi esterni."""
import importlib.util
import json
import os
import sys

from conftest import PACCHETTI, env_pulito, esegui


def _modulo(nome, script):
    spec = importlib.util.spec_from_file_location(nome, script)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def test_controlla_aggiornamenti_normale_e_repo_sbagliata(tmp_path, monkeypatch):
    script = PACCHETTI / "sicurezza-aggiornamenti-mensili" / "controlla_aggiornamenti.py"
    modulo = _modulo("aggiornamenti_prova", script)
    note = tmp_path / "controlli"; skill = tmp_path / "skill"; skill.mkdir()
    monkeypatch.setattr(modulo, "CARTELLA_NOTE", note)
    monkeypatch.setattr(modulo, "CARTELLE_SKILL", skill)
    monkeypatch.setattr(modulo, "CARTELLE_EXTRA", [])
    monkeypatch.setattr(modulo, "controlla_npm", lambda: [])
    assert modulo.main() == 0
    assert "Nessuna cartella" in next(note.glob("aggiornamenti-*.md")).read_text(encoding="utf-8")
    righe, cambiata = modulo.controlla_repo(tmp_path / "non-repo")
    assert cambiata is False and "fetch fallito" in "\n".join(righe)


def test_controlli_salute_normale_e_tipo_sconosciuto(tmp_path):
    script = PACCHETTI / "sicurezza-controlli-salute" / "controlli.py"
    recente = tmp_path / "esito.txt"; recente.write_text("ESITO: OK\n", encoding="utf-8")
    config = tmp_path / "controlli.json"
    config.write_text(json.dumps({"file_stato": str(tmp_path / "stato.json"), "controlli": [
        {"nome": "file finto", "tipo": "file_recente", "percorso": str(recente),
         "ore_max": 1, "contiene": "ESITO: OK"},
        {"nome": "comando finto", "tipo": "comando", "comando": [sys.executable, "-c", "pass"]}
    ]}), encoding="utf-8")
    r = esegui(script, "--config", config, "--prova", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0 and "OK    file finto" in r.stdout
    config.write_text(json.dumps({"file_stato": str(tmp_path / "stato.json"), "controlli": [
        {"nome": "sbagliato", "tipo": "inesistente"}]}), encoding="utf-8")
    r = esegui(script, "--config", config, "--prova", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 1 and "tipo sconosciuto" in r.stdout


def test_copia_datata_normale_e_file_mancante(tmp_path):
    script = PACCHETTI / "sicurezza-copie-datate" / "copia_datata.py"
    originale = tmp_path / "config.json"; originale.write_text("{}\n", encoding="utf-8")
    r = esegui(script, originale, "prova", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0
    copia = next(tmp_path.glob("config.json.bak-*-prova"))
    assert copia.read_bytes() == originale.read_bytes()
    assert esegui(script, tmp_path / "manca", cwd=tmp_path).returncode == 2


def test_versioni_locali_normale_e_nome_sconosciuto(tmp_path, monkeypatch, capsys):
    script = PACCHETTI / "sicurezza-versioni-locali" / "versioni_locali.py"
    modulo = _modulo("versioni_locali_prova", script)
    pagine = tmp_path / "pagine"; pagine.mkdir(); (pagine / "index.html").write_text("<h1>Prova</h1>\n")
    monkeypatch.setattr(modulo, "CARTELLE", {"pagine": pagine})
    monkeypatch.setattr(modulo, "CARTELLA_STORIA", tmp_path / "storia")
    monkeypatch.setattr(sys, "argv", ["versioni_locali.py", "prima versione"])
    assert modulo.main() == 0
    assert (tmp_path / "storia/pagine.git").is_dir()
    monkeypatch.setattr(sys, "argv", ["versioni_locali.py", "storia", "sconosciuta", "index.html"])
    assert modulo.main() == 2
    assert "Nome sconosciuto" in capsys.readouterr().out


def test_immagine_con_codex_finto_e_senza_codex(tmp_path):
    script = PACCHETTI / "skill-media" / "immagine.py"
    home = tmp_path / "home"; codex_home = tmp_path / "codex-home"; bin_dir = tmp_path / "bin"; bin_dir.mkdir()
    codex = bin_dir / "codex"
    codice = (
        "#!%s\nimport json, os, pathlib\n"
        "d=pathlib.Path(os.environ['CODEX_HOME'])/'generated_images'/'thread-finto'; d.mkdir(parents=True)\n"
        "(d/'immagine.png').write_bytes(b'PNG-finto')\n"
        "print(json.dumps({'type':'thread.started','thread_id':'thread-finto'}))\n" % sys.executable)
    codex.write_text(codice, encoding="utf-8"); codex.chmod(0o755)
    env = env_pulito(home=home, CODEX_HOME=codex_home)
    env["PATH"] = str(bin_dir)
    out = tmp_path / "uscita.png"
    r = esegui(script, "Immagine finta", "-o", out, env=env, cwd=tmp_path)
    assert r.returncode == 0 and out.read_bytes() == b"PNG-finto"
    vuoto = tmp_path / "vuoto"; vuoto.mkdir(); env["PATH"] = str(vuoto)
    r = esegui(script, "Immagine finta", "-o", out, env=env, cwd=tmp_path)
    assert r.returncode != 0 and "Non trovo il comando codex" in r.stderr


def test_scan_pagine_legali_normale_e_cartella_mancante(tmp_path):
    script = PACCHETTI / "skill-pagine-legali/pagine-legali/scripts/scan.py"
    sito = tmp_path / "sito"; sito.mkdir()
    (sito / "index.html").write_text(
        '<html lang="it"><body><form action="https://moduli.test/invia">'
        '<input type="email" name="email"><button>Invia</button></form></body></html>', encoding="utf-8")
    r = esegui(script, sito, "--json", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0
    dati = json.loads(r.stdout)
    assert dati and "moduli.test" in json.dumps(dati)
    assert esegui(script, tmp_path / "manca", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path).returncode != 0
