#!/usr/bin/env python3
"""commenti-doc: commenti Google Docs agganciati a frasi precise (Docs API insertComment).

Comandi: leggi, commenta, lotto, rispondi, chiudi.  Vedi --help e
la skill `commenti-doc` inclusa in questo pacchetto.
Solo libreria standard. Chiama `gog api call ...` con subprocess (mai shell).
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
    ROMA = ZoneInfo("Europe/Rome")
except Exception:  # pragma: no cover
    ROMA = None

ACCOUNT_DEFAULT = os.environ.get("GOOGLE_DOCS_ACCOUNT", "")
MAX_NOTA = 2048
PLACEHOLDER = "￼"
RUOLI_COMMENTO = {"commenter", "writer", "owner", "organizer", "fileOrganizer"}
RUOLI_ACCESSO = RUOLI_COMMENTO | {"reader"}


class Errore(Exception):
    pass


# ---------------------------------------------------------------- gog

def prepara_ambiente():
    """Usa solo credenziali fornite dall'ambiente; non legge file privati."""
    env = dict(os.environ)
    if not env.get("GOG_KEYRING_PASSWORD"):
        raise Errore("GOG_KEYRING_PASSWORD mancante nell'ambiente")
    return env


_ENV = None


def gog(account, api, ver, metodo, params, body=None, scrive=False):
    if not account:
        raise Errore("account Google mancante: usa --account o GOOGLE_DOCS_ACCOUNT")
    global _ENV
    if _ENV is None:
        _ENV = prepara_ambiente()
    cmd = ["gog", "api", "call", api, ver, metodo, "-a", account,
           "--params", json.dumps(params)]
    if body is not None:
        cmd += ["--body", json.dumps(body)]
    if scrive:
        cmd += ["--allow-write", "--force"]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=_ENV, timeout=120)
    except FileNotFoundError:
        raise Errore("comando gog non trovato nel PATH")
    except subprocess.TimeoutExpired:
        raise Errore(f"gog {metodo}: nessuna risposta dopo 120 secondi")
    if r.returncode != 0:
        msg = (r.stderr.strip() or r.stdout.strip() or "errore sconosciuto")[:800]
        raise Errore(f"gog {metodo} è fallito: {msg}")
    out = r.stdout.strip()
    if not out:
        return {}
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        raise Errore(f"gog {metodo}: risposta non JSON: {out[:300]}")


# ---------------------------------------------------------------- utilità

def estrai_id(s):
    s = s.strip()
    m = re.search(r"/d/([A-Za-z0-9_-]{15,})", s)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{15,}", s):
        return s
    raise Errore(f"non riconosco l'ID o l'URL del documento: {s[:80]}")


def link(doc_id, comment_id):
    return f"https://docs.google.com/document/d/{doc_id}/edit?disco={comment_id}"


def ora_it(iso):
    try:
        d = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if ROMA:
            d = d.astimezone(ROMA)
        return d.strftime("%d/%m/%Y %H:%M")
    except Exception:
        return iso or ""


def u16(c):
    return 2 if ord(c) > 0xFFFF else 1


def valida_email(e):
    e = e.strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", e):
        raise Errore(f"indirizzo email non valido: {e}")
    return e


# ---------------------------------------------------------------- lettura documento

class TabTesto:
    """Testo piatto di una tab con la mappa carattere -> indici Docs (UTF-16)."""

    def __init__(self, tab_id, titolo, livello):
        self.id = tab_id
        self.titolo = titolo
        self.livello = livello
        self.chars = []
        self.inizi = []
        self.fini = []
        self._norm = None

    @property
    def testo(self):
        return "".join(self.chars)

    def aggiungi_run(self, contenuto, start):
        pos = start
        for c in contenuto:
            n = u16(c)
            self.chars.append(c)
            self.inizi.append(pos)
            self.fini.append(pos + n)
            pos += n

    def aggiungi_segnaposto(self, start, end):
        for i in range(start, max(end, start + 1)):
            self.chars.append(PLACEHOLDER)
            self.inizi.append(i)
            self.fini.append(i + 1)

    def normalizzato(self):
        """Testo normalizzato + mappa indice normalizzato -> (char iniziale, char finale)."""
        if self._norm is None:
            out, ni, nf = [], [], []
            for i, c in enumerate(self.chars):
                c = norm_char(c)
                if c == " ":
                    if out and out[-1] == " ":
                        nf[-1] = i
                        continue
                out.append(c)
                ni.append(i)
                nf.append(i)
            self._norm = ("".join(out), ni, nf)
        return self._norm


