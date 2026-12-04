import shutil

import pytest

from conftest import PACCHETTI


PACCHETTI_CAMBIATI = (
    "sicurezza-commit-senza-chiavi",
    "sicurezza-repo-solo-private",
    "sicurezza-controlli-salute",
    "memoria-contraddizioni-notturne",
    "hook-piu-temi-un-elenco",
    "hook-a-che-punto",
    "hook-domanda-breve",
    "hook-stato-a-inizio-sessione",
    "sicurezza-segreti-file-unico",
    "canali-task-sulla-fonte",
    "skill-come-sta-il-sistema",
)


@pytest.mark.parametrize("slug", PACCHETTI_CAMBIATI)
def test_si_copia_e_si_rimuove_da_home_finta(tmp_path, slug):
    destinazione = tmp_path / "home/strumenti" / slug
    shutil.copytree(PACCHETTI / slug, destinazione)
    assert (destinazione / "LEGGIMI.md").is_file()
    shutil.rmtree(destinazione)
    assert not destinazione.exists()
