#!/usr/bin/env python3
"""Hook SessionStart opzionale: mette nel contesto al massimo cinque contraddizioni aperte."""
import argparse
import contextlib
import io
import json
import pathlib
import sys


def main(argv=None):
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description="Hook SessionStart per contraddizioni aperte.")
    ap.add_argument("--aperte", required=True)
    # Un hook non deve mai rompere l'avvio: argomenti sbagliati = esce 0 senza output.
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            args, sconosciuti = ap.parse_known_args(argv)
    except (SystemExit, argparse.ArgumentError):
        return 0
    if sconosciuti:
        return 0
    try:
        json.load(sys.stdin)
    except Exception:
        pass
    try:
        voci = json.loads(pathlib.Path(args.aperte).expanduser().read_text(encoding="utf-8"))[:5]
    except (OSError, ValueError, TypeError):
        voci = []
    if not isinstance(voci, list) or not voci:
        return 0
    righe = ["CONTRADDIZIONI APERTE FRA MEMORIA E REGOLE (massimo 5):"]
    for x in voci:
        righe.append(f"- {x.get('file', '?')}: memoria «{x.get('memoria_dice', '')[:140]}»; regola «{x.get('regola_dice', '')[:140]}».")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                              "additionalContext": "\n".join(righe)}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
