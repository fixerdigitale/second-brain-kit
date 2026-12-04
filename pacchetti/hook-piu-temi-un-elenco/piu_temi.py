#!/usr/bin/env python3
"""Hook UserPromptSubmit: nei messaggi lunghi con più temi chiede un elenco iniziale."""
import argparse
import contextlib
import io
import json
import re
import sys


CAMBIO = re.compile(
    r"\b(poi|un'altra cosa|un altra cosa|tra l'altro|inoltre|a proposito|ultima cosa|oltre a questo|"
    r"and then|another thing|by the way|also|in addition|one more thing|last thing|as for)\b", re.I)
ELENCO = re.compile(r"(?m)^\s*(?:[-*]|\d+[.)])\s+\S")
SALTARE = re.compile(r"^\s*(?:/|<|\[)")
LOG = re.compile(r"(?m)^\s*(?:\d{4}-\d\d-\d\d[ T]\d\d:\d\d|(?:INFO|DEBUG|WARN|ERROR)\b|\[[A-Z]+\])")
PAROLE_VICINE = re.compile(r"[^\W\d_]{2,}\s+[^\W\d_]{2,}")
MINIMO = 200
CONTESTO = ("MESSAGGIO CON PIÙ TEMI: comincia la risposta con «Ho capito: 1. … 2. … 3. …», "
            "una voce per ogni tema espresso dall'utente. Poi tratta ogni voce e, prima di finire, "
            "controlla che nessun tema sia rimasto senza risposta. Se il messaggio ha un tema solo, ignora questo avviso.")


def sembra_log(testo):
    """Un log incollato: molte righe corte che iniziano uguale, o più di metà righe senza prosa."""
    righe = [r.strip() for r in testo.splitlines() if r.strip()]
    if len(righe) < 4:
        return False
    if sum(1 for r in righe if not PAROLE_VICINE.search(r)) * 2 > len(righe):
        return True
    corte = [r for r in righe if len(r) <= 80]
    if len(corte) * 2 > len(righe):
        inizi = {}
        for r in corte:
            inizi[r[:5].lower()] = inizi.get(r[:5].lower(), 0) + 1
        if max(inizi.values()) * 2 >= len(corte) and max(inizi.values()) >= 4:
            return True
    return False


def ha_piu_temi(testo):
    t = (testo or "").strip()
    if len(t) < MINIMO or SALTARE.match(t) or "```" in t or len(LOG.findall(t)) >= 5 or sembra_log(t):
        return False
    segnali = {x.lower() for x in CAMBIO.findall(t)}
    elenco = len(ELENCO.findall(t)) >= 2
    return len(segnali) >= 2 or (bool(segnali) and elenco)


def main(argv=None):
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            _, sconosciuti = argparse.ArgumentParser(
                description="Hook Claude Code per non perdere temi nei messaggi lunghi.").parse_known_args(argv)
        except (SystemExit, argparse.ArgumentError):
            return 0
    if sconosciuti:
        return 0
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
