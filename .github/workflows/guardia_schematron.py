#!/usr/bin/env python3
"""
Guardia Schematron — esegue le regole Schematron scritte nell'ODD del micro-commit.

jing valida la parte RELAX NG e non esegue lo Schematron incorporato; lxml si ferma a
XPath 1.0, mentre le regole dell'ODD usano XPath 2.0 (for, tokenize). Qui ogni
sch:pattern dell'ODD diventa un modo XSLT, eseguito da Saxon sul documento con XInclude
risolto. Le regole si leggono dall'ODD a ogni esecuzione: non ce n'è copia nello script.
Le guardie Python restano: coprono anche @wit/@hand, @varSeq, corr, subst e cartulazione.

Esce con codice 1 (e messaggi ::error:: per GitHub Actions) se una regola è violata.

Uso:  python3 guardia_schematron.py TEXT_XML [ODD]
      (default ODD: castello-anima-odd.odd nella cartella del TEXT)
Richiede: lxml, saxonche.
"""
import os
import sys
from lxml import etree
from saxonche import PySaxonProcessor

SCH = "{http://purl.oclc.org/dsdl/schematron}"
XSL = "{http://www.w3.org/1999/XSL/Transform}"


def corpo(sorgente, dest):
    """Copia il messaggio di report/assert, traducendo sch:name in name()."""
    etree.SubElement(dest, XSL + "text").text = sorgente.text or ""
    for figlio in sorgente:
        if figlio.tag != SCH + "name":
            raise ValueError(f"elemento Schematron non gestito nel messaggio: {figlio.tag}")
        etree.SubElement(dest, XSL + "value-of", select="name()")
        etree.SubElement(dest, XSL + "text").text = figlio.tail or ""


def foglio(odd):
    """Traduce gli sch:pattern dell'ODD in un foglio XSLT 3.0; ritorna (foglio, id dei pattern)."""
    radice = etree.parse(odd).getroot()
    ns = {n.get("prefix"): n.get("uri") for n in radice.iter(SCH + "ns")}
    xsl = etree.Element(XSL + "stylesheet", nsmap={"xsl": XSL[1:-1], **ns}, version="3.0")
    etree.SubElement(xsl, XSL + "output", method="text")
    avvio = etree.SubElement(xsl, XSL + "template", match="/")
    ids = []
    for pattern in radice.iter(SCH + "pattern"):
        ids.append(pattern.get("id"))
        modo = f"p{len(ids)}"
        etree.SubElement(xsl, XSL + "mode", name=modo, **{"on-no-match": "shallow-skip"})
        etree.SubElement(avvio, XSL + "apply-templates", select="*", mode=modo)
        for k, regola in enumerate(pattern):
            if regola.tag != SCH + "rule":
                raise ValueError(f"elemento Schematron non gestito: {regola.tag}")
            # in un pattern vale la prima regola che corrisponde: priorità decrescente
            t = etree.SubElement(xsl, XSL + "template", match=regola.get("context"),
                                 mode=modo, priority=str(1000 - k))
            etree.SubElement(t, XSL + "text").text = f"C\t{pattern.get('id')}\n"
            for c in regola:
                if c.tag == SCH + "let":
                    etree.SubElement(t, XSL + "variable", name=c.get("name"), select=c.get("value"))
                elif c.tag in (SCH + "report", SCH + "assert"):
                    test = c.get("test")
                    se = etree.SubElement(t, XSL + "if",
                                          test=test if c.tag == SCH + "report" else f"not({test})")
                    msg = etree.SubElement(se, XSL + "variable", name="msg")
                    corpo(c, msg)
                    etree.SubElement(se, XSL + "value-of", select=(
                        f"'E\t[{pattern.get('id')}] ' || normalize-space($msg) || "
                        "' (presso #' || (ancestor-or-self::*/@xml:id)[last()] || ')\n'"))
                else:
                    raise ValueError(f"elemento Schematron non gestito: {c.tag}")
            etree.SubElement(t, XSL + "apply-templates", select="*", mode=modo)
    if not ids:
        raise ValueError(f"nessun sch:pattern in {odd}")
    return etree.tostring(xsl, encoding="unicode"), ids


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    text = sys.argv[1]
    odd = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(text), "castello-anima-odd.odd")
    try:
        doc = etree.parse(text)
        doc.xinclude()
        xslt, ids = foglio(odd)
        with PySaxonProcessor(license=False) as saxon:
            esegui = saxon.new_xslt30_processor().compile_stylesheet(stylesheet_text=xslt)
            nodo = saxon.parse_xml(xml_text=etree.tostring(doc.getroot(), encoding="unicode"))
            righe = (esegui.transform_to_string(xdm_node=nodo) or "").splitlines()
    except Exception as e:  # anche un errore XPath in una regola è un esito negativo
        print(f"::error::Guardia Schematron: esecuzione fallita su {text}: {e}")
        return 1
    errori = [r[2:] for r in righe if r.startswith("E\t")]
    if errori:
        print(f"::error::Guardia Schematron: {len(errori)} violazioni in {text}")
        for e in errori:
            print("  -", e)
        return 1
    contesti = ", ".join("%s %d" % (i, righe.count("C\t" + i)) for i in ids)
    print(f"Guardia Schematron superata su {text}: {len(ids)} regole dell'ODD (nodi controllati: {contesti}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