_APOSTROFI = "‘’‚‛′ʼ`´"
_VIRGOLETTE = "“”„‟″"


def norm_char(c):
    if c in _APOSTROFI:
        return "'"
    if c in _VIRGOLETTE:
        return '"'
    if c.isspace() or c in " ​  \u000b":
        return " "
    return c


def norm_frase(f):
    out = []
    for c in f:
        c = norm_char(c)
        if c == " " and out and out[-1] == " ":
            continue
        out.append(c)
    return "".join(out).strip()


def _cammina(contenuto, tt):
    for el in contenuto or []:
        if "paragraph" in el:
            for e in el["paragraph"].get("elements", []):
                if "textRun" in e:
                    tt.aggiungi_run(e["textRun"].get("content", ""), e.get("startIndex", 0))
                else:
                    tt.aggiungi_segnaposto(e.get("startIndex", 0), e.get("endIndex", 0))
        elif "table" in el:
            for riga in el["table"].get("tableRows", []):
                for cella in riga.get("tableCells", []):
                    _cammina(cella.get("content"), tt)
        elif "tableOfContents" in el:
            _cammina(el["tableOfContents"].get("content"), tt)


def _tab_ricorsive(tabs, livello, acc):
    for t in tabs or []:
        props = t.get("tabProperties", {})
        dt = t.get("documentTab")
        if dt is not None:
            tt = TabTesto(props.get("tabId", ""), props.get("title", ""), livello)
            _cammina(dt.get("body", {}).get("content"), tt)
            acc.append(tt)
        _tab_ricorsive(t.get("childTabs"), livello + 1, acc)


def leggi_documento(account, doc_id):
    d = gog(account, "docs", "v1", "docs.documents.get",
            {"documentId": doc_id, "includeTabsContent": True})
    tabs = []
    _tab_ricorsive(d.get("tabs"), 0, tabs)
    if not tabs:
        raise Errore("il documento non ha tab leggibili")
    return d.get("title", ""), tabs


# ---------------------------------------------------------------- ricerca frase

def contesto(tt, a, b, n=40):
    pre = tt.testo[max(0, a - n):a]
    post = tt.testo[b:b + n]
    mid = tt.testo[a:b]
    if len(mid) > 80:
        mid = mid[:40] + " … " + mid[-30:]
    f = lambda s: s.replace("\n", "⏎").replace("\u000b", "⏎").replace(PLACEHOLDER, "◻")
    return f"…{f(pre)}[[{f(mid)}]]{f(post)}…"


def trova_occorrenze(tabs, frase, tab_id=None):
    """Elenco di occorrenze: prima esatta; se zero, normalizzata."""
    if not frase or not frase.strip():
        raise Errore("la frase è vuota")
    scope = tabs
    if tab_id:
        scope = [t for t in tabs if t.id == tab_id]
        if not scope:
            elenco = ", ".join(f"{t.id} («{t.titolo}»)" for t in tabs)
            raise Errore(f"tab «{tab_id}» inesistente. Tab disponibili: {elenco}")
    trovate = []
    for tt in scope:
        testo, pos = tt.testo, 0
        while True:
            i = testo.find(frase, pos)
            if i < 0:
                break
            j = i + len(frase)
            trovate.append(dict(tab=tt, a=i, b=j, come="esatta",
                                start=tt.inizi[i], end=tt.fini[j - 1]))
            pos = j
    if trovate:
        return trovate
    nf = norm_frase(frase)
    if not nf:
        return []
    for tt in scope:
        nt, ni, nfn = tt.normalizzato()
        pos = 0
        while True:
            i = nt.find(nf, pos)
            if i < 0:
                break
            j = i + len(nf)
            a, b = ni[i], nfn[j - 1] + 1
            trovate.append(dict(tab=tt, a=a, b=b, come="normalizzata",
                                start=tt.inizi[a], end=tt.fini[b - 1]))
            pos = j
    return trovate


