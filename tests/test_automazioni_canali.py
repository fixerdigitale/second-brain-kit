"""Script di automazioni e canali su dati finti, senza Claude Code né rete."""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

from conftest import PACCHETTI, env_pulito, esegui, solo_posix


def _modulo(nome, script):
    spec = importlib.util.spec_from_file_location(nome, script)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _claude_finto(bin_dir, testo="risultato finto"):
    bin_dir.mkdir()
    p = bin_dir / "claude"
    p.write_text("#!%s\nprint(%r)\n" % (sys.executable, testo), encoding="utf-8")
    p.chmod(0o755)
    return bin_dir


@solo_posix
def test_ponte_telefono_ciclo_normale_e_id_duplicato(tmp_path):
    script = PACCHETTI / "automazioni-ok-dal-telefono" / "ponte_telefono.py"
    home = tmp_path / "home"; lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    env = env_pulito(home=home)
    assert esegui(script, "configura", "--canale", "file", env=env, cwd=lavoro).returncode == 0
    assert esegui(script, "chiedi", "prova-1", "Vado avanti?", "--cartella", lavoro,
                  env=env, cwd=lavoro).returncode == 0
    domande = json.loads((home / ".claude/ponte/domande.json").read_text(encoding="utf-8"))
    codice = domande["prova-1"]["codice"]
    (home / ".claude/ponte/risposte-finte.txt").write_text(codice + " sì\n", encoding="utf-8")
    finto = _claude_finto(tmp_path / "bin") / "claude"
    r = esegui(script, "giro", "--claude", finto, env=env, cwd=lavoro)
    assert r.returncode == 0 and "ripartita" in r.stdout
    assert "ripartita" in esegui(script, "stato", env=env, cwd=lavoro).stdout
    r = esegui(script, "chiedi", "prova-1", "Di nuovo?", "--cartella", lavoro,
               env=env, cwd=lavoro)
    assert r.returncode != 0 and "esiste già" in r.stderr


def test_ferma_sessioni_lista_tieni_e_argomento_mancante(tmp_path):
    script = PACCHETTI / "automazioni-pulizia-sessioni-ferme" / "ferma_sessioni.py"
    env = env_pulito(home=tmp_path / "home")
    assert esegui(script, "tieni", "sessione-finta", env=env, cwd=tmp_path).returncode == 0
    lista = tmp_path / "home/.claude/ferma-sessioni-tieni.txt"
    assert "sessione-finta" in lista.read_text(encoding="utf-8")
    assert esegui(script, "libera", "sessione-finta", env=env, cwd=tmp_path).returncode == 0
    assert "sessione-finta" not in lista.read_text(encoding="utf-8")
    assert esegui(script, "tieni", env=env, cwd=tmp_path).returncode != 0


@pytest.mark.skipif(sys.platform.startswith("win"), reason="su Windows il pacchetto usa psutil")
def test_ferma_sessioni_chiude_solo_quella_vecchia_e_libera(tmp_path):
    script = PACCHETTI / "automazioni-pulizia-sessioni-ferme" / "ferma_sessioni.py"
    # Un processo finto che si chiama «claude»: un collegamento all'interprete Python.
    # Non una copia di `sleep`: su Ubuntu è un programma unico per tutti i comandi
    # (sceglie dal nome con cui parte) e sul Mac i programmi di sistema non si copiano.
    # Sul Python «framework» del Mac, bin/python è un lanciatore che rimette il proprio
    # percorso al posto del nome: il collegamento punta all'interprete vero dentro Python.app.
    interprete = Path(sys.base_prefix) / "Resources/Python.app/Contents/MacOS/Python"
    interprete = interprete if interprete.is_file() else Path(sys.executable)
    home = tmp_path / "home"; env = env_pulito(home=home)
    processi = []
    try:
        for nome, stato in (("vecchia", "libera"), ("attiva", "attiva"), ("aperta", "aperta")):
            lavoro = tmp_path / nome; lavoro.mkdir()
            claude = lavoro / "claude"; claude.symlink_to(interprete)
            processo = subprocess.Popen([str(claude), "-c", "import time; time.sleep(600)"], cwd=lavoro)
            processi.append((nome, processo))
            cartella_sessione = home / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(lavoro))
            cartella_sessione.mkdir(parents=True)
            sessione = cartella_sessione / f"{nome}.jsonl"
            if stato == "aperta":
                sessione.write_text(json.dumps({"type": "assistant", "message": {"content": [
                    {"type": "tool_use", "id": "strumento-1", "name": "Bash"}]}}) + "\n", encoding="utf-8")
            else:
                sessione.write_text("{}\n", encoding="utf-8")
            if stato != "attiva":
                vecchio = time.time() - 7200
                os.utime(sessione, (vecchio, vecchio))
        r = esegui(script, env=env, cwd=tmp_path)
        assert r.returncode == 0 and "CHIUDEREI" in r.stdout and "aspetta la risposta" in r.stdout
        r = esegui(script, "ferma", env=env, cwd=tmp_path)
        assert r.returncode == 0 and "chiusa" in r.stdout
        processi[0][1].wait(timeout=3)
        assert processi[1][1].poll() is None and processi[2][1].poll() is None
    finally:
        for _, processo in processi:
            if processo.poll() is None:
                processo.terminate()
                processo.wait(timeout=3)


