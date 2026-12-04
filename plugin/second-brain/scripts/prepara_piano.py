#!/usr/bin/env python3
"""Prepara in modo deterministico la classificazione del piano di upgrade.

Legge l'indice, lo stato e `studio-segni.json`, scritto da `studia` così:
  {"schede": {"slug": {"esito": "si|in parte|no|non so", "prova": "..."}},
   "ha_server": {"esito": "si|no|non so", "prova": "..."},
   "usa_git": {"esito": "si|no|non so", "prova": "..."},
   "capacita_avanzate": [{"capacita": "...", "prova": "...", "schede": ["slug"]}]}
Esiti accettati (maiuscole e accenti non contano): si/sì/yes, in parte/partly, no,
non so/unknown. Un «si» o «in parte» senza prova vale «non so». Mancano slug del
catalogo: errore (uscita 1) con l'elenco. Slug che il catalogo non ha: avviso.
`ha_server` dice se la persona ha un server (vedi agents/studia.md): vale solo se lo stato
non dichiara già `dove_puo_girare` e rende possibili le schede da server.

Uso:
  prepara_piano.py --stato <stato.json> --studio <studio-segni.json>
                   [--catalogo <catalogo-indice.json>] [--output <file.json>]

Se --output manca, scrive piano-preparato.json accanto allo stato.
Su stdout stampa un riassunto compatto (conteggi, primi tre, un elenco per sezione):
si legge quello, non l'intero JSON. Gli avvisi vanno su stderr.
Codici di uscita: 0 fatto, 1 dati non validi, 2 errore d'uso.
Solo libreria standard di Python 3.
"""
import argparse
import json
import os
import sys
import tempfile
import time
import unicodedata


QUI = os.path.dirname(os.path.abspath(__file__))
CATALOGO_PREDEFINITO = os.path.realpath(os.path.join(QUI, "..", "catalogo-indice.json"))
ESITI = {"si": "si", "yes": "si", "in parte": "in parte", "partly": "in parte",
         "partially": "in parte", "partial": "in parte", "no": "no",
         "non so": "non so", "unknown": "non so"}
CHIAVI_STUDIO = ("capacita_avanzate", "ha_server", "schede", "usa_git")
GRUPPI = ("1-non-perdere", "2-non-rispiegare", "3-non-rifare", "4-delegare")
RANGO_GRUPPO = {nome: n for n, nome in enumerate(GRUPPI)}
RANGO_TONO = {"T0": 0, "T1": 1, "T2": 2, "T3": 3}
RANGO_LIVELLO = {"base": 0, "medio": 1, "avanzato": 2}
# Dentro ogni gruppo vengono prima queste, nell'ordine scritto: è l'ordine in cui l'autore
# le consiglierebbe a chi non ha niente (prima una copia fuori dal PC, poi le chiavi, poi i permessi;
# prima le correzioni scritte, poi il resto). Le schede non elencate seguono per livello
# (base prima di medio), area e posizione nel catalogo.
PRIORITA = (
    "sicurezza-copia-settimanale", "sicurezza-backup-notturno", "sicurezza-copie-datate",
    "sicurezza-prova-ripristino", "sicurezza-niente-password-in-chat", "sicurezza-segreti-file-unico",
    "sicurezza-permessi-deny-ask", "sicurezza-commit-senza-chiavi", "hook-guardia-comandi",
    "memoria-feedback-why-how", "memoria-claude-md-a-sezioni", "memoria-indice-e-regole-doro",
    "memoria-fatti-vs-correzioni", "memoria-handoff-e-sistema", "hook-stato-a-inizio-sessione",
    "skill-pipeline-di-lavoro", "agenti-revisore-prima-di-mandare", "ricerca-archivio-soluzioni",
)
RANGO_PRIORITA = {slug: n for n, slug in enumerate(PRIORITA)}
ORDINE_FAMIGLIE = ("sicurezza", "memoria", "ricerca", "impara", "skill", "agenti", "automazioni", "canali")
# Schede che servono solo a chi usa git: se lo studio dice che non lo usa, «non adesso».
RICHIEDE_GIT = ("sicurezza-commit-senza-chiavi", "sicurezza-repo-solo-private")
ALIAS_AREE = {"automazioni_canali": "automazioni", "sicurezza_ripristino": "sicurezza"}