def scegli(tabs, item):
    """Ritorna (occorrenza, None) oppure (None, messaggio_errore)."""
    frase = item["frase"]
    occ = trova_occorrenze(tabs, frase, item.get("tab"))
    breve = frase if len(frase) <= 60 else frase[:57] + "..."
    if not occ:
        return None, f"frase non trovata: «{breve}»"
    n = item.get("occorrenza")
    if n is not None:
        if not isinstance(n, int) or n < 1 or n > len(occ):
            return None, (f"occorrenza {n} non valida per «{breve}»: "
                          f"la frase compare {len(occ)} volte")
        return occ[n - 1], None
    if len(occ) > 1:
        righe = [f"la frase «{breve}» compare {len(occ)} volte: scegli con --occorrenza N"]
        for k, o in enumerate(occ, 1):
            righe.append(f"  {k}) tab «{o['tab'].titolo}» ({o['tab'].id}): "
                         f"{contesto(o['tab'], o['a'], o['b'])}")
        return None, "\n".join(righe)
    return occ[0], None


# ---------------------------------------------------------------- permessi

def permessi(account, doc_id):
    perm, token = [], None
    while True:
        p = {"fileId": doc_id, "supportsAllDrives": True, "pageSize": 100,
             "fields": "nextPageToken,permissions(emailAddress,role,type,domain)"}
        if token:
            p["pageToken"] = token
        r = gog(account, "drive", "v3", "drive.permissions.list", p)
        perm += r.get("permissions", [])
        token = r.get("nextPageToken")
        if not token:
            return perm


def ha_accesso(perm, email, serve_commento=False):
    ok = RUOLI_COMMENTO if serve_commento else RUOLI_ACCESSO
    dom = email.split("@", 1)[1]
    for p in perm:
        if p.get("role") not in ok:
            continue
        if p.get("type") == "user" and (p.get("emailAddress") or "").lower() == email:
            return True
        if p.get("type") == "domain" and (p.get("domain") or "").lower() == dom:
            return True
    return False


# ---------------------------------------------------------------- piano e invio

def prepara_item(it, idx):
    if not isinstance(it, dict):
        raise Errore(f"voce {idx}: deve essere un oggetto JSON")
    frase, nota = it.get("frase"), it.get("nota")
    if not isinstance(frase, str) or not frase.strip():
        raise Errore(f"voce {idx}: manca «frase»")
    if not isinstance(nota, str) or not nota.strip():
        raise Errore(f"voce {idx}: manca «nota»")
    ment = it.get("menziona") or []
    if isinstance(ment, str):
        ment = [ment]
    ment = [valida_email(e) for e in ment]
    ass = valida_email(it["assegna"]) if it.get("assegna") else None
    testo = nota.strip()
    for e in ment:
        if f"@{e}" not in testo.lower():
            testo += f" @{e}"
    if len(testo) > MAX_NOTA:
        raise Errore(f"voce {idx}: la nota è lunga {len(testo)} caratteri, il massimo è {MAX_NOTA}")
    occ = it.get("occorrenza")
    if occ is not None:
        try:
            occ = int(occ)
        except (TypeError, ValueError):
            raise Errore(f"voce {idx}: «occorrenza» deve essere un numero")
    return dict(frase=frase, nota=nota.strip(), testo=testo, occorrenza=occ,
                tab=it.get("tab"), assegna=ass, menziona=ment, n=idx)


