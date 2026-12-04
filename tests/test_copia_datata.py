"""stato.py copia-datata conserva l'originale e non sovrascrive copie esistenti."""
import pytest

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


def test_copia_datata_numera_con_2_e_3(tmp_path, casa):
    sorgente = tmp_path / "CLAUDE.md"
    sorgente.write_text("x\n", encoding="utf-8")
    env = env_pulito(home=casa)
    for _ in range(3):
        assert esegui(SCRIPT, "copia-datata", sorgente, env=env).returncode == 0
    nomi = sorted(p.name.split("second-brain")[1] for p in tmp_path.glob("CLAUDE.md.bak-*"))
    assert nomi == ["", "-2", "-3"]


def test_copia_datata_percorso_relativo_parte_da_cartella(tmp_path, casa):
    lavoro = tmp_path / "lavoro"
    altrove = tmp_path / "altrove"
    lavoro.mkdir()
    altrove.mkdir()
    (lavoro / "MAPPA.md").write_text("mappa\n", encoding="utf-8")
    (altrove / "MAPPA.md").write_text("sbagliata\n", encoding="utf-8")
    r = esegui(SCRIPT, "--cartella", lavoro, "copia-datata", "MAPPA.md", cwd=altrove, env=env_pulito(home=casa))
    assert r.returncode == 0, r.stderr
    copie = list(lavoro.glob("MAPPA.md.bak-*"))
    assert len(copie) == 1 and copie[0].read_text(encoding="utf-8") == "mappa\n"
    assert not list(altrove.glob("*.bak-*"))


def test_copia_datata_sorgente_illeggibile_non_lascia_copie(tmp_path, monkeypatch):
    import builtins
    import sys
    sys.path.insert(0, str(SCRIPTS))
    import stato
    sorgente = tmp_path / "f.txt"
    sorgente.write_text("x", encoding="utf-8")
    reale = builtins.open

    def finto(p, *a, **k):
        if str(p) == str(sorgente):
            raise PermissionError(13, "Permission denied")
        return reale(p, *a, **k)

    monkeypatch.setattr(stato, "open", finto, raising=False)
    with pytest.raises(stato.ErroreUso):
        stato.copia_datata(str(sorgente))
    assert list(tmp_path.glob("f.txt.bak-*")) == []


def test_copia_datata_errore_a_meta_chiude_il_descrittore_e_toglie_la_copia(tmp_path, monkeypatch):
    import os
    import sys
    sys.path.insert(0, str(SCRIPTS))
    import stato
    sorgente = tmp_path / "f.txt"
    sorgente.write_text("x", encoding="utf-8")
    if not os.path.isdir("/proc/self/fd"):
        pytest.skip("serve /proc/self/fd")
    prima = len(os.listdir("/proc/self/fd"))

    def rotto(*a, **k):
        raise OSError("disco pieno")

    monkeypatch.setattr(stato.shutil, "copyfileobj", rotto)
    with pytest.raises(OSError):
        stato.copia_datata(str(sorgente))
    assert list(tmp_path.glob("f.txt.bak-*")) == []
    assert len(os.listdir("/proc/self/fd")) == prima