class DatiNonValidi(Exception):
    pass


def normalizza(testo):
    """Minuscolo, senza accenti, spazi singoli: «Sì » e «si» diventano uguali."""
    t = unicodedata.normalize("NFKD", str(testo or ""))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(t.casefold().split())


def esito_normale(grezzo, prova):
    """(esito, prova). Un esito sconosciuto e' un errore; sì/in parte senza prova valgono «non so»."""
    esito = ESITI.get(normalizza(grezzo))
    if esito is None:
        return None, prova
    if esito in ("si", "in parte") and not prova:
        return "non so", prova
    return esito, prova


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


def ambiente(stato, ha_server="non so"):
    """Dove puo' girare la persona. Una risposta esplicita dello stato vince; se manca, un
    server trovato dallo studio (`ha_server: si`) vale come server; poi il PC acceso di notte."""
    dichiarato = str(stato.get("dove_puo_girare") or "").strip().lower()
    if dichiarato in ("server", "computer sempre acceso"):
        return 2, "server"
    if dichiarato in ("pc acceso", "pc on"):
        return 1, "PC acceso"
    if dichiarato in ("pc", "solo pc"):
        return 0, "solo PC"
    if ha_server == "si":
        return 2, "server (visto dallo studio)"
    if stato.get("pc_acceso_di_notte") is True:
        return 1, "PC acceso"
    return 0, "solo PC"


def requisito_ambiente(scheda):
    """0 PC, 1 PC acceso, 2 server. Una scheda da server con stato_tipo «pc» e' la versione
    per PC di una cosa che l'autore fa su un server: il requisito e' il PC."""
    dove = str(scheda.get("dove_gira") or "PC").strip().lower()
    if dove == "server":
        return 0 if scheda.get("stato_tipo") == "pc" else 2
    if dove == "pc acceso":
        return 1
    return 0


def slug_saltati(stato):
    """Slug saltati in questo giro: voci di `saltati` (testo o {"slug", "data"}) e missioni
    con stato «saltata» (campo `slug` della missione, altrimenti l'id)."""
    fuori = set()
    saltati = stato.get("saltati")
    for x in saltati if isinstance(saltati, list) else []:
        if isinstance(x, dict):
            if x.get("slug"):
                fuori.add(str(x["slug"]))
        else:
            fuori.update(str(x).split())
    missioni = stato.get("missioni")
    for m in missioni if isinstance(missioni, list) else []:
        if isinstance(m, dict) and m.get("stato") == "saltata":
            fuori.add(str(m.get("slug") or m.get("id") or ""))
    fuori.discard("")
    return fuori


def motivo_non_adesso(scheda, stato, tono, voto, rango_ambiente, saltati=(), usa_git="non so"):
    """Regole meccaniche: niente giudizio sui contenuti della scheda.

    Un server richiede `dove_puo_girare: server`; `PC acceso` richiede il PC
    acceso; il livello non supera tono e livello dell'area; una proposta resta
    fuori per T0-T1 o per un'area a 0-1; una scheda saltata (in `saltati` o missione «saltata») non rientra subito.
    Una scheda da server con stato_tipo «pc» ha il requisito del PC.
    """
    richiesto = requisito_ambiente(scheda)
    if richiesto > rango_ambiente:
        return "serve un server" if richiesto == 2 else "serve il PC acceso"
    livello = RANGO_LIVELLO.get(str(scheda.get("livello") or "medio").lower(), 1)
    if livello > RANGO_TONO.get(tono, 0) or livello > livello_massimo(voto):
        return "livello fuori portata adesso"
    if scheda.get("stato_tipo") == "proposta" and (RANGO_TONO.get(tono, 0) <= 1 or livello_massimo(voto) == 0):
        return "è una proposta: prima vengono le basi"
    slug = scheda.get("slug", "")
    if slug in RICHIEDE_GIT and usa_git == "no":
        return "non usi git: serve solo a chi lo usa"
    if slug in saltati:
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
    """Fino a tre voci, al massimo due per gruppo. Se i gruppi diversi non bastano, il posto
    si riempie anche dallo stesso gruppo; con meno di tre adatte ne escono min(3, adatte)."""
    voluti = min(3, len(adatte))
    scelti, per_gruppo = [], {}
    for x in adatte:
        gruppo = x.get("gruppo_piano")
        if per_gruppo.get(gruppo, 0) >= 2:
            continue
        scelti.append(x)
        per_gruppo[gruppo] = per_gruppo.get(gruppo, 0) + 1
        if len(scelti) == voluti:
            break
    for x in adatte:
        if len(scelti) >= voluti:
            break
        if x not in scelti:
            scelti.append(x)
    return [x for x in adatte if x in scelti]


