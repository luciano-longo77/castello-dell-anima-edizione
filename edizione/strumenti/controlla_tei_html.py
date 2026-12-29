"""Confronta i conteggi del <text> TEI con le pagine generate da genera_capitoli.py.

Uso: python edizione/strumenti/controlla_tei_html.py   (richiede lxml; esce con 1 se un conteggio non coincide)
Scrive _site/controllo-mc-1.txt e _site/controllo-mc-2.txt. Il valore atteso è sempre quello del TEI.
"""
import sys
from pathlib import Path

from lxml import etree, html

RADICE = Path(__file__).resolve().parents[2]
TEI = {"t": "http://www.tei-c.org/ns/1.0"}


def classe(nome):
    return f"contains(concat(' ', @class, ' '), ' {nome} ')"


# elemento TEI -> come capitolo.xsl lo scrive nella pagina
RESA = {
    "app": classe("variante"),
    "lem": classe("lem"),
    "rdg": classe("rdg"),
    "term": f"{classe('stato')} or {classe('termine')}",
    "del": classe("cancellatura"),
    "add": classe("aggiunta"),
    "supplied": classe("integrazione"),
    "gap": f"{classe('lacuna')} and not({classe('illeggibile')})",
    "unclear": f"{classe('incerta')} or {classe('illeggibile')}",
}

fallito = False
for n in (1, 2):
    testo = etree.parse(RADICE / f"Micro-commits/MC-{n}/data/release/castello-anima-MC{n}-completed.xml").find(".//t:text", TEI)
    pagine = [html.fromstring(f.read_text(encoding="utf-8")) for f in (RADICE / f"_site/mc-{n}").glob("*.html")]
    righe = []
    for nome, condizione in RESA.items():
        # la legenda usa le stesse classi e non è testo
        resi = sum(len(p.xpath(f"//article//*[{condizione}][not(ancestor::ul[@class='legenda'])]")) for p in pagine)
        righe.append((nome, len(testo.findall(f".//t:{nome}", TEI)), resi))
    ancore_tei = testo.xpath(".//t:p[not(parent::t:argument)]/@xml:id", namespaces=TEI)
    ancore_html = [a for p in pagine for a in p.xpath("//div[@class='testo']//p[not(@class)]/@id")]
    paragrafi = len(testo.xpath(".//t:p[not(parent::t:argument)]", namespaces=TEI))
    righe.append(("p con ancora", paragrafi, len(ancore_html)))

    diverse = sorted(set(ancore_tei) ^ set(ancore_html))
    esito = [f"{a}: ancora presente solo nel TEI o solo nella pagina" for a in diverse]
    esito += [f"{nome}: TEI {tei}, HTML {resi}" for nome, tei, resi in righe if tei != resi]
    fallito = fallito or bool(esito)
    rapporto = [f"Controllo TEI-HTML, rilascio MC-{n}", "", f"{'elemento':<14}{'TEI':>6}{'HTML':>6}  esito"]
    rapporto += [f"{nome:<14}{tei:>6}{resi:>6}  {'ok' if tei == resi else 'DIVERSO'}" for nome, tei, resi in righe]
    rapporto += ["", "ESITO: " + ("i conteggi coincidono" if not esito else "ERRORE"), *esito, ""]
    (RADICE / f"_site/controllo-mc-{n}.txt").write_text("\n".join(rapporto), encoding="utf-8", newline="\n")
    print("\n".join(rapporto))
sys.exit(fallito)
