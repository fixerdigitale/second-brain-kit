import json
import os

from conftest import PACCHETTI, env_pulito, esegui


PACCHETTO = PACCHETTI / "memoria-contraddizioni-notturne"


def test_claude_finto_scrive_rapporto_e_hook_mostra_massimo_cinque(tmp_path):
    home = tmp_path / "home"
    memoria = home / ".claude/projects/progetto/memory"
    memoria.mkdir(parents=True)
    (memoria / "vecchia.md").write_text("Usa sempre il servizio remoto.", encoding="utf-8")
    claude_md = home / "CLAUDE.md"
    claude_md.write_text("Usa solo il programma locale.", encoding="utf-8")
    indice = home / "MEMORY.md"
    indice.write_text("## Regole d'oro\nNiente servizi remoti.\n", encoding="utf-8")
    binario = tmp_path / "bin"
    binario.mkdir()
    finto = binario / "claude"
    risposta = {"contraddizioni": [{"file": "vecchia.md", "memoria_dice": "servizio remoto",
                "regola_dice": "solo locale", "gravita": "alta", "correzione": "Aggiorna la memoria."}]}
    finto.write_text("#!/bin/sh\ncat >/dev/null\nprintf '%s' '" + json.dumps(risposta) + "'\n", encoding="utf-8")
    os.chmod(finto, 0o755)
    stato = home / ".controllo-contraddizioni"
    env = env_pulito(home=home, PATH=str(binario) + os.pathsep + os.environ.get("PATH", ""))
    r = esegui(PACCHETTO / "contraddizioni.py", "--memoria", memoria, "--claude-md", claude_md,
               "--indice", indice, "--stato", stato, env=env)
    assert r.returncode == 1, r.stderr
    assert "vecchia.md" in (stato / "ultimo.md").read_text(encoding="utf-8")
    assert (memoria / "vecchia.md").read_text(encoding="utf-8") == "Usa sempre il servizio remoto."
    hook = esegui(PACCHETTO / "contraddizioni_sessione.py", "--aperte", stato / "aperte.json",
                  env=env, stdin="{}")
    dati = json.loads(hook.stdout)
    assert "vecchia.md" in dati["hookSpecificOutput"]["additionalContext"]
    for p in stato.iterdir():
        p.unlink()
    stato.rmdir()
