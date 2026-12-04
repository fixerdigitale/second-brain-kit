"""trascrivi.py con ffmpeg e faster_whisper finti, senza rete o modelli."""
import os
import stat

from conftest import PACCHETTI, env_pulito, esegui

SCRIPT = PACCHETTI / "ricerca-trascrizioni-locali" / "trascrivi.py"


def test_help():
    assert esegui(SCRIPT, "--help").returncode == 0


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
