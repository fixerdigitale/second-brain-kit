"""prepara_piano.py classifica, ordina e conta senza affidare queste scelte al modello."""
import json

from conftest import SCRIPTS, esegui


SCRIPT = SCRIPTS / "prepara_piano.py"


def scheda(slug, gruppo, **extra):
    dati = {
        "slug": slug, "titolo": slug, "titolo_en": slug, "scheda": "catalogo/x/%s.md" % slug,
        "scheda_en": "catalog/x/%s.md" % slug, "area_onboarding": "memoria",
        "gruppo_piano": gruppo, "dove_gira": "PC", "livello": "base", "costo": "5 min",
        "stato_tipo": "uso", "pacchetto": "", "problema": "problema", "quando_non_serve": "",
    }
    dati.update(extra)
    return dati


def scrivi_json(percorso, dati):
    percorso.write_text(json.dumps(dati, ensure_ascii=False), encoding="utf-8")


def test_prepara_classifica_ordina_e_limita_i_primi_tre(tmp_path):
    catalogo = tmp_path / "catalogo.json"
    stato = tmp_path / "stato.json"
    studio = tmp_path / "studio.json"
    output = tmp_path / "preparato.json"
    schede = [
        scheda("a", "1-non-perdere"), scheda("b", "1-non-perdere"),
        scheda("c", "1-non-perdere"), scheda("d", "2-non-rispiegare"),
        scheda("server", "4-delegare", dove_gira="server"),
        scheda("avanzata", "3-non-rifare", livello="avanzato"),
        scheda("proposta", "2-non-rispiegare", stato_tipo="proposta"),
        scheda("presente", "2-non-rispiegare"), scheda("parziale", "3-non-rifare"),
        scheda("incerta", "4-delegare"),
    ]
    scrivi_json(catalogo, {"schede": schede})
    scrivi_json(stato, {"tono": "T1", "pc_acceso_di_notte": False,
                         "aree": {"memoria": {"voto": 2, "stato": "completo"}}, "saltati": []})
    esiti = {x["slug"]: {"esito": "no", "prova": "cercato"} for x in schede}
    esiti["presente"] = {"esito": "si", "prova": "CLAUDE.md:4"}
    esiti["parziale"] = {"esito": "in parte", "prova": "2 file"}
    esiti["incerta"] = {"esito": "non so", "prova": ""}
    scrivi_json(studio, {"schede": esiti, "capacita_avanzate": [
        {"capacita": "freno", "prova": "hook", "schede": ["presente"]}]})

    r = esegui(SCRIPT, "--catalogo", catalogo, "--stato", stato, "--studio", studio,
               "--output", output)
    assert r.returncode == 0, r.stderr
    dati = json.loads(output.read_text(encoding="utf-8"))
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["a", "b", "d"]
    assert dati["totali"] == {"adatte": 4, "migliorabili": 1, "ce_l_hai": 1,
                               "da_chiarire": 1, "non_adesso": 3}
    motivi = {x["slug"]: x["motivo"] for x in dati["non_adesso"]}
    assert motivi["server"] == "serve un server"
    assert motivi["avanzata"] == "livello fuori portata adesso"
    assert "proposta" in motivi["proposta"]
    prima = output.read_bytes()
    r = esegui(SCRIPT, "--catalogo", catalogo, "--stato", stato, "--studio", studio,
               "--output", output)
    assert r.returncode == 0 and output.read_bytes() == prima


def test_prepara_rifiuta_esiti_e_slug_sconosciuti(tmp_path):
    catalogo, stato, studio = (tmp_path / n for n in ("catalogo.json", "stato.json", "studio.json"))
    scrivi_json(catalogo, {"schede": [scheda("a", "1-non-perdere")]})
    scrivi_json(stato, {"tono": "T0", "aree": {"memoria": {"voto": 1}}})
    scrivi_json(studio, {"schede": {"altro": {"esito": "forse", "prova": ""}}})
    r = esegui(SCRIPT, "--catalogo", catalogo, "--stato", stato, "--studio", studio)
    assert r.returncode == 1
    assert "mancano 1 schede" in r.stderr and ": a" in r.stderr


def test_slug_sconosciuto_e_solo_un_avviso(tmp_path):
    catalogo, stato, studio = (tmp_path / n for n in ("catalogo.json", "stato.json", "studio.json"))
    scrivi_json(catalogo, {"schede": [scheda("a", "1-non-perdere")]})
    scrivi_json(stato, {"tono": "T0", "aree": {"memoria": {"voto": 1}}})
    scrivi_json(studio, {"schede": {"a": {"esito": "no", "prova": "x"}, "vecchio": {"esito": "no"}}})
    r = esegui(SCRIPT, "--catalogo", catalogo, "--stato", stato, "--studio", studio,
               "--output", tmp_path / "o.json")
    assert r.returncode == 0, r.stderr
    assert "avviso" in r.stderr and "vecchio" in r.stderr


