import shutil

from conftest import PACCHETTI


def test_skill_contiene_le_due_procedure_e_il_si(tmp_path):
    installata = tmp_path / "home/.claude/skills/task-sulla-fonte"
    shutil.copytree(PACCHETTI / "canali-task-sulla-fonte", installata)
    testo = (installata / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "verifica prima di riportare" in testo
    assert "giro settimanale" in testo
    for scelta in ("riprendo", "parcheggio", "chiudo"):
        assert scelta in testo
    assert "solo dopo il sì" in testo
    assert "senza prova non segnare `fatta`" in testo
    shutil.rmtree(installata)
    assert not installata.exists()
