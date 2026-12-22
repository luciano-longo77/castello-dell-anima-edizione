"""Contrasto WCAG di ogni colore di testo di cornice.css su ogni fondo possibile: minimo 4,5:1.

Uso: python edizione/strumenti/controlla_contrasti.py [foglio.css]   (esce con 1 se qualcosa non va)
"""
import re
import sys
from pathlib import Path

MINIMO = 4.5
FONDI_SCURI = {"barra", "accento"}
TESTI_CHIARI = {"barra-testo", "chiaro"}


def luminanza(esadecimale):
    canali = [int(esadecimale[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canali]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrasto(a, b):
    chiaro, scuro = sorted((luminanza(a), luminanza(b)), reverse=True)
    return (chiaro + 0.05) / (scuro + 0.05)


assert round(contrasto("#000000", "#FFFFFF"), 2) == 21
assert round(contrasto("#777777", "#FFFFFF"), 2) == 4.48  # il grigio che manca la soglia di poco

if len(sys.argv) > 1:
    foglio = Path(sys.argv[1])
else:
    foglio = Path(__file__).resolve().parents[1] / "assets/cornice.css"
css = re.sub(r"/\*.*?\*/", "", foglio.read_text(encoding="utf-8"), flags=re.S)
radice = re.search(r":root\{(.*?)\}", css, re.S)
colori = dict(re.findall(r"--([\w-]+):(#[0-9A-Fa-f]{6});", radice[1]))
regole = css.replace(radice[0], "")
errori = []

testi, fondi = set(), set()
for proprieta, valore in re.findall(r"(?<![\w-])(color|background(?:-color)?|opacity|filter)\s*:\s*([^;}]+)", regole):
    nome = re.fullmatch(r"var\(--([\w-]+)\)", valore.strip())
    if not nome or nome[1] not in colori:
        errori.append(f"{proprieta}:{valore.strip()} non passa da una variabile di colore: contrasto non controllabile")
    else:
        (testi if proprieta == "color" else fondi).add(nome[1])

prove = 0
for testo in sorted(testi):
    for fondo in sorted(fondi):
        if (testo in TESTI_CHIARI) != (fondo in FONDI_SCURI):
            continue
        prove += 1
        c = contrasto(colori[testo], colori[fondo])
        if c < MINIMO:
            errori.append(f"{testo} su {fondo}: {c:.2f}")
        print(f"{c:5.2f}  {testo} {colori[testo]} su {fondo} {colori[fondo]}")

if not prove:
    errori.append("nessuna coppia trovata")
print(f"{prove} coppie, minimo richiesto {MINIMO}:1")
for errore in errori:
    print("ERRORE", errore)
sys.exit(bool(errori))
