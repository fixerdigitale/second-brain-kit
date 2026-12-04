"""pannello.py legge file finti e genera HTML locale sicuro."""
from conftest import PACCHETTI, esegui

SCRIPT = PACCHETTI / "canali-pannello-di-controllo" / "pannello.py"


def test_help():
    assert esegui(SCRIPT, "--help").returncode == 0


def test_genera_le_cinque_risposte_e_scappa_html(tmp_path):
    radice = tmp_path / "vault"
    radice.mkdir()
    (radice / "TASK.md").write_text("# In corso\n- Preparare pagina\n", encoding="utf-8")
    (radice / "DA-APPROVARE.md").write_text("- Approva <script>alert(1)</script>\n", encoding="utf-8")
    (radice / "ELEMENTI.md").write_text("- Report settimanale\n", encoding="utf-8")
    (radice / "BRIEF-2026-12-04.md").write_text("# Oggi\nFinire la prova\n", encoding="utf-8")
    (radice / "SALUTE.md").write_text("Tutto verde\n", encoding="utf-8")
    (radice / "SEMAFORO.md").write_text("Consumi: verde\n", encoding="utf-8")
    uscita = tmp_path / "pannello.html"
    risultato = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita)
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr
    pagina = uscita.read_text(encoding="utf-8")
    for domanda in ("Cosa aspetta me?", "Cosa sta succedendo?", "Cosa è stato prodotto?", "Quanto costa?", "Chi può vedere cosa?"):
        assert domanda in pagina
    assert "Preparare pagina" in pagina and "Tutto verde" in pagina and "Consumi: verde" in pagina
    assert "<script>alert(1)</script>" not in pagina
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in pagina


def test_cartella_mancante_esce_2(tmp_path):
    assert esegui(SCRIPT, "--cartella", tmp_path / "manca").returncode == 2
