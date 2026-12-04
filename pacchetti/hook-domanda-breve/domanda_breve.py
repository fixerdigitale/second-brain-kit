#!/usr/bin/env python3
"""Hook UserPromptSubmit per Claude Code: se il tuo messaggio è una domanda breve e non un ordine,
ricorda a Claude di rispondere e basta, senza partire con lavori lunghi.

Decide solo dal testo: breve, finisce con "?" o comincia con una parola da domanda, e non
contiene verbi di lavoro (fai, crea, sistema, scrivi...). Non legge file, non blocca niente.
Solo libreria standard. Mac, Windows, Linux.
"""
import json
import argparse
import contextlib
import io
import re
import sys

MAX_CAR_CON_PUNTO = 220
MAX_CAR_SENZA_PUNTO = 120

INTERROGATIVE = (
    r"(come|com'è|cosa|che cosa|che|perché|perche|quanto|quanti|quanta|quante|dove|quando|chi|quale|quali|"
    r"è|c'è|ce l'abbiamo|posso|possiamo|riusciamo|riesci|conviene|serve|servirebbe|si può|non si può|ha senso|"
    r"abbiamo|hai|ho|devo|dobbiamo|esiste|esistono|funziona|sono|siamo|vale|"
    r"how|what|why|where|when|who|which|can|could|should|is|are|does|do)"
)
APERTURA = re.compile(r"^(?:(?:e|ma|allora|ok|poi|senti|scusa)[\s,.]+)*" + INTERROGATIVE + r"\b", re.I)
# Verbi di lavoro: se ci sono, non è una domanda pura e l'hook sta zitto. Aggiungi i tuoi.
LAVORO = re.compile(
    r"\b(fai|fammi|crea|creami|costruisci|scrivi|scrivimi|sistema|sistemami|aggiorna|installa|lancia|vai|"
    r"procedi|parti|implementa|cancella|elimina|modifica|metti|aggiungi|togli|cambia|prova|controlla|verifica|"
    r"cerca|guarda|apri|manda|pubblica|rifai|correggi|salva|leggi|carica|dimmi|dammi|mostrami|voglio|vorrei|"
    r"esegui|riavvia|continua|prosegui|do|make|create|write|fix|install|run|change|add|remove|send|publish)\b", re.I)
AUTONOMIA = re.compile(r"senza fermarti|fino alla fine|lavora in autonomia|work autonomously|until it is done", re.I)
STATO = re.compile(r"a che punto|dove siamo|fammi il punto|come siamo messi|where are we|what(?:'s| is) the status", re.I)

MESSAGGIO = (
    "DOMANDA BREVE: l'utente sta chiedendo, non ordinando. Rispondi in poche righe. Niente sotto-agenti, "
    "niente modifiche a file, niente lavori lunghi: al massimo 3 letture rapide per verificare un fatto. "
    "Se per rispondere serve lavoro, dillo in una riga e proponi i passi: parte solo se l'utente conferma."
)


def e_domanda_breve(testo):
    t = (testo or "").strip()
    if STATO.search(t):
        return False
    if not t or t.startswith(("/", "<", "[")) or AUTONOMIA.search(t) or LAVORO.search(t):
        return False
    if len(re.findall(r"[.!?]\s", t + " ")) > 3:
        return False
    if t.endswith("?") and len(t) <= MAX_CAR_CON_PUNTO:
        return True
    return len(t) <= MAX_CAR_SENZA_PUNTO and bool(APERTURA.match(t))


def main(argv=None):
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            _, sconosciuti = argparse.ArgumentParser(
                description="Hook Claude Code per domande brevi.").parse_known_args(argv)
        except (SystemExit, argparse.ArgumentError):
            return 0
    if sconosciuti:
        return 0
    try:
        if e_domanda_breve(json.load(sys.stdin).get("prompt", "")):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                     "additionalContext": MESSAGGIO}}, ensure_ascii=False))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
