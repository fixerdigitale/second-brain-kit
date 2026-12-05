import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
AGENTI = {"main", "copy", "copywriter", "frontend", "meta", "progetti", "archivista", "marketer", "creativo", "tecnico", "sistemista", "ricercatore", "analista", "pm-esterno"}
RIMANDI = {"cerca-strumento", "copy-italia", "media", "metodo-design", "pagine-legali", "pipeline-copy", "qa-percorso-utente", "roadmap-lavoro", "web-research", "video-dal-copione", "contro-parere", "soluzioni", "health-check"}
SKILL_INCLUSE = {"checkpoint-workflow", "git-workflow", "pm-playbook", "review-gate", "ascolto", "brief-ricerca", "business-growth-scout", "business-partner-advisor", "business-plan-mvp", "commenti-doc", "metodi-marketing", "prossime-10-ads", "ricerca-mercato", "sequenza-lancio", "video-understanding", "brief-giornaliero", "whatsapp-digest", "segnalazioni"}

def test_ogni_agente_ha_i_file_richiesti():
    base = ROOT / "openclaw" / "agenti"
    assert {p.name for p in base.iterdir() if p.is_dir()} == AGENTI
    for agente in AGENTI:
        for nome in ("IDENTITY.md", "SOUL.md", "AGENTS.md", "USER.esempio.md"):
            path = base / agente / nome
            assert path.is_file() and path.stat().st_size > 20, path

def test_esempio_openclaw_e_json_valido_e_completo():
    data = json.loads((ROOT / "openclaw" / "openclaw.esempio.json").read_text())
    assert set(data) == {"agents"}
    assert set(data["agents"]) == {"defaults", "entries"}
    assert set(data["agents"]["entries"]) == AGENTI

def test_ogni_skill_citata_e_reperibile():
    data = json.loads((ROOT / "openclaw" / "openclaw.esempio.json").read_text())
    citate = {s for a in data["agents"]["entries"].values() for s in a.get("skills", [])}
    incluse = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()}
    testo_terzi = (ROOT / "SKILL-DI-TERZI.md").read_text()
    terzi = {s for cell in re.findall(r"^\| ([^|]+) \|", testo_terzi, re.M) for s in re.findall(r"`([^`]+)`", cell)}
    assert not sorted(citate - incluse - RIMANDI - terzi)

def test_rimandi_del_kit_esistono():
    for nome in ("skill-cerca-strumento", "skill-copy-italiano", "skill-media", "skill-metodo-design", "skill-pagine-legali", "skill-pipeline-copy", "skill-qa-percorso-utente", "skill-roadmap-lavoro", "skill-web-research", "skill-video-dal-copione", "skill-contro-parere", "ricerca-archivio-soluzioni", "skill-come-sta-il-sistema"):
        assert (REPO / "pacchetti" / nome).is_dir(), nome

def test_skill_incluse_e_accessori():
    incluse = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()}
    assert incluse == SKILL_INCLUSE
    accessori = [
        "commenti-doc/scripts/commenti-doc.py",
        "ricerca-mercato/scripts/trends.py",
        "ricerca-mercato/scripts/zona.py",
        "video-understanding/analyze_video.py",
        *[f"metodi-marketing/{nome}.md" for nome in ("audit-offerta", "cruscotto-numeri", "feedback-retention", "interviste", "lead-magnet-budget", "router-funnel", "sop", "test-mvp")],
    ]
    for relativo in accessori:
        assert (ROOT / "skills" / relativo).is_file(), relativo

def test_agenti_claude_code_hanno_istruzioni_sufficienti():
    files = sorted((ROOT / "claude-code" / "agents").glob("*.md"))
    assert len(files) == len(AGENTI)
    for path in files:
        righe = path.read_text().splitlines()
        assert 10 <= len(righe) <= 25, (path, len(righe))
