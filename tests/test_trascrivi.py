"""trascrivi.py con ffmpeg e faster_whisper finti, senza rete o modelli."""
import os
import stat
import sys

import pytest

from conftest import PACCHETTI, env_pulito, esegui, solo_posix

SCRIPT = PACCHETTI / "ricerca-trascrizioni-locali" / "trascrivi.py"


def test_help():
    assert esegui(SCRIPT, "--help").returncode == 0


@solo_posix
def test_scrive_txt_e_srt_con_whisper_finto(tmp_path):
    sorgente = tmp_path / "lezione.mp4"
    sorgente.write_bytes(b"media finto")
    binari = tmp_path / "bin"
    moduli = tmp_path / "moduli"
    binari.mkdir()
    (moduli / "faster_whisper").mkdir(parents=True)
    ffmpeg = binari / "ffmpeg"
    ffmpeg.write_text("#!/bin/sh\nprintf '%s\\n' \"$*\" > \"$FFMPEG_LOG\"\nfor ultimo do :; done\nprintf wav > \"$ultimo\"\n", encoding="utf-8")
    ffmpeg.chmod(ffmpeg.stat().st_mode | stat.S_IXUSR)
    (moduli / "faster_whisper" / "__init__.py").write_text(
        "from types import SimpleNamespace\n"
        "class WhisperModel:\n"
        "  def __init__(self, nome, device, compute_type):\n"
        "    assert nome == 'small' and device == 'cpu' and compute_type == 'int8'\n"
        "  def transcribe(self, file, language, vad_filter):\n"
        "    assert language == 'it' and vad_filter is True\n"
        "    return iter([SimpleNamespace(start=0.0,end=1.25,text=' Prima frase. '), SimpleNamespace(start=1.25,end=2.5,text='Seconda frase.')]), {}\n",
        encoding="utf-8")
    uscita = tmp_path / "uscita"
    log = tmp_path / "ffmpeg.log"
    env = env_pulito(home=tmp_path / "home", PATH=str(binari) + os.pathsep + os.environ.get("PATH", ""),
                     PYTHONPATH=moduli, FFMPEG_LOG=log)
    risultato = esegui(SCRIPT, sorgente, "--modello", "small", "--lingua", "it", "--uscita", uscita, env=env)
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr
    assert (uscita / "lezione.txt").read_text(encoding="utf-8") == "Prima frase.\nSeconda frase.\n"
    srt = (uscita / "lezione.srt").read_text(encoding="utf-8")
    assert "00:00:00,000 --> 00:00:01,250" in srt
    assert "00:00:01,250 --> 00:00:02,500" in srt
    comando = log.read_text(encoding="utf-8")
    assert "-vn -ac 1 -ar 16000" in comando


def test_file_mancante_esce_2(tmp_path):
    assert esegui(SCRIPT, tmp_path / "manca.wav").returncode == 2


@solo_posix
def test_nome_con_punti_non_viene_tagliato_e_nome_con_trattino_e_assoluto(tmp_path):
    sorgente = tmp_path / "-call 2026.12.04.mp4"
    sorgente.write_bytes(b"media finto")
    binari = tmp_path / "bin"; moduli = tmp_path / "moduli"
    binari.mkdir(); (moduli / "faster_whisper").mkdir(parents=True)
    ffmpeg = binari / "ffmpeg"
    ffmpeg.write_text("#!/bin/sh\nprintf '%s\\n' \"$*\" > \"$FFMPEG_LOG\"\nfor ultimo do :; done\nprintf wav > \"$ultimo\"\n", encoding="utf-8")
    ffmpeg.chmod(ffmpeg.stat().st_mode | stat.S_IXUSR)
    (moduli / "faster_whisper/__init__.py").write_text(
        "class WhisperModel:\n"
        "  def __init__(self,*a,**k): pass\n"
        "  def transcribe(self,*a,**k): return iter([]), {}\n", encoding="utf-8")
    log = tmp_path / "ffmpeg.log"
    env = env_pulito(PATH=str(binari) + os.pathsep + os.environ.get("PATH", ""),
                     PYTHONPATH=moduli, FFMPEG_LOG=log)
    r = esegui(SCRIPT, sorgente.name, "--modello", "small", env=env, cwd=tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert (tmp_path / "-call 2026.12.04.txt").is_file()
    assert (tmp_path / "-call 2026.12.04.srt").is_file()
    comando = log.read_text(encoding="utf-8")
    assert str(sorgente.resolve()) in comando


# Finge un Mac cambiando os.name: su Windows romperebbe pathlib nel resto della prova.
@pytest.mark.skipif(sys.platform.startswith("win"), reason="simula un Mac cambiando os.name")
def test_memoria_macos_usa_sysctl_se_sysconf_non_disponibile(monkeypatch):
    import importlib.util
    spec = importlib.util.spec_from_file_location("trascrivi_macos", SCRIPT)
    modulo = importlib.util.module_from_spec(spec); spec.loader.exec_module(modulo)
    monkeypatch.setattr(modulo.os, "name", "posix")
    monkeypatch.setattr(modulo.sys, "platform", "darwin")
    monkeypatch.setattr(modulo.os, "sysconf", lambda _: (_ for _ in ()).throw(ValueError()))
    monkeypatch.setattr(modulo.subprocess, "check_output", lambda *a, **k: b"17179869184\n")
    assert modulo.memoria_gb() == 16
