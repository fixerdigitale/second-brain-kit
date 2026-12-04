#!/usr/bin/env python3
"""Lancia un comando con le sole variabili ammesse lette da un file NOME=valore."""
import argparse
import os
import pathlib
import re
import subprocess
import sys


NOME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
VIETATI = re.compile(r"^(?:PATH|HOME|SHELL|ENV|IFS|CDPATH|USER|LOGNAME|TMPDIR|TEMP|TMP|PYTHON.*|LD_.*|DYLD_.*|GIT_.*|NODE_OPTIONS|BASH_ENV|PERL5OPT|RUBYOPT|JAVA_TOOL_OPTIONS)$", re.I)
WINDOWS = os.name == "nt"


def leggi_nomi(percorso):
    nomi = set()
    for numero, riga in enumerate(pathlib.Path(percorso).read_text(encoding="utf-8-sig").splitlines(), 1):
        riga = riga.strip()
        if not riga or riga.startswith("#"):
            continue
        if not NOME.fullmatch(riga) or VIETATI.fullmatch(riga):
            raise ValueError(f"nome non ammesso alla riga {numero}")
        nomi.add(riga)
    return nomi


def leggi_env(percorso, ammessi):
    scelti = {}
    for numero, riga in enumerate(pathlib.Path(percorso).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not riga.strip() or riga.lstrip().startswith("#"):
            continue
        if "=" not in riga:
            raise ValueError(f"riga {numero}: serve NOME=valore")
        riga = re.sub(r"^\s*export\s+", "", riga, flags=re.I)
        nome, valore = riga.split("=", 1)
        nome = nome.strip()
        if not NOME.fullmatch(nome):
            raise ValueError(f"riga {numero}: nome non valido")
        valore = valore.strip()
        if len(valore) >= 2 and valore[0] == valore[-1] and valore[0] in "\"'":
            valore = valore[1:-1]
        else:
            valore = re.sub(r"\s+#.*$", "", valore).rstrip()
        if nome in ammessi:
            scelti[nome] = valore
    return scelti


def esegui_comando(comando, ambiente):
    if WINDOWS:
        return subprocess.run(comando, env=ambiente).returncode
    os.execvpe(comando[0], comando, ambiente)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lancia un comando con le sole chiavi elencate come ammesse.")
    ap.add_argument("--env", required=True, help="file NOME=valore, mai eseguito")
    ap.add_argument("--nomi", required=True, help="file con un nome ammesso per riga")
    ap.add_argument("comando", nargs=argparse.REMAINDER, help="comando dopo --")
    args = ap.parse_args(argv)
    comando = args.comando[1:] if args.comando[:1] == ["--"] else args.comando
    if not comando:
        ap.error("manca il comando da eseguire dopo --")
    try:
        chiavi = leggi_env(pathlib.Path(args.env).expanduser(), leggi_nomi(pathlib.Path(args.nomi).expanduser()))
    except (OSError, ValueError) as e:
        print("con-chiavi: " + str(e), file=sys.stderr)
        return 2
    ambiente = os.environ.copy()
    ambiente.update(chiavi)
    try:
        return esegui_comando(comando, ambiente)
    except FileNotFoundError:
        print("con-chiavi: comando non trovato", file=sys.stderr)
        return 127


if __name__ == "__main__":
    raise SystemExit(main())
