#!/usr/bin/env python3.13
# -*- coding: utf-8 -*-
"""
changelog.py — estrattore deterministico dei "fatti" dell'edizione + diff per il changelog.

Scopo: dare CERTEZZA che ogni modifica strutturale di un micro-commit venga registrata.
Legge l'XML di un MC (data/castello-anima-text.xml, con il TEI-Header via XInclude),
calcola uno "snapshot" esaustivo (per capitolo: paragrafi, carte e conteggio di OGNI
elemento d'interesse), lo confronta con lo snapshot precedente salvato in
docs/.changelog-state.json e produce un blocco Markdown col delta completo.

Uso:
  python3.13 tool/changelog.py snapshot Micro-commits/MC-2        # stampa lo snapshot (JSON)
  python3.13 tool/changelog.py update   Micro-commits/MC-2        # diff vs stato salvato ->
                                                                  #   aggiorna docs/.changelog-state.json
                                                                  #   e accoda a docs/CHANGELOG-auto.md
  python3.13 tool/changelog.py update   Micro-commits/MC-2 --dry  # mostra il delta senza scrivere nulla

Dipendenze: lxml (python3.13). Nessuna rete. Nessun commit (quello resta all'utente/CI).
"""
from __future__ import annotations
import sys, os, json, datetime, hashlib
from lxml import etree

TEI = "http://www.tei-c.org/ns/1.0"
def ln(e): return etree.QName(e).localname if isinstance(e.tag, str) else None

# elementi di cui contiamo le occorrenze dentro ogni capitolo
COUNT_TAGS = ["choice","orig","reg","abbr","expan","sic","corr","app","lem","rdg",
              "del","add","subst","retrace","supplied","gap","unclear","quote","bibl",
              "foreign","note","pb","fw","lb"]

def chapter_facts(div):
    facts = {t: 0 for t in COUNT_TAGS}
    facts["lb_break_no"] = 0
    facts["term_ref"] = 0
    paras, carte = [], []
    for el in div.iter():
        t = ln(el)
        if t in facts: facts[t] += 1
        if t == "lb" and el.get("break") == "no": facts["lb_break_no"] += 1
        if t == "term" and el.get("ref"): facts["term_ref"] += 1
        if t == "pb" and el.get("n"): carte.append(el.get("n"))
        if t == "p" and el.get("n"): paras.append(el.get("n"))
    return {"paragraphs": paras, "p_count": len(paras), "carte": carte, "elements": facts}

def snapshot(mcdir):
    mc = os.path.basename(mcdir.rstrip("/"))
    textfile = os.path.join(mcdir, "data", "castello-anima-text.xml")
    headerfile = os.path.join(mcdir, "data", "TEI-Header.xml")
    snap = {"mc": mc, "text_file": textfile, "generated": None}
    try:
        tree = etree.parse(textfile)
    except Exception as e:
        snap["well_formed"] = False
        snap["error"] = str(e)
        return snap
    snap["well_formed"] = True
    root = tree.getroot()
    chapters = {}
    for div in root.iter("{%s}div" % TEI):
        if div.get("type") == "chapter" and div.get("n"):
            chapters[div.get("n")] = chapter_facts(div)
    snap["chapters"] = chapters
    # id dichiarati nel testo (non nell'header incluso: parse senza xinclude)
    snap["xml_ids_text"] = len(root.findall(".//*[@{http://www.w3.org/XML/1998/namespace}id]"))
    # fingerprint del contenuto testuale (per rilevare modifiche non strutturali)
    snap["sha256_text"] = hashlib.sha256(open(textfile,"rb").read()).hexdigest()[:16]
    if os.path.exists(headerfile):
        snap["sha256_header"] = hashlib.sha256(open(headerfile,"rb").read()).hexdigest()[:16]
    return snap

