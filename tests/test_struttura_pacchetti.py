"""Contratto pubblico dei pacchetti: LEGGIMI, JSON e frontmatter installabili."""
import json
import re

import pytest

from conftest import PACCHETTI

PACCHETTI_NOMI = sorted(p.name for p in PACCHETTI.iterdir() if p.is_dir())


def test_ogni_cartella_di_pacchetti_ha_la_sua_scheda_e_viceversa():
    indice = json.loads((PACCHETTI.parent / "plugin" / "second-brain" / "catalogo-indice.json").read_text(encoding="utf-8"))
    schede = indice["schede"] if isinstance(indice, dict) else indice
    dalle_schede = sorted({re.sub(r"^pacchetti/|/.*$", "", s["pacchetto"]) for s in schede if s.get("pacchetto")})
    assert dalle_schede == PACCHETTI_NOMI


@pytest.mark.parametrize("nome", PACCHETTI_NOMI)
def test_leggimi_ha_installazione_prova_rimozione_e_inglese(nome):
    testo = (PACCHETTI / nome / "LEGGIMI.md").read_text(encoding="utf-8")
    assert any(t in testo for t in ("Dove si copia", "Come si mette", "Dove si mette", "Dove si copia il modello")), nome
    assert "Come si prova" in testo, nome
    assert "Come si toglie" in testo, nome
    assert "## English" in testo, nome


@pytest.mark.parametrize("file", sorted(PACCHETTI.rglob("*.json")), ids=lambda p: str(p.relative_to(PACCHETTI)))
def test_json_dei_pacchetti_valido(file):
    json.loads(file.read_text(encoding="utf-8"))


FRONTMATTER = sorted(set(PACCHETTI.rglob("SKILL.md")) |
                     {p for p in PACCHETTI.rglob("*.md") if ".claude" in p.parts and "agents" in p.parts})


@pytest.mark.parametrize("file", FRONTMATTER, ids=lambda p: str(p.relative_to(PACCHETTI)))
def test_skill_e_agenti_hanno_frontmatter_valido(file):
    testo = file.read_text(encoding="utf-8")
    assert testo.startswith("---\n"), file
    testa = testo.split("---", 2)[1]
    nome = re.search(r"^name:\s*(.+)$", testa, re.M)
    descrizione = re.search(r"^description:\s*(.+)$", testa, re.M)
    assert nome and nome.group(1).strip(), file
    assert descrizione and descrizione.group(1).strip(), file


def test_i_riferimenti_interni_ai_pacchetti_esistono():
    errori = []
    for leggimi in PACCHETTI.glob("*/LEGGIMI.md"):
        testo = leggimi.read_text(encoding="utf-8")
        for riferimento in re.findall(r"pacchetti/([a-z0-9-]+)/", testo):
            if not (PACCHETTI / riferimento).is_dir():
                errori.append(f"{leggimi.parent.name}: {riferimento}")
    assert not errori, errori
