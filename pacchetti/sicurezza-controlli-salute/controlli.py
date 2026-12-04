#!/usr/bin/env python3
"""Controlli di salute che avvisano solo quando lo stato cambia (rotto -> ok, ok -> rotto).

Guarda il RISULTATO, non se qualcosa è partito: un sito che risponde 200 ma con un file rotto,
un backup che "gira" ma il cui esito è vecchio di due giorni, un comando che esce con errore.

Uso:
  python3 controlli.py                 un giro: controlla, salva lo stato, avvisa solo sui cambi
  python3 controlli.py --prova         controlla e stampa, senza avvisare e senza salvare lo stato
  python3 controlli.py --config F      usa un altro file di controlli (di serie: controlli.json accanto)

Su Windows: py controlli.py
Solo libreria standard di Python 3. Mac, Windows e Linux.

Tipi di controllo in controlli.json:
  {"nome": "...", "tipo": "sito_browser", "url": "https://..."}
      scarica la pagina, gli script, i fogli CSS, gli @import e i font; di serie solo sullo stesso sito
      (solo_stesso_dominio: sito.it, www.sito.it, cdn.sito.it sono lo stesso sito; false = anche terze parti).
  {"nome": "...", "tipo": "lavoro_fermo", "percorso": "...", "ore_max": 6}
      il file di esito o log di un lavoro programmato deve essere cambiato entro ore_max.
  {"nome": "...", "tipo": "url", "url": "https://...", "file_collegati": true}
      la pagina deve rispondere 200; con file_collegati controlla anche script, css e immagini
      dello stesso dominio (una pagina a 200 con un .js a 404 per chi la apre è rotta).
  {"nome": "...", "tipo": "file_recente", "percorso": "...", "ore_max": 30, "contiene": "ESITO: OK"}
      il file deve esistere, essere più giovane di ore_max e (se indicato) contenere quel testo.
  {"nome": "...", "tipo": "comando", "comando": ["git", "-C", "...", "status"], "timeout": 60}
      il comando deve uscire con codice 0. È una lista: niente shell, niente sorprese con le virgolette.
"""
import argparse
import datetime
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

QUI = pathlib.Path(__file__).resolve().parent
UA = {"User-Agent": "Mozilla/5.0 controlli-salute"}


def leggi_url(u, timeout=20):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # rete giù, certificato scaduto, nome che non risolve...
        return 0, type(e).__name__.encode()


def controllo_url(c):
    codice, corpo = leggi_url(c["url"])
    if codice != 200:
        return False, f"risponde {codice or 'niente'}"
    if not c.get("file_collegati"):
        return True, "200"
    dominio = urllib.parse.urlparse(c["url"]).netloc
    html = corpo.decode("utf-8", "ignore")
    rotti = []
    for a in sorted(set(re.findall(r'(?:src|href)="([^"]+\.(?:js|css|woff2?|svg|png|jpe?g|webp)[^"]*)"', html))):
        pieno = urllib.parse.urljoin(c["url"], a)
        if urllib.parse.urlparse(pieno).netloc != dominio:
            continue
        cc, _ = leggi_url(pieno)
        if cc != 200:
            rotti.append(f"{a[:60]} → {cc}")
    if rotti:
        return False, "pagina 200 ma file rotti: " + "; ".join(rotti[:3])
    return True, "200, file collegati ok"


class RisorsePagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.risorse = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and a.get("src"):
            self.risorse.append((a["src"], "script"))
        if tag == "link" and a.get("href") and set((a.get("rel") or "").lower().split()) & {"stylesheet", "preload"}:
            tipo = "css" if "stylesheet" in (a.get("rel") or "").lower() else (a.get("as") or "file")
            if tipo in ("css", "style", "font"):
                self.risorse.append((a["href"], tipo))


SECONDI_LIVELLI = {"co", "com", "org", "net", "gov", "edu", "ac", "or", "ne", "go"}


