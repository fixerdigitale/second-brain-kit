"""The upgrade folder: audit, ladder and the 12 component cards, Italian and English.

Checks the fixed structure the assistant relies on, that the level table of every card is the
same row as in AUDIT.md, and that every relative link points to a file that exists.
"""
import re
from pathlib import Path

import pytest

from conftest import REPO

UPGRADE = REPO / "upgrade"
COMPONENTI = sorted((UPGRADE / "componenti").glob("*.md"))
COMPONENTI_EN = sorted((UPGRADE / "en" / "componenti").glob("*.md"))

TITOLI_IT = ["A cosa serve", "Segni che ce l'hai", "Prerequisiti", "Quando non ti serve",
             "Se usi già…", "Passi", "Prova", "Come tornare indietro", "Schede e pacchetti del kit"]
TITOLI_EN = ["What it is for", "Signs you have it", "Prerequisites", "When you don't need it",
             "If you already use…", "Steps", "Test", "How to go back", "Kit cards and packages"]

FILE_MD = sorted(UPGRADE.rglob("*.md")) + [REPO / "README.md", REPO / "README.it.md", REPO / "CLAUDE.md"]
LINK = re.compile(r"\]\(([^)\s]+)\)")


def _titoli(testo):
    return [t.strip() for t in re.findall(r"^## (.+)$", testo, flags=re.M)]


def _righe_livelli(testo):
    """Rows of the level table: | 0 | ... | with the level number in the first cell."""
    return [r.strip() for r in testo.splitlines() if re.match(r"^\|\s*[0-3]\s*\|", r.strip())]


def _riga_audit(audit, numero):
    for r in audit.splitlines():
        if re.match(rf"^\|\s*{int(numero)}\s*\|", r):
            celle = [c.strip() for c in r.strip().strip("|").split("|")]
            return celle[-4:]  # levels 0, 1, 2, 3
    raise AssertionError(f"component {numero} missing from the audit table")


def test_dodici_componenti_in_italiano_e_in_inglese():
    assert len(COMPONENTI) == 12
    assert [p.name for p in COMPONENTI] == [p.name for p in COMPONENTI_EN]


@pytest.mark.parametrize("file,titoli,audit", [(p, TITOLI_IT, "AUDIT.md") for p in COMPONENTI] +
                         [(p, TITOLI_EN, "en/AUDIT.md") for p in COMPONENTI_EN],
                         ids=lambda v: v.name if isinstance(v, Path) else "")
def test_scheda_ha_schema_fisso_e_livelli_uguali_all_audit(file, titoli, audit):
    testo = file.read_text(encoding="utf-8")
    assert testo.startswith("---\n"), file
    numero = re.search(r'^componente:\s*"?(\d{2})"?', testo, flags=re.M).group(1)
    assert file.name.startswith(numero + "-"), file
    assert _titoli(testo) == titoli, file
    livelli = _righe_livelli(testo)
    assert len(livelli) == 4, (file, livelli)
    attesi = _riga_audit((UPGRADE / audit).read_text(encoding="utf-8"), numero)
    trovati = [[c.strip() for c in r.strip("|").split("|")][-1] for r in livelli]
    assert trovati == attesi, file


@pytest.mark.parametrize("file", FILE_MD, ids=lambda p: str(p.relative_to(REPO)))
def test_link_relativi_esistono(file):
    testo = file.read_text(encoding="utf-8")
    rotti = []
    for destinazione in LINK.findall(testo):
        if re.match(r"^(https?:|mailto:|#)", destinazione):
            continue
        percorso = destinazione.split("#", 1)[0]
        if percorso and not (file.parent / percorso).exists():
            rotti.append(destinazione)
    assert not rotti, (file, rotti)


@pytest.mark.parametrize("file", sorted(UPGRADE.rglob("*.md")), ids=lambda p: str(p.relative_to(REPO)))
def test_upgrade_non_sostituisce(file):
    """The promise of the folder: it adds next to what the person has. The audit says so explicitly."""
    testo = " ".join(file.read_text(encoding="utf-8").lower().split())
    if file.name == "AUDIT.md":
        assert ("non si sostituisce" in testo) or ("never replace" in testo or "is not a move" in testo), file