def prepara_con(tmp_path, schede, stato, esiti, extra=None):
    catalogo, st, studio, out = (tmp_path / n for n in ("c.json", "s.json", "st.json", "o.json"))
    scrivi_json(catalogo, {"schede": schede})
    scrivi_json(st, stato)
    dati = {"schede": esiti}
    dati.update(extra or {})
    scrivi_json(studio, dati)
    r = esegui(SCRIPT, "--catalogo", catalogo, "--stato", st, "--studio", studio, "--output", out)
    return r, (json.loads(out.read_text(encoding="utf-8")) if out.exists() else None)


STATO_BASE = {"tono": "T3", "aree": {"memoria": {"voto": 3}}, "saltati": []}


def test_esiti_con_accenti_inglese_e_prova_vuota(tmp_path):
    nomi = ["a", "b", "c", "d", "e", "f", "g", "h"]
    schede = [scheda(n, "1-non-perdere") for n in nomi]
    esiti = {"a": {"esito": "Sì", "prova": "f:1"}, "b": {"esito": " SI ", "prova": "f:2"},
             "c": {"esito": "In  Parte", "prova": "f:3"}, "d": {"esito": "non so", "prova": ""},
             "e": {"esito": "yes", "prova": "f:4"}, "f": {"esito": "Partly", "prova": "f:5"},
             "g": {"esito": "unknown"}, "h": {"esito": "sì", "prova": ""}}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert r.returncode == 0, r.stderr
    assert [x["slug"] for x in dati["ce_l_hai"]] == ["a", "b", "e"]
    assert [x["slug"] for x in dati["altri_migliorabili"]] == ["c", "f"]
    # «non so» e «sì» senza prova finiscono fra le da chiarire
    assert [x["slug"] for x in dati["da_chiarire"]] == ["d", "g", "h"]
    esiti["a"]["esito"] = "forse"
    r, _ = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert r.returncode == 1 and "esito non valido per a" in r.stderr


def test_voce_del_catalogo_non_oggetto_si_salta_con_avviso(tmp_path):
    r, dati = prepara_con(tmp_path, [scheda("a", "1-non-perdere"), "x", {"titolo": "senza slug"}],
                          STATO_BASE, {"a": {"esito": "no", "prova": ""}})
    assert r.returncode == 0, r.stderr
    assert "Traceback" not in r.stderr and r.stderr.count("avviso") == 2
    assert dati["totale_catalogo"] == 1


def test_scheda_da_server_versione_pc_ha_il_requisito_del_pc(tmp_path):
    schede = [scheda("demo", "3-non-rifare", dove_gira="server", stato_tipo="pc"),
              scheda("vero-server", "4-delegare", dove_gira="server")]
    esiti = {x["slug"]: {"esito": "no", "prova": ""} for x in schede}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert r.returncode == 0, r.stderr
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["demo"]
    assert [x["slug"] for x in dati["non_adesso"]] == ["vero-server"]


def test_ha_server_dallo_studio_apre_le_schede_da_server(tmp_path):
    schede = [scheda("vero-server", "4-delegare", dove_gira="server")]
    esiti = {"vero-server": {"esito": "no", "prova": ""}}
    for ha, atteso in (({"esito": "si", "prova": "~/.ssh/config: Host vps"}, "adatte"),
                       ({"esito": "sì", "prova": ""}, "non_adesso"),
                       ({"esito": "no", "prova": "nessun Host"}, "non_adesso")):
        r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti, {"ha_server": ha})
        assert r.returncode == 0, r.stderr
        assert dati["totali"][atteso] == 1, (ha, dati["totali"])
    # una risposta esplicita dello stato vince sul segno dello studio
    stato = dict(STATO_BASE, dove_puo_girare="solo PC")
    r, dati = prepara_con(tmp_path, schede, stato, esiti,
                          {"ha_server": {"esito": "si", "prova": "Host vps"}})
    assert dati["totali"]["non_adesso"] == 1


def test_primi_tre_con_meno_di_tre_adatte_e_posto_riempito_dallo_stesso_gruppo(tmp_path):
    schede = [scheda(n, "1-non-perdere") for n in "abcde"]
    esiti = {n: {"esito": "no", "prova": ""} for n in "abcde"}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["a", "b", "c"]   # tutte dello stesso gruppo
    esiti.update({n: {"esito": "si", "prova": "f:1"} for n in "cde"})
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["a", "b"]
    esiti["b"] = {"esito": "si", "prova": "f:1"}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["a"]


