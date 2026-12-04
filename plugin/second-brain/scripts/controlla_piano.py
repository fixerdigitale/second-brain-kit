"""Controlla completezza e conteggi di PIANO-UPGRADE.md.

Verifica che ogni scheda del catalogo compaia una volta sola, che i link
puntino a schede esistenti, che «Inizia da qui» contenga tre voci (o tutte
le adatte, se sono meno di tre), che ogni confronto abbia esito, prova e
perché, e che il conteggio finale coincida con le sezioni e con il totale
del catalogo. Il testo si normalizza prima (Unicode NFC, apostrofi
tipografici come ') e le intestazioni si riconoscono con espressioni tolleranti.

Con --preparato <piano-preparato.json> controlla anche che il modello non
abbia rifatto le scelte dello script: ogni scheda sta nella sezione decisa da
`prepara_piano.py`, i primi tre coincidono, e se un confronto dice «il tuo è
migliore» esiste la sezione «Dove il tuo setup è migliore». Regola per le
«da chiarire»: dopo la risposta della persona il modello può spostarle in
qualunque sezione; tutte le altre schede restano dove le ha messe lo script.

Uso:
  controlla_piano.py <PIANO-UPGRADE.md> [--catalogo <catalogo-indice.json>]
                     [--preparato <piano-preparato.json>]

Codici di uscita: 0 piano valido, 1 errori trovati, 2 errore d'uso.
Solo libreria standard di Python 3.
"""
import argparse
import collections
import json
import os
import re
import sys
import unicodedata


QUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO_PREDEFINITO = os.path.realpath(os.path.join(QUI, "..", "catalogo-indice.json"))
LINK = re.compile(
    r"\]\((?:https://github\.com/[^ )]+/blob/main/)?((?:catalogo|catalog)/[^ )#]+\.md)(?:#[^ )]+)?\)"
)
TITOLO = re.compile(r"^\s{0,3}##(?!#)\s*(.+?)\s*#*\s*$")
ELEMENTO = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
NOMI_SEZIONI = (
    ("inizia", r"inizia da qui|start here"),
    ("altri_adatti", r"tutti gli altri miglioramenti|all the other improvements"),
    ("migliorabili", r"ce l'?hai,?\s+migliorabile|you have it,?\s+could be better"),
    ("ce_l_hai", r"ce l'?hai\s+gia|you already have it"),
    ("migliore", r"dove il tuo setup e migliore|where your setup is better"),
    ("da_chiarire", r"da chiarire|to clarify"),
    ("non_adesso", r"non adesso|not now"),
)
ESITO = re.compile(r"\b(il tuo è migliore|equivalente|il kit aggiunge|yours is better|equivalent|the kit adds)\b", re.I)
MIGLIORE = re.compile(r"\b(il tuo è migliore|yours is better)\b", re.I)
PROVA = re.compile(r"\b(prova|evidence):", re.I)
PERCHE = re.compile(r"\b(perché|why):", re.I)
SEZIONI_DECISE = (("inizia_da_qui", "inizia"), ("altri_adatti", "altri_adatti"),
                  ("altri_migliorabili", "migliorabili"), ("ce_l_hai", "ce_l_hai"),
                  ("non_adesso", "non_adesso"), ("da_chiarire", "da_chiarire"))


def normalizza_testo(testo):
    """NFC, senza BOM, apostrofi tipografici come '."""
    testo = unicodedata.normalize("NFC", testo.lstrip("\ufeff"))
    return re.sub("[\u2018\u2019\u02bc\u00b4`]", "'", testo)


def nome_sezione(titolo):
    t = unicodedata.normalize("NFKD", normalizza_testo(titolo))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"^[\s*_\d.)\-]+", "", t.casefold()).strip()
    for nome, modello in NOMI_SEZIONI:
        if re.match(modello, t):
            return nome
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


def carica_preparato(percorso):
    try:
        with open(percorso, encoding="utf-8-sig") as fh:
            dati = json.load(fh)
    except (OSError, ValueError) as exc:
        raise ValueError("piano preparato non leggibile: %s" % exc)
    if not isinstance(dati, dict):
        raise ValueError("il piano preparato deve contenere un oggetto JSON")
    return dati


