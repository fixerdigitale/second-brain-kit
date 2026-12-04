"""controlla_piano.py verifica tutte le schede, le sezioni, i link e i conteggi."""
import json

from conftest import SCRIPTS, esegui


SCRIPT = SCRIPTS / "controlla_piano.py"


def prepara(tmp_path):
    catalogo = tmp_path / "catalogo.json"
    schede = [{"slug": "s%d" % n, "scheda": "catalogo/x/s%d.md" % n,
               "scheda_en": "catalog/x/s%d.md" % n} for n in range(1, 9)]
    catalogo.write_text(json.dumps({"schede": schede}), encoding="utf-8")
    return catalogo


def link(n, percorso=None):
    percorso = percorso or "catalogo/x/s%d.md" % n
    return "[Scheda %d](https://github.com/fixerdigitale/second-brain-kit/blob/main/%s)" % (n, percorso)


def piano_valido():
    return """# Il tuo piano
## Inizia da qui (i primi 3)
### 1. %s
### 2. %s
### 3. %s
## Tutti gli altri miglioramenti adatti a te
### Non perdere
4. %s
## Ce l'hai, migliorabile
- %s: Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.
## Ce l'hai già
- %s: Equivalente. Prova: file:3. Perché: copre lo stesso caso.
## Dove il tuo setup è migliore
- Freno più sicuro. Prova: hook. Perché: blocca prima.
## Da chiarire
- %s
## Non adesso
- %s
**In tutto 8 schede:** 4 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 1 non adesso.
""" % tuple(link(n) for n in range(1, 9))


