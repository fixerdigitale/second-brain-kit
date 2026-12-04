#!/usr/bin/env python3
"""Elenca i repository GitHub pubblici non ammessi; li rende privati solo con --applica e conferma."""
import argparse
import json
import pathlib
import subprocess
import sys


def gh(*args):
    try:
        r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        raise RuntimeError("gh non è installato o non è nel PATH")
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip() or "gh è uscito con errore")
    return r.stdout


def proprietari():
    utente = json.loads(gh("api", "user"))["login"]
    organizzazioni = json.loads(gh("api", "user/orgs", "--paginate"))
    return [utente] + [x["login"] for x in organizzazioni]


def ammessi_da(percorso):
    p = pathlib.Path(percorso).expanduser()
    if not p.exists():
        return set()
    return {r.strip().lower() for r in p.read_text(encoding="utf-8").splitlines()
            if r.strip() and not r.lstrip().startswith("#")}


def pubblici(proprietario):
    dati = json.loads(gh("repo", "list", proprietario, "--visibility", "public", "--limit", "1000",
                         "--json", "nameWithOwner"))
    return [x["nameWithOwner"] for x in dati]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Avvisa sui repository GitHub pubblici non presenti nell'elenco ammesso.")
    ap.add_argument("--ammessi", required=True, help="file con owner/repo pubblici ammessi, uno per riga")
    ap.add_argument("--applica", action="store_true", help="chiede conferma e rende privati i repository trovati")
    args = ap.parse_args(argv)
    try:
        ammessi = ammessi_da(args.ammessi)
        trovati = sorted({repo for owner in proprietari() for repo in pubblici(owner)
                          if repo.lower() not in ammessi})
    except (RuntimeError, ValueError, KeyError) as e:
        print("Errore: " + str(e), file=sys.stderr)
        return 2
    if not trovati:
        print("OK: nessun repository pubblico fuori dall'elenco ammesso.")
        return 0
    print("ATTENZIONE: repository pubblici non ammessi:")
    for repo in trovati:
        print("- " + repo)
    if not args.applica:
        print("Nessuna modifica. Usa --applica per chiedere la conferma.")
        return 1
    if input("Scrivi SI per renderli privati: ").strip() != "SI":
        print("Nessuna modifica.")
        return 1
    falliti = []
    for repo in trovati:
        try:
            gh("repo", "edit", repo, "--visibility", "private", "--accept-visibility-change-consequences")
            print("Reso privato: " + repo)
        except RuntimeError as e:
            falliti.append(repo)
            print(f"Non modificato: {repo}: {e}", file=sys.stderr)
    return 2 if falliti else 0


if __name__ == "__main__":
    raise SystemExit(main())
