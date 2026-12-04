#!/usr/bin/env python3
"""Prepara in modo deterministico la classificazione del piano di upgrade.

Legge l'indice, lo stato e `studio-segni.json`, scritto da `studia` così:
  {"schede": {"slug": {"esito": "si|in parte|no|non so", "prova": "..."}},
   "capacita_avanzate": [{"capacita": "...", "prova": "...", "schede": ["slug"]}]}

Uso:
  prepara_piano.py --stato <stato.json> --studio <studio-segni.json>
                   [--catalogo <catalogo-indice.json>] [--output <file.json>]

Se --output manca, scrive piano-preparato.json accanto allo stato.
Codici di uscita: 0 fatto, 1 dati non validi, 2 errore d'uso.
Solo libreria standard di Python 3.
"""
import argparse
import json
import os
import sys
import tempfile
import time


QUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO_PREDEFINITO = os.path.realpath(os.path.join(QUI, "..", "catalogo-indice.json"))
ESITI = {"si", "in parte", "no", "non so"}
GRUPPI = ("1-non-perdere", "2-non-rispiegare", "3-non-rifare", "4-delegare")
RANGO_GRUPPO = {nome: n for n, nome in enumerate(GRUPPI)}
RANGO_TONO = {"T0": 0, "T1": 1, "T2": 2, "T3": 3}
RANGO_LIVELLO = {"base": 0, "medio": 1, "avanzato": 2}
ALIAS_AREE = {"automazioni_canali": "automazioni", "sicurezza_ripristino": "sicurezza"}


class DatiNonValidi(Exception):
    pass


def carica(percorso, nome):
    try:
        with open(percorso, encoding="utf-8") as fh:
            dati = json.load(fh)
    except (OSError, ValueError) as exc:
        raise DatiNonValidi("%s non leggibile: %s" % (nome, exc))
    if not isinstance(dati, dict):
        raise DatiNonValidi("%s deve contenere un oggetto JSON" % nome)
    return dati


def dati_area(stato, area):
    aree = stato.get("aree") or {}
    dati = aree.get(area)
    if not isinstance(dati, dict) or dati.get("voto") is None:
        dati = aree.get(ALIAS_AREE.get(area, ""), dati)
    return dati if isinstance(dati, dict) else {}


def livello_massimo(voto):
    """0-1: base, 2: medio, 3: avanzato. Un voto mancante resta prudente: base."""
    try:
        voto = int(voto)
    except (TypeError, ValueError):
        voto = 0
    return 2 if voto >= 3 else 1 if voto >= 2 else 0


def ambiente(stato):
    dichiarato = str(stato.get("dove_puo_girare") or "").strip().lower()
    if dichiarato in ("server", "computer sempre acceso"):
        return 2, "server"
    if dichiarato in ("pc acceso", "pc on"):
        return 1, "PC acceso"
    if dichiarato in ("pc", "solo pc"):
        return 0, "solo PC"
    if stato.get("pc_acceso_di_notte") is True:
        return 1, "PC acceso"
    return 0, "solo PC"


def requisito_ambiente(dove):
    dove = str(dove or "PC").strip().lower()
    if dove == "server":
        return 2
    if dove == "pc acceso":
        return 1
    return 0


def motivo_non_adesso(scheda, stato, tono, voto, rango_ambiente):
    """Regole meccaniche: niente giudizio sui contenuti della scheda.

    Un server richiede `dove_puo_girare: server`; `PC acceso` richiede il PC
    acceso; il livello non supera tono e livello dell'area; una proposta resta
    fuori per T0-T1 o per un'area a 0-1; una scheda saltata non rientra subito.
    """
    richiesto = requisito_ambiente(scheda.get("dove_gira"))
    if richiesto > rango_ambiente:
        return "serve un server" if richiesto == 2 else "serve il PC acceso"
    livello = RANGO_LIVELLO.get(str(scheda.get("livello") or "medio").lower(), 1)
    if livello > RANGO_TONO.get(tono, 0) or livello > livello_massimo(voto):
        return "livello fuori portata adesso"
    if scheda.get("stato_tipo") == "proposta" and (RANGO_TONO.get(tono, 0) <= 1 or livello_massimo(voto) == 0):
        return "è una proposta: prima vengono le basi"
    slug = scheda.get("slug", "")
    if any(slug == str(x) or slug in str(x).split() for x in (stato.get("saltati") or [])):
        return "l'hai saltata in questo giro"
    area_stato = str(dati_area(stato, scheda.get("area_onboarding", "")).get("stato") or "").lower()
    if "non serve" in area_stato or "not needed" in area_stato:
        return "questa area non serve adesso"
    return ""


def voce(scheda, esito, prova, motivo=""):
    chiavi = ("slug", "titolo", "titolo_en", "scheda", "scheda_en", "area_onboarding",
              "gruppo_piano", "dove_gira", "livello", "costo", "stato_tipo", "pacchetto",
              "problema", "quando_non_serve")
    fuori = {k: scheda.get(k, "") for k in chiavi}
    fuori.update({"esito_studio": esito, "prova": prova, "motivo": motivo})
    return fuori


def primi_tre(adatte):
    scelti, per_gruppo = [], {}
    for x in adatte:
        gruppo = x.get("gruppo_piano")
        if per_gruppo.get(gruppo, 0) >= 2:
            continue
        scelti.append(x)
        per_gruppo[gruppo] = per_gruppo.get(gruppo, 0) + 1
        if len(scelti) == 3:
            break
    return scelti