def leggi_piano(percorso):
    try:
        with open(percorso, encoding="utf-8") as fh:
            return fh.read()
    except OSError as exc:
        raise ValueError("piano non leggibile: %s" % exc)


def link_per_sezione(testo, per_percorso, errori):
    """Slug per sezione. Nelle sezioni dei confronti ogni elemento di elenco, righe di
    continuazione comprese, deve avere esito, Prova e Perché. Ritorna anche `info`: se un confronto
    dice «il tuo è migliore» e quante voci ha la sezione «Dove il tuo setup è migliore»."""
    sezioni = collections.defaultdict(list)
    corrente = "altro"
    tutti = []
    elemento = None          # (riga di inizio, righe, slug) dell'elemento aperto
    stato = {"migliore": False, "voci_sezione": 0}

    def chiudi():
        nonlocal elemento
        if elemento and elemento[2]:
            numero, righe, slugs = elemento
            blocco = " ".join(righe)
            if MIGLIORE.search(blocco):
                stato["migliore"] = True
            if not (ESITO.search(blocco) and PROVA.search(blocco) and PERCHE.search(blocco)):
                for slug in slugs:
                    errori.append("riga %d: confronto incompleto per %s: servono esito, Prova e Perché"
                                  % (numero, slug))
        elemento = None

    for numero, riga in enumerate(testo.splitlines(), 1):
        m_titolo = TITOLO.match(riga)
        if m_titolo:
            chiudi()
            corrente = nome_sezione(m_titolo.group(1))
            continue
        if corrente == "migliore" and ELEMENTO.match(riga):
            stato["voci_sezione"] += 1
        trovati = LINK.findall(riga)
        confronto = corrente in ("migliorabili", "ce_l_hai")
        if confronto:
            rientrata = bool(re.match(r"^\s{2,}\S", riga)) or riga.startswith("\t")
            if not riga.strip():
                continue
            nuovo = bool(ELEMENTO.match(riga)) or (trovati and not rientrata) or elemento is None
            if nuovo:
                chiudi()
                elemento = (numero, [riga], [])
            else:
                elemento[1].append(riga)
        for percorso in trovati:
            slug = per_percorso.get(percorso)
            if not slug:
                errori.append("riga %d: il link non punta a una scheda del catalogo: %s" % (numero, percorso))
                continue
            tutti.append(slug)
            sezioni[corrente].append(slug)
            if confronto:
                elemento[2].append(slug)
    chiudi()
    return sezioni, tutti, stato


def conteggio_dichiarato(testo):
    it = re.search(
        r"(?:\*\*)?In tutto\s+(\d+)\s+schede:(?:\*\*)?\s*(\d+)\s+adatte,\s*(\d+)\s+migliorabili,\s*"
        r"(\d+)\s+che hai già,\s*(\d+)\s+da chiarire,\s*(\d+)\s+non adesso", testo, re.I)
    en = re.search(
        r"(?:\*\*)?(\d+)\s+cards in all:(?:\*\*)?\s*(\d+)\s+fit,\s*(\d+)\s+could be better,\s*"
        r"(\d+)\s+you already have,\s*(\d+)\s+to clarify,\s*(\d+)\s+not now", testo, re.I)
    m = it or en
    return tuple(map(int, m.groups())) if m else None