def esegui(account, doc_id, voci, condividi, prova, rigoroso):
    items = [prepara_item(v, i) for i, v in enumerate(voci, 1)]
    if not items:
        raise Errore("nessun commento da creare")
    titolo, tabs = leggi_documento(account, doc_id)
    print(f"Documento: {titolo or doc_id}")

    pronti, scartati = [], []
    for it in items:
        o, err = scegli(tabs, it)
        if err:
            scartati.append((it, err))
        else:
            pronti.append((it, o))

    if scartati and (rigoroso or len(items) == 1):
        for it, err in scartati:
            print(f"Errore (voce {it['n']}): {err}", file=sys.stderr)
        print("Non ho creato nessun commento.", file=sys.stderr)
        return 1

    # permessi
    persone = []
    for it, _ in pronti:
        for e in it["menziona"] + ([it["assegna"]] if it["assegna"] else []):
            if e not in persone:
                persone.append(e)
    mancanti = []
    if persone:
        perm = permessi(account, doc_id)
        ass = {it["assegna"] for it, _ in pronti if it["assegna"]}
        mancanti = [e for e in persone if not ha_accesso(perm, e, serve_commento=e in ass)]
        if mancanti and not condividi and not prova:
            for e in mancanti:
                print(f"Errore: {e} non ha accesso al Doc: rilancia con --condividi "
                      f"per dargli accesso da commentatore", file=sys.stderr)
            print("Non ho creato nessun commento.", file=sys.stderr)
            return 1

    # riepilogo
    for it, o in pronti:
        tt = o["tab"]
        print(f"\n[voce {it['n']}] frase trovata ({o['come']}) nel tab «{tt.titolo}» ({tt.id}), "
              f"indici {o['start']}-{o['end']}")
        print(f"  contesto: {contesto(tt, o['a'], o['b'])}")
        print(f"  nota: {it['testo']}")
        if it["assegna"]:
            print(f"  assegnato a: {it['assegna']}")
    for it, err in scartati:
        print(f"\n[voce {it['n']}] NON CREATO - {err}")
    if mancanti:
        if prova:
            print("\nSenza accesso: " + ", ".join(mancanti))
            print("Senza --condividi il comando si fermerebbe; con --condividi darebbe "
                  "accesso da commentatore (senza email di condivisione).")
        else:
            print("\nDo accesso da commentatore (senza email di condivisione) a: "
                  + ", ".join(mancanti))
    if prova:
        print(f"\n(prova) Non ho scritto niente. Commenti che creerei: {len(pronti)}.")
        return 0
    if not pronti:
        print("\nNessun commento creato.")
        return 1

    for e in mancanti:
        gog(account, "drive", "v3", "drive.permissions.create",
            {"fileId": doc_id, "sendNotificationEmail": False, "supportsAllDrives": True},
            {"type": "user", "role": "commenter", "emailAddress": e}, scrive=True)

    richieste = []
    for it, o in pronti:
        rng = {"startIndex": o["start"], "endIndex": o["end"], "tabId": o["tab"].id}
        c = {"content": it["testo"], "range": rng}
        if it["assegna"]:
            c["assigneeEmailAddress"] = it["assegna"]
        richieste.append({"insertComment": c})
    r = gog(account, "docs", "v1", "docs.documents.batchUpdate",
            {"documentId": doc_id}, {"requests": richieste}, scrive=True)
    risposte = r.get("replies", [])
    if len(risposte) != len(pronti):
        raise Errore(f"risposta inattesa da Docs ({len(risposte)} risposte per "
                     f"{len(pronti)} richieste): {json.dumps(r)[:300]}")

    print(f"\nCreati {len(pronti)} commenti:")
    for (it, o), rp in zip(pronti, risposte):
        th = rp.get("insertComment", {}).get("commentThread", {})
        cid = th.get("commentId", "?")
        print(f"- frase: «{html.unescape(th.get('plainTextQuote') or o['tab'].testo[o['a']:o['b']])}»")
        print(f"  commentId: {cid}")
        print(f"  link: {link(doc_id, cid)}")
    if scartati:
        print(f"\nATTENZIONE: {len(scartati)} voci NON create (vedi sopra).")
    return 0


