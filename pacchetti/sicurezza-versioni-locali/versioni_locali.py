#!/usr/bin/env python3
"""Versioni locali di pagine e documenti, senza GitHub.

Ogni volta che gira fa un commit di quello che è cambiato nelle cartelle che scegli (pagine HTML,
report, documenti in Markdown). Nessun remoto, nessun push: la storia resta sul tuo PC.
Il .git sta FUORI dalla cartella (in CARTELLA_STORIA), così non finisce in un sito pubblicato
né nella sincronizzazione di Drive o OneDrive.

Uso:
  python3 versioni_locali.py                       commit di tutte le cartelle (lo lancia il pianificatore)
  python3 versioni_locali.py "messaggio"           commit a mano, con un messaggio tuo
  python3 versioni_locali.py storia <nome> <file>  le versioni di un file (nome = chiave in CARTELLE)
  python3 versioni_locali.py recupera <nome> <commit> <file> <dove-salvarlo>
                                                   salva una versione vecchia accanto, senza toccare l'originale
Su Windows: py versioni_locali.py ...
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys

# --- da configurare -------------------------------------------------------
CARTELLE = {
    "pagine": pathlib.Path("~/<cartella-pagine>").expanduser(),
    "documenti": pathlib.Path("~/<cartella-documenti>").expanduser(),
}
CARTELLA_STORIA = pathlib.Path("~/.versioni-locali").expanduser()
ESTENSIONI = {".html", ".htm", ".css", ".js", ".json", ".md", ".svg", ".txt", ".csv", ".yaml", ".yml"}
MAX_MB = 5
# ---------------------------------------------------------------------------

ESCLUSI = {".git", "node_modules", ".obsidian", "__pycache__", ".trash"}
NOMI_VIETATI = (".env", ".pem", ".key", "id_rsa", "credentials", "secrets")


def git(nome, *argomenti):
    opz = [f"--git-dir={CARTELLA_STORIA / (nome + '.git')}", f"--work-tree={CARTELLE[nome]}"]
    return subprocess.run(["git", *opz, *argomenti], capture_output=True, text=True)


def git_bytes(nome, *argomenti):
    opz = [f"--git-dir={CARTELLA_STORIA / (nome + '.git')}", f"--work-tree={CARTELLE[nome]}"]
    return subprocess.run(["git", *opz, *argomenti], capture_output=True)


def git_abbastanza_nuovo(minimo=(2, 24)):
    """True se git è alla versione minima (--end-of-options esiste dalla 2.24)."""
    try:
        out = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout
        numeri = re.search(r"(\d+)\.(\d+)", out)
        return bool(numeri) and (int(numeri.group(1)), int(numeri.group(2))) >= minimo
    except OSError:
        return False


def scrivi_esito(percorso, stato, dettaglio):
    p = pathlib.Path(percorso).expanduser()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"data": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                             "stato": stato, "dettaglio": dettaglio}, ensure_ascii=False) + "\n",
                 encoding="utf-8")


def prepara(nome):
    git_dir = CARTELLA_STORIA / (nome + ".git")
    if not git_dir.exists():
        CARTELLA_STORIA.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-q", "--bare", str(git_dir)], check=True)
        subprocess.run(["git", f"--git-dir={git_dir}", "config", "core.bare", "false"], check=True)
    if git(nome, "remote").stdout.strip():
        return "ha un remoto: questo repo non deve andare online, toglilo con `git remote remove`"
    return ""


def file_da_tenere(radice):
    for f in radice.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in ESTENSIONI:
            continue
        rel = f.relative_to(radice)
        if ESCLUSI & set(rel.parts) or any(v in f.name.lower() for v in NOMI_VIETATI):
            continue
        if f.stat().st_size > MAX_MB * 1024 * 1024:
            continue
        yield rel.as_posix()


def commit(nome, messaggio):
    radice = CARTELLE[nome]
    if not radice.is_dir():
        return f"{nome}: cartella non trovata ({radice}), salto", True
    problema = prepara(nome)
    if problema:
        return f"{nome}: FERMATO, {problema}", False
    git(nome, "add", "-u")  # registra i file cancellati o cambiati già seguiti
    elenco = list(file_da_tenere(radice))
    for i in range(0, len(elenco), 200):  # a gruppi, per non superare la lunghezza massima del comando
        git(nome, "add", "--", *elenco[i:i + 200])
    if git(nome, "diff", "--cached", "--quiet").returncode == 0:
        return f"{nome}: niente di nuovo", True
    r = git(nome, "-c", "user.name=Versioni locali", "-c", "user.email=versioni@localhost",
            "commit", "-q", "-m", messaggio)
    if r.returncode != 0:
        return f"{nome}: commit FALLITO: {r.stderr.strip()[:200]}", False
    stat = git(nome, "show", "--stat", "--format=", "HEAD").stdout.strip().splitlines()
    return f"{nome}: {git(nome, 'log', '-1', '--format=%h').stdout.strip()} {stat[-1] if stat else ''}", True


def main() -> int:
    a = sys.argv[1:]
    esito = CARTELLA_STORIA / "ultimo.json"
    if "--esito" in a:
        i = a.index("--esito")
        if i + 1 >= len(a):
            print("--esito richiede un percorso")
            return 2
        esito = pathlib.Path(a[i + 1]).expanduser()
        del a[i:i + 2]
    if a[:1] in (["-h"], ["--help"]):
        print(__doc__)
        return 0

    comando_a_mano = bool(a) and a[0] in {"storia", "recupera"}

    def fine(codice, dettaglio, stato=None):
        # L'esito racconta il giro automatico: storia e recupera non lo toccano.
        if not comando_a_mano:
            scrivi_esito(esito, stato or ("verde" if codice == 0 else "rosso"), dettaglio)
        return codice

    if a and a[0] in {"storia", "recupera"}:
        richiesti = 3 if a[0] == "storia" else 5
        if len(a) != richiesti or len(a) < 2 or a[1] not in CARTELLE:
            print(__doc__)
            print("Nome sconosciuto. Scegli fra: " + ", ".join(CARTELLE))
            return fine(2, "argomenti non validi")
    if a and a[0] == "storia" and len(a) == 3:
        print(git(a[1], "log", "--format=%h  %ad  %s", "--date=format:%d/%m/%Y %H:%M", "--", a[2]).stdout
              or "Nessuna versione per questo file.")
        return fine(0, "storia letta")
    if a and a[0] == "recupera" and len(a) == 5:
        if a[2].startswith("-"):
            print("Riferimento di commit non valido: non può iniziare con «-».")
            return fine(2, "riferimento non valido")
        if not git_abbastanza_nuovo():
            print("Il recupero richiede git 2.24 o più recente (serve --end-of-options): "
                  "aggiorna git e riprova.")
            return fine(1, "git troppo vecchio")
        r = git_bytes(a[1], "show", "--end-of-options", f"{a[2]}:{a[3]}")
        if r.returncode != 0:
            print("Non trovo quella versione: " + r.stderr.decode("utf-8", "replace").strip()[:200])
            return fine(1, "versione non trovata")
        dest = pathlib.Path(a[4]).expanduser()
        if dest.exists():
            print(f"{dest} esiste già: scegli un altro nome, non sovrascrivo.")
            return fine(1, "destinazione già esistente")
        dest.write_bytes(r.stdout)
        print(f"Versione {a[2]} salvata in {dest}. L'originale non è stato toccato.")
        return fine(0, f"versione recuperata in {dest}")
    messaggio = a[0] if a else f"versioni automatiche {datetime.datetime.now():%d/%m/%Y %H:%M}"
    ok = True
    righe = []
    for nome in CARTELLE:
        riga, riuscito = commit(nome, messaggio)
        print(riga)
        righe.append(riga)
        ok = ok and riuscito
    stato = "rosso" if not ok else ("giallo" if any("salto" in r for r in righe) else "verde")
    return fine(0 if ok else 1, " | ".join(righe), stato)


if __name__ == "__main__":
    sys.exit(main())