def test_registra_limiti_normale_e_json_rotto(tmp_path):
    script = PACCHETTI / "automazioni-semaforo-consumi" / "registra_limiti.py"
    home = tmp_path / "home"; env = env_pulito(home=home)
    dati = {"rate_limits": {"five_hour": {"used_percentage": 31},
                             "seven_day": {"used_percentage": 12}}}
    r = esegui(script, env=env, cwd=tmp_path, stdin=json.dumps(dati))
    assert r.returncode == 0 and "5 ore 31%" in r.stdout
    assert json.loads((home / ".claude/limiti-ultimi.json").read_text())["seven_day"]["used_percentage"] == 12
    r = esegui(script, env=env, cwd=tmp_path, stdin="rotto")
    assert r.returncode == 0 and r.stdout.strip() == "Claude"


def test_semaforo_normale_e_tetto_senza_valore(tmp_path):
    script = PACCHETTI / "automazioni-semaforo-consumi" / "semaforo.py"
    home = tmp_path / "home"; dati = home / ".claude/limiti-ultimi.json"; dati.parent.mkdir(parents=True)
    dati.write_text(json.dumps({"ts": int(time.time()),
        "seven_day": {"used_percentage": 10, "resets_at": time.time() + 86400},
        "five_hour": {"used_percentage": 10, "resets_at": time.time() + 3600}}), encoding="utf-8")
    env = env_pulito(home=home)
    r = esegui(script, "--tetto", "80", env=env, cwd=tmp_path)
    assert r.returncode == 0 and "VERDE" in r.stdout
    r = esegui(script, "--tetto", env=env, cwd=tmp_path)
    assert r.returncode == 2 and "serve una percentuale" in r.stdout


def test_turno_libero_prova_normale_e_argomento_mancante(tmp_path):
    script = PACCHETTI / "automazioni-semaforo-consumi" / "turno_libero.py"
    home = tmp_path / "home"; (home / ".claude").mkdir(parents=True)
    (home / ".claude/limiti-ultimi.json").write_text(json.dumps({"ts": int(time.time()),
        "seven_day": {"used_percentage": 10, "resets_at": time.time() + 3600},
        "five_hour": {"used_percentage": 10, "resets_at": time.time() + 1800}}), encoding="utf-8")
    lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    (lavoro / "CODA.md").write_text("## Nota finta\nScrivi un riepilogo.\n", encoding="utf-8")
    env = env_pulito(home=home)
    r = esegui(script, "--cartella", lavoro, "--prova", env=env, cwd=lavoro)
    assert r.returncode == 0 and "Farei: Nota finta" in r.stdout
    assert esegui(script, env=env, cwd=lavoro).returncode == 2


