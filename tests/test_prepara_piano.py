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
    assert "slug non presenti" in r.stderr


def test_prepara_help():
    r = esegui(SCRIPT, "--help")
    assert r.returncode == 0 and "--studio" in r.stdout
