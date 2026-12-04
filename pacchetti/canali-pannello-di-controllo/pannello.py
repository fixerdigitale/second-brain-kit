#!/usr/bin/env python3
"""Genera un pannello HTML locale dai file del Second Brain Kit."""
import argparse
import html
import json
import sys
from datetime import datetime
from pathlib import Path


SEZIONI = [
    ("Cosa aspetta me?", ("DA-APPROVARE.md", "DA-RIVEDERE.md"), "Nessuna coda di approvazione trovata."),
    ("Cosa sta succedendo?", ("TASK.md", "BRIEF-OGGI.md", "STATO.md"), "Nessuna board o stato trovato."),
    ("Cosa è stato prodotto?", ("ELEMENTI.md",), "Nessun catalogo delle consegne trovato."),
    ("Quanto costa?", ("CONSUMI.md", "SEMAFORO.md"), "Nessun file dei consumi trovato."),
    ("Chi può vedere cosa?", ("ACCESSI.md", "CHI-VEDE-COSA.md"), "Pagina locale: la vede chi può aprire questo file HTML."),
]
SALUTE = ("ESITO-CONTROLLI.md", "SALUTE.md", "controlli-esito.md")
# Dove scrivono i pacchetti del kit, se non li hai spostati.
SALUTE_DEFAULT = "~/.controlli-salute/stato.json"      # sicurezza-controlli-salute
LIMITI_DEFAULT = "~/.claude/limiti-ultimi.json"         # automazioni-semaforo-consumi
MASSIMO_PER_SEZIONE = 8


def visibile(radice, percorso):
    """Salta cartelle nascoste (.git, .obsidian, .trash) e node_modules."""
    parti = percorso.relative_to(radice).parts[:-1]
    return not any(p.startswith(".") or p == "node_modules" for p in parti)


def cerca(radice, schema):
    return [p for p in radice.rglob(schema) if p.is_file() and visibile(radice, p)]


def piu_recenti(percorsi):
    return sorted(set(percorsi), key=lambda p: (p.stat().st_mtime, str(p)), reverse=True)


def file_per_nome(radice, nomi):
    trovati = []
    for nome in nomi:
        trovati.extend(cerca(radice, nome))
    return piu_recenti(trovati)


def brief_recente(radice):
    """Il brief del mattino scrive <vault>/brief/AAAA-MM-GG.md; accetta anche BRIEF*.md."""
    candidati = cerca(radice, "BRIEF*.md") + [p for p in cerca(radice, "*.md") if p.parent.name == "brief"]
    candidati = piu_recenti(candidati)
    return candidati[0] if candidati else None