def leggi_ha_server(studio, avvisi, chiave="ha_server"):
    grezzo = studio.get(chiave)
    if grezzo is None:
        return "non so"
    if isinstance(grezzo, dict):
        esito, prova = grezzo.get("esito"), str(grezzo.get("prova") or "").strip()
    else:
        esito, prova = grezzo, ""
    normale, _ = esito_normale(esito, prova)
    if normale is None or normale == "in parte":
        avvisi.append("%s: valore non riconosciuto (%s), vale «non so»" % (chiave, esito))
        return "non so"
    return normale


def prepara(catalogo, stato, studio, avvisi=None):
    avvisi = avvisi if avvisi is not None else []
    grezze = catalogo.get("schede")
    if not isinstance(grezze, list):
        raise DatiNonValidi("il catalogo non contiene schede")
    schede = []
    for n, x in enumerate(grezze, 1):
        if isinstance(x, dict) and x.get("slug"):
            schede.append(x)
        else:
            avvisi.append("voce %d del catalogo saltata: non e' un oggetto con uno slug" % n)
    if not schede:
        raise DatiNonValidi("il catalogo non contiene schede")
    esiti = studio.get("schede")
    if esiti is None:
        esiti = {k: v for k, v in studio.items() if k not in CHIAVI_STUDIO}
    if not isinstance(esiti, dict):
        raise DatiNonValidi("studio-segni.json non contiene l'oggetto schede")
    slugs = {s["slug"] for s in schede}
    mancanti = sorted(slugs - set(esiti))
    if mancanti:
        raise DatiNonValidi("mancano %d schede in studio-segni.json (riscrivilo con tutte le schede): %s"
                            % (len(mancanti), ", ".join(mancanti)))
    sconosciuti = sorted(set(esiti) - slugs)
    if sconosciuti:
        avvisi.append("slug non presenti nel catalogo, ignorati: " + ", ".join(sconosciuti))

    tono = str(stato.get("tono") or "T0").upper()
    if tono not in RANGO_TONO:
        raise DatiNonValidi("tono non valido nello stato: " + tono)
    ha_server = leggi_ha_server(studio, avvisi)
    usa_git = leggi_ha_server(studio, avvisi, "usa_git")
    rango_ambiente, nome_ambiente = ambiente(stato, ha_server)
    saltati = slug_saltati(stato)
    sezioni = {k: [] for k in ("adatte", "migliorabili", "ce_l_hai", "da_chiarire", "non_adesso")}

    for posizione, scheda in enumerate(schede):
        slug = scheda.get("slug")
        trovato = esiti[slug]
        if isinstance(trovato, str):
            trovato = {"esito": trovato, "prova": ""}
        if not isinstance(trovato, dict):
            raise DatiNonValidi("esito non valido per " + str(slug))
        prova = str(trovato.get("prova") or "").strip()
        esito, prova = esito_normale(trovato.get("esito") or "non so", prova)
        if esito is None:
            raise DatiNonValidi("esito non valido per %s: %s (ammessi: si, in parte, no, non so)"
                                % (slug, trovato.get("esito")))
        area = dati_area(stato, scheda.get("area_onboarding", ""))
        motivo = motivo_non_adesso(scheda, stato, tono, area.get("voto"), rango_ambiente, saltati, usa_git)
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
        famiglia = str(x["slug"]).split("-", 1)[0]
        return (RANGO_GRUPPO.get(x.get("gruppo_piano"), len(GRUPPI)),
                RANGO_PRIORITA.get(x["slug"], len(PRIORITA)),
                RANGO_LIVELLO.get(str(x.get("livello") or "medio").lower(), 1),
                ORDINE_FAMIGLIE.index(famiglia) if famiglia in ORDINE_FAMIGLIE else len(ORDINE_FAMIGLIE),
                x["_posizione"])

    for nome in sezioni:
        sezioni[nome].sort(key=ordine)
        for x in sezioni[nome]:
            del x["_posizione"]
    inizio = primi_tre(sezioni["adatte"])
    slug_inizio = [x["slug"] for x in inizio]
    # I primi tre li propone lo script; il modello può sostituirli solo con altri candidati
    # (le prime 6 adatte nell'ordine), se la prova della persona lo giustifica.
    candidati = [x["slug"] for x in sezioni["adatte"][:max(6, len(inizio))]]
    capacita = studio.get("capacita_avanzate") or []
    if not isinstance(capacita, list):
        raise DatiNonValidi("capacita_avanzate deve essere una lista")
    totali = {nome: len(voci) for nome, voci in sezioni.items()}
    return {
        "versione": 1, "tono": tono, "ambiente": nome_ambiente, "ha_server": ha_server,
        "totale_catalogo": len(schede), "inizia_da_qui": inizio, "candidati_inizio": candidati,
        "altri_adatti": [x for x in sezioni["adatte"] if x["slug"] not in slug_inizio],
        "altri_migliorabili": sezioni["migliorabili"],
        "ce_l_hai": sezioni["ce_l_hai"], "da_chiarire": sezioni["da_chiarire"],
        "non_adesso": sezioni["non_adesso"], "capacita_avanzate": capacita, "totali": totali,
    }


