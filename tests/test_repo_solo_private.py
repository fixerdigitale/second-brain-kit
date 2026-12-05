import os

from conftest import PACCHETTI, env_pulito, esegui, solo_posix


SCRIPT = PACCHETTI / "sicurezza-repo-solo-private" / "repo_solo_private.py"


def prepara_gh(tmp_path):
    binario = tmp_path / "bin"
    binario.mkdir()
    gh = binario / "gh"
    gh.write_text("""#!/bin/sh
case "$*" in
  "api user") echo '{"login":"persona"}' ;;
  "api user/orgs --paginate") echo '[{"login":"gruppo"}]' ;;
  "repo list persona"*) echo '[{"nameWithOwner":"persona/aperto"}]' ;;
  "repo list gruppo"*) echo '[{"nameWithOwner":"gruppo/ammesso"}]' ;;
  "repo edit"*) echo "$*" >> "$GH_REGISTRO" ;;
  *) exit 2 ;;
esac
""", encoding="utf-8")
    os.chmod(gh, 0o755)
    return binario


@solo_posix
def test_avvisa_senza_modificare_e_applica_solo_dopo_si(tmp_path):
    ammessi = tmp_path / "ammessi.txt"
    ammessi.write_text("gruppo/ammesso\n", encoding="utf-8")
    registro = tmp_path / "modifiche.txt"
    env = env_pulito(PATH=prepara_gh(tmp_path), GH_REGISTRO=registro)
    r = esegui(SCRIPT, "--ammessi", ammessi, env=env)
    assert r.returncode == 1 and "persona/aperto" in r.stdout
    assert not registro.exists()
    r = esegui(SCRIPT, "--ammessi", ammessi, "--applica", env=env, stdin="NO\n")
    assert r.returncode == 1 and not registro.exists()
    r = esegui(SCRIPT, "--ammessi", ammessi, "--applica", env=env, stdin="SI\n")
    assert r.returncode == 0
    assert "persona/aperto --visibility private" in registro.read_text(encoding="utf-8")


@solo_posix
def test_organizzazioni_su_due_pagine_ed_eof_senza_terminale(tmp_path):
    binario = tmp_path / "bin"; binario.mkdir()
    gh = binario / "gh"
    gh.write_text("""#!/bin/sh
case "$*" in
  "api user") echo '{"login":"persona"}' ;;
  "api user/orgs --paginate") echo '[{"login":"gruppo1"}][{"login":"gruppo2"}]' ;;
  "repo list"*) echo '[]' ;;
  *) exit 2 ;;
esac
""", encoding="utf-8")
    os.chmod(gh, 0o755)
    ammessi = tmp_path / "ammessi.txt"; ammessi.write_text("", encoding="utf-8")
    esito = tmp_path / "ultimo.txt"
    env = env_pulito(PATH=binario)
    r = esegui(SCRIPT, "--ammessi", ammessi, "--esito", esito, env=env)
    assert r.returncode == 0 and "verde" in esito.read_text(encoding="utf-8")

    # Un repository inatteso con stdin chiuso non deve mostrare un traceback.
    gh.write_text(gh.read_text(encoding="utf-8").replace("echo '[]'", "echo '[{\"nameWithOwner\":\"persona/aperto\"}]'"), encoding="utf-8")
    r = esegui(SCRIPT, "--ammessi", ammessi, "--applica", env=env, stdin="")
    assert r.returncode == 1 and "terminale" in r.stderr.lower()


def test_esito_non_scrivibile_da_messaggio_e_codice_1(tmp_path):
    ammessi = tmp_path / "ammessi.txt"; ammessi.write_text("persona/aperto\ngruppo/ammesso\n", encoding="utf-8")
    blocco = tmp_path / "file"; blocco.write_text("x", encoding="utf-8")
    r = esegui(SCRIPT, "--ammessi", ammessi, "--esito", blocco / "sotto" / "ultimo.txt",
               env=env_pulito(PATH=prepara_gh(tmp_path)))
    assert r.returncode == 1 and "non riesco a scrivere l'esito" in r.stderr and "Traceback" not in r.stderr