def test_board_ciclo_normale_e_task_inesistente(tmp_path):
    script = PACCHETTI / "canali-board-task" / "board.py"
    board = tmp_path / "board"
    assert esegui(script, "--cartella", board, "nuova", "Bozza finta", "--stima", "45").returncode == 0
    assert esegui(script, "--cartella", board, "inizia", "T-1", "--chi", "claude").returncode == 0
    assert esegui(script, "--cartella", board, "tempo", "T-1", "20").returncode == 0
    assert esegui(script, "--cartella", board, "fatta", "T-1").returncode == 0
    testo = (board / "TASK.md").read_text(encoding="utf-8")
    assert "## Fatto (1)" in testo and "45 min" in testo and "20 min" in testo
    assert esegui(script, "--cartella", board, "fatta", "T-99").returncode != 0


def test_cartella_cliente_normale_e_niente_uscita_dalla_radice(tmp_path, monkeypatch):
    script = PACCHETTI / "canali-drive-cartelle-cliente" / "cartella_cliente.py"
    modulo = _modulo("cartella_cliente_prova", script)
    monkeypatch.setattr(modulo, "RADICE", tmp_path / "drive/Clienti")
    modulo.RADICE.parent.mkdir(parents=True)
    assert modulo.main(["script", "crea", "Cliente Finto"]) == 0
    assert len(list((modulo.RADICE / "Cliente Finto").iterdir())) == 5
    assert modulo.main(["script", "crea", "../fuori"]) == 2
    assert not (tmp_path / "drive/fuori").exists()


@pytest.mark.parametrize("nome", [r"Azienda\\Fuori", "con", "NUL.txt", "com1", "LPT9.pdf"])
def test_cartella_cliente_rifiuta_separatori_e_nomi_riservati_windows(tmp_path, monkeypatch, nome):
    script = PACCHETTI / "canali-drive-cartelle-cliente" / "cartella_cliente.py"
    modulo = _modulo("cartella_cliente_nomi_" + re.sub(r"\W", "_", nome), script)
    monkeypatch.setattr(modulo, "RADICE", tmp_path / "drive/Clienti")
    modulo.RADICE.parent.mkdir(parents=True)
    assert modulo.main(["script", "crea", nome]) == 2
    assert not (modulo.RADICE / nome).exists()


@solo_posix
def test_lavora_interno_normale_e_permessi_sbagliati(tmp_path):
    script = PACCHETTI / "canali-lavori-in-background" / "lavora.py"
    risultati = tmp_path / "risultati"; lavoro = tmp_path / "lavoro"; lavoro.mkdir()
    bin_dir = _claude_finto(tmp_path / "bin")
    env = env_pulito(home=tmp_path / "home")
    env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    r = esegui(script, "Brief finto", "--interno", "--nome", "esito", "--titolo", "Prova",
               "--cartella", risultati, "--cwd", lavoro, env=env, cwd=lavoro)
    assert r.returncode == 0 and "risultato finto" in (risultati / "esito.md").read_text(encoding="utf-8")
    assert esegui(script, "Brief", "--permessi", "totale", env=env, cwd=lavoro).returncode == 2


def test_coda_prova_normale(tmp_path):
    script = PACCHETTI / "canali-lavoro-notte" / "coda.py"
    vault = tmp_path / "vault"; vault.mkdir()
    (vault / "CODA.md").write_text("## Lavoro finto\nScrivi un file.\n", encoding="utf-8")
    r = esegui(script, "--vault", vault, "--prova", env=env_pulito(home=tmp_path / "home"), cwd=vault)
    assert r.returncode == 0 and "farei: Lavoro finto" in r.stdout


def test_cartella_cliente_toglie_punto_finale_e_dice_il_motivo(tmp_path, monkeypatch, capsys):
    script = PACCHETTI / "canali-drive-cartelle-cliente" / "cartella_cliente.py"
    modulo = _modulo("cartella_cliente_punto", script)
    monkeypatch.setattr(modulo, "RADICE", tmp_path / "drive/Clienti")
    modulo.RADICE.parent.mkdir(parents=True)
    assert modulo.main(["script", "crea", "Acme S.r.l."]) == 0
    assert (modulo.RADICE / "Acme S.r.l" / "04 Consegne").is_dir()
    for nome, motivo in (("..", "«..»"), ("a/b", "una sola cartella"), (" . ", "«..»"),
                         ("", "vuoto"), ("...", "vuoto"), ("NUL.", "riservato")):
        capsys.readouterr()
        assert modulo.main(["script", "crea", nome]) == 2
        assert motivo in capsys.readouterr().out, nome
