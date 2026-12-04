#!/usr/bin/env python3
"""Trascrive un audio o video in locale con faster-whisper e scrive TXT e SRT."""
import argparse
import ctypes
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def memoria_gb():
    try:
        if os.name == "nt":
            class Stato(ctypes.Structure):
                _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong),
                            ("total", ctypes.c_ulonglong), ("avail", ctypes.c_ulonglong),
                            ("page_total", ctypes.c_ulonglong), ("page_avail", ctypes.c_ulonglong),
                            ("virtual_total", ctypes.c_ulonglong), ("virtual_avail", ctypes.c_ulonglong),
                            ("extended", ctypes.c_ulonglong)]
            stato = Stato()
            stato.length = ctypes.sizeof(Stato)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stato)):
                return stato.total / 1024 ** 3
        pagine = os.sysconf("SC_PHYS_PAGES")
        dimensione = os.sysconf("SC_PAGE_SIZE")
        return pagine * dimensione / 1024 ** 3
    except (AttributeError, OSError, ValueError):
        if sys.platform == "darwin":
            try:
                return int(subprocess.check_output(["sysctl", "-n", "hw.memsize"], timeout=5)) / 1024 ** 3
            except (OSError, ValueError, subprocess.SubprocessError):
                pass
        return 0


def modello_scelto(nome):
    if nome != "auto":
        return nome
    return "large-v3-turbo" if memoria_gb() >= 16 else "small"


def tempo_srt(secondi):
    millisecondi = max(0, round(float(secondi) * 1000))
    ore, resto = divmod(millisecondi, 3_600_000)
    minuti, resto = divmod(resto, 60_000)
    secondi_interi, milli = divmod(resto, 1000)
    return f"{ore:02}:{minuti:02}:{secondi_interi:02},{milli:03}"


def estrai_audio(sorgente, wav):
    risultato = subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(sorgente),
        "-vn", "-ac", "1", "-ar", "16000", "-y", str(wav),
    ], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3600)
    if risultato.returncode:
        raise RuntimeError("ffmpeg non riesce a estrarre l'audio: " + risultato.stderr.strip())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="audio o video da trascrivere")
    parser.add_argument("--lingua", default="it", help="codice lingua, per esempio it o en")
    parser.add_argument("--modello", choices=("auto", "large-v3-turbo", "small"), default="auto")
    parser.add_argument("--uscita", help="cartella di uscita; default: accanto al file")
    args = parser.parse_args(argv)
    sorgente = Path(args.file).expanduser().resolve()
    if not sorgente.is_file():
        print(f"File non trovato: {sorgente}", file=sys.stderr)
        return 2
    if shutil.which("ffmpeg") is None:
        print("ffmpeg non trovato nel PATH", file=sys.stderr)
        return 2
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper non installato: python -m pip install faster-whisper", file=sys.stderr)
        return 2

    uscita = Path(args.uscita).expanduser() if args.uscita else sorgente.parent
    uscita.mkdir(parents=True, exist_ok=True)
    modello = modello_scelto(args.modello)
    try:
        with tempfile.TemporaryDirectory(prefix="trascrivi-") as temporanea:
            wav = Path(temporanea) / "audio.wav"
            estrai_audio(sorgente, wav)
            motore = WhisperModel(modello, device="cpu", compute_type="int8")
            segmenti, _ = motore.transcribe(str(wav), language=args.lingua, vad_filter=True)
            parti = list(segmenti)
        testo = "\n".join(str(s.text).strip() for s in parti if str(s.text).strip()) + "\n"
        srt = []
        for indice, segmento in enumerate(parti, 1):
            srt.extend([str(indice), f"{tempo_srt(segmento.start)} --> {tempo_srt(segmento.end)}",
                        str(segmento.text).strip(), ""])
        txt = uscita / (sorgente.stem + ".txt")
        srt_file = uscita / (sorgente.stem + ".srt")
        txt.write_text(testo, encoding="utf-8")
        srt_file.write_text("\n".join(srt), encoding="utf-8")
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as errore:
        print(f"Trascrizione non riuscita: {errore}", file=sys.stderr)
        return 1
    print(f"Trascrizione scritta: {txt} e {srt_file} (modello {modello})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
