"""Prove locali degli hook: payload reali di Claude Code, HOME finta, niente rete."""
import json
import shutil

import pytest

from conftest import PACCHETTI, env_pulito, esegui


def _copia_pacchetto(tmp_path, nome):
    sorgente = PACCHETTI / nome
    destinazione = tmp_path / "home" / ".claude" / "hooks"
    destinazione.mkdir(parents=True)
    for file in sorgente.iterdir():
        if file.is_file() and file.name != "LEGGIMI.md" and not file.name.startswith("settings-"):
            shutil.copy2(file, destinazione / file.name)
    return destinazione


def _evento(nome, lavoro, **extra):
    dati = {"hook_event_name": nome, "session_id": "prova", "cwd": str(lavoro),
            "transcript_path": str(lavoro / "sessione.jsonl")}
    dati.update(extra)
    return json.dumps(dati)


def test_avviso_contesto_normale_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-contesto-avviso-e-compressione" / "avviso_contesto.py"
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    (lavoro / "sessione.jsonl").write_text(json.dumps({
        "type": "assistant", "message": {"usage": {"input_tokens": 90,
        "cache_read_input_tokens": 20, "cache_creation_input_tokens": 0}}}) + "\n", encoding="utf-8")
    env = env_pulito(home=tmp_path / "home", AVVISO_CONTESTO_SOGLIA="100",
                     AVVISO_CONTESTO_ALTA="200", TMPDIR=tmp_path / "tmp")
    (tmp_path / "tmp").mkdir()
    r = esegui(script, env=env, cwd=lavoro,
               stdin=_evento("UserPromptSubmit", lavoro, prompt="Continua"))
    assert r.returncode == 0 and "AVVISO CONTESTO" in r.stdout
    r = esegui(script, env=env, cwd=lavoro, stdin="{rotto")
    assert r.returncode == 0 and r.stdout == ""


def test_domanda_breve_normale_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-domanda-breve" / "domanda_breve.py"
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    r = esegui(script, env=env_pulito(home=tmp_path / "home"), cwd=lavoro,
               stdin=_evento("UserPromptSubmit", lavoro, prompt="come funziona il backup?"))
    assert r.returncode == 0 and "DOMANDA BREVE" in r.stdout
    r = esegui(script, env=env_pulito(home=tmp_path / "home"), cwd=lavoro, stdin="non-json")
    assert r.returncode == 0 and r.stdout == ""


@pytest.mark.parametrize("pacchetto,script", [
    ("hook-domanda-breve", "domanda_breve.py"),
    ("hook-piu-temi-un-elenco", "piu_temi.py"),
    ("hook-a-che-punto", "a_che_punto.py"),
])
def test_hook_prompt_ignora_argomenti_sconosciuti(tmp_path, pacchetto, script):
    percorso = PACCHETTI / pacchetto / script
    r = esegui(percorso, "--argomento-nuovo", env=env_pulito(home=tmp_path / "home"),
               stdin=json.dumps({"prompt": "a che punto siamo?"}))
    assert r.returncode == 0 and r.stdout == "" and r.stderr == ""


