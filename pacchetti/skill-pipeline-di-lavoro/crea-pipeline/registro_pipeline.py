#!/usr/bin/env python3
"""Registro delle pipeline: una riga per ogni volta che una pipeline gira, e i conti che ne escono.

Una pipeline è una skill in `.claude/skills/pipeline-<nome>/` con accanto `registro.md`.
Questo script fa tre cose, senza rete e senza dipendenze:

  aggiungi <cartella-pipeline> --esito ok|corretto [--passi 2,4] [--minuti 25] [--nota "..."]
      scrive una riga nel registro (lo crea se manca).
  stato <cartella-pipeline>
      dice quante volte ha girato, quante volte è andata bene al primo colpo, quanti «ok» di fila
      ci sono adesso, quali passi vengono corretti più spesso, e cosa conviene fare dopo.
  indice <cartella-di-lavoro> [--scrivi]
      elenca le pipeline trovate in `.claude/skills/pipeline-*/`, con i loro conti; con --scrivi
      aggiorna la tabella fra i marcatori di `pipeline/INDICE.md`.

«ok» vuol dire: a ogni punto di controllo la persona ha detto sì senza correggere.
«corretto» vuol dire: almeno un passo è stato corretto (scrivi quali con --passi).

Codici di uscita: 0 fatto, 2 argomenti sbagliati o cartella mancante.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

INTESTAZIONE = """# Registro · {nome}

Una riga per ogni volta che la pipeline gira. La scrive Claude alla fine del lavoro con
`registro_pipeline.py aggiungi`. «ok» = a ogni punto di controllo è arrivato un sì senza correzioni.

| Data | Esito | Passi corretti | Minuti | Nota |
|---|---|---|---|---|
"""
INIZIO, FINE = "<!-- pipeline:inizio -->", "<!-- pipeline:fine -->"
OK_PER_PROPORRE = 5
MAI_AUTOMATICI = "invii a persone vere, spese, pubblicazioni, cancellazioni"


def scrivi_utf8(testo):
    sys.stdout.buffer.write((testo + "\n").encode("utf-8"))


def leggi_testo(percorso):
    """Legge un file UTF-8; se è salvato in un'altra codifica esce con 2 e lo dice, senza traceback."""
    try:
        return percorso.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        sys.stderr.write(f"{percorso} non è in UTF-8: riaprilo e salvalo come UTF-8, poi riprova.\n")
        sys.exit(2)


def leggi_righe(registro):
    """Le righe del registro come dizionari, nell'ordine in cui sono scritte."""
    if not registro.is_file():
        return []
    righe = []
    for linea in leggi_testo(registro).splitlines():
        celle = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celle) < 5 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", celle[0]):
            continue
        esito = celle[1].lower()
        if esito not in ("ok", "corretto"):
            continue
        passi = [p for p in re.split(r"[,\s]+", celle[2]) if p.isdigit()]
        minuti = int(celle[3]) if celle[3].isdigit() else None
        righe.append({"data": celle[0], "esito": esito, "passi": passi, "minuti": minuti, "nota": celle[4]})
    return righe


def nome_pipeline(cartella):
    skill = cartella / "SKILL.md"
    if skill.is_file():
        m = re.search(r"^name:[ \t]*(.+)$", leggi_testo(skill), re.M)
        if m:
            return m.group(1).strip().strip("'\"")
    return cartella.name


def conti(righe):
    usi = len(righe)
    ok = sum(1 for r in righe if r["esito"] == "ok")
    di_fila = 0
    for r in reversed(righe):
        if r["esito"] != "ok":
            break
        di_fila += 1
    ultimi = righe[-5:]
    frequenti = {}
    for r in ultimi:
        for p in r["passi"]:
            frequenti[p] = frequenti.get(p, 0) + 1
    minuti = [r["minuti"] for r in righe if r["minuti"] is not None]
    return {"usi": usi, "ok": ok, "di_fila": di_fila, "frequenti": frequenti, "minuti": minuti}


def consigli(c):
    if c["usi"] == 0:
        return ["Non ha ancora girato: la prima volta che la usi, scrivi la riga alla fine."]
    out = []
    if c["usi"] < 3:
        out.append("Troppo presto per cambiarla: aspetta almeno 3 giri.")
    for passo, volte in sorted(c["frequenti"].items(), key=lambda x: (-x[1], int(x[0]))):
        if volte >= 2:
            out.append(f"Il passo {passo} è stato corretto {volte} volte negli ultimi 5 giri: "
                       "rivedilo con la persona e scrivi la correzione dentro il passo.")
    if c["di_fila"] >= OK_PER_PROPORRE:
        out.append(f"{c['di_fila']} ok di fila: puoi proporre di togliere un punto di controllo. "
                   f"Decide la persona, uno alla volta. Mai per {MAI_AUTOMATICI}.")
    if not out:
        out.append("Niente da cambiare: continua a scrivere una riga a ogni giro.")
    return out


def riassunto(c):
    if c["usi"] == 0:
        return "mai usata"
    giri = "1 giro" if c["usi"] == 1 else f"{c['usi']} giri"
    testo = f"{giri}, {c['ok']} ok al primo colpo, {c['di_fila']} ok di fila"
    if len(c["minuti"]) >= 4:
        meta = len(c["minuti"]) // 2
        prima = sum(c["minuti"][:meta]) / meta
        dopo = sum(c["minuti"][meta:]) / (len(c["minuti"]) - meta)
        testo += f", minuti medi da {prima:.0f} a {dopo:.0f}"
    return testo


def cartella_valida(percorso, parser):
    cartella = Path(percorso).expanduser()
    if not cartella.is_dir():
        parser.exit(2, f"Cartella non trovata: {cartella}\n")
    return cartella


