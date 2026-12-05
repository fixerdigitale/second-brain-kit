"""registro_pipeline.py: registro di una riga per giro, conti, consigli e indice delle pipeline."""
import shutil

from conftest import PACCHETTI, REPO, SCRIPTS, esegui

SCRIPT = SCRIPTS / "registro_pipeline.py"
PACCHETTO = PACCHETTI / "skill-pipeline-di-lavoro"
MODELLI = REPO / "plugin" / "second-brain" / "modelli" / "pipeline"


def pipeline_finta(radice, nome="pipeline-prova", descrizione="Report di prova. Usala il lunedì."):
    cartella = radice / ".claude" / "skills" / nome
    cartella.mkdir(parents=True)
    (cartella / "SKILL.md").write_text(
        f"---\nname: {nome}\ndescription: >\n  {descrizione}\n---\n\n# Prova\n", encoding="utf-8")
    return cartella


def test_copie_nel_pacchetto_identiche_al_plugin():
    assert (PACCHETTO / "crea-pipeline" / "registro_pipeline.py").read_bytes() == SCRIPT.read_bytes()
    for nome in ("INDICE.md", "SKILL-modello.md"):
        assert (PACCHETTO / "crea-pipeline" / nome).read_bytes() == (MODELLI / nome).read_bytes()


def test_aggiungi_crea_registro_e_conta_ok_di_fila(tmp_path):
    cartella = pipeline_finta(tmp_path)
    r = esegui(SCRIPT, "aggiungi", cartella, "--esito", "corretto", "--passi", "2, 3", "--minuti", "30",
               "--data", "2026-11-01", "--nota", "titolo | sbagliato")
    assert r.returncode == 0, r.stderr
    assert "1 giro, 0 ok al primo colpo" in r.stdout
    for giorno in range(2, 7):
        assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok", "--minuti", "10",
                      "--data", f"2026-11-0{giorno}").returncode == 0
    registro = (cartella / "registro.md").read_text(encoding="utf-8")
    assert "# Registro · pipeline-prova" in registro
    assert "| 2026-11-01 | corretto | 2,3 | 30 | titolo / sbagliato |" in registro
    r = esegui(SCRIPT, "stato", cartella)
    assert "6 giri, 5 ok al primo colpo, 5 ok di fila" in r.stdout
    assert "togliere un punto di controllo" in r.stdout and "Mai per invii" in r.stdout


def test_passo_corretto_spesso_e_troppo_presto(tmp_path):
    cartella = pipeline_finta(tmp_path)
    esegui(SCRIPT, "aggiungi", cartella, "--esito", "corretto", "--passi", "4")
    esegui(SCRIPT, "aggiungi", cartella, "--esito", "corretto", "--passi", "4,1")
    r = esegui(SCRIPT, "stato", cartella)
    assert "Troppo presto" in r.stdout
    assert "Il passo 4 è stato corretto 2 volte" in r.stdout
    assert "Il passo 1" not in r.stdout


def test_errori_argomenti_escono_con_2(tmp_path):
    cartella = pipeline_finta(tmp_path)
    assert esegui(SCRIPT, "aggiungi", tmp_path / "manca", "--esito", "ok").returncode == 2
    r = esegui(SCRIPT, "aggiungi", cartella, "--esito", "corretto")
    assert r.returncode == 2 and "--passi" in r.stderr
    assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok", "--passi", "due").returncode == 2
    assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok", "--data", "05/12/2026").returncode == 2
    assert not (cartella / "registro.md").exists()


def test_righe_scritte_a_mano_sbagliate_non_rompono_i_conti(tmp_path):
    cartella = pipeline_finta(tmp_path)
    (cartella / "registro.md").write_text(
        "| Data | Esito | Passi | Minuti | Nota |\n|---|---|---|---|---|\n"
        "| ieri | ok | - | - | |\n| 2026-11-01 | forse | - | - | |\n| 2026-11-02 | ok | - | x | |",
        encoding="utf-8")
    r = esegui(SCRIPT, "stato", cartella)
    assert "1 giro, 1 ok al primo colpo, 1 ok di fila" in r.stdout
    assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok").returncode == 0
    assert "2 giri" in esegui(SCRIPT, "stato", cartella).stdout