def test_saltate_da_missioni_e_da_saltati_strutturati(tmp_path):
    schede = [scheda(n, "1-non-perdere") for n in ("a", "b", "c", "d")]
    esiti = {n: {"esito": "no", "prova": ""} for n in "abcd"}
    stato = dict(STATO_BASE, saltati=[{"slug": "a", "data": "2026-12-01"}, "fase 2-3 (modo confronto)"],
                 missioni=[{"id": "regole-deny", "slug": "b", "stato": "saltata"},
                           {"id": "c", "stato": "saltata"},
                           {"id": "d", "stato": "saltata-prima"}])
    r, dati = prepara_con(tmp_path, schede, stato, esiti)
    assert r.returncode == 0, r.stderr
    assert sorted(x["slug"] for x in dati["non_adesso"]) == ["a", "b", "c"]
    assert [x["slug"] for x in dati["inizia_da_qui"]] == ["d"]


def test_stdout_e_un_riassunto_compatto(tmp_path):
    schede = [scheda(n, "1-non-perdere") for n in ("a", "b", "c", "d")]
    esiti = {n: {"esito": "no", "prova": ""} for n in "abcd"}
    esiti["d"] = {"esito": "si", "prova": "f:1"}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    righe = r.stdout.splitlines()
    assert any(x.startswith("primi tre (3): a, b, c") for x in righe)
    assert any(x.startswith("ce_l_hai (1): d [si]") for x in righe)
    assert len(r.stdout) < 1000


def test_prepara_help():
    r = esegui(SCRIPT, "--help")
    assert r.returncode == 0 and "--studio" in r.stdout


def test_dentro_il_gruppo_prima_la_copia_poi_le_altre(tmp_path):
    """Per chi non ha niente il primo passo è una copia fuori dal PC, non un hook:
    la priorità vince sull'ordine alfabetico del catalogo."""
    nomi = ["hook-guardia-email", "sicurezza-commit-senza-chiavi", "sicurezza-copia-settimanale",
            "hook-contesto-avviso-e-compressione", "memoria-feedback-why-how", "sicurezza-copie-datate"]
    gruppi = {"hook-contesto-avviso-e-compressione": "2-non-rispiegare", "memoria-feedback-why-how": "2-non-rispiegare"}
    schede = [scheda(n, gruppi.get(n, "1-non-perdere")) for n in nomi]
    esiti = {n: {"esito": "no", "prova": ""} for n in nomi}
    r, dati = prepara_con(tmp_path, schede, {"tono": "T0", "aree": {"memoria": {"voto": 1}}}, esiti)
    assert r.returncode == 0, r.stdout + r.stderr
    assert [x["slug"] for x in dati["inizia_da_qui"]] == [
        "sicurezza-copia-settimanale", "sicurezza-copie-datate", "memoria-feedback-why-how"]


def test_senza_git_le_schede_di_git_vanno_in_non_adesso(tmp_path):
    schede = [scheda("sicurezza-commit-senza-chiavi", "1-non-perdere"), scheda("altra", "1-non-perdere")]
    esiti = {x["slug"]: {"esito": "no", "prova": ""} for x in schede}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti, {"usa_git": {"esito": "no", "prova": "0 .git"}})
    assert r.returncode == 0, r.stdout + r.stderr
    assert [x["slug"] for x in dati["non_adesso"]] == ["sicurezza-commit-senza-chiavi"]
    assert "git" in dati["non_adesso"][0]["motivo"]
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti, {"usa_git": {"esito": "si", "prova": "2 .git"}})
    assert dati["non_adesso"] == []


def test_candidati_per_i_primi_tre_sono_le_prime_sei_adatte(tmp_path):
    nomi = ["s%d" % n for n in range(1, 9)]
    schede = [scheda(n, "1-non-perdere" if i % 2 else "3-non-rifare") for i, n in enumerate(nomi)]
    esiti = {n: {"esito": "no", "prova": ""} for n in nomi}
    r, dati = prepara_con(tmp_path, schede, STATO_BASE, esiti)
    assert r.returncode == 0, r.stderr
    adatte = [x["slug"] for x in dati["inizia_da_qui"] + dati["altri_adatti"]]
    assert len(dati["candidati_inizio"]) == 6
    assert set(x["slug"] for x in dati["inizia_da_qui"]) <= set(dati["candidati_inizio"]) <= set(adatte)
    assert "candidati per i primi tre:" in r.stdout