@pytest.mark.parametrize("pacchetto,script,prompt", [
    ("hook-domanda-breve", "domanda_breve.py", "perché l’attività è già conclusa?"),
    ("hook-piu-temi-un-elenco", "piu_temi.py", "Prima attività completata; inoltre c’è un secondo tema?"),
    ("hook-a-che-punto", "a_che_punto.py", "A che punto è l’attività 📌?"),
])
def test_hook_prompt_usa_utf8_anche_con_stdio_cp1252(tmp_path, pacchetto, script, prompt):
    percorso = PACCHETTI / pacchetto / script
    env = env_pulito(home=tmp_path / "home", PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    r = esegui(percorso, env=env, stdin=json.dumps({"prompt": prompt}, ensure_ascii=False))
    assert r.returncode == 0
    assert "�" not in r.stdout + r.stderr


def test_guardia_email_normale_e_input_rotto(tmp_path):
    hooks = _copia_pacchetto(tmp_path, "hook-guardia-email")
    (hooks / "indirizzi_email.txt").write_text("prova@esempio.test\n", encoding="utf-8")
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    evento = _evento("PreToolUse", lavoro, tool_name="WebFetch", tool_use_id="t1",
                     tool_input={"url": "https://sito.test/?from=prova%40esempio.test"})
    r = esegui(hooks / "guardia_email.py", env=env_pulito(home=tmp_path / "home"),
               cwd=lavoro, stdin=evento)
    assert r.returncode == 0
    assert json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
    r = esegui(hooks / "guardia_email.py", env=env_pulito(home=tmp_path / "home"),
               cwd=lavoro, stdin="[]")
    assert r.returncode == 0 and r.stdout == ""


def test_handoff_prima_e_dopo_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-handoff-prima-compressione" / "handoff_compressione.py"
    home = tmp_path / "home"; lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    (lavoro / "sessione.jsonl").write_text(
        json.dumps({"type": "user", "message": {"role": "user", "content": "Controlla le date."}}) + "\n",
        encoding="utf-8")
    env = env_pulito(home=home)
    r = esegui(script, "prima", env=env, cwd=lavoro,
               stdin=_evento("PreCompact", lavoro, trigger="manual", custom_instructions=""))
    assert r.returncode == 0
    assert "Controlla le date" in (home / ".claude/handoff-backup/prova.md").read_text(encoding="utf-8")
    r = esegui(script, "dopo", env=env, cwd=lavoro,
               stdin=_evento("SessionStart", lavoro, source="compact"))
    assert "HANDOFF.md" in r.stdout
    assert esegui(script, "prima", env=env, cwd=lavoro, stdin="rotto").returncode == 0


def test_smistatore_normale_una_volta_e_input_rotto(tmp_path):
    hooks = _copia_pacchetto(tmp_path, "hook-smistatore-procedure")
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    procedure = json.loads((hooks / "procedure.json").read_text(encoding="utf-8"))
    procedure[2]["file"] = str(lavoro / "procedure/proposta.md")
    (lavoro / "procedure").mkdir(); (lavoro / "procedure/proposta.md").write_text("# Procedura\n", encoding="utf-8")
    (hooks / "procedure.json").write_text(json.dumps(procedure), encoding="utf-8")
    tmp = tmp_path / "temporanei"; tmp.mkdir()
    env = env_pulito(home=tmp_path / "home", TMPDIR=tmp)
    evento = _evento("UserPromptSubmit", lavoro, prompt="fammi un preventivo")
    primo = esegui(hooks / "smistatore.py", env=env, cwd=lavoro, stdin=evento)
    secondo = esegui(hooks / "smistatore.py", env=env, cwd=lavoro, stdin=evento)
    assert "Proposta commerciale" in primo.stdout and secondo.stdout == ""
    assert esegui(hooks / "smistatore.py", env=env, cwd=lavoro, stdin="rotto").returncode == 0


def test_stato_inizio_normale_e_input_rotto(tmp_path):
    hooks = _copia_pacchetto(tmp_path, "hook-stato-a-inizio-sessione")
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    stato = lavoro / "stato.md"; stato.write_text("Progetto finto attivo.\n", encoding="utf-8")
    (hooks / "stato_file.txt").write_text(str(stato) + "\n", encoding="utf-8")
    env = env_pulito(home=tmp_path / "home")
    r = esegui(hooks / "stato_inizio.py", env=env, cwd=lavoro,
               stdin=_evento("SessionStart", lavoro, source="startup"))
    assert r.returncode == 0 and "Progetto finto attivo" in r.stdout
    r = esegui(hooks / "stato_inizio.py", env=env, cwd=lavoro, stdin="rotto")
    assert r.returncode == 0 and json.loads(r.stdout)["hookSpecificOutput"]["hookEventName"] == "SessionStart"


def test_stato_inizio_utf8_con_stdio_cp1252(tmp_path):
    hooks = _copia_pacchetto(tmp_path, "hook-stato-a-inizio-sessione")
    stato = tmp_path / "attività.md"
    stato.write_text("Attività pronta 🚀\n", encoding="utf-8")
    (hooks / "stato_file.txt").write_text(str(stato) + "\n", encoding="utf-8")
    env = env_pulito(home=tmp_path / "home", PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    r = esegui(hooks / "stato_inizio.py", env=env, stdin='{"source":"avvio"}')
    assert r.returncode == 0 and "Attività pronta 🚀" in r.stdout


def test_statusline_normale_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-statusline-contesto" / "statusline.py"
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    dati = {"model": {"display_name": "Opus"}, "workspace": {"current_dir": str(lavoro)},
            "context_window": {"total_input_tokens": 84000, "context_window_size": 200000,
                               "used_percentage": 42}}
    r = esegui(script, env=env_pulito(home=tmp_path / "home"), cwd=lavoro, stdin=json.dumps(dati))
    assert r.returncode == 0 and "Opus" in r.stdout and "84k/200k 42%" in r.stdout
    r = esegui(script, env=env_pulito(home=tmp_path / "home"), cwd=lavoro, stdin="rotto")
    assert r.returncode == 0 and r.stdout.strip() == "?"


def test_suono_accetta_evento_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-suono-fine-lavoro" / "fine_lavoro.py"
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    env = env_pulito(home=tmp_path / "home")
    normale = esegui(script, "fine", env=env, cwd=lavoro,
                     stdin=_evento("Stop", lavoro, stop_hook_active=False, last_assistant_message="Fatto"))
    rotto = esegui(script, "sconosciuto", env=env, cwd=lavoro, stdin="rotto")
    assert normale.returncode == 0 and rotto.returncode == 0


def test_registro_tempo_normale_e_input_rotto(tmp_path):
    script = PACCHETTI / "hook-tempo-per-task" / "registro_tempo.py"
    home = tmp_path / "home"; lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    env = env_pulito(home=home)
    r = esegui(script, "segna", env=env, cwd=lavoro,
               stdin=_evento("UserPromptSubmit", lavoro, prompt="#task prova-tempo controlla"))
    assert r.returncode == 0
    righe = (home / ".claude/registro-tempo.jsonl").read_text(encoding="utf-8").splitlines()
    assert json.loads(righe[0])["task"] == "prova-tempo"
    r = esegui(script, "segna", env=env, cwd=lavoro, stdin="rotto")
    assert r.returncode == 0 and len((home / ".claude/registro-tempo.jsonl").read_text().splitlines()) == 2
