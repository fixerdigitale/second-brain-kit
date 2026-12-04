#!/usr/bin/env python3
"""Hook UserPromptSubmit: per richieste di stato impone quattro parti semplici."""
import argparse
import contextlib
import io
import json
import pathlib
import re
import sys


RICHIESTA = re.compile(
    r"\b(a che punto|dove siamo|come siamo messi|non ho capito|non capisco|riassumi|riepiloga|fammi il punto|"
    r"where are we|what's the status|what is the status|i don't understand|i do not understand|summari[sz]e|recap)\b",
    re.I)
FORMATO = ("RICHIESTA DI STATO: rispondi con quattro titoli, in questo ordine: "
           "1. Cosa è fatto. 2. Cosa manca. 3. Prossimo passo. 4. Cosa serve da te. "
           "Usa parole semplici, niente sigle non spiegate. Se un dato non è verificato, scrivi «non verificato».")


def main(argv=None):
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description="Hook Claude Code per risposte di stato chiare.")
    ap.add_argument("--stato", help="file di stato facoltativo da mettere nel contesto")
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            args, sconosciuti = ap.parse_known_args(argv)
        except (SystemExit, argparse.ArgumentError):
            return 0
    if sconosciuti:
        return 0
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (ValueError, AttributeError):
        return 0
    if not RICHIESTA.search(prompt or ""):
        return 0
    contesto = FORMATO
    if args.stato:
        p = pathlib.Path(args.stato).expanduser()
        try:
            righe = p.read_text(encoding="utf-8", errors="replace").splitlines()[:80]
            contesto += "\n\nSTATO FACOLTATIVO LETTO ADESSO:\n" + "\n".join(righe)
        except OSError:
            contesto += "\n\nIl file di stato facoltativo non è leggibile: dillo, non inventarlo."
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                              "additionalContext": contesto}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