def leggi_json(percorso):
    try:
        return json.loads(percorso.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def quando(secondi):
    try:
        return datetime.fromtimestamp(secondi).astimezone().strftime("%d/%m %H:%M")
    except (OverflowError, OSError, ValueError):
        return "?"


def blocco(titolo, testo):
    return f'<article><h3>{html.escape(titolo)}</h3><pre>{html.escape(testo)}</pre></article>'


def blocco_file(radice, percorso):
    testo = percorso.read_text(encoding="utf-8", errors="replace")
    return blocco(str(percorso.relative_to(radice)), testo)


def blocco_salute(percorso):
    stato = leggi_json(percorso)
    if not isinstance(stato, dict) or not stato:
        return ""
    righe = []
    for nome, esito in stato.items():
        esito = esito if isinstance(esito, dict) else {}
        segno = "OK   " if esito.get("ok") else "ROTTO"
        righe.append(f"{segno} {nome}: {esito.get('dettaglio', '')}")
    rotti = sum(1 for r in righe if r.startswith("ROTTO"))
    titolo = f"Controlli di salute ({quando(percorso.stat().st_mtime)}): " + (
        f"{rotti} da guardare" if rotti else "tutto a posto")
    return blocco(titolo, "\n".join(sorted(righe, key=lambda r: not r.startswith("ROTTO"))))


def blocco_limiti(percorso):
    dati = leggi_json(percorso)
    if not isinstance(dati, dict):
        return ""
    nomi = {"five_hour": "Finestra di 5 ore", "seven_day": "Settimana"}
    righe = []
    for chiave, nome in nomi.items():
        v = dati.get(chiave)
        if isinstance(v, dict) and v.get("used_percentage") is not None:
            righe.append(f"{nome}: {float(v['used_percentage']):.0f}% usato")
    if not righe:
        return ""
    lettura = f" (lettura del {quando(dati['ts'])})" if isinstance(dati.get("ts"), (int, float)) else ""
    return blocco("Limiti dell'abbonamento" + lettura, "\n".join(righe))


def pagina(radice, salute, limiti):
    blocchi = []
    for titolo, nomi, vuoto in SEZIONI:
        file = file_per_nome(radice, nomi)
        extra = []
        if titolo == "Cosa sta succedendo?":
            brief = brief_recente(radice)
            if brief and brief not in file:
                file.insert(0, brief)
            file += [p for p in file_per_nome(radice, SALUTE) if p not in file]
            if salute and salute.is_file():
                extra.append(blocco_salute(salute))
        if titolo == "Quanto costa?" and limiti and limiti.is_file():
            extra.append(blocco_limiti(limiti))
        contenuto = "".join(extra) + "".join(blocco_file(radice, p) for p in file[:MASSIMO_PER_SEZIONE])
        if not contenuto:
            contenuto = f'<p class="vuoto">{html.escape(vuoto)}</p>'
        blocchi.append(f'<section><h2>{html.escape(titolo)}</h2>{contenuto}</section>')
    aggiornato = datetime.now().astimezone().strftime("%d/%m/%Y %H:%M %Z")
    return """<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pannello di controllo</title><style>
:root{color-scheme:light dark;--bg:#f4f4f0;--card:#fff;--ink:#17202a;--muted:#5b6474;--line:#d7d9de}
@media(prefers-color-scheme:dark){:root{--bg:#101317;--card:#191e24;--ink:#f3f5f7;--muted:#aab2bd;--line:#343b44}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:1180px;margin:auto;padding:32px 18px 64px}header{margin-bottom:28px}h1{font-size:clamp(34px,6vw,64px);line-height:1;margin:0 0 10px}header p,.vuoto{color:var(--muted)}
.griglia{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:18px}section{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;min-width:0}section:first-child{border-top:5px solid #e45858}h2{font-size:22px;margin:0 0 16px}h3{font-size:13px;color:var(--muted);margin:18px 0 6px;overflow-wrap:anywhere}pre{white-space:pre-wrap;overflow-wrap:anywhere;margin:0;padding:14px;background:var(--bg);border-radius:10px;font:14px/1.45 ui-monospace,monospace;max-height:420px;overflow:auto}
</style></head><body><main><header><h1>Il lavoro, in un posto</h1><p>Aggiornato: """ + html.escape(aggiornato) + """. Pagina locale, nessun server.</p></header><div class="griglia">""" + "".join(blocchi) + """</div></main></body></html>"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cartella", required=True, help="radice dei file del kit (il vault)")
    parser.add_argument("--uscita", help="file HTML; default: <cartella>/pannello.html")
    parser.add_argument("--salute", default=SALUTE_DEFAULT,
                        help=f"stato dei controlli di salute; default {SALUTE_DEFAULT}")
    parser.add_argument("--limiti", default=LIMITI_DEFAULT,
                        help=f"ultima lettura dei limiti dell'abbonamento; default {LIMITI_DEFAULT}")
    args = parser.parse_args(argv)
    radice = Path(args.cartella).expanduser().resolve()
    if not radice.is_dir():
        print(f"Cartella non trovata: {radice}", file=sys.stderr)
        return 2
    uscita = Path(args.uscita).expanduser() if args.uscita else radice / "pannello.html"
    salute = Path(args.salute).expanduser() if args.salute else None
    limiti = Path(args.limiti).expanduser() if args.limiti else None
    try:
        uscita.parent.mkdir(parents=True, exist_ok=True)
        uscita.write_text(pagina(radice, salute, limiti), encoding="utf-8")
    except OSError as errore:
        print(f"Pannello non scritto: {errore}", file=sys.stderr)
        return 1
    print(f"Pannello scritto: {uscita}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