def prepara(catalogo, stato, studio):
    schede = catalogo.get("schede")
    if not isinstance(schede, list) or not schede:
        raise DatiNonValidi("il catalogo non contiene schede")
    esiti = studio.get("schede", studio)
    if not isinstance(esiti, dict):
        raise DatiNonValidi("studio-segni.json non contiene l'oggetto schede")
    slugs = {s.get("slug") for s in schede}
    sconosciuti = sorted(set(esiti) - slugs - {"capacita_avanzate"})
    if sconosciuti:
        raise DatiNonValidi("slug non presenti nel catalogo: " + ", ".join(sconosciuti))

    tono = str(stato.get("tono") or "T0").upper()
    if tono not in RANGO_TONO:
        raise DatiNonValidi("tono non valido nello stato: " + tono)
    rango_ambiente, nome_ambiente = ambiente(stato)
    sezioni = {k: [] for k in ("adatte", "migliorabili", "ce_l_hai", "da_chiarire", "non_adesso")}

    for posizione, scheda in enumerate(schede):
        slug = scheda.get("slug")
        trovato = esiti.get(slug, {"esito": "non so", "prova": ""})
        if not isinstance(trovato, dict):
            raise DatiNonValidi("esito non valido per " + str(slug))
        esito = str(trovato.get("esito") or "non so").strip().lower()
        if esito not in ESITI:
            raise DatiNonValidi("esito non valido per %s: %s" % (slug, esito))
        prova = str(trovato.get("prova") or "").strip()
        area = dati_area(stato, scheda.get("area_onboarding", ""))
        motivo = motivo_non_adesso(scheda, stato, tono, area.get("voto"), rango_ambiente)
        x = voce(scheda, esito, prova, motivo)
        x["_posizione"] = posizione
        if esito == "si":
            sezione = "ce_l_hai"
        elif esito == "in parte":
            sezione = "migliorabili"
        elif motivo:
            sezione = "non_adesso"
        elif esito == "no":
            sezione = "adatte"
        else:
            sezione = "da_chiarire"
        sezioni[sezione].append(x)

    def ordine(x):
        return (RANGO_GRUPPO.get(x.get("gruppo_piano"), len(GRUPPI)), x["_posizione"])

    for nome in sezioni:
        sezioni[nome].sort(key=ordine)
        for x in sezioni[nome]:
            del x["_posizione"]
    inizio = primi_tre(sezioni["adatte"])
    slug_inizio = [x["slug"] for x in inizio]
    capacita = studio.get("capacita_avanzate") or []
    if not isinstance(capacita, list):
        raise DatiNonValidi("capacita_avanzate deve essere una lista")
    totali = {nome: len(voci) for nome, voci in sezioni.items()}
    return {
        "versione": 1, "tono": tono, "ambiente": nome_ambiente,
        "totale_catalogo": len(schede), "inizia_da_qui": inizio,
        "altri_adatti": [x for x in sezioni["adatte"] if x["slug"] not in slug_inizio],
        "altri_migliorabili": sezioni["migliorabili"],
        "ce_l_hai": sezioni["ce_l_hai"], "da_chiarire": sezioni["da_chiarire"],
        "non_adesso": sezioni["non_adesso"], "capacita_avanzate": capacita, "totali": totali,
    }


def scrivi_atomico(percorso, dati):
    cartella = os.path.dirname(os.path.abspath(percorso))
    os.makedirs(cartella, exist_ok=True)
    fd, temporaneo = tempfile.mkstemp(dir=cartella, prefix=".piano-preparato-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(dati, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(temporaneo, percorso)
    except Exception:
        try:
            os.unlink(temporaneo)
        except OSError:
            pass
        raise


def main(argv=None):
    ap = argparse.ArgumentParser(description="Prepara classificazione, ordine, primi tre e conteggi del piano.")
    ap.add_argument("--catalogo", default=CATALOGO_PREDEFINITO, help="catalogo-indice.json")
    ap.add_argument("--stato", required=True, help="second-brain/.onboarding/stato.json")
    ap.add_argument("--studio", required=True, help="second-brain/studio-segni.json")
    ap.add_argument("--output", help="JSON da scrivere (predefinito: accanto allo stato)")
    args = ap.parse_args(argv)
    iniziato = time.monotonic()
    try:
        dati = prepara(carica(args.catalogo, "catalogo"), carica(args.stato, "stato"),
                       carica(args.studio, "studio"))
        output = args.output or os.path.join(os.path.dirname(os.path.abspath(args.stato)), "piano-preparato.json")
        scrivi_atomico(output, dati)
    except DatiNonValidi as exc:
        print("errore: " + str(exc), file=sys.stderr)
        return 1
    except OSError as exc:
        print("errore di scrittura: " + str(exc), file=sys.stderr)
        return 1
    millisecondi = round((time.monotonic() - iniziato) * 1000)
    t = dati["totali"]
    print("preparato: %s" % output)
    print("%d schede: %d adatte, %d migliorabili, %d già presenti, %d da chiarire, %d non adesso; %d ms"
          % (dati["totale_catalogo"], t["adatte"], t["migliorabili"], t["ce_l_hai"],
             t["da_chiarire"], t["non_adesso"], millisecondi))
    return 0


if __name__ == "__main__":
    sys.exit(main())
