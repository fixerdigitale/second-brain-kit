"""The catalog index, the catalog READMEs and the numbers written in the READMEs are up to date."""
from conftest import SCRIPTS, esegui

SCRIPT = SCRIPTS / "genera_indice_catalogo.py"


def test_controlla_esce_0():
    r = esegui(SCRIPT, "--controlla", timeout=120)
    assert r.returncode == 0, "genera_indice_catalogo.py --controlla failed:\n" + r.stdout + r.stderr


def test_changelog_only_newest_version_is_checked():
    """Old CHANGELOG entries keep the numbers of their time; only the newest version is checked."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("gic", SCRIPT)
    gic = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gic)
    righe = ["# Changelog", "## 2.1.0", "- 90 schede", "## 2.0.0", "- 88 schede",
             "## English", "### 2.1.0", "- 90 cards", "### 2.0.0", "- 88 cards"]
    scelte = [r for _, r in gic.righe_da_controllare("CHANGELOG.md", righe)]
    assert "- 90 schede" in scelte and "- 90 cards" in scelte
    assert "- 88 schede" not in scelte and "- 88 cards" not in scelte
    assert len(gic.righe_da_controllare("README.md", righe)) == len(righe)