def dominio_del_sito(nome):
    """Il dominio «del sito»: ultimi due pezzi del nome, tre se il penultimo è corto (co.uk, com.au)."""
    nome = (nome or "").lower().rstrip(".")
    pezzi = nome.split(".")
    if len(pezzi) < 3 or all(p.isdigit() for p in pezzi):  # nome corto, o indirizzo IP
        return nome
    n = 3 if len(pezzi[-1]) == 2 and pezzi[-2] in SECONDI_LIVELLI else 2
    return ".".join(pezzi[-n:])


def stesso_sito(url_a, url_b):
    """True se i due indirizzi sono lo stesso sito: www.sito.it, cdn.sito.it e sito.it lo sono."""
    a, b = (urllib.parse.urlparse(u).hostname or "" for u in (url_a, url_b))
    return bool(a) and dominio_del_sito(a) == dominio_del_sito(b)


def controllo_sito_browser(c):
    codice, corpo = leggi_url(c["url"], int(c.get("timeout", 20)))
    if codice != 200:
        return False, f"pagina: {codice or 'nessuna risposta'}"
    parser = RisorsePagina()
    parser.feed(corpo.decode("utf-8", "ignore"))
    solo_stesso_dominio = c.get("solo_stesso_dominio", True)
    coda = [(urllib.parse.urljoin(c["url"], u), tipo) for u, tipo in parser.risorse]
    viste, rotti, n = set(), [], 0
    while coda:
        url, tipo = coda.pop(0)
        if (url in viste or not url.startswith(("http://", "https://")) or
                (solo_stesso_dominio and not stesso_sito(url, c["url"]))):
            continue
        viste.add(url)
        stato, contenuto = leggi_url(url, int(c.get("timeout", 20)))
        n += 1
        if stato != 200:
            rotti.append(f"{url[:90]} → {stato or 'niente'}")
            continue
        if tipo in ("css", "style"):
            css = contenuto.decode("utf-8", "ignore")
            for ref in re.findall(r"@import\s+(?:url\(\s*)?['\"]?([^)\"'\s;]+)", css, re.I):
                coda.append((urllib.parse.urljoin(url, ref), "css"))
            for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)", css, re.I):
                if not ref.startswith(("data:", "#")):
                    coda.append((urllib.parse.urljoin(url, ref), "font"))
    if rotti:
        return False, "file non a 200: " + "; ".join(rotti[:3])
    return True, f"pagina e {n} file caricati: 200"


def controllo_lavoro_fermo(c):
    p = pathlib.Path(os.path.expanduser(c["percorso"]))
    if not p.is_file():
        return False, "il file di esito o log non c'è"
    ore = (datetime.datetime.now().timestamp() - p.stat().st_mtime) / 3600
    massimo = float(c["ore_max"])
    if ore > massimo:
        return False, f"nessun aggiornamento da {ore:.1f} ore (massimo {massimo:g})"
    return True, f"ultimo aggiornamento {ore:.1f} ore fa"


def controllo_file_recente(c):
    p = pathlib.Path(os.path.expanduser(c["percorso"]))
    if not p.is_file():
        return False, "il file non c'è"
    ore = (datetime.datetime.now().timestamp() - p.stat().st_mtime) / 3600
    if ore > float(c.get("ore_max", 30)):
        return False, f"vecchio di {ore:.0f} ore (massimo {c.get('ore_max', 30)})"
    atteso = c.get("contiene")
    if atteso and atteso not in p.read_text(encoding="utf-8", errors="ignore"):
        return False, f"non contiene «{atteso}»"
    return True, f"aggiornato {ore:.1f} ore fa"


def controllo_comando(c):
    try:
        r = subprocess.run(c["comando"], capture_output=True, text=True, timeout=int(c.get("timeout", 60)))
    except FileNotFoundError:
        return False, "comando non trovato"
    except subprocess.TimeoutExpired:
        return False, "troppo lento (timeout)"
    if r.returncode != 0:
        return False, f"uscito con codice {r.returncode}"
    return True, "ok"


TIPI = {"url": controllo_url, "sito_browser": controllo_sito_browser,
        "file_recente": controllo_file_recente, "lavoro_fermo": controllo_lavoro_fermo,
        "comando": controllo_comando}