PAROLA_MOTIVO = (("server", "server"), ("pc acceso", "pc-acceso"), ("livello", "livello"),
                 ("proposta", "proposta"), ("saltata", "saltata"), ("area", "area"), ("git", "git"))


def parola(x, sezione):
    if sezione == "non_adesso":
        motivo = str(x.get("motivo") or "").lower()
        return next((p for k, p in PAROLA_MOTIVO if k in motivo), "altro")
    if sezione in ("inizia", "altri_adatti"):
        return str(x.get("gruppo_piano") or "-")[:1]
    return str(x.get("esito_studio") or "-").replace(" ", "-")


def riassunto(dati, percorso, millisecondi):
    """Righe compatte per la regia: conteggi, primi tre, un elenco per sezione (slug e una parola:
    gruppo 1-4, esito o motivo breve)."""
    t = dati["totali"]
    righe = ["preparato: %s" % percorso,
             "%d schede: %d adatte, %d migliorabili, %d già presenti, %d da chiarire, %d non adesso; %d ms"
             % (dati["totale_catalogo"], t["adatte"], t["migliorabili"], t["ce_l_hai"],
                t["da_chiarire"], t["non_adesso"], millisecondi),
             "tono %s, ambiente %s" % (dati["tono"], dati["ambiente"]),
             "primi tre (%d): %s" % (len(dati["inizia_da_qui"]),
                                      ", ".join(x["slug"] for x in dati["inizia_da_qui"]) or "-"),
             "candidati per i primi tre: %s" % (", ".join(dati.get("candidati_inizio") or []) or "-")]
    elenchi = (("altri_adatti", "altri_adatti"), ("altri_migliorabili", "migliorabili"),
               ("ce_l_hai", "ce_l_hai"), ("da_chiarire", "da_chiarire"), ("non_adesso", "non_adesso"))
    for chiave, nome in elenchi:
        voci = dati[chiave]
        righe.append("%s (%d): %s" % (nome, len(voci),
                                       ", ".join("%s [%s]" % (x["slug"], parola(x, nome)) for x in voci) or "-"))
    righe.append("capacita_avanzate: %d" % len(dati["capacita_avanzate"]))
    return righe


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
    avvisi = []
    try:
        dati = prepara(carica(args.catalogo, "catalogo"), carica(args.stato, "stato"),
                       carica(args.studio, "studio"), avvisi)
        output = args.output or os.path.join(os.path.dirname(os.path.abspath(args.stato)), "piano-preparato.json")
        scrivi_atomico(output, dati)
    except DatiNonValidi as exc:
        for a in avvisi:
            print("avviso: " + a, file=sys.stderr)
        print("errore: " + str(exc), file=sys.stderr)
        return 1
    except OSError as exc:
        print("errore di scrittura: " + str(exc), file=sys.stderr)
        return 1
    for a in avvisi:
        print("avviso: " + a, file=sys.stderr)
    millisecondi = round((time.monotonic() - iniziato) * 1000)
    print("\n".join(riassunto(dati, output, millisecondi)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
