import json
import os
import importlib.util

from conftest import PACCHETTI, env_pulito, esegui, solo_posix


PACCHETTO = PACCHETTI / "memoria-contraddizioni-notturne"


@solo_posix
def test_claude_finto_scrive_rapporto_e_hook_mostra_massimo_cinque(tmp_path):
    home = tmp_path / "home"
    memoria = home / ".claude/projects/progetto/memory"
    memoria.mkdir(parents=True)
    (memoria / "vecchia.md").write_text("Usa sempre il servizio remoto.", encoding="utf-8")
    claude_md = home / "CLAUDE.md"
    claude_md.write_text("Usa solo il programma locale.", encoding="utf-8")
    indice = home / "MEMORY.md"
    indice.write_text("## Regole d'oro\nNiente servizi remoti.\n", encoding="utf-8")
    binario = tmp_path / "bin"
    binario.mkdir()
    finto = binario / "claude"
    risposta = {"contraddizioni": [{"file": "vecchia.md", "memoria_dice": "servizio remoto",
                "regola_dice": "solo locale", "gravita": "alta", "correzione": "Aggiorna la memoria."}]}
    finto.write_text("#!/bin/sh\ncat >/dev/null\nprintf '%s' '" + json.dumps(risposta) + "'\n", encoding="utf-8")
    os.chmod(finto, 0o755)
    stato = home / ".controllo-contraddizioni"
    env = env_pulito(home=home, PATH=str(binario) + os.pathsep + os.environ.get("PATH", ""))
    r = esegui(PACCHETTO / "contraddizioni.py", "--memoria", memoria, "--claude-md", claude_md,
               "--indice", indice, "--stato", stato, env=env)
    assert r.returncode == 1, r.stderr
    assert "vecchia.md" in (stato / "ultimo.md").read_text(encoding="utf-8")
    assert (memoria / "vecchia.md").read_text(encoding="utf-8") == "Usa sempre il servizio remoto."
    hook = esegui(PACCHETTO / "contraddizioni_sessione.py", "--aperte", stato / "aperte.json",
                  env=env, stdin="{}")
    dati = json.loads(hook.stdout)
    assert "vecchia.md" in dati["hookSpecificOutput"]["additionalContext"]
    for p in stato.iterdir():
        p.unlink()
    stato.rmdir()


def test_file_di_memoria_cancellato_sparisce_dalle_aperte(tmp_path):
    memoria = tmp_path / "memory"; memoria.mkdir()
    regole = tmp_path / "CLAUDE.md"; regole.write_text("# Regole\n", encoding="utf-8")
    stato = tmp_path / "stato"; stato.mkdir()
    (stato / "stato.json").write_text(json.dumps({"ultimo": 0, "hash_regole": "altro", "coda": ["cancellato.md"]}), encoding="utf-8")
    (stato / "aperte.json").write_text(json.dumps([{"file": "cancellato.md", "memoria_dice": "vecchio"}]), encoding="utf-8")
    claude = tmp_path / "claude"
    claude.write_text("#!/bin/sh\necho '{\"contraddizioni\":[]}'\n", encoding="utf-8")
    claude.chmod(0o755)
    r = esegui(PACCHETTO / "contraddizioni.py", "--memoria", memoria, "--claude-md", regole,
               "--stato", stato, "--claude", claude)
    assert r.returncode == 0
    assert json.loads((stato / "aperte.json").read_text(encoding="utf-8")) == []


def test_comando_claude_risolto_e_subprocess_utf8(monkeypatch):
    script = PACCHETTO / "contraddizioni.py"
    spec = importlib.util.spec_from_file_location("contraddizioni_comando", script)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    visto = {}
    monkeypatch.setattr(modulo.shutil, "which", lambda comando: "/finto/claude.cmd")
    def run(args, **kwargs):
        visto.update({"args": args, **kwargs})
        return type("R", (), {"returncode": 0, "stdout": '{"contraddizioni":[]}', "stderr": ""})()
    monkeypatch.setattr(modulo.subprocess, "run", run)
    assert modulo.risposta_claude("attività 🚀", "claude") == []
    assert visto["args"][0] == "/finto/claude.cmd"
    assert visto["encoding"] == "utf-8" and visto["errors"] == "replace"


def test_hook_contraddizioni_utf8_con_stdio_cp1252(tmp_path):
    aperte = tmp_path / "aperte.json"
    aperte.write_text(json.dumps([{"file": "attività.md", "memoria_dice": "pronta 🚀", "regola_dice": "verifica"}], ensure_ascii=False), encoding="utf-8")
    env = env_pulito(PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    r = esegui(PACCHETTO / "contraddizioni_sessione.py", "--aperte", aperte, env=env, stdin="{}")
    assert r.returncode == 0 and "attività.md" in r.stdout and "🚀" in r.stdout


@solo_posix
def test_aperte_confronta_il_nome_del_file_anche_senza_md_e_tiene_le_voci_senza_file(tmp_path):
    memoria = tmp_path / "memory"; memoria.mkdir()
    (memoria / "a.md").write_text("uno\n", encoding="utf-8")
    (memoria / "b.md").write_text("due\n", encoding="utf-8")
    regole = tmp_path / "CLAUDE.md"; regole.write_text("# Regole\n", encoding="utf-8")
    stato = tmp_path / "stato"; stato.mkdir()
    (stato / "aperte.json").write_text(json.dumps([
        {"file": "memory/b", "memoria_dice": "resta, b esiste"},
        {"file": "/vecchio/percorso/cancellato", "memoria_dice": "sparisce"},
        {"memoria_dice": "senza file, resta"}]), encoding="utf-8")
    claude = tmp_path / "claude"
    claude.write_text("#!/bin/sh\necho '{\"contraddizioni\":[]}'\n", encoding="utf-8")
    claude.chmod(0o755)
    r = esegui(PACCHETTO / "contraddizioni.py", "--memoria", memoria, "--claude-md", regole,
               "--stato", stato, "--claude", claude, "--max-caratteri", "1")
    assert r.returncode == 0, r.stderr
    dette = [x["memoria_dice"] for x in json.loads((stato / "aperte.json").read_text(encoding="utf-8"))]
    assert dette == ["resta, b esiste", "senza file, resta"]
