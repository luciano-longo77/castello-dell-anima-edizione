"""Genera in _site/ le pagine di capitolo di MC-1 e MC-2 con edizione/xslt/capitolo.xsl.

Uso: python edizione/strumenti/genera_capitoli.py   (richiede saxonche)
Poi: python edizione/strumenti/controlla_tei_html.py
"""
import shutil
from pathlib import Path

from saxonche import PySaxonProcessor

RADICE = Path(__file__).resolve().parents[2]
SITO = RADICE / "_site"

SITO.mkdir(exist_ok=True)
(SITO / ".gitignore").write_text("*\n", encoding="utf-8")  # generato: non va nel repository
shutil.copytree(RADICE / "edizione/assets", SITO / "assets", dirs_exist_ok=True)
shutil.copytree(RADICE / "vocab", SITO / "vocab", dirs_exist_ok=True)  # le schede degli stati vi rimandano
with PySaxonProcessor(license=False) as saxon:
    foglio = saxon.new_xslt30_processor().compile_stylesheet(stylesheet_file=str(RADICE / "edizione/xslt/capitolo.xsl"))
    for n in (1, 2):
        master = RADICE / f"Micro-commits/MC-{n}/data/release/castello-anima-MC{n}-completed.xml"
        shutil.rmtree(SITO / f"mc-{n}", ignore_errors=True)  # solo pagine generate: una vecchia falserebbe il controllo
        foglio.transform_to_string(source_file=str(master))  # un errore del foglio solleva PySaxonApiError
        print(f"MC-{n}: {len(list((SITO / f'mc-{n}').glob('*.html')))} pagine in {SITO / f'mc-{n}'}")
