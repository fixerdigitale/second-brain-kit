"""stato.py copia-datata conserva l'originale e non sovrascrive copie esistenti."""
from conftest import SCRIPTS, env_pulito, esegui


SCRIPT = SCRIPTS / "stato.py"


def test_copia_datata_senza_stato_e_senza_sovrascrivere(tmp_path, casa):
    sorgente = tmp_path / "CLAUDE.md"
    sorgente.write_text("prima\n", encoding="utf-8")
    env = env_pulito(home=casa)
    prima = esegui(SCRIPT, "copia-datata", sorgente, env=env)
    seconda = esegui(SCRIPT, "copia-datata", sorgente, env=env)
    assert prima.returncode == seconda.returncode == 0
    copie = sorted(tmp_path.glob("CLAUDE.md.bak-*-second-brain*"))
    assert len(copie) == 2
    assert all(p.read_text(encoding="utf-8") == "prima\n" for p in copie)
    sorgente.write_text("dopo\n", encoding="utf-8")
    assert all(p.read_text(encoding="utf-8") == "prima\n" for p in copie)


def test_copia_datata_file_mancante(casa, tmp_path):
    r = esegui(SCRIPT, "copia-datata", tmp_path / "manca.md", env=env_pulito(home=casa))
    assert r.returncode == 2
    assert "file non trovato" in r.stderr


def test_help_documenta_copia_datata():
    r = esegui(SCRIPT, "--help")
    assert r.returncode == 0 and "copia-datata" in r.stdout