# ---------------------------------------------------------------- comandi

def lista_commenti(account, doc_id, tutti):
    campi = ("nextPageToken,comments(id,anchor,quotedFileContent,content,"
             "author(displayName,emailAddress),resolved,createdTime,"
             "replies(content,author(displayName),action))")
    out, token = [], None
    while True:
        p = {"fileId": doc_id, "fields": campi, "includeDeleted": False, "pageSize": 100}
        if token:
            p["pageToken"] = token
        r = gog(account, "drive", "v3", "drive.comments.list", p)
        out += r.get("comments", [])
        token = r.get("nextPageToken")
        if not token:
            break
    if not tutti:
        out = [c for c in out if not c.get("resolved")]
    return out


def cmd_leggi(a):
    doc_id = estrai_id(a.doc)
    titolo, tabs = leggi_documento(a.account, doc_id)
    commenti = lista_commenti(a.account, doc_id, a.tutti)
    if a.json:
        print(json.dumps({
            "documento": {"id": doc_id, "titolo": titolo},
            "tab": [{"id": t.id, "titolo": t.titolo, "testo": t.testo} for t in tabs],
            "commenti": commenti}, ensure_ascii=False, indent=2))
        return 0
    print(f"Documento: {titolo} ({doc_id})")
    for t in tabs:
        print(f"\n=== Tab «{t.titolo}» (id {t.id}) ===")
        print(t.testo.replace(PLACEHOLDER, "◻").rstrip("\n"))
    stato = "tutti" if a.tutti else "aperti"
    print(f"\n=== Commenti {stato}: {len(commenti)} ===")
    for c in commenti:
        aut = c.get("author", {})
        quota = html.unescape((c.get("quotedFileContent") or {}).get("value", ""))
        if len(quota) > 120:
            quota = quota[:117] + "..."
        chiuso = " [RISOLTO]" if c.get("resolved") else ""
        agganciato = "agganciato" if c.get("anchor") else "non agganciato"
        print(f"\n[{c['id']}]{chiuso} {aut.get('displayName', '?')} "
              f"({ora_it(c.get('createdTime'))}, {agganciato})")
        if quota:
            print(f"  su: «{quota}»")
        print(f"  {c.get('content', '')}")
        for r in c.get("replies", []):
            az = f" [{r['action']}]" if r.get("action") else ""
            print(f"  ↳ {r.get('author', {}).get('displayName', '?')}{az}: {r.get('content', '')}")
    return 0


def cmd_commenta(a):
    item = dict(frase=a.frase, nota=a.nota, occorrenza=a.occorrenza, tab=a.tab,
                assegna=a.assegna, menziona=a.menziona or [])
    return esegui(a.account, estrai_id(a.doc), [item], a.condividi, a.prova, True)


def cmd_lotto(a):
    try:
        voci = json.loads(Path(a.file).read_text(encoding="utf-8"))
    except OSError as e:
        raise Errore(f"non riesco a leggere {a.file}: {e.strerror}")
    except json.JSONDecodeError as e:
        raise Errore(f"{a.file} non è JSON valido: {e}")
    if not isinstance(voci, list):
        raise Errore("il file deve contenere una lista JSON di oggetti {frase, nota, ...}")
    return esegui(a.account, estrai_id(a.doc), voci, a.condividi, a.prova, a.rigoroso)


