"""Controlli locali degli script del pacchetto video."""
import json
import os
import stat
import subprocess
import sys

from conftest import PACCHETTI, env_pulito, esegui, solo_posix

BASE = PACCHETTI / "skill-video-dal-copione" / "video-director" / "scripts"
TIMELINE = BASE / "check_timeline.py"
QA = BASE / "qa_video.py"


def timeline_minima():
    return {
        "meta": {"w": 1920, "h": 1080, "fps": 30, "dur": 4, "clock": "reads", "hookWaiver": "prova"},
        "scenes": [{"id": "uno", "start": 0, "end": 4, "beats": {"apri": 0}}],
        "terms": [],
    }


def test_timeline_help_e_file_valido(tmp_path):
    aiuto = esegui(TIMELINE, "--help")
    assert aiuto.returncode == 0
    piano = tmp_path / "timeline.json"
    piano.write_text(json.dumps(timeline_minima()), encoding="utf-8")
    risultato = esegui(TIMELINE, piano)
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr


@solo_posix
def test_qa_video_con_ffmpeg_finti(tmp_path):
    video = tmp_path / "prova.mp4"
    video.write_bytes(b"video finto per il test")
    binari = tmp_path / "bin"
    binari.mkdir()
    ffprobe = binari / "ffprobe"
    ffprobe.write_text("#!/bin/sh\nprintf '%s' '{\"streams\":[{\"width\":640,\"height\":360,\"avg_frame_rate\":\"30/1\"}],\"format\":{\"duration\":\"2.0\",\"format_name\":\"mov,mp4\"}}'\n", encoding="utf-8")
    ffmpeg = binari / "ffmpeg"
    ffmpeg.write_text("#!/bin/sh\nfor ultimo do :; done\nprintf x > \"$ultimo\"\n", encoding="utf-8")
    for file in (ffprobe, ffmpeg):
        file.chmod(file.stat().st_mode | stat.S_IXUSR)
    env = env_pulito(home=tmp_path / "home", PATH=str(binari) + os.pathsep + os.environ.get("PATH", ""))
    uscita = tmp_path / "qa"
    risultato = esegui(QA, video, "--out", uscita, env=env)
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr
    assert (uscita / "report.txt").is_file()
    assert len(list(uscita.glob("fotogramma-*.jpg"))) == 3


def test_qa_video_help_e_file_mancante(tmp_path):
    assert esegui(QA, "--help").returncode == 0
    risultato = esegui(QA, tmp_path / "manca.mp4")
    assert risultato.returncode == 2


def test_timeline_calcola_la_battuta_con_il_denominatore(tmp_path):
    piano = timeline_minima()
    piano["meta"].update({"clock": "music", "bpm": 120, "meter": "6/8", "dur": 4.5, "loop": True})
    piano["scenes"][0]["end"] = 4.5
    file = tmp_path / "timeline.json"
    file.write_text("\ufeff" + json.dumps(piano), encoding="utf-8")
    risultato = esegui(TIMELINE, file)
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr
