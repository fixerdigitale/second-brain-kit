import shutil

from conftest import PACCHETTI


def test_skill_ha_tutti_i_controlli_e_non_segna_assente_rosso(tmp_path):
    installata = tmp_path / "home/.claude/skills/come-sta-il-sistema"
    shutil.copytree(PACCHETTI / "skill-come-sta-il-sistema", installata)
    testo = (installata / "SKILL.md").read_text(encoding="utf-8").lower()
    for voce in ("salute", "backup", "ripristino", "contraddizioni", "aggiornamenti",
                  "versioni locali", "repository privati"):
        assert voce in testo
    assert "non c'è" in testo and "non chiamarlo rosso" in testo
    assert "prova | data" in testo
    shutil.rmtree(installata)
    assert not installata.exists()
