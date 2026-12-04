#!/usr/bin/env python3
"""Controlla completezza e conteggi di PIANO-UPGRADE.md.

Verifica che ogni scheda del catalogo compaia una volta sola, che i link
puntino a schede esistenti, che «Inizia da qui» contenga tre voci, che ogni
confronto abbia esito, prova e perché, e che il conteggio finale coincida con
le sezioni e con il totale del catalogo.

Uso:
  controlla_piano.py <PIANO-UPGRADE.md> [--catalogo <catalogo-indice.json>]

Codici di uscita: 0 piano valido, 1 errori trovati, 2 errore d'uso.
Solo libreria standard di Python 3.
"""
import argparse
import collections
import json
import os
import re
import sys


QUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO_PREDEFINITO = os.path.realpath(os.path.join(QUI, "..", "catalogo-indice.json"))
LINK = re.compile(
    r"\]\((?:https://github\.com/[^ )]+/blob/main/)?((?:catalogo|catalog)/[^ )#]+\.md)(?:#[^ )]+)?\)"
)


def nome_sezione(titolo):
    t = titolo.strip().casefold()
    if t.startswith(("inizia da qui", "start here")):
        return "inizia"
    if t.startswith(("tutti gli altri miglioramenti", "all the other improvements")):
        return "altri_adatti"
    if t.startswith(("ce l'hai, migliorabile", "you have it, could be better")):
        return "migliorabili"
    if t.startswith(("ce l'hai già", "you already have it")):
        return "ce_l_hai"
    if t.startswith(("da chiarire", "to clarify")):
        return "da_chiarire"
    if t.startswith(("non adesso", "not now")):
        return "non_adesso"
    return "altro"


def carica_catalogo(percorso):
    try:
        with open(percorso, encoding="utf-8") as fh:
            dati = json.load(fh)
    except (OSError, ValueError) as exc:
        raise ValueError("catalogo non leggibile: %s" % exc)
    schede = dati.get("schede") if isinstance(dati, dict) else None
    if not isinstance(schede, list) or not schede:
        raise ValueError("il catalogo non contiene schede")
    per_percorso = {}
    for scheda in schede:
        for campo in ("scheda", "scheda_en"):
            if scheda.get(campo):
                per_percorso[scheda[campo]] = scheda["slug"]
    return {s["slug"] for s in schede}, per_percorso


def leggi_piano(percorso):
    try:
        with open(percorso, encoding="utf-8") as fh:
            return fh.read()
    except OSError as exc:
        raise ValueError("piano non leggibile: %s" % exc)


def link_per_sezione(testo, per_percorso, errori):
    sezioni = collections.defaultdict(list)
    corrente = "altro"
    tutti = []
    for numero, riga in enumerate(testo.splitlines(), 1):
        m_titolo = re.match(r"^##\s+(.+)$", riga)
        if m_titolo:
            corrente = nome_sezione(m_titolo.group(1))
        for percorso in LINK.findall(riga):
            slug = per_percorso.get(percorso)
            if not slug:
                errori.append("riga %d: il link non punta a una scheda del catalogo: %s" % (numero, percorso))
                continue
            tutti.append(slug)
            sezioni[corrente].append(slug)
            if corrente in ("migliorabili", "ce_l_hai"):
                esito = re.search(
                    r"\b(il tuo è migliore|equivalente|il kit aggiunge|yours is better|equivalent|the kit adds)\b",
                    riga, re.I)
                prova = re.search(r"\b(prova|evidence):", riga, re.I)
                perche = re.search(r"\b(perché|why):", riga, re.I)
                if not (esito and prova and perche):
                    errori.append("riga %d: confronto incompleto per %s: servono esito, Prova e Perché"
                                   % (numero, slug))
    return sezioni, tutti


def conteggio_dichiarato(testo):
    it = re.search(
        r"\*\*In tutto\s+(\d+)\s+schede:\*\*\s*(\d+)\s+adatte,\s*(\d+)\s+migliorabili,\s*"
        r"(\d+)\s+che hai già,\s*(\d+)\s+da chiarire,\s*(\d+)\s+non adesso", testo, re.I)
    en = re.search(
        r"\*\*(\d+)\s+cards in all:\*\*\s*(\d+)\s+fit,\s*(\d+)\s+could be better,\s*"
        r"(\d+)\s+you already have,\s*(\d+)\s+to clarify,\s*(\d+)\s+not now", testo, re.I)
    m = it or en
    return tuple(map(int, m.groups())) if m else None


def controlla(testo, slugs_catalogo, per_percorso):
    errori = []
    sezioni, tutti = link_per_sezione(testo, per_percorso, errori)
    contati = collections.Counter(tutti)
    mancanti = sorted(slugs_catalogo - set(contati))
    doppi = sorted(slug for slug, n in contati.items() if n > 1)
    if mancanti:
        errori.append("schede mancanti (%d): %s" % (len(mancanti), ", ".join(mancanti)))
    if doppi:
        errori.append("schede presenti più di una volta: " + ", ".join(doppi))
    if len(sezioni["inizia"]) != 3:
        errori.append("«Inizia da qui» contiene %d schede, non 3" % len(sezioni["inizia"]))

    dichiarato = conteggio_dichiarato(testo)
    if dichiarato is None:
        errori.append("conteggio finale non trovato o formato non riconosciuto")
        return errori
    totale, adatte, migliorabili, ce_l_hai, da_chiarire, non_adesso = dichiarato
    veri = (
        len(sezioni["inizia"]) + len(sezioni["altri_adatti"]),
        len(sezioni["migliorabili"]), len(sezioni["ce_l_hai"]),
        len(sezioni["da_chiarire"]), len(sezioni["non_adesso"]),
    )
    dichiarati = (adatte, migliorabili, ce_l_hai, da_chiarire, non_adesso)
    nomi = ("adatte", "migliorabili", "ce l'hai già", "da chiarire", "non adesso")
    for nome, scritto, vero in zip(nomi, dichiarati, veri):
        if scritto != vero:
            errori.append("conteggio %s: scritto %d, nelle sezioni %d" % (nome, scritto, vero))
    if totale != len(slugs_catalogo):
        errori.append("totale finale: scritto %d, catalogo %d" % (totale, len(slugs_catalogo)))
    if sum(dichiarati) != totale:
        errori.append("la somma finale è %d, non %d" % (sum(dichiarati), totale))
    if sum(veri) != len(slugs_catalogo):
        errori.append("le sezioni contengono %d schede, il catalogo %d" % (sum(veri), len(slugs_catalogo)))
    return errori


def main(argv=None):
    ap = argparse.ArgumentParser(description="Controlla completezza, link, primi tre e conteggi del piano.")
    ap.add_argument("piano", help="PIANO-UPGRADE.md")
    ap.add_argument("--catalogo", default=CATALOGO_PREDEFINITO, help="catalogo-indice.json")
    args = ap.parse_args(argv)
    try:
        slugs, per_percorso = carica_catalogo(args.catalogo)
        testo = leggi_piano(args.piano)
    except ValueError as exc:
        print("errore: " + str(exc), file=sys.stderr)
        return 2
    errori = controlla(testo, slugs, per_percorso)
    if errori:
        for errore in errori:
            print("errore: " + errore, file=sys.stderr)
        return 1
    print("piano valido: %d schede, confronti, conteggi e link corretti" % len(slugs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
