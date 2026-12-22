# `tests/` — Regressione della validazione (MC-2)

La CI (`.github/workflows/validate.yml`) dimostra che i **dati buoni passano**.
Questa suite dimostra il complemento necessario a un'edizione affidabile: che gli
**input sbagliati vengano respinti** da schema e guardie. Non basta che lo schema
*accetti* il dataset corrente; deve anche *impedire* configurazioni errate.

## Come funziona

`run_regression.py` parte dai **dati reali** (`../data/`), applica **una mutazione
errata alla volta a runtime** — in memoria, i file di release **non vengono toccati** —
e verifica che il validatore competente **fallisca** (exit ≠ 0). Include i
**controlli positivi** (i dati validi devono passare).

La verifica delle guardie avviene in una cartella temporanea in cui vengono copiati
anche `TEI-Header.xml` (per l'XInclude) e `guardia.config.json` (la cartulazione
attesa del micro-commit, **168r–183v**), così il controllo è quello reale di CI.

Casi coperti (16: 4 positivi e 12 negativi):

| # | Mutazione | Deve respingerla |
|---|---|---|
| + | testo valido | guardia_apparato / guardia_puntatori / guardia_schematron / jing |
| 1 | `retrace` dentro `<app>` | guardia_apparato |
| 2 | `@varSeq` con una sola `<rdg>` | guardia_apparato |
| 3 | `<corr>` senza `@resp` | guardia_apparato |
| 4 | `<pb>` fuori dalla sequenza 168r–183v | guardia_apparato |
| 5 | `retrace` con `@hand` ≠ `#ink_3-dark` | guardia_apparato |
| 6 | `term/@ref` a stato inesistente | guardia_puntatori |
| 7 | `@wit` pendente | guardia_puntatori |
| 8 | `<interp>` (elemento cancellato dall'ODD) | jing (RELAX NG) |
| 9 | elemento inesistente `<zzz>` | jing (RELAX NG) |
| 10 | `@corresp` pendente | guardia_schematron (regola 1 dell'ODD) |
| 11 | `term/@ref` a un `xml:id` che non è uno stato | guardia_schematron (regola 3) |
| 12 | `retrace` dentro `<app>` | guardia_schematron (regola 4) |

> **Nota sul caso 3.** MC-2 non usa `sic`/`corr` (0 casi, per scelta editoriale): la
> mutazione **sintetizza** un `<choice><sic/><corr/></choice>` privo di `@resp` per
> verificare che la guardia intercetti comunque la regola «ogni `<corr>` porta `@resp`».

## Esecuzione

```bash
pip install lxml saxonche
sudo apt-get install -y libxml2-utils jing
python3 Micro-commits/MC-2/tests/run_regression.py
```

Esce con codice `0` se **tutti i test eseguiti** passano (buoni accettati, cattivi
respinti), `1` altrimenti. Se **jing** non è installato, i tre casi di schema (quello positivo e 8–9)
vengono **saltati** (non falliti) e la suite resta verde in locale; in CI, dove jing
è presente, vengono eseguiti. La CI lancia la suite dopo la validazione dei dati.
