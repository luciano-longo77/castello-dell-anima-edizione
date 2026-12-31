# CI dell'edizione - validazione

A ogni `push`/`pull_request` su `main` che tocca i dati (`Micro-commits/**/data/**`), le suite di regressione
(`Micro-commits/**/tests/**`), i modelli generici
(`tei-model/**`) o il workflow, GitHub Actions verifica che ciascun micro-commit resti
**ben formato, valido e coerente**.

[![Validate MC](https://github.com/luciano-longo77/castello-dell-anima-edizione/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-dell-anima-edizione/actions/workflows/validate.yml)

## Il workflow

| File | Nome | Quando parte |
|---|---|---|
| `validate.yml` | **Validate MC** | push e pull request su `main` che toccano `Micro-commits/**/data/**`, `Micro-commits/**/tests/**`, `tei-model/**` o `.github/workflows/**` (workflow e guardie); avvio manuale (`workflow_dispatch`) |
| `changelog.yml` | **Changelog (fatti automatici)** | push su `main` che toccano `data/castello-anima-text.xml` o `TEI-Header.xml` di un MC, oppure `MC-2/tool/changelog.py`; avvio manuale. Gli MC elencati in `DEPOSITATI` sono saltati |
| `veste.yml` | **Veste dell'edizione** | push sul ramo `veste` che toccano `edizione/**`, i master di release, `CITATION.cff`, `sitemap.xml`, `vocab/**` o il workflow; avvio manuale. Genera le pagine dei capitoli di MC-1 e MC-2, ne confronta i conteggi con il TEI (`edizione/strumenti/controlla_tei_html.py`: se uno non coincide il workflow fallisce) e conserva `_site/` come artefatto `veste`: non pubblica su Pages |

Per ogni `Micro-commits/*/data/castello-anima-text.xml`, in sequenza:

1. **NFC** — tutti gli `*.xml` e `*.odd` della cartella `data/` in forma Unicode NFC (`guardia_nfc.py`).
2. **Ben formato + XInclude** — `xmllint --noout --xinclude`: il `<text>` include il `teiHeader`
   (`<xi:include href="TEI-Header.xml" xpointer="element(/1/1)"/>`) e il documento risolto è ben formato.
3. **RelaxNG** — `jing castello-anima-odd.rng` sul documento **risolto** (header + text).
4. **Guardia puntatori** (`guardia_puntatori.py`) — sul documento risolto ricontrolla i vincoli che
   `jing` non esegue (lo Schematron incorporato non è eseguito da jing) più l'aggancio del layer 2, tre invarianti:
   integrità referenziale di `@wit/@hand/@resp/@ref/@target/@corresp/@ana/@scribeRef/@sameAs/@who/@select/@source`
   (perimetro = Schematron *rule 1* dell'ODD — `@who/@select/@source` — **più** `@wit/@hand`, propri
   dell'apparato genetico e non coperti dallo Schematron),
   `term/@ref` → categoria di `#stati-mistici`, `change/@ana` → categoria di `#fase`.
5. **Guardia apparato** (`guardia_apparato.py`) — controlli *filologico-strutturali* del modello
   genetico che né `jing` né la guardia puntatori coprono: ogni `<retrace>` con `@hand="#ink_3-dark"`,
   `@resp="#s-teresa"` e fuori da `<app>`; `@varSeq` solo in un `<app>` con ≥2 `<rdg>`; ogni `<corr>`
   con `@resp`; ogni `<subst>` con `<add>` e `<del>`/`<surplus>`; sequenza `<pb>/@n` = intervallo di
   `data/guardia.config.json` (MC-1: 158r…168r, 21 facciate; MC-2: 168r…183v, 32 facciate; monotòna,
   senza salti), coerente con `docs/Struttura-cartulazione.md`. **Nota:** resta un controllo *strutturale*, non di correttezza
   filologica (un `corr` opinabile ma ben formato passa comunque).
6. **Guardia Schematron** (`guardia_schematron.py`) — esegue con Saxon le regole Schematron lette
   dall'ODD del micro-commit (due in MC-1, quattro in MC-2). Fa fede insieme alle guardie Python, che
   coprono in più `@wit/@hand`, la mano del `<retrace>`, `@varSeq`, `corr`, `subst` e la cartulazione.
7. **Master di release** (`data/release/*completed.xml`) — `jing`, guardia puntatori e guardia Schematron.

> **Perché sul documento risolto.** Header e testo sono file separati uniti via XInclude: la
> validazione (schema e puntatori) ha senso solo dopo la risoluzione dell'include, quando i
> puntatori del testo trovano gli `xml:id` dichiarati nel `teiHeader`.

Infine, sui **modelli generici** (`tei-model/**/*.xml`) si esegue una verifica di **sola forma**
(NFC + buona formazione `xmllint --noout`). I modelli **non** sono validati contro l'ODD di
progetto: sono scheletri con placeholder (elementi vuoti, un solo `msItem` esemplificativo, ecc.)
la cui conformità piena si controlla in oXygen, non in CI.

## Lo schema è uno *snapshot* per micro-commit
Ogni `Micro-commits/MC-<n>/data/castello-anima-odd.rng` è una **copia congelata** dello schema con
cui quel micro-commit è stato validato e pubblicato: è parte della release.
La CI valida sempre ogni testo **contro l'RNG che sta nella sua stessa cartella**, così
un MC già rilasciato resta riproducibile anche se lo schema evolve in un MC successivo. Lo schema è
generato dall'ODD (`castello-anima-odd.odd` → `.rng`); l'ODD è la fonte normativa.

## Log dei fatti automatici (`changelog.yml`)

Il workflow **Changelog (fatti automatici)** estrae con `tool/changelog.py` i «fatti» strutturali
dell'XML (capitoli, paragrafi, carte, conteggi di elementi) e li scrive nel **riepilogo del run**,
come promemoria di controllo. È di **sola lettura**: non committa e non fa push. I **micro-commit già
depositati** (oggi `MC-1` e `MC-2`) sono esclusi dal ciclo (variabile `DEPOSITATI` nel workflow).

I file del log automatico — `docs/CHANGELOG-auto.md` e `docs/.changelog-state.json` — li aggiorna
**chi prepara il commit**, lanciando in locale e includendoli nel commit:

```bash
python3.13 Micro-commits/MC-<n>/tool/changelog.py update Micro-commits/MC-<n>
```

`CHANGELOG-auto.md` è il registro **tecnico generato**: non sostituisce `CHANGELOG.md`, curato a mano
con le motivazioni ecdotiche.

## Eseguire la validazione in locale (prima di committare)
```bash
pip install lxml saxonche
sudo apt-get install -y libxml2-utils jing
./scripts/validate.sh Micro-commits/MC-2   # tutto in un comando
# oppure, passo per passo:
DIR=Micro-commits/MC-1/data
python3 .github/workflows/guardia_nfc.py "$DIR"
xmllint --noout --xinclude "$DIR/castello-anima-text.xml"
xmllint --nofixup-base-uris --xinclude "$DIR/castello-anima-text.xml" > resolved.xml
jing "$DIR/castello-anima-odd.rng" resolved.xml
python3 .github/workflows/guardia_puntatori.py "$DIR/castello-anima-text.xml"
python3 .github/workflows/guardia_apparato.py "$DIR/castello-anima-text.xml"
python3 .github/workflows/guardia_schematron.py "$DIR/castello-anima-text.xml"
```
