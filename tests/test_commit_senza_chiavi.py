import os
import shutil
import subprocess

from conftest import FINTO_GITHUB, PACCHETTI, SCRIPTS, env_pulito


PACCHETTO = PACCHETTI / "sicurezza-commit-senza-chiavi"


def git(repo, env, *args):
    return subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True)


def test_copia_scanner_identica():
    assert (PACCHETTO / "cerca_segreti.py").read_bytes() == (SCRIPTS / "cerca_segreti.py").read_bytes()


def test_hook_blocca_chiave_e_lascia_passare_file_pulito(tmp_path):
    home = tmp_path / "home"
    hooks = home / ".config/second-brain-kit/git-hooks"
    hooks.mkdir(parents=True)
    for nome in ("pre-commit", "cerca_segreti.py"):
        shutil.copy2(PACCHETTO / nome, hooks / nome)
    os.chmod(hooks / "pre-commit", 0o755)
    binario = tmp_path / "bin"
    binario.mkdir()
    for nome in ("git", "python3", "env"):
        sorgente = shutil.which(nome)
        assert sorgente
        os.symlink(sorgente, binario / nome)
    env = env_pulito(home=home, PATH=str(binario), GIT_CONFIG_GLOBAL=home / ".gitconfig")
    repo = tmp_path / "repo"
    repo.mkdir()
    assert git(repo, env, "init").returncode == 0
    git(repo, env, "config", "user.name", "Persona di prova")
    git(repo, env, "config", "user.email", "prova@invalid.local")
    assert git(repo, env, "config", "--global", "core.hooksPath", str(hooks)).returncode == 0
    (repo / "pulito.txt").write_text("nessuna credenziale\n", encoding="utf-8")
    git(repo, env, "add", "pulito.txt")
    assert git(repo, env, "commit", "-m", "pulito").returncode == 0
    (repo / "config.txt").write_text("token=" + FINTO_GITHUB + "\n", encoding="utf-8")
    git(repo, env, "add", "config.txt")
    bloccato = git(repo, env, "commit", "-m", "da bloccare")
    assert bloccato.returncode != 0
    assert "COMMIT BLOCCATO" in bloccato.stderr
    assert FINTO_GITHUB not in bloccato.stderr
    assert git(repo, env, "config", "--global", "--unset", "core.hooksPath").returncode == 0


def test_hook_preferisce_gitleaks_quando_presente(tmp_path):
    binario = tmp_path / "bin"
    binario.mkdir()
    for nome in ("python3", "env"):
        sorgente = shutil.which(nome)
        assert sorgente
        os.symlink(sorgente, binario / nome)
    registro = tmp_path / "gitleaks.txt"
    gitleaks = binario / "gitleaks"
    gitleaks.write_text("#!/bin/sh\nprintf '%s' \"$*\" > \"$GITLEAKS_REGISTRO\"\n", encoding="utf-8")
    os.chmod(gitleaks, 0o755)
    env = env_pulito(PATH=binario, GITLEAKS_REGISTRO=registro)
    r = subprocess.run([str(PACCHETTO / "pre-commit")], env=env, capture_output=True, text=True)
    assert r.returncode == 0
    assert "git --pre-commit --staged --redact" in registro.read_text(encoding="utf-8")
