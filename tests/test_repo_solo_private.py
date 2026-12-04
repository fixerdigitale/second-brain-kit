import os

from conftest import PACCHETTI, env_pulito, esegui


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