def diff(old, new):
    """ritorna lista di righe Markdown che descrivono OGNI cambiamento strutturale."""
    lines = []
    oc = (old or {}).get("chapters", {}) or {}
    nc = new.get("chapters", {}) or {}
    if old is None:
        lines.append(f"- Snapshot iniziale: capitoli {', '.join(sorted(nc, key=int)) or '—'}.")
    # capitoli aggiunti / rimossi
    for c in sorted(set(nc) - set(oc), key=int):
        f = nc[c]
        lines.append(f"- **Aggiunto cap. {c}**: §§ {f['paragraphs'][0] if f['paragraphs'] else '?'}–"
                     f"{f['paragraphs'][-1] if f['paragraphs'] else '?'} "
                     f"({f['p_count']} paragrafi), carte {', '.join(f['carte']) or '—'}.")
    for c in sorted(set(oc) - set(nc), key=int):
        lines.append(f"- **Rimosso cap. {c}**.")
    # capitoli modificati
    for c in sorted(set(oc) & set(nc), key=int):
        a, b = oc[c], nc[c]
        sub = []
        pa, pb_ = set(a["paragraphs"]), set(b["paragraphs"])
        if pb_ - pa: sub.append(f"paragrafi aggiunti: {', '.join(sorted(pb_-pa, key=int))}")
        if pa - pb_: sub.append(f"paragrafi rimossi: {', '.join(sorted(pa-pb_, key=int))}")
        if a["carte"] != b["carte"]:
            add = [x for x in b["carte"] if x not in a["carte"]]
            rem = [x for x in a["carte"] if x not in b["carte"]]
            if add: sub.append(f"carte aggiunte: {', '.join(add)}")
            if rem: sub.append(f"carte rimosse: {', '.join(rem)}")
        ed = []
        for k in sorted(set(a["elements"]) | set(b["elements"])):
            x, y = a["elements"].get(k,0), b["elements"].get(k,0)
            if x != y: ed.append(f"{k} {y-x:+d} (→{y})")
        if ed: sub.append("elementi: " + ", ".join(ed))
        if sub:
            lines.append(f"- **Cap. {c}** — " + "; ".join(sub) + ".")
    # fingerprint (modifiche senza effetti strutturali, es. correzioni di refusi)
    if old is not None:
        if old.get("sha256_text") != new.get("sha256_text") and not any("Cap." in l or "cap." in l for l in lines):
            lines.append("- Modifiche testuali senza variazione strutturale "
                         f"(sha testo {old.get('sha256_text')}→{new.get('sha256_text')}): "
                         "da annotare a mano se significative.")
        if old.get("sha256_header") != new.get("sha256_header"):
            lines.append(f"- `TEI-Header.xml` modificato (sha {old.get('sha256_header')}→{new.get('sha256_header')}).")
    if not lines:
        lines.append("- Nessuna modifica strutturale rilevata.")
    return lines

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    cmd, mcdir = sys.argv[1], sys.argv[2]
    dry = "--dry" in sys.argv[3:]
    snap = snapshot(mcdir)
    if cmd == "snapshot":
        print(json.dumps(snap, ensure_ascii=False, indent=2)); return
    if cmd == "update":
        statefile = os.path.join(mcdir, "docs", ".changelog-state.json")
        autofile = os.path.join(mcdir, "docs", "CHANGELOG-auto.md")
        old = json.load(open(statefile, encoding="utf-8")) if os.path.exists(statefile) else None
        rows = diff(old, snap)
        today = datetime.date.today().isoformat()
        block = f"## [{today}] — fatti (auto)\n" + "\n".join(rows) + "\n"
        print(block)
        if dry: return
        # accoda in testa a CHANGELOG-auto.md
        header = ("# Changelog — fatti automatici (" + snap["mc"] + ")\n\n"
                  "Registro **tecnico, generato automaticamente** dall'XML a ogni aggiornamento: "
                  "elenca in modo esaustivo le variazioni strutturali (capitoli, paragrafi, carte, "
                  "conteggi di elementi). Non sostituisce `CHANGELOG.md` curato a mano, che aggiunge "
                  "le motivazioni ecdotiche; serve a garantire che nessun cambiamento sfugga.\n\n")
        prev = ""
        if os.path.exists(autofile):
            txt = open(autofile, encoding="utf-8").read()
            prev = txt.split("\n\n", 2)[-1] if txt.startswith("# Changelog") else txt
        open(autofile, "w", encoding="utf-8").write(header + block + "\n" + prev)
        json.dump(snap, open(statefile, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"[scritto] {autofile}\n[aggiornato] {statefile}")
        return
    print("comando sconosciuto:", cmd); sys.exit(2)

if __name__ == "__main__":
    main()
