#!/usr/bin/env python3
"""Controlla un video locale e salva rapporto e fotogrammi campione.

Usa solo la libreria standard di Python. Richiede ffprobe e ffmpeg nel PATH.
Non invia file in rete.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def esegui(comando):
    return subprocess.run(comando, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=120)


def leggi_video(file_video):
    comando = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate",
        "-show_entries", "format=duration,format_name", "-of", "json", str(file_video),
    ]
    risultato = esegui(comando)
    if risultato.returncode:
        raise RuntimeError("ffprobe non riesce a leggere il video: " + risultato.stderr.strip())
    dati = json.loads(risultato.stdout)
    if not dati.get("streams"):
        raise RuntimeError("nessuna traccia video trovata")
    return dati


def fotogramma(file_video, secondo, destinazione):
    risultato = esegui([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{secondo:.3f}",
        "-i", str(file_video), "-frames:v", "1", "-y", str(destinazione),
    ])
    if risultato.returncode:
        raise RuntimeError("ffmpeg non riesce a estrarre un fotogramma: " + risultato.stderr.strip())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="file video locale da controllare")
    parser.add_argument("--out", default="qa-video", help="cartella del rapporto (default: qa-video)")
    args = parser.parse_args(argv)

    file_video = Path(args.video).expanduser()
    uscita = Path(args.out).expanduser()
    if not file_video.is_file():
        print(f"Video non trovato: {file_video}", file=sys.stderr)
        return 2
    mancanti = [nome for nome in ("ffprobe", "ffmpeg") if shutil.which(nome) is None]
    if mancanti:
        print("Comandi mancanti: " + ", ".join(mancanti), file=sys.stderr)
        return 2

    try:
        dati = leggi_video(file_video)
        formato = dati.get("format", {})
        traccia = dati["streams"][0]
        durata = float(formato.get("duration", 0))
        if durata <= 0:
            raise RuntimeError("durata non valida")
        uscita.mkdir(parents=True, exist_ok=True)
        tempi = [max(0, min(durata - 0.001, durata * quota)) for quota in (0.1, 0.5, 0.9)]
        immagini = []
        for indice, secondo in enumerate(tempi, 1):
            destinazione = uscita / f"fotogramma-{indice}.jpg"
            fotogramma(file_video, secondo, destinazione)
            immagini.append(destinazione.name)
        righe = [
            f"File: {file_video.name}",
            f"Formato: {formato.get('format_name', 'non rilevato')}",
            f"Dimensioni: {traccia.get('width', '?')}x{traccia.get('height', '?')}",
            f"FPS dichiarati: {traccia.get('avg_frame_rate') or traccia.get('r_frame_rate') or 'non rilevati'}",
            f"Durata: {durata:.3f} s",
            "Fotogrammi da guardare: " + ", ".join(immagini),
            "Esito automatico: file leggibile. Il contenuto va ancora guardato a schermo.",
        ]
        (uscita / "report.txt").write_text("\n".join(righe) + "\n", encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError, RuntimeError, subprocess.TimeoutExpired) as errore:
        print(f"Controllo non riuscito: {errore}", file=sys.stderr)
        return 1
    print(f"Controllo scritto in {uscita}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
