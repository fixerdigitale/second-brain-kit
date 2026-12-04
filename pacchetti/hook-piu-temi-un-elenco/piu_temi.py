#!/usr/bin/env python3
"""Hook UserPromptSubmit: nei messaggi lunghi con più temi chiede un elenco iniziale."""
import argparse
import json
import re
import sys


CAMBIO = re.compile(
    r"\b(poi|un'altra cosa|un altra cosa|tra l'altro|inoltre|a proposito|ultima cosa|oltre a questo|"
    r"and then|another thing|by the way|also|in addition|one more thing|last thing|as for)\b", re.I)
ELENCO = re.compile(r"(?m)^\s*(?:[-*]|\d+[.)])\s+\S")
SALTARE = re.compile(r"^\s*(?:/|<|\[)")
CONTESTO = ("MESSAGGIO CON PIÙ TEMI: comincia la risposta con «Ho capito: 1. … 2. … 3. …», "
            "una voce per ogni tema espresso dall'utente. Poi tratta ogni voce e, prima di finire, "
            "controlla che nessun tema sia rimasto senza risposta. Se il messaggio ha un tema solo, ignora questo avviso.")


def ha_piu_temi(testo):
    t = (testo or "").strip()
    if len(t) < 280 or SALTARE.match(t):
        return False
    segnali = len(CAMBIO.findall(t))
    elenco = len(ELENCO.findall(t))
    return segnali >= 1 or elenco >= 2 or len(t) >= 900


def main(argv=None):
    argparse.ArgumentParser(description="Hook Claude Code per non perdere temi nei messaggi lunghi.").parse_args(argv)
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (ValueError, AttributeError):
        return 0
    if ha_piu_temi(prompt):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                  "additionalContext": CONTESTO}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