def test_indice_stampa_e_scrive_fra_i_marcatori(tmp_path):
    pipeline_finta(tmp_path, "pipeline-a", "Controllo del CRM. Usala alle 8.")
    pipeline_finta(tmp_path, "pipeline-b", "Una descrizione " + "molto lunga " * 30)
    (tmp_path / ".claude" / "skills" / "altra-skill").mkdir()
    r = esegui(SCRIPT, "indice", tmp_path)
    assert "`pipeline-a` | Controllo del CRM. | mai usata" in r.stdout
    assert "altra-skill" not in r.stdout and "…" in r.stdout
    assert esegui(SCRIPT, "indice", tmp_path, "--scrivi").returncode == 2  # manca INDICE.md
    (tmp_path / "pipeline").mkdir()
    shutil.copy(MODELLI / "INDICE.md", tmp_path / "pipeline" / "INDICE.md")
    assert esegui(SCRIPT, "indice", tmp_path, "--scrivi").returncode == 0
    testo = (tmp_path / "pipeline" / "INDICE.md").read_text(encoding="utf-8")
    assert "`pipeline-a`" in testo and "(nessuna ancora)" not in testo
    assert "## Registrazioni" in testo and testo.count("<!-- pipeline:inizio -->") == 1
    esegui(SCRIPT, "indice", tmp_path, "--scrivi")
    assert (tmp_path / "pipeline" / "INDICE.md").read_text(encoding="utf-8") == testo


def test_esempio_crm_del_pacchetto():
    r = esegui(SCRIPT, "stato", PACCHETTO / "esempi" / "pipeline-controllo-crm")
    assert "7 giri, 5 ok al primo colpo, 5 ok di fila, minuti medi da 9 a 4" in r.stdout


def test_plugin_senza_formato_vecchio():
    assert not (REPO / "plugin" / "second-brain" / "skills" / "definisci-pipeline").exists()
    manifest = (REPO / "plugin" / "second-brain" / "modelli" / "MANIFEST.txt").read_text(encoding="utf-8")
    assert "crea pipeline/INDICE.md" in manifest and "PIPELINE.md" not in manifest


def test_valori_impossibili_e_codifica_sbagliata(tmp_path):
    cartella = pipeline_finta(tmp_path)
    assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok", "--data", "2026-13-45").returncode == 2
    assert esegui(SCRIPT, "aggiungi", cartella, "--esito", "ok", "--minuti", "-3").returncode == 2
    assert not (cartella / "registro.md").exists()
    (cartella / "registro.md").write_bytes("| 2026-11-01 | ok | - | 5 | caffè |\n".encode("cp1252"))
    r = esegui(SCRIPT, "stato", cartella)
    assert r.returncode == 2 and "UTF-8" in r.stderr and "Traceback" not in r.stderr


def test_descrizione_sulla_riga_sotto_e_apici_singoli(tmp_path):
    sotto = tmp_path / ".claude" / "skills" / "pipeline-sotto"
    sotto.mkdir(parents=True)
    (sotto / "SKILL.md").write_text("---\nname: pipeline-sotto\ndescription:\n  Testo sotto. Altro.\n---\n", encoding="utf-8")
    apici = tmp_path / ".claude" / "skills" / "pipeline-apici"
    apici.mkdir(parents=True)
    (apici / "SKILL.md").write_text("---\nname: pipeline-apici\ndescription: 'L''offerta. Poi.'\n---\n", encoding="utf-8")
    r = esegui(SCRIPT, "indice", tmp_path)
    assert "`pipeline-sotto` | Testo sotto. |" in r.stdout
    assert "`pipeline-apici` | L'offerta. |" in r.stdout