def test_piano_valido(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    piano.write_text(piano_valido(), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr
    assert "8 schede" in r.stdout


def test_elenca_doppi_mancanti_conteggi_e_link_rotti(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace(link(8), link(1)).replace("4 adatte", "5 adatte")
    testo += "\n- " + link(2, "catalogo/x/non-esiste.md") + "\n"
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 1
    assert "schede mancanti" in r.stderr
    assert "più di una volta" in r.stderr
    assert "non punta" in r.stderr
    assert "conteggio adatte" in r.stderr


def test_rifiuta_confronto_senza_prova_e_perche(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    piano.write_text(piano_valido().replace(
        "Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.",
        "tu hai qualcosa, il kit aggiunge altro"), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 1
    assert "confronto incompleto" in r.stderr


def test_accetta_confronti_in_inglese(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace(
        "Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.",
        "The kit adds a check. Evidence: file:2. Why: it is missing today.").replace(
        "Equivalente. Prova: file:3. Perché: copre lo stesso caso.",
        "Yours is better. Evidence: file:3. Why: it covers one extra case.").replace(
        "## Inizia da qui (i primi 3)", "## Start here (the first 3)").replace(
        "## Tutti gli altri miglioramenti adatti a te", "## All the other improvements").replace(
        "## Ce l'hai, migliorabile", "## You have it, could be better").replace(
        "## Ce l'hai già", "## You already have it").replace(
        "## Da chiarire", "## To clarify").replace(
        "## Non adesso", "## Not now").replace(
        "**In tutto 8 schede:** 4 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 1 non adesso.",
        "**8 cards in all:** 4 fit, 1 could be better, 1 you already have, 1 to clarify, 1 not now.")
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr


def test_controlla_help():
    r = esegui(SCRIPT, "--help")
    assert r.returncode == 0 and "PIANO-UPGRADE" in r.stdout


def test_apostrofi_tipografici_e_unicode_non_rompono_le_sezioni(tmp_path):
    import unicodedata
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace("Ce l'hai", "Ce l\u2019hai").replace("già", "gia\u0300")
    testo = unicodedata.normalize("NFD", testo).replace("\n", "\r\n")
    piano.write_text(testo, encoding="utf-8", newline="")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr


def test_intestazioni_tolleranti(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = (piano_valido().replace("## Ce l'hai già", "##  **Ce l'hai già** ##")
             .replace("## Da chiarire", "## Da chiarire (2)").replace("## Non adesso", "##Non adesso"))
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr


def test_confronto_con_righe_di_continuazione(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace(
        "Il kit aggiunge un controllo. Prova: file:2. Perché: oggi manca.",
        "Il kit aggiunge un controllo.\n  Prova: file:2.\n  Perché: oggi manca.")
    piano.write_text(testo, encoding="utf-8")
    assert esegui(SCRIPT, piano, "--catalogo", catalogo).returncode == 0
    piano.write_text(testo.replace("  Perché: oggi manca.\n", "  niente\n"), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 1 and "confronto incompleto" in r.stderr


def test_con_meno_di_tre_adatte_inizia_da_qui_ha_tutte_le_adatte(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace("### 3. %s\n" % link(3), "").replace("### 2. %s\n" % link(2), "")
    testo = testo.replace("4. %s\n" % link(4), "").replace(link(3), "").replace(link(2), "")
    # adesso: una sola adatta (la 1); le altre due vanno fra i «non adesso»
    testo = testo.replace("- %s\n**In tutto" % link(8), "- %s\n- %s\n- %s\n- %s\n**In tutto" % (link(8), link(2), link(3), link(4)))
    testo = testo.replace("4 adatte", "1 adatte").replace("1 non adesso", "4 non adesso")
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo)
    assert r.returncode == 0, r.stderr


def preparato_json(tmp_path, **sezioni):
    base = {"inizia_da_qui": [], "altri_adatti": [], "altri_migliorabili": [], "ce_l_hai": [],
            "da_chiarire": [], "non_adesso": [], "capacita_avanzate": []}
    base.update(sezioni)
    percorso = tmp_path / "piano-preparato.json"
    dati = {k: [{"slug": "s%d" % n} for n in v] if k != "capacita_avanzate" else v for k, v in base.items()}
    if "candidati_inizio" in dati:
        dati["candidati_inizio"] = ["s%d" % n for n in sezioni["candidati_inizio"]]
    percorso.write_text(json.dumps(dati), encoding="utf-8")
    return percorso


def preparato_di_piano_valido(tmp_path, **extra):
    return preparato_json(tmp_path, inizia_da_qui=[1, 2, 3], altri_adatti=[4], altri_migliorabili=[5],
                          ce_l_hai=[6], da_chiarire=[7], non_adesso=[8], **extra)


def test_preparato_conferma_un_piano_fedele(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    piano.write_text(piano_valido(), encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", preparato_di_piano_valido(tmp_path))
    assert r.returncode == 0, r.stderr


def test_preparato_rifiuta_sezione_cambiata_e_primi_tre_diversi(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    # la 8 («non adesso» per lo script) passa fra le adatte, la 4 fra i primi tre: conteggi coerenti
    testo = piano_valido().replace("- %s\n**In tutto" % link(8), "**In tutto")
    testo = testo.replace("4. %s\n" % link(4), "4. %s\n5. %s\n" % (link(4), link(8)))
    testo = testo.replace("5 adatte", "5 adatte").replace("4 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 1 non adesso",
                                                         "5 adatte, 1 migliorabili, 1 che hai già, 1 da chiarire, 0 non adesso")
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", preparato_di_piano_valido(tmp_path))
    assert r.returncode == 1
    assert "s8 sta in «altri_adatti», lo script l'ha messa in «non_adesso»" in r.stderr
    scambio = piano_valido().replace(link(3), "@@").replace(link(4), link(3)).replace("@@", link(4))
    piano.write_text(scambio, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", preparato_di_piano_valido(tmp_path))
    assert r.returncode == 1 and "fuori dai candidati" in r.stderr
    # se lo script ha messo la 4 fra i candidati, lo scambio con un motivo è ammesso
    con_candidati = preparato_di_piano_valido(tmp_path, candidati_inizio=[1, 2, 3, 4])
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", con_candidati)
    assert r.returncode == 0, r.stderr


def test_preparato_le_da_chiarire_si_possono_spostare(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    # dopo la risposta della persona la 7 passa a «Ce l'hai già»
    testo = piano_valido().replace("- %s\n## Non adesso" % link(7), "## Non adesso")
    testo = testo.replace("## Dove il tuo", "- %s: Equivalente. Prova: file:4. Perché: lo copre.\n## Dove il tuo" % link(7))
    testo = testo.replace("1 che hai già, 1 da chiarire", "2 che hai già, 0 da chiarire")
    piano.write_text(testo, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", preparato_di_piano_valido(tmp_path))
    assert r.returncode == 0, r.stderr


def test_preparato_richiede_la_sezione_se_un_confronto_dice_migliore(tmp_path):
    catalogo = prepara(tmp_path)
    piano = tmp_path / "PIANO-UPGRADE.md"
    testo = piano_valido().replace("Equivalente. Prova: file:3.", "Il tuo è migliore: freno. Prova: file:3.")
    piano.write_text(testo, encoding="utf-8")
    prep = preparato_di_piano_valido(tmp_path)
    assert esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", prep).returncode == 0
    senza = testo.replace("## Dove il tuo setup è migliore\n- Freno più sicuro. Prova: hook. Perché: blocca prima.\n", "")
    piano.write_text(senza, encoding="utf-8")
    r = esegui(SCRIPT, piano, "--catalogo", catalogo, "--preparato", prep)
    assert r.returncode == 1 and "manca la sezione" in r.stderr


def test_la_riga_del_conteggio_dello_skill_e_quella_del_modello():
    from conftest import REPO
    plugin = REPO / "plugin" / "second-brain"
    skill = (plugin / "skills" / "piano-upgrade" / "SKILL.md").read_text(encoding="utf-8")
    for modello in (plugin / "modelli" / "PIANO-UPGRADE.md", plugin / "modelli" / "en" / "PIANO-UPGRADE.md"):
        riga = modello.read_text(encoding="utf-8").strip().splitlines()[-1]
        assert riga.startswith("**") and riga in skill, riga
