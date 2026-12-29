"""Genera _site/prova.html da edizione/modelli/pagina.html. Uso: python edizione/strumenti/genera_prova.py"""
import re
import shutil
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
EDIZIONE = RADICE / "edizione"
SITO = RADICE / "_site"

cff = (RADICE / "CITATION.cff").read_text(encoding="utf-8")


def campo(nome):
    return re.search(rf'^{nome}: "(.+)"$', cff, re.M)[1]


anno, mese, giorno = campo("date-released").split("-")
MESI = ("gennaio febbraio marzo aprile maggio giugno luglio agosto "
        "settembre ottobre novembre dicembre").split()
versione = campo("version")
# DOI di versione appena CITATION.cff lo riporta (dopo il deposito), altrimenti DOI di progetto.
di_versione = re.search(rf'^\s+value: "(.+)"\n\s+description: "DOI della versione {versione}"', cff, re.M)
doi, tipo_doi = (di_versione[1], "versione") if di_versione else (campo("doi"), "progetto")
rinvio_doi = f'DOI di {tipo_doi}: <a href="https://doi.org/{doi}">{doi}</a>'
titolo = campo("title").replace("'", "’")

valori = {
    "title": "III, 6 (pagina di prova)",
    "radice": "",
    "tipo": "lettura",
    "nav-testo": "page",
    "rilascio": f"Rilascio <strong>{versione}</strong> · capitoli VI–X · "
                "ms. Palermo, Bibl. Comunale, 2 Qq E 29",
    "citazione": f"Longo, Luciano (a cura di), <em>{titolo}</em>, {int(giorno)} {MESI[int(mese) - 1]} {anno}. "
                 f"{rinvio_doi}.",
    "versione": versione,
    "body": (EDIZIONE / "modelli/prova-corpo.html").read_text(encoding="utf-8").replace("$doi$", rinvio_doi),
}

modello = (EDIZIONE / "modelli/pagina.html").read_text(encoding="utf-8")
# Le voci di navigazione non correnti restano "false"; ogni altra variabile mancante è un errore.
pagina = re.sub(r"\$([\w-]+)\$",
                lambda m: valori.get(m[1], "false") if m[1].startswith("nav-") else valori[m[1]], modello)

SITO.mkdir(exist_ok=True)
(SITO / ".gitignore").write_text("*\n", encoding="utf-8")  # generato: non va nel repository
shutil.copytree(EDIZIONE / "assets", SITO / "assets", dirs_exist_ok=True)


def collegamento(m):
    # Nella sola prova: le pagine degli Step 4-7 non esistono ancora.
    esiste = m[1].startswith(("http", "#")) or (SITO / m[1]).exists()
    return m[0] if esiste else 'href="#"'


pagina = re.sub(r'href="([^"]*)"', collegamento, pagina)
(SITO / "prova.html").write_text(pagina, encoding="utf-8", newline="\n")
print(SITO / "prova.html")
