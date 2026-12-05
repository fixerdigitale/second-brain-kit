#!/usr/bin/env python3
"""
Analisi video via modello multimodale (OpenRouter) — per reel e video.

Tentativo 1: google/gemma-4-31b-it:free (gratis, ma può essere limitato dal pool
condiviso OpenRouter e rispondere con 429).
Tentativo 2 (fallback): google/gemini-2.5-flash-lite (a pagamento).

Uso: analyze_video.py <path_video> "<domanda/prompt>"
Stampa la risposta del modello su stdout. Exit code 1 se entrambi falliscono.
"""
import argparse
import os
import sys
import json
import base64
import urllib.request
import urllib.error

MODELS = ["google/gemma-4-31b-it:free", "google/gemini-2.5-flash-lite"]
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def load_key():
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY mancante nell'ambiente")
    return key


def analyze(video_path, prompt, model, key):
    with open(video_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    body = {
        "model": model,
        "messages": [
            {"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "video_url", "video_url": {"url": f"data:video/mp4;base64,{b64}"}},
            ]}
        ],
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": USER_AGENT},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as r:
        d = json.loads(r.read())
    return d["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser(
        description="Analizza un video con un modello multimodale via OpenRouter.")
    parser.add_argument("path_video", help="percorso del video MP4")
    parser.add_argument("prompt", help="domanda da porre sul video")
    args = parser.parse_args()
    key = load_key()

    last_err = None
    for model in MODELS:
        try:
            result = analyze(args.path_video, args.prompt, model, key)
            print(result)
            return 0
        except urllib.error.HTTPError as e:
            last_err = f"{model}: HTTP {e.code} — {e.read().decode()[:300]}"
            continue

    print(f"Entrambi i modelli hanno fallito. Ultimo errore: {last_err}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
