#!/usr/bin/env python3
"""Confronta memoria Claude Code e regole fisse; scrive un rapporto, senza correggere i file."""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time


ECCEZIONE = "eccezione voluta rispetto alle regole"


def testo_regole(claude_md, indice):
    parti = [pathlib.Path(claude_md).read_text(encoding="utf-8", errors="replace")]
    if indice:
        t = pathlib.Path(indice).read_text(encoding="utf-8", errors="replace")
        m = re.search(r"(?ims)^##\s+Regole d'oro\b.*?(?=^##\s|\Z)", t)
        parti.append(m.group(0) if m else t)
    return "\n\n".join(parti)


def risposta_claude(prompt, comando):
    eseguibile = shutil.which(comando)
    if not eseguibile:
        raise RuntimeError(f"comando non trovato: {comando}")
    args = [eseguibile, "-p", "--tools", "", "--strict-mcp-config", "--no-session-persistence"]
    with tempfile.TemporaryDirectory(prefix="contraddizioni-") as cwd:
        r = subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", cwd=cwd, timeout=600)
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300])
    testo = re.sub(r"^```(?:json)?\s*|\s*```$", "", r.stdout.strip())
    dati = json.loads(testo)
    if not isinstance(dati.get("contraddizioni"), list):
        raise ValueError("la risposta non contiene contraddizioni[]")
    return dati["contraddizioni"]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Trova contraddizioni fra memoria Claude Code e regole fisse.")
    ap.add_argument("--memoria", required=True, help="cartella memory del progetto Claude Code")
    ap.add_argument("--claude-md", required=True)
    ap.add_argument("--indice", help="MEMORY.md con le Regole d'oro")
    ap.add_argument("--stato", required=True, help="cartella per rapporto, aperte e stato")
    ap.add_argument("--max-caratteri", type=int, default=90000)
    ap.add_argument("--claude", default="claude", help="comando Claude Code")
    ap.add_argument("--tutto", action="store_true")
    args = ap.parse_args(argv)
    memoria, stato_dir = pathlib.Path(args.memoria).expanduser(), pathlib.Path(args.stato).expanduser()
    try:
        regole = testo_regole(args.claude_md, args.indice)
    except OSError as e:
        print("Errore leggendo le regole: " + str(e), file=sys.stderr)
        return 2
    stato_dir.mkdir(parents=True, exist_ok=True)
    stato_file = stato_dir / "stato.json"
    try:
        stato = json.loads(stato_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        stato = {}
    files = sorted(memoria.glob("*.md"))
    hash_regole = hashlib.sha256(regole.encode()).hexdigest()
    if args.tutto or hash_regole != stato.get("hash_regole"):
        coda = [p.name for p in files]
    else:
        coda = list(stato.get("coda", []))
        ultimo = float(stato.get("ultimo", 0))
        coda += [p.name for p in files if p.stat().st_mtime > ultimo and p.name not in coda]
    scelte, usati, eccezioni = [], 0, []
    for nome in coda:
        p = memoria / nome
        if not p.is_file():
            continue
        testo = p.read_text(encoding="utf-8", errors="replace")
        if ECCEZIONE in testo.lower():
            eccezioni.append(nome)
            continue
        pezzo = testo[:20000]
        if scelte and usati + len(pezzo) > args.max_caratteri:
            break
        scelte.append((nome, pezzo))
        usati += len(pezzo)
    prompt = ("Trova solo contraddizioni operative vere fra REGOLE e MEMORIE. Non segnalare stile o dettagli. "
              "Rispondi solo JSON: {\"contraddizioni\":[{\"file\":...,\"memoria_dice\":...,"
              "\"regola_dice\":...,\"gravita\":\"alta|media\",\"correzione\":...}]}.\n\n"
              "<REGOLE>\n" + regole + "\n</REGOLE>\n" + "\n".join(
                  f'<MEMORIA file="{n}">\n{t}\n</MEMORIA>' for n, t in scelte))
    try:
        trovate = risposta_claude(prompt, args.claude) if scelte else []
    except (OSError, RuntimeError, ValueError, json.JSONDecodeError) as e:
        print("Errore chiamando Claude: " + str(e), file=sys.stderr)
        return 2
    processati = {n for n, _ in scelte} | set(eccezioni)
    rimasti = [n for n in coda if n not in processati]
    try:
        vecchie = json.loads((stato_dir / "aperte.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        vecchie = []
    esistenti = {p.name for p in files}

    def nome_file(voce):
        """Nome del file della voce (anche se scritto con un percorso o senza .md); None se manca."""
        f = voce.get("file") if isinstance(voce, dict) else None
        if not f or not isinstance(f, str):
            return None
        nome = pathlib.Path(f).name
        return nome if nome.endswith(".md") or nome in esistenti else nome + ".md"

    aperte = [x for x in vecchie if nome_file(x) is None or
              (nome_file(x) not in processati and nome_file(x) in esistenti)]
    aperte += trovate
    (stato_dir / "aperte.json").write_text(json.dumps(aperte, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    righe = ["# Contraddizioni fra memoria e regole", "", time.strftime("Controllo: %Y-%m-%d %H:%M"),
             f"File controllati: {len(scelte)}. Contraddizioni: {len(trovate)}. File rimasti: {len(rimasti)}.", ""]
    for x in trovate:
        righe += [f"- **{x.get('gravita', 'media')} — {x.get('file', '?')}**",
                  f"  - memoria: {x.get('memoria_dice', '')}", f"  - regola: {x.get('regola_dice', '')}",
                  f"  - correzione proposta: {x.get('correzione', '')}"]
    if eccezioni:
        righe += ["", "Eccezioni volute: " + ", ".join(eccezioni)]
    (stato_dir / "ultimo.md").write_text("\n".join(righe) + "\n", encoding="utf-8")
    stato_file.write_text(json.dumps({"ultimo": time.time(), "hash_regole": hash_regole,
                                      "coda": rimasti}, indent=2) + "\n", encoding="utf-8")
    print(f"Controllati {len(scelte)} file; contraddizioni {len(trovate)}; rimasti {len(rimasti)}.")
    return 1 if trovate else 0


if __name__ == "__main__":
    raise SystemExit(main())
