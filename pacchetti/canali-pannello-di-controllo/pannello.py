#!/usr/bin/env python3
"""Genera un pannello HTML locale dai file del Second Brain Kit."""
import argparse
import html
import sys
from datetime import datetime
from pathlib import Path


SEZIONI = [
    ("Cosa aspetta me?", ("DA-APPROVARE.md",), "Nessuna coda di approvazione trovata."),
    ("Cosa sta succedendo?", ("TASK.md", "BRIEF-OGGI.md", "STATO.md"), "Nessuna board o stato trovato."),
    ("Cosa è stato prodotto?", ("ELEMENTI.md",), "Nessun catalogo delle consegne trovato."),
    ("Quanto costa?", ("CONSUMI.md", "SEMAFORO.md", "semaforo.json"), "Nessun file dei consumi trovato."),
    ("Chi può vedere cosa?", ("ACCESSI.md", "CHI-VEDE-COSA.md"), "Pagina locale: la vede chi può aprire questo file HTML."),
]
SALUTE = ("ESITO-CONTROLLI.md", "SALUTE.md", "controlli-esito.md")


def file_per_nome(radice, nomi):
    trovati = []
    for nome in nomi:
        trovati.extend(p for p in radice.rglob(nome) if p.is_file())
    return sorted(set(trovati), key=lambda p: (p.stat().st_mtime, str(p)), reverse=True)


def brief_recente(radice):
    candidati = [p for p in radice.rglob("BRIEF*.md") if p.is_file()]
    return max(candidati, key=lambda p: (p.stat().st_mtime, str(p))) if candidati else None


def blocco_file(radice, percorso):
    testo = percorso.read_text(encoding="utf-8", errors="replace")
    relativo = percorso.relative_to(radice)
    return (f'<article><h3>{html.escape(str(relativo))}</h3>'
            f'<pre>{html.escape(testo)}</pre></article>')


def pagina(radice):
    blocchi = []
    for titolo, nomi, vuoto in SEZIONI:
        file = file_per_nome(radice, nomi)
        if titolo == "Cosa sta succedendo?":
            brief = brief_recente(radice)
            if brief and brief not in file:
                file.append(brief)
            for controllo in file_per_nome(radice, SALUTE):
                if controllo not in file:
                    file.append(controllo)
        contenuto = "".join(blocco_file(radice, p) for p in file[:8])
        if not contenuto:
            contenuto = f'<p class="vuoto">{html.escape(vuoto)}</p>'
        blocchi.append(f'<section><h2>{html.escape(titolo)}</h2>{contenuto}</section>')
    aggiornato = datetime.now().astimezone().strftime("%d/%m/%Y %H:%M %Z")
    return """<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pannello di controllo</title><style>
:root{color-scheme:light dark;--bg:#f4f4f0;--card:#fff;--ink:#17202a;--muted:#667085;--line:#d7d9de}
@media(prefers-color-scheme:dark){:root{--bg:#101317;--card:#191e24;--ink:#f3f5f7;--muted:#aab2bd;--line:#343b44}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:1180px;margin:auto;padding:32px 18px 64px}header{margin-bottom:28px}h1{font-size:clamp(34px,6vw,64px);line-height:1;margin:0 0 10px}header p,.vuoto{color:var(--muted)}
.griglia{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}section{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;min-width:0}section:first-child{border-top:5px solid #e45858}h2{font-size:22px;margin:0 0 16px}h3{font-size:13px;color:var(--muted);margin:18px 0 6px;word-break:break-all}pre{white-space:pre-wrap;overflow-wrap:anywhere;margin:0;padding:14px;background:var(--bg);border-radius:10px;font:14px/1.45 ui-monospace,monospace}
</style></head><body><main><header><h1>Il lavoro, in un posto</h1><p>Aggiornato: """ + html.escape(aggiornato) + """. Pagina locale, nessun server.</p></header><div class="griglia">""" + "".join(blocchi) + """</div></main></body></html>"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cartella", required=True, help="radice dei file del kit")
    parser.add_argument("--uscita", help="file HTML; default: <cartella>/pannello.html")
    args = parser.parse_args(argv)
    radice = Path(args.cartella).expanduser().resolve()
    if not radice.is_dir():
        print(f"Cartella non trovata: {radice}", file=sys.stderr)
        return 2
    uscita = Path(args.uscita).expanduser() if args.uscita else radice / "pannello.html"
    try:
        uscita.parent.mkdir(parents=True, exist_ok=True)
        uscita.write_text(pagina(radice), encoding="utf-8")
    except OSError as errore:
        print(f"Pannello non scritto: {errore}", file=sys.stderr)
        return 1
    print(f"Pannello scritto: {uscita}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
