import os
import shutil
import subprocess
import zipfile

from conftest import FINTO_GITHUB, PACCHETTI, SCRIPTS, env_pulito, solo_posix


PACCHETTO = PACCHETTI / "sicurezza-commit-senza-chiavi"


def git(repo, env, *args):
    return subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True)


def test_copia_scanner_identica():
    assert (PACCHETTO / "cerca_segreti.py").read_bytes() == (SCRIPTS / "cerca_segreti.py").read_bytes()


@solo_posix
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


@solo_posix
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


@solo_posix
def test_hook_senza_gitleaks_blocca_docx_e_nome_pem_in_stage(tmp_path):
    home = tmp_path / "home"
    hooks = home / ".config/second-brain-kit/git-hooks"
    hooks.mkdir(parents=True)
    for nome in ("pre-commit", "cerca_segreti.py"):
        shutil.copy2(PACCHETTO / nome, hooks / nome)
    os.chmod(hooks / "pre-commit", 0o755)
    binario = tmp_path / "bin"
    binario.mkdir()
    for nome in ("git", "python3", "env"):
        os.symlink(shutil.which(nome), binario / nome)
    env = env_pulito(home=home, PATH=binario, GIT_CONFIG_GLOBAL=home / ".gitconfig")
    repo = tmp_path / "repo"
    repo.mkdir()
    assert git(repo, env, "init").returncode == 0
    git(repo, env, "config", "user.name", "Persona di prova")
    git(repo, env, "config", "user.email", "prova@invalid.local")
    git(repo, env, "config", "--global", "core.hooksPath", str(hooks))
    valore_finto = "Venditore" + "8832x"
    with zipfile.ZipFile(repo / "a.docx", "w") as z:
        z.writestr("word/document.xml", "<w:p><w:t>pass" + "word: " + valore_finto + "</w:t></w:p>")
    (repo / "my.pem").write_text("certificato finto\n", encoding="utf-8")
    git(repo, env, "add", "a.docx", "my.pem")
    r = git(repo, env, "commit", "-m", "da bloccare")
    assert r.returncode != 0
    uscita = r.stdout + r.stderr  # git inoltra l'output dell'hook sul proprio stderr
    assert "a.docx:1:password" in uscita
    assert "my.pem:0:" in uscita
    assert valore_finto not in r.stdout + r.stderr


@solo_posix
def test_hook_ripiega_sullo_scanner_se_gitleaks_non_conosce_git(tmp_path):
    binario = tmp_path / "bin"
    binario.mkdir()
    for nome in ("python3", "git", "env"):
        os.symlink(shutil.which(nome), binario / nome)
    gitleaks = binario / "gitleaks"
    gitleaks.write_text("#!/bin/sh\necho 'unknown command git' >&2\nexit 1\n", encoding="utf-8")
    os.chmod(gitleaks, 0o755)
    r = subprocess.run([str(PACCHETTO / "pre-commit")], env=env_pulito(PATH=binario), cwd=tmp_path,
                       capture_output=True, text=True)
    assert r.returncode == 2
    assert "possibile chiave" not in r.stderr


def _ambiente_hook(tmp_path, con_gitleaks=None):
    binario = tmp_path / "bin"
    binario.mkdir()
    for nome in ("python3", "git", "env", "sh"):
        sorgente = shutil.which(nome)
        if sorgente:
            os.symlink(sorgente, binario / nome)
    if con_gitleaks:
        g = binario / "gitleaks"
        g.write_text(con_gitleaks, encoding="utf-8")
        os.chmod(g, 0o755)
    home = tmp_path / "home"
    home.mkdir()
    return env_pulito(home=home, PATH=binario, GIT_CONFIG_GLOBAL=home / ".gitconfig")


@solo_posix
def test_hook_mostra_l_output_redatto_di_gitleaks_quando_blocca(tmp_path):
    env = _ambiente_hook(tmp_path, "#!/bin/sh\necho 'Finding: REDACTED' >&2\necho 'File: config.txt' \nexit 1\n")
    assert "--redact" in (PACCHETTO / "pre-commit").read_text(encoding="utf-8")
    r = subprocess.run([str(PACCHETTO / "pre-commit")], env=env, cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 1
    assert "Finding: REDACTED" in r.stderr and "File: config.txt" in r.stderr


@solo_posix
def test_hook_riserva_mostra_il_percorso_originale_non_quello_temporaneo(tmp_path):
    env = _ambiente_hook(tmp_path)
    hook = tmp_path / "hook"
    hook.mkdir()
    for nome in ("pre-commit", "cerca_segreti.py"):
        shutil.copy2(PACCHETTO / nome, hook / nome)
    os.chmod(hook / "pre-commit", 0o755)
    repo = tmp_path / "repo"
    (repo / "sotto").mkdir(parents=True)
    git(repo, env, "init")
    (repo / "sotto" / "config.txt").write_text("token=" + FINTO_GITHUB + "\n", encoding="utf-8")
    git(repo, env, "add", "sotto/config.txt")
    r = subprocess.run([str(hook / "pre-commit")], env=env, cwd=repo, capture_output=True, text=True)
    uscita = r.stdout + r.stderr
    assert r.returncode == 1
    assert "sotto/config.txt:1:" in uscita
    assert "controllo-commit-" not in uscita and FINTO_GITHUB not in uscita
