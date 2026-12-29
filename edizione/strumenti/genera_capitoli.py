"""Genera _site/mc-2/cap-6.html … cap-10.html con edizione/xslt/capitolo.xsl e controlla ancore e conteggi.

Uso: python edizione/strumenti/genera_capitoli.py   (richiede saxonche e lxml; esce con 1 se qualcosa non va)
"""
import shutil
import sys
from pathlib import Path

from lxml import etree, html
from saxonche import PySaxonProcessor

RADICE = Path(__file__).resolve().parents[2]
SITO = RADICE / "_site"
MASTER = RADICE / "Micro-commits/MC-2/data/release/castello-anima-MC2-completed.xml"
TEI = {"t": "http://www.tei-c.org/ns/1.0"}
CLASSI = {"app": ("variante",), "term": ("stato", "termine"), "del": ("cancellatura",), "add": ("aggiunta",),
          "supplied": ("integrazione",)}

SITO.mkdir(exist_ok=True)
(SITO / ".gitignore").write_text("*\n", encoding="utf-8")  # generato: non va nel repository
shutil.copytree(RADICE / "edizione/assets", SITO / "assets", dirs_exist_ok=True)
with PySaxonProcessor(license=False) as saxon:
    foglio = saxon.new_xslt30_processor().compile_stylesheet(stylesheet_file=str(RADICE / "edizione/xslt/capitolo.xsl"))
    foglio.transform_to_string(source_file=str(MASTER))  # un errore del foglio solleva PySaxonApiError

errori = []
for cap in etree.parse(MASTER).xpath("//t:div[@type='chapter']", namespaces=TEI):
    file = SITO / f"mc-2/cap-{cap.get('n')}.html"
    pagina = html.fromstring(file.read_text(encoding="utf-8"))
    attese = cap.xpath(".//t:p/@xml:id", namespaces=TEI)
    trovate = pagina.xpath("//div[@class='testo']//p/@id")
    if attese != trovate or len(cap.xpath(".//t:p[not(@xml:id or parent::t:argument)]", namespaces=TEI)):
        errori.append(f"{file.name}: ancore diverse dagli xml:id: {set(attese) ^ set(trovate)}")
    conti = [f"{len(trovate)} paragrafi"]
    for nome, classi in CLASSI.items():
        nel_tei = len(cap.xpath(f".//t:{nome}", namespaces=TEI))
        # fuori dal conto la legenda, che usa le stesse classi
        nella_pagina = sum(len(pagina.xpath(f"//article//*[@class='{c}'][not(ancestor::ul[@class='legenda'])]")) for c in classi)
        conti.append(f"{nome} {nella_pagina}/{nel_tei}")
        if nella_pagina != nel_tei:
            errori.append(f"{file.name}: {nome} resi {nella_pagina}, nel TEI {nel_tei}")
    print(file.name, ", ".join(conti))
for errore in errori:
    print("ERRORE", errore)
sys.exit(bool(errori))
