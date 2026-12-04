#!/usr/bin/env python3
"""Elenca i repository GitHub pubblici non ammessi; li rende privati solo con --applica e conferma."""
import argparse
import datetime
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
    organizzazioni = json_concatenati(gh("api", "user/orgs", "--paginate"))
    return [utente] + [x["login"] for x in organizzazioni]


def json_concatenati(testo):
    """gh --paginate stampa un array JSON per pagina, uno dopo l'altro: li legge tutti in una lista."""
    decodificatore, i, elementi = json.JSONDecoder(), 0, []
    while True:
        while i < len(testo) and testo[i].isspace():
            i += 1
        if i >= len(testo):
            return elementi
        pezzo, i = decodificatore.raw_decode(testo, i)
        elementi.extend(pezzo if isinstance(pezzo, list) else [pezzo])


def scrivi_esito(percorso, stato, dettaglio):
    p = pathlib.Path(percorso).expanduser()
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"Data: {datetime.datetime.now().astimezone().isoformat(timespec='seconds')} | {stato} | {dettaglio}\n",
                     encoding="utf-8")
    except OSError as e:
        print(f"Errore: non riesco a scrivere l'esito in {p}: {e}", file=sys.stderr)
        raise SystemExit(1)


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
    ap.add_argument("--esito", default="~/.repo-solo-private/ultimo.txt",
                    help="file di esito; default: ~/.repo-solo-private/ultimo.txt")
    args = ap.parse_args(argv)
    try:
        ammessi = ammessi_da(args.ammessi)
        trovati = sorted({repo for owner in proprietari() for repo in pubblici(owner)
                          if repo.lower() not in ammessi})
    except (RuntimeError, ValueError, KeyError) as e:
        print("Errore: " + str(e), file=sys.stderr)
        scrivi_esito(args.esito, "rosso", "controllo non riuscito")
        return 2
    if not trovati:
        print("OK: nessun repository pubblico fuori dall'elenco ammesso.")
        scrivi_esito(args.esito, "verde", "nessun repository pubblico inatteso")
        return 0
    print("ATTENZIONE: repository pubblici non ammessi:")
    for repo in trovati:
        print("- " + repo)
    if not args.applica:
        print("Nessuna modifica. Usa --applica per chiedere la conferma.")
        scrivi_esito(args.esito, "rosso", f"{len(trovati)} repository pubblici inattesi")
        return 1
    try:
        conferma = input("Scrivi SI per renderli privati: ").strip()
    except EOFError:
        print("Conferma non letta: serve un terminale interattivo.", file=sys.stderr)
        scrivi_esito(args.esito, "rosso", f"{len(trovati)} repository pubblici inattesi")
        return 1
    if conferma != "SI":
        print("Nessuna modifica.")
        scrivi_esito(args.esito, "rosso", f"{len(trovati)} repository pubblici inattesi")
        return 1
    falliti = []
    for repo in trovati:
        try:
            gh("repo", "edit", repo, "--visibility", "private", "--accept-visibility-change-consequences")
            print("Reso privato: " + repo)
        except RuntimeError as e:
            falliti.append(repo)
            print(f"Non modificato: {repo}: {e}", file=sys.stderr)
    codice = 2 if falliti else 0
    scrivi_esito(args.esito, "rosso" if falliti else "verde",
                 f"{len(falliti)} modifiche fallite" if falliti else "repository inattesi resi privati")
    return codice


if __name__ == "__main__":
    raise SystemExit(main())