def _rispondi(account, doc_id, cid, testo, chiudi):
    body = {}
    if testo:
        body["content"] = testo
    if chiudi:
        body["action"] = "resolve"
    r = gog(account, "drive", "v3", "drive.replies.create",
            {"fileId": doc_id, "commentId": cid, "fields": "id,content,action"},
            body, scrive=True)
    return r


def cmd_rispondi(a):
    if len(a.testo) > MAX_NOTA:
        raise Errore(f"il testo è lungo {len(a.testo)} caratteri, il massimo è {MAX_NOTA}")
    doc_id = estrai_id(a.doc)
    r = _rispondi(a.account, doc_id, a.commento, a.testo, a.chiudi)
    print(f"Risposta creata (id {r.get('id', '?')})" + (" e commento chiuso." if a.chiudi else "."))
    print(f"link: {link(doc_id, a.commento)}")
    return 0


def cmd_chiudi(a):
    doc_id = estrai_id(a.doc)
    _rispondi(a.account, doc_id, a.commento, None, True)
    print("Commento chiuso.")
    print(f"link: {link(doc_id, a.commento)}")
    return 0


def parser():
    base = argparse.ArgumentParser(add_help=False)
    base.add_argument("--account", "-a", default=ACCOUNT_DEFAULT,
                      help="account Google (default: GOOGLE_DOCS_ACCOUNT)")
    p = argparse.ArgumentParser(
        prog="commenti-doc",
        description="Commenti Google Docs agganciati a frasi precise.")
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("leggi", parents=[base], help="testo del Doc + commenti aperti")
    s.add_argument("doc", help="ID o URL del documento")
    s.add_argument("--tutti", action="store_true", help="includi i commenti risolti")
    s.add_argument("--json", action="store_true")
    s.set_defaults(f=cmd_leggi)

    s = sp.add_parser("commenta", parents=[base], help="un commento agganciato a una frase")
    s.add_argument("doc")
    s.add_argument("--frase", required=True, help="testo esatto da agganciare")
    s.add_argument("--nota", required=True, help="testo del commento (max 2048)")
    s.add_argument("--occorrenza", type=int, help="quale occorrenza (1,2,...) se la frase è ripetuta")
    s.add_argument("--tab", help="ID della tab (default: cerca in tutte)")
    s.add_argument("--assegna", help="assegna il commento a questa email")
    s.add_argument("--menziona", nargs="+", action="extend", metavar="EMAIL",
                   help="menziona una o più email (aggiunge @email alla nota)")
    s.add_argument("--condividi", action="store_true",
                   help="dai accesso da commentatore a chi non ce l'ha")
    s.add_argument("--prova", action="store_true", help="mostra cosa farebbe, senza scrivere")
    s.set_defaults(f=cmd_commenta)

    s = sp.add_parser("lotto", parents=[base], help="più commenti in una sola chiamata")
    s.add_argument("doc")
    s.add_argument("file", help='JSON: [{"frase","nota","occorrenza"?,"tab"?,"assegna"?,"menziona"?:[]}]')
    s.add_argument("--condividi", action="store_true")
    s.add_argument("--prova", action="store_true")
    s.add_argument("--rigoroso", action="store_true",
                   help="se una frase manca (o è ambigua) non crea niente")
    s.set_defaults(f=cmd_lotto)

    s = sp.add_parser("rispondi", parents=[base], help="rispondi a un commento")
    s.add_argument("doc")
    s.add_argument("commento", help="commentId")
    s.add_argument("--testo", required=True)
    s.add_argument("--chiudi", action="store_true", help="chiudi (risolvi) il commento")
    s.set_defaults(f=cmd_rispondi)

    s = sp.add_parser("chiudi", parents=[base], help="chiudi (risolvi) un commento")
    s.add_argument("doc")
    s.add_argument("commento", help="commentId")
    s.set_defaults(f=cmd_chiudi)
    return p


def main():
    a = parser().parse_args()
    try:
        return a.f(a)
    except Errore as e:
        print(f"Errore: {e}", file=sys.stderr)
        return 1
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    sys.exit(main())
