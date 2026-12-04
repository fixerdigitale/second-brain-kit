#!/usr/bin/env python3
"""Lancia un comando con le sole variabili ammesse lette da un file NOME=valore."""
import argparse
import os
import pathlib
import re
import shutil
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
        if valore[:1] in ("\"", "'") and valore.find(valore[0], 1) > 0:
            # tra virgolette: si legge fino alla virgoletta di chiusura, il resto (commento) si scarta
            valore = valore[1:valore.find(valore[0], 1)]
        else:
            valore = re.sub(r"\s+#.*$", "", valore).rstrip()
        if nome in ammessi:
            scelti[nome] = valore
    return scelti


def esegui_comando(comando, ambiente):
    if WINDOWS:
        # su Windows serve il percorso intero per trovare anche i .cmd e i .bat
        trovato = shutil.which(comando[0], path=ambiente.get("PATH") or ambiente.get("Path"))
        if trovato:
            comando = [trovato, *comando[1:]]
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
    except PermissionError:
        print("con-chiavi: permesso negato sul comando (non è eseguibile o la cartella non è accessibile)",
              file=sys.stderr)
        return 126


if __name__ == "__main__":
    raise SystemExit(main())