def comando_aggiungi(args, parser):
    cartella = cartella_valida(args.cartella, parser)
    if args.passi and not re.fullmatch(r"\d+(\s*,\s*\d+)*", args.passi):
        parser.exit(2, "--passi vuole numeri separati da virgole, per esempio 2,4\n")
    if args.esito == "corretto" and not args.passi:
        parser.exit(2, "Con --esito corretto scrivi quali passi con --passi (per esempio --passi 3)\n")
    if args.data:
        try:
            date.fromisoformat(args.data)
        except ValueError:
            parser.exit(2, "--data vuole una data vera nella forma AAAA-MM-GG\n")
    if args.minuti is not None and args.minuti < 0:
        parser.exit(2, "--minuti vuole un numero intero da 0 in su\n")
    registro = cartella / "registro.md"
    if not registro.is_file():
        registro.write_text(INTESTAZIONE.format(nome=nome_pipeline(cartella)), encoding="utf-8")
    nota = " ".join((args.nota or "").replace("|", "/").split())
    passi = ",".join(p.strip() for p in args.passi.split(",")) if args.passi else "-"
    minuti = str(args.minuti) if args.minuti is not None else "-"
    riga = f"| {args.data or date.today().isoformat()} | {args.esito} | {passi} | {minuti} | {nota} |\n"
    testo = leggi_testo(registro)
    if not testo.endswith("\n"):
        testo += "\n"
    registro.write_text(testo + riga, encoding="utf-8")
    c = conti(leggi_righe(registro))
    scrivi_utf8(f"Scritto in {registro}: {riassunto(c)}.")
    return 0


def comando_stato(args, parser):
    cartella = cartella_valida(args.cartella, parser)
    c = conti(leggi_righe(cartella / "registro.md"))
    scrivi_utf8(f"{nome_pipeline(cartella)}: {riassunto(c)}.")
    for consiglio in consigli(c):
        scrivi_utf8(f"- {consiglio}")
    return 0


def trova_pipeline(radice):
    skills = radice / ".claude" / "skills"
    if not skills.is_dir():
        return []
    return sorted(p for p in skills.glob("pipeline-*") if (p / "SKILL.md").is_file())


def descrizione(cartella):
    testo = leggi_testo(cartella / "SKILL.md")
    m = re.search(r"^description:[ \t]*(.*)$", testo, re.M)
    if not m:
        return ""
    valore = m.group(1).strip()
    if valore in ("", ">", "|", ">-", "|-", ">+", "|+"):
        resto = testo[m.end():].split("\n")[1:]
        pezzi = []
        for linea in resto:
            if linea.startswith((" ", "\t")) and linea.strip():
                pezzi.append(linea.strip())
            else:
                break
        valore = " ".join(pezzi)
    if len(valore) >= 2 and valore[0] == valore[-1] == "'":
        valore = valore[1:-1].replace("''", "'")
    valore = valore.strip("'\"")
    frase = re.split(r"(?<=[.!?])\s", valore, maxsplit=1)[0]
    if len(frase) > 160:
        frase = frase[:160].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return frase


def tabella_indice(radice):
    righe = ["| Pipeline | Quando si usa | Come va |", "|---|---|---|"]
    trovate = trova_pipeline(radice)
    for cartella in trovate:
        c = conti(leggi_righe(cartella / "registro.md"))
        quando = descrizione(cartella).replace("|", "/")
        righe.append(f"| `{cartella.name}` | {quando} | {riassunto(c)} |")
    if not trovate:
        righe.append("| (nessuna ancora) | | |")
    return "\n".join(righe)


def comando_indice(args, parser):
    radice = cartella_valida(args.cartella, parser)
    tabella = tabella_indice(radice)
    if not args.scrivi:
        scrivi_utf8(tabella)
        return 0
    indice = radice / "pipeline" / "INDICE.md"
    if not indice.is_file():
        parser.exit(2, f"Manca {indice}: crealo dal modello prima di aggiornarlo.\n")
    testo = leggi_testo(indice)
    if INIZIO not in testo or FINE not in testo:
        parser.exit(2, f"In {indice} mancano i marcatori {INIZIO} e {FINE}.\n")
    prima, resto = testo.split(INIZIO, 1)
    _, dopo = resto.split(FINE, 1)
    indice.write_text(f"{prima}{INIZIO}\n{tabella}\n{FINE}{dopo}", encoding="utf-8")
    scrivi_utf8(f"Aggiornato {indice}: {len(trova_pipeline(radice))} pipeline.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sotto = parser.add_subparsers(dest="comando", required=True)
    a = sotto.add_parser("aggiungi", help="scrive una riga nel registro")
    a.add_argument("cartella")
    a.add_argument("--esito", required=True, choices=("ok", "corretto"))
    a.add_argument("--passi", help="passi corretti, per esempio 2,4")
    a.add_argument("--minuti", type=int)
    a.add_argument("--nota")
    a.add_argument("--data", help="AAAA-MM-GG; di serie oggi")
    s = sotto.add_parser("stato", help="conti e consigli di una pipeline")
    s.add_argument("cartella")
    i = sotto.add_parser("indice", help="tabella delle pipeline di una cartella di lavoro")
    i.add_argument("cartella")
    i.add_argument("--scrivi", action="store_true", help="aggiorna pipeline/INDICE.md fra i marcatori")
    args = parser.parse_args(argv)
    return {"aggiungi": comando_aggiungi, "stato": comando_stato, "indice": comando_indice}[args.comando](args, parser)


if __name__ == "__main__":
    sys.exit(main())
