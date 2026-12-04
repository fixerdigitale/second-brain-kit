"""Lo stato viene riletto dal disco e l'onboarding vieta di usare date ricordate in chat."""
import json

from conftest import SCRIPTS, env_pulito, esegui


SCRIPT = SCRIPTS / "stato.py"
ONBOARDING = SCRIPTS.parent / "skills" / "onboarding" / "SKILL.md"


def test_leggi_vede_subito_una_modifica_fatta_su_disco(tmp_path, casa):
    lavoro = tmp_path / "lavoro"
    lavoro.mkdir()
    env = env_pulito(home=casa)
    assert esegui(SCRIPT, "--cartella", lavoro, "crea", env=env).returncode == 0
    percorso = lavoro / "second-brain" / ".onboarding" / "stato.json"
    dati = json.loads(percorso.read_text(encoding="utf-8"))
    dati["fase"] = 5
    dati["piano"]["data"] = "2026-11-19"
    percorso.write_text(json.dumps(dati), encoding="utf-8")
    r = esegui(SCRIPT, "--cartella", lavoro, "leggi", env=env)
    assert r.returncode == 0
    assert "Passo 6 di 8" in r.stdout


def test_skill_impone_rilettura_anche_nella_sessione_aperta():
    testo = ONBOARDING.read_text(encoding="utf-8")
    assert "A ogni invocazione" in testo
    assert "non usare valori\n   ricordati dalla conversazione" in testo
    assert "se divergono, mostrale entrambe" in testo