def avvisa(testo):
    """Notifica del sistema. Il testo passa come argomento o variabile, mai dentro un comando."""
    sistema = platform.system()
    try:
        if sistema == "Darwin":
            subprocess.run(["osascript", "-e", "on run argv", "-e",
                            'display notification (item 1 of argv) with title "Controlli di salute"',
                            "-e", "end run", testo], timeout=20)
        elif sistema == "Windows":
            script = ("Add-Type -AssemblyName System.Windows.Forms; Add-Type -AssemblyName System.Drawing; "
                      "$n = New-Object System.Windows.Forms.NotifyIcon; "
                      "$n.Icon = [System.Drawing.SystemIcons]::Warning; $n.Visible = $true; "
                      "$n.ShowBalloonTip(15000, 'Controlli di salute', $env:AVVISO_TESTO, 'Warning'); "
                      "Start-Sleep -Seconds 16; $n.Dispose()")
            subprocess.run(["powershell", "-NoProfile", "-Command", script],
                           env={**os.environ, "AVVISO_TESTO": testo[:250]}, timeout=40)
        elif shutil.which("notify-send"):
            subprocess.run(["notify-send", "Controlli di salute", testo], timeout=20)
    except Exception:
        pass  # se la notifica non parte, resta la riga nel registro
    print("AVVISO: " + testo)


def main() -> int:
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(QUI / "controlli.json"))
    ap.add_argument("--prova", action="store_true")
    a = ap.parse_args()

    try:
        config = json.loads(pathlib.Path(a.config).read_text(encoding="utf-8-sig"))
        if not isinstance(config, dict) or not isinstance(config.get("controlli"), list):
            raise ValueError("manca la lista «controlli»")
    except (OSError, ValueError) as errore:
        print(f"Config non utilizzabile ({a.config}): {errore}", file=sys.stderr)
        return 2
    file_stato = pathlib.Path(os.path.expanduser(config.get("file_stato", str(QUI / "stato.json"))))
    registro = file_stato.with_name("registro.jsonl")
    try:
        prima = json.loads(file_stato.read_text(encoding="utf-8")) if file_stato.exists() else {}
        if not isinstance(prima, dict):
            raise ValueError("non è un oggetto JSON")
    except (OSError, ValueError) as errore:
        print(f"AVVISO: stato precedente illeggibile, riparto da vuoto ({type(errore).__name__}).")
        prima = {}

    ora = {}
    cambi = []
    for c in config["controlli"]:
        nome = c.get("nome", "controllo senza nome")
        try:
            funz = TIPI.get(c.get("tipo"))
            ok, dettaglio = funz(c) if funz else (False, f"tipo sconosciuto: {c.get('tipo')}")
        except Exception as errore:
            messaggio = str(errore).replace("\n", " ").strip()[:120]
            dettaglio = f"errore: {type(errore).__name__}: {messaggio or 'senza dettagli'}"
            ok = False
        ora[nome] = {"ok": ok, "dettaglio": dettaglio}
        print(f"{'OK   ' if ok else 'ROTTO'} {nome}: {dettaglio}")
        era_ok = prima.get(nome, {}).get("ok", True)  # alla prima volta, «ok» è lo stato di partenza
        if era_ok and not ok:
            cambi.append(f"ROTTO {nome}: {dettaglio}")
        elif not era_ok and ok:
            cambi.append(f"di nuovo ok: {nome}")

    if a.prova:
        print("\n(prova: nessun avviso, stato non salvato)")
        return 0 if all(v["ok"] for v in ora.values()) else 1

    file_stato.parent.mkdir(parents=True, exist_ok=True)
    file_stato.write_text(json.dumps(ora, ensure_ascii=False, indent=1), encoding="utf-8")
    quando = datetime.datetime.now().isoformat(timespec="seconds")
    with registro.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"quando": quando, "rotti": [k for k, v in ora.items() if not v["ok"]],
                            "cambi": cambi}, ensure_ascii=False) + "\n")
    if cambi:
        avvisa(" | ".join(cambi))
    return 0 if all(v["ok"] for v in ora.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
