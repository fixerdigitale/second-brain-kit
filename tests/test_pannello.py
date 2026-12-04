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
    risultato = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita, "--salute", "", "--limiti", "")
    assert risultato.returncode == 0, risultato.stdout + risultato.stderr
    pagina = uscita.read_text(encoding="utf-8")
    for domanda in ("Cosa aspetta me?", "Cosa sta succedendo?", "Cosa è stato prodotto?", "Quanto costa?", "Chi può vedere cosa?"):
        assert domanda in pagina
    assert "Preparare pagina" in pagina and "Tutto verde" in pagina and "Consumi: verde" in pagina
    assert "<script>alert(1)</script>" not in pagina
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in pagina


def test_cartella_mancante_esce_2(tmp_path):
    assert esegui(SCRIPT, "--cartella", tmp_path / "manca").returncode == 2


def test_legge_i_file_veri_dei_pacchetti(tmp_path):
    """brief/AAAA-MM-GG.md, ~/.controlli-salute/stato.json, ~/.claude/limiti-ultimi.json, DA-RIVEDERE.md."""
    import json
    radice = tmp_path / "vault"
    (radice / "brief").mkdir(parents=True)
    (radice / "brief" / "2026-12-03.md").write_text("Brief di ieri\n", encoding="utf-8")
    (radice / "brief" / "2026-12-04.md").write_text("Brief di oggi: chiamare il fornitore\n", encoding="utf-8")
    import os
    os.utime(radice / "brief" / "2026-12-03.md", (1, 1))
    (radice / "notte" / "2026-12-04").mkdir(parents=True)
    (radice / "notte" / "2026-12-04" / "DA-RIVEDERE.md").write_text("- [ ] bozza notturna\n", encoding="utf-8")
    (radice / ".git").mkdir()
    (radice / ".git" / "TASK.md").write_text("non deve comparire\n", encoding="utf-8")
    salute = tmp_path / "stato.json"
    salute.write_text(json.dumps({"backup": {"ok": False, "dettaglio": "ultimo 9 giorni fa"},
                                  "sito": {"ok": True, "dettaglio": "200"}}), encoding="utf-8")
    limiti = tmp_path / "limiti.json"
    limiti.write_text(json.dumps({"ts": 1700000000, "fonte": "statusline",
                                  "five_hour": {"used_percentage": 12.4, "resets_at": None},
                                  "seven_day": {"used_percentage": 61.0, "resets_at": None}}), encoding="utf-8")
    uscita = tmp_path / "p.html"
    r = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita, "--salute", salute, "--limiti", limiti)
    assert r.returncode == 0, r.stdout + r.stderr
    pagina = uscita.read_text(encoding="utf-8")
    assert "chiamare il fornitore" in pagina and "Brief di ieri" not in pagina
    assert "bozza notturna" in pagina
    assert "ROTTO backup: ultimo 9 giorni fa" in pagina and "1 da guardare" in pagina
    assert "Settimana: 61% usato" in pagina and "Finestra di 5 ore: 12% usato" in pagina
    assert "non deve comparire" not in pagina


def test_file_di_stato_rotti_o_assenti_non_fermano(tmp_path):
    radice = tmp_path / "vault"
    radice.mkdir()
    rotto = tmp_path / "rotto.json"
    rotto.write_text("{non json", encoding="utf-8")
    uscita = tmp_path / "p.html"
    r = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita, "--salute", rotto, "--limiti", tmp_path / "manca.json")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "Nessun file dei consumi trovato." in uscita.read_text(encoding="utf-8")


def test_taglia_file_oltre_200_kb_ed_esclude_forme_di_chiave(tmp_path):
    radice = tmp_path / "vault"; radice.mkdir()
    (radice / "TASK.md").write_text("prima riga\n" + "x" * (210 * 1024), encoding="utf-8")
    prefisso = "ghp" + "_"
    (radice / "DA-APPROVARE.md").write_text("chiave=" + prefisso + "A1b2C3d4" * 5, encoding="utf-8")
    uscita = tmp_path / "pannello.html"
    r = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita, "--salute", "", "--limiti", "")
    assert r.returncode == 0
    pagina = uscita.read_text(encoding="utf-8")
    assert "… file tagliato" in pagina
    assert "escluso: sembra contenere una chiave" in pagina
    assert prefisso + "A1b2C3d4" not in pagina


def test_scanner_indicato_decide_se_escludere_senza_stampare_valori(tmp_path):
    radice = tmp_path / "vault"; radice.mkdir()
    (radice / "TASK.md").write_text("contenuto normale\n", encoding="utf-8")
    scanner = tmp_path / "scanner.py"
    scanner.write_text("import sys; print(sys.argv[1] + ':1:password'); raise SystemExit(1)\n", encoding="utf-8")
    uscita = tmp_path / "pannello.html"
    r = esegui(SCRIPT, "--cartella", radice, "--uscita", uscita, "--scanner", scanner,
               "--salute", "", "--limiti", "")
    assert r.returncode == 0
    assert "escluso: sembra contenere una chiave" in uscita.read_text(encoding="utf-8")


def test_nome_file_sospetto_non_basta_a_escludere_ma_la_chiave_si(tmp_path):
    import shutil
    from conftest import FINTO_OPENAI
    aut = tmp_path / "pannello"
    aut.mkdir()
    shutil.copy(SCRIPT, aut / "pannello.py")
    shutil.copy(PACCHETTI / "sicurezza-commit-senza-chiavi" / "cerca_segreti.py", aut / "cerca_segreti.py")
    radice = tmp_path / "vault"
    radice.mkdir()
    (radice / "ACCESSI.md").write_text("Chi vede cosa: Anna, Marco\n", encoding="utf-8")
    (radice / "CHI-VEDE-COSA.md").write_text("chiave: " + FINTO_OPENAI + "\n", encoding="utf-8")
    uscita = tmp_path / "p.html"
    r = esegui(aut / "pannello.py", "--cartella", radice, "--uscita", uscita, "--salute", "", "--limiti", "")
    assert r.returncode == 0, r.stdout + r.stderr
    pagina = uscita.read_text(encoding="utf-8")
    assert "Chi vede cosa: Anna, Marco" in pagina
    assert FINTO_OPENAI not in pagina and "sembra contenere una chiave" in pagina