def controlla(testo, slugs_catalogo, per_percorso, preparato=None):
    errori = []
    testo = normalizza_testo(testo)
    sezioni, tutti, info = link_per_sezione(testo, per_percorso, errori)
    contati = collections.Counter(tutti)
    mancanti = sorted(slugs_catalogo - set(contati))
    doppi = sorted(slug for slug, n in contati.items() if n > 1)
    if mancanti:
        errori.append("schede mancanti (%d): %s" % (len(mancanti), ", ".join(mancanti)))
    if doppi:
        errori.append("schede presenti più di una volta: " + ", ".join(doppi))
    adatte = len(sezioni["inizia"]) + len(sezioni["altri_adatti"])
    attesi = min(3, adatte)
    if preparato is not None:
        attesi = len(preparato.get("inizia_da_qui") or [])
    if len(sezioni["inizia"]) != attesi:
        errori.append("«Inizia da qui» contiene %d schede, ne servono %d" % (len(sezioni["inizia"]), attesi))
    if preparato is not None:
        errori.extend(controlla_preparato(sezioni, preparato, info))

    dichiarato = conteggio_dichiarato(testo)
    if dichiarato is None:
        errori.append("conteggio finale non trovato o formato non riconosciuto")
        return errori
    totale, adatte_scritte, migliorabili, ce_l_hai, da_chiarire, non_adesso = dichiarato
    veri = (
        adatte,
        len(sezioni["migliorabili"]), len(sezioni["ce_l_hai"]),
        len(sezioni["da_chiarire"]), len(sezioni["non_adesso"]),
    )
    dichiarati = (adatte_scritte, migliorabili, ce_l_hai, da_chiarire, non_adesso)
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


def controlla_preparato(sezioni, preparato, info):
    """Il piano non rifà le scelte di prepara_piano.py."""
    errori = []
    decise = {}
    for chiave, sezione in SEZIONI_DECISE:
        for x in preparato.get(chiave) or []:
            if isinstance(x, dict) and x.get("slug"):
                decise[x["slug"]] = sezione
    for sezione, slugs in sorted(sezioni.items()):
        if sezione == "altro":
            continue
        for slug in slugs:
            voluta = decise.get(slug)
            if voluta is None or voluta == "da_chiarire" or voluta == sezione:
                continue
            if {voluta, sezione} == {"inizia", "altri_adatti"}:
                continue   # scambio fra i primi tre e gli altri adatti: lo controlla il blocco sotto
            errori.append("%s sta in «%s», lo script l'ha messa in «%s»" % (slug, sezione, voluta))
    attesi = [x.get("slug") for x in preparato.get("inizia_da_qui") or [] if isinstance(x, dict)]
    candidati = preparato.get("candidati_inizio") or attesi
    fuori = [s for s in sezioni["inizia"] if s not in candidati]
    if fuori:
        errori.append("primi tre fuori dai candidati dello script: %s (candidati: %s)"
                      % (", ".join(fuori), ", ".join(candidati) or "-"))
    gruppi = {}
    for x in preparato.get("inizia_da_qui", []) + preparato.get("altri_adatti", []):
        if isinstance(x, dict):
            gruppi[x.get("slug")] = x.get("gruppo_piano")
    conta = {}
    for s in sezioni["inizia"]:
        conta[gruppi.get(s)] = conta.get(gruppi.get(s), 0) + 1
    if len(set(gruppi.get(c) for c in candidati)) > 1 and max(conta.values() or [0]) > 2:
        errori.append("più di due dello stesso gruppo fra i primi tre")
    if info["migliore"] and not info["voci_sezione"]:
        errori.append("un confronto dice «il tuo è migliore» ma manca la sezione «Dove il tuo setup è migliore»"
                      " (con almeno una voce)")
    return errori


def main(argv=None):
    ap = argparse.ArgumentParser(description="Controlla completezza, link, primi tre e conteggi del piano.")
    ap.add_argument("piano", help="PIANO-UPGRADE.md")
    ap.add_argument("--catalogo", default=CATALOGO_PREDEFINITO, help="catalogo-indice.json")
    ap.add_argument("--preparato", help="piano-preparato.json: controlla anche sezioni e primi tre decisi dallo script")
    args = ap.parse_args(argv)
    try:
        slugs, per_percorso = carica_catalogo(args.catalogo)
        testo = leggi_piano(args.piano)
        preparato = carica_preparato(args.preparato) if args.preparato else None
    except ValueError as exc:
        print("errore: " + str(exc), file=sys.stderr)
        return 2
    errori = controlla(testo, slugs, per_percorso, preparato)
    if errori:
        for errore in errori:
            print("errore: " + errore, file=sys.stderr)
        return 1
    print("piano valido: %d schede, confronti, conteggi e link corretti" % len(slugs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
