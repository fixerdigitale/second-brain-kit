"""Prove degli script per memoria, apprendimento e ricerca su vault e sessioni finti."""
import json
import shutil
from datetime import datetime, timezone

from conftest import PACCHETTI, env_pulito, esegui


def test_distribuisci_regole_normale_e_file_mancanti(tmp_path):
    sorgente = PACCHETTI / "impara-regole-base-uniche"
    installata = tmp_path / "strumento"; shutil.copytree(sorgente, installata)
    destinazione = tmp_path / "agente.md"
    destinazione.write_text("---\nname: prova\ndescription: agente finto\n---\n\nCorpo.\n", encoding="utf-8")
    (installata / "destinazioni.txt").write_text(str(destinazione) + "\n", encoding="utf-8")
    r = esegui(installata / "distribuisci_regole.py", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0 and "regole-base: inizio" in destinazione.read_text(encoding="utf-8")
    (installata / "REGOLE-BASE.md").unlink()
    r = esegui(installata / "distribuisci_regole.py", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 2 and "Mancano" in r.stdout


def test_regole_doro_normale_e_cartella_mancante(tmp_path):
    script = PACCHETTI / "impara-regole-proposte-con-ok" / "regole_doro.py"
    memoria = tmp_path / "memoria"; memoria.mkdir()
    (memoria / "MEMORY.md").write_text("# Memoria\n\n## Regole d'oro\n\n", encoding="utf-8")
    (memoria / "feedback_breve.md").write_text(
        '---\ndescription: "Scrivi risposte brevi: evita testo inutile"\n---\n'
        '**Aggiornamento del 01/01/2026**\n**Aggiornamento del 02/01/2026**\n', encoding="utf-8")
    assert esegui(script, "proponi", "--memoria", memoria).returncode == 0
    proposte = memoria / "PROPOSTE-REGOLE.md"
    proposte.write_text(proposte.read_text(encoding="utf-8").replace("- [ ]", "- [x]"), encoding="utf-8")
    assert esegui(script, "applica", "--memoria", memoria).returncode == 0
    assert "feedback_breve.md" in (memoria / "MEMORY.md").read_text(encoding="utf-8")
    assert esegui(script, "proponi", "--memoria", tmp_path / "manca").returncode == 2


def test_raccogli_chat_normale_e_senza_origine(tmp_path):
    script = PACCHETTI / "memoria-fatti-da-chat-e-vocali" / "raccogli_chat.py"
    chat = tmp_path / "chat"; chat.mkdir()
    oggi = datetime.now().strftime("%d/%m/%y, %H:%M")
    (chat / "Chat WhatsApp con Gruppo Prova.txt").write_text(
        f"{oggi} - Utente Finto: Il progetto è approvato.\n", encoding="utf-8")
    solo = tmp_path / "solo.txt"; solo.write_text("Gruppo Prova\n", encoding="utf-8")
    out = tmp_path / "raccolta.md"
    r = esegui(script, "--chat", chat, "--solo", solo, "--giorni", "1", "--out", out,
               env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0 and "Il progetto è approvato" in out.read_text(encoding="utf-8")
    assert esegui(script, env=env_pulito(home=tmp_path / "home"), cwd=tmp_path).returncode == 2


def test_raccogli_sessioni_normale_e_ore_sbagliate(tmp_path):
    script = PACCHETTI / "memoria-raccolta-sessioni" / "raccogli_sessioni.py"
    home = tmp_path / "home"; progetto = home / ".claude/projects/progetto-finto"; progetto.mkdir(parents=True)
    riga = {"type": "user", "timestamp": datetime.now(timezone.utc).isoformat(),
            "message": {"role": "user", "content": "Prepara un riepilogo finto."}}
    (progetto / "sessione.jsonl").write_text(json.dumps(riga) + "\n", encoding="utf-8")
    out = tmp_path / "ultima.md"
    r = esegui(script, "--ore", "1", "--out", out, env=env_pulito(home=home), cwd=tmp_path)
    assert r.returncode == 0 and "Prepara un riepilogo finto" in out.read_text(encoding="utf-8")
    assert esegui(script, "--ore", "male", env=env_pulito(home=home), cwd=tmp_path).returncode == 2


def test_archivia_handoff_normale_e_cartella_mancante(tmp_path):
    script = PACCHETTI / "memoria-riordino-handoff" / "archivia_handoff.py"
    progetto = tmp_path / "progetto"; progetto.mkdir()
    sezioni = ["## Lavoro %d\n%s\n" % (i, "testo " * 4000) for i in range(1, 6)]
    (progetto / "HANDOFF.md").write_text("# Handoff\n\n## Lavori\n" + "".join(sezioni), encoding="utf-8")
    r = esegui(script, progetto, "--applica", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0 and list(progetto.glob("HANDOFF-ARCHIVIO-*.md"))
    assert list(progetto.glob("HANDOFF.md.bak-*"))
    assert esegui(script, tmp_path / "manca", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path).returncode == 1


def test_controlla_etichette_normale_e_vault_mancante(tmp_path):
    script = PACCHETTI / "memoria-vault-etichette-alla-nascita" / "controlla_etichette.py"
    vault = tmp_path / "vault"; vault.mkdir()
    (vault / "completa.md").write_text("---\nentita: progetto\nlivello: interno\nvisibile_a: [io]\n---\n", encoding="utf-8")
    (vault / "incompleta.md").write_text("# Nota\n", encoding="utf-8")
    r = esegui(script, vault, env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0 and "incompleta.md" in r.stdout and "1 senza etichette" in r.stdout
    assert esegui(script, tmp_path / "manca", env=env_pulito(home=tmp_path / "home"), cwd=tmp_path).returncode == 2


def test_archivio_soluzioni_normale_e_comando_incompleto(tmp_path):
    script = PACCHETTI / "ricerca-archivio-soluzioni" / "soluzioni.py"
    archivio = tmp_path / "soluzioni"; env = env_pulito(home=tmp_path / "home", SOLUZIONI_DIR=archivio)
    r = esegui(script, "nuova", "errore-finto", env=env, cwd=tmp_path)
    assert r.returncode == 0 and (archivio / "errore-finto.md").is_file()
    assert esegui(script, "indice", env=env, cwd=tmp_path).returncode == 0
    assert "errore-finto" in esegui(script, "cerca", "errore", env=env, cwd=tmp_path).stdout
    assert esegui(script, "mostra", env=env, cwd=tmp_path).returncode == 1


def test_call_in_markdown_normale_e_sorgente_mancante(tmp_path):
    script = PACCHETTI / "ricerca-call-trascritte" / "call_in_markdown.py"
    sorgente = tmp_path / "trascrizioni"; sorgente.mkdir(); uscita = tmp_path / "call"
    (sorgente / "2026-12-01-progetto-finto.vtt").write_text(
        "WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nUtente Finto: Partiamo lunedì.\n", encoding="utf-8")
    r = esegui(script, sorgente, uscita, env=env_pulito(home=tmp_path / "home"), cwd=tmp_path)
    assert r.returncode == 0
    nota = next(uscita.glob("*.md")).read_text(encoding="utf-8")
    assert "Partiamo lunedì" in nota and "Utente Finto" in nota
    assert esegui(script, tmp_path / "manca", uscita, cwd=tmp_path).returncode == 1


def test_genera_inventario_normale_e_progetto_mancante(tmp_path):
    script = PACCHETTI / "ricerca-inventario-notturno" / "genera_inventario.py"
    home = tmp_path / "home"; skill = home / ".claude/skills/prova"; skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: prova\ndescription: Skill finta.\n---\n", encoding="utf-8")
    progetto = tmp_path / "progetto"; (progetto / ".claude").mkdir(parents=True)
    env_file = progetto / ".env"; env_file.write_text("CHIAVE_FINTA=valore\n", encoding="utf-8")
    out = progetto / "INVENTARIO.md"
    r = esegui(script, "--progetto", progetto, "--env", env_file, env=env_pulito(home=home), cwd=progetto)
    assert r.returncode == 0 and "CHIAVE_FINTA" in out.read_text(encoding="utf-8")
    assert "valore" not in out.read_text(encoding="utf-8")
    assert esegui(script, "--progetto", tmp_path / "manca", env=env_pulito(home=home), cwd=tmp_path).returncode == 2
