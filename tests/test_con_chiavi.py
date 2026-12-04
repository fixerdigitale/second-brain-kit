import sys

from conftest import PACCHETTI, env_pulito, esegui


SCRIPT = PACCHETTI / "sicurezza-segreti-file-unico" / "con_chiavi.py"


def test_passa_solo_nomi_ammessi_senza_stampare_valori(tmp_path):
    env_file = tmp_path / "chiavi.env"
    valore = "ValoreFinto987654321"
    env_file.write_text("SERVIZIO_CHIAVE=" + valore + "\nALTRA_CHIAVE=NonPassare987654\n", encoding="utf-8")
    nomi = tmp_path / "nomi.txt"
    nomi.write_text("SERVIZIO_CHIAVE\n", encoding="utf-8")
    figlio = tmp_path / "figlio.py"
    figlio.write_text("import os; print('SI' if 'SERVIZIO_CHIAVE' in os.environ else 'NO'); print('SI' if 'ALTRA_CHIAVE' not in os.environ else 'NO')", encoding="utf-8")
    r = esegui(SCRIPT, "--env", env_file, "--nomi", nomi, "--", sys.executable, figlio,
               env=env_pulito())
    assert r.returncode == 0 and r.stdout.splitlines() == ["SI", "SI"]
    assert valore not in r.stdout + r.stderr


def test_rifiuta_riga_che_non_e_nome_valore(tmp_path):
    env_file = tmp_path / "chiavi.env"
    env_file.write_text("comando da non eseguire\n", encoding="utf-8")
    nomi = tmp_path / "nomi.txt"
    nomi.write_text("SERVIZIO_CHIAVE\n", encoding="utf-8")
    r = esegui(SCRIPT, "--env", env_file, "--nomi", nomi, "--", sys.executable, "-c", "print('PARTITO')")
    assert r.returncode == 2 and "PARTITO" not in r.stdout
