# (MC2) Micro‑progetto di Edizione Critica Digitale
## `<text>` — Libro III, Capitoli VI–X
**Edizione critica digitale del *Castello dell’anima*** **ms. Palermo, BCP, 2 Qq E 29**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)](https://creativecommons.org/licenses/by/4.0/)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Micro-commit](https://img.shields.io/badge/Micro--commit-MC2-informational)
![Libro III](https://img.shields.io/badge/Libro%20III-capp.%20VI%E2%80%93X-blue)
![Carte: 168r–183v](https://img.shields.io/badge/carte-168r%E2%80%93183v-556B2F)
![Status](https://img.shields.io/badge/status-validato-brightgreen)

## A cosa serve questo documento

Questo file spiega **cosa contiene il file dati `castello-anima-text.xml`** (il testo trascritto del Libro III, capp. VI–X) e **come è codificato**. È il complementare di [`Header-README.md`](Header-README.md): quello descrive il `teiHeader` (il modello descrittivo e interpretativo), questo il `<text>` (il contenuto trascritto capitolo per capitolo).

Sul piano fisico i due file restano **separati**: `castello-anima-text.xml` richiama l’header via `<xi:include href="TEI-Header.xml" xpointer="element(/1/1)"/>`, così l’header è modellato una sola volta e i puntatori del testo (`@wit`, `@hand`, `@ref`, `@target`) risolvono a validazione agli `xml:id` dichiarati nell’header (con l’elaborazione XInclude attiva).

> **File**: `castello-anima-text.xml` (dati) · include `TEI-Header.xml` via XInclude
> **Schema**: TEI P5 + ODD di progetto (`castello-anima-odd.odd` → `.rng`)
> **Testimone**: ms. 2 Qq E 29, Biblioteca Comunale di Palermo
> **Estensione**: capp. VI–X, cc. 168r–183v (32 `<pb>`), §§ 73–195 (120 effettivi)

## Cartulazione e struttura del Libro III

- **Fascia materiale**: cc. **168r–183v** (32 facciate; i `<pb>` sono monotòni, senza salti né duplicati).
- **Numerazione dei paragrafi**: nell’autografo i paragrafi sono numerati dall’autrice in modo continuo per tutto il libro; `@n` riproduce questa numerazione con i salti d’autrice conservati (§§98–99 nel cap. VI; §177 nel cap. IX); l’edizione a stampa (Casapullo 2015) numera invece i paragrafi per capitolo. In MC‑2: §§ **73–195** — VI §§73–107 · VII §§108–131 · VIII §§132–160 · IX §§161–182 · X §§183–195 —, **120 paragrafi effettivi**.
- **Capitoli a doppia rubrica**: VI e IX usano `<div type="section" n="a"/"b">` per le due sotto‑sezioni interne.
- L’autorità sulla cartulazione (tabella topografica, carte condivise ai confini) è [`Struttura-cartulazione.md`](Struttura-cartulazione.md).

## Modello a tre layer

Il corpo testuale adotta lo **stesso profilo leggero del `teiHeader`**, articolato in tre layer:

1. **Filologico-grafico** — struttura (`div`/`head`/`argument`/`p`, `pb`/`lb`/`fw`), trascrizione a due livelli (`<choice>`) e apparato genetico (`<app>`/`<lem>`/`<rdg>` con `<del>`/`<add>`/`<subst>` dentro l’apparato), le rivergature a inchiostro (`<retrace>`) e i guasti materiali (`<unclear>`/`<gap>`/`<supplied>`).
2. **Mistico-dottrinale** — lessico agganciato via `<term ref="…">` al **vocabolario controllato degli stati** dichiarato nel `teiHeader` (`taxonomy xml:id="stati-mistici"`).
3. **Intertestuale** — citazioni e rimandi alle fonti (`<cit>`/`<quote>`/`<bibl>`, `<ref target="…">`).

> **Nota sullo scope.** L’annotazione interpretativa multiassiale (`<seg>` con `@ana`, `<figure>`, `<span>`, `<rs>`, le catene semantiche e l’indice d’impatto) **non** fa parte di questo modello. L’unità di riferimento è il paragrafo `<p n="…">`, non il `<seg>`.

---

## Architettura strutturale

In MC‑2 il `<body>` contiene il **Libro III, capp. VI–X** (non c’è proemio: i capp. I–V e il proemio sono in MC‑1). I capitoli sono `<div type="chapter">`; quelli a doppia rubrica (VI, IX) hanno due `<div type="section" n="a"/"b">`.

```text
<text>
├── <front>
│   └── <titlePage> (<docTitle>/<titlePart>, <docAuthor>)
└── <body>
    └── <div type="book" n="3">                       (Libro III)
        └── <div type="chapter" n="6..10" xml:id="III-capN">
            ├── <head>, <argument>
            ├── (VI, IX) <div type="section" n="a"/"b"> con <argument> proprio
            └── <p n="*" xml:id="*">   ← unità di riferimento
                ├── layer 1: <choice> (orig/reg, abbr/expan)
                ├── layer 1: <lb>, <retrace>, <gap>/<supplied>
                ├── layer 1: <app> (<lem wit="#txt-c"/>, <rdg wit="#txt-b0"> con <del>/<add>/<subst>)
                ├── layer 2: <term ref="#…"/>
                └── layer 3: <cit>/<quote>/<bibl>
```

---

## Layer 1 — filologico-grafico

### Trascrizione a due livelli (`<choice>`)
La lezione diplomatica e la sua regolarizzazione coesistono, senza che l’una sostituisca l’altra (in MC‑2 se ne contano **868** coppie: **845** `orig`/`reg`, **23** `abbr`/`expan`, **0** `sic`/`corr`). Le `reg` assolvono due funzioni distinte — normalizzazioni grafiche reversibili e **lezioni sostanziali** (regola «lezione = interpretativa») — censite in [`censimento-reg.md`](censimento-reg.md).

```xml
<choice><orig>à</orig><reg resp="#editor">a</reg></choice>
<choice><abbr>dunq(ue)</abbr><expan resp="#editor">dunque</expan></choice>
```

### Fenomeni materiali e correzioni autoriali
Dentro l’apparato (`<app>`): `<del>` e `<add>` (`@hand`/`@resp`; `@place` su **30** `<add>` su **60**, quelle fuori da `<subst>`), `<subst>` (**30**, senza attributi). Inline, **fuori** dall’apparato: `<retrace>` (rivergatura a inchiostro, mano `#ink_3-dark`, testo invariato; **24** occorrenze in MC‑2), `<unclear>`, `<gap>` (**20**), `<supplied>` (**22** integrazioni editoriali; `@reason="hole"|"abrasion"`).

### Apparato genetico d’autrice
Ogni `<app>` (**101** in MC‑2) ha un `<lem wit="#txt-c">` e **una sola** `<rdg wit="#txt-b0">`, con `<del>`/`<add>`/`<subst>` **dentro** la lettura; `@varSeq` si usa **solo** quando concorrono ≥2 `<rdg>` (**0 casi** in MC‑2). Le aggiunte marginali tarde (mano T3, `#ink_3-dark`) stanno nel `<lem>` come `<add>`, senza `<subst>`; la `<rdg wit="#txt-b0">` resta vuota, perché la prima stesura non le contiene.

| `xml:id` | Livello genetico |
|---|---|
| `txt-b0` | Tb0 — testo base |
| `txt-b1`…`txt-4` | Tb1–T4 — interventi successivi (T3 = `#ink_3-dark`; T4 = mano esterna) |
| `txt-c` | Tc — testo critico costituito (`@resp="#editor"`), lemma dell’edizione |

Le mani (`@hand`) rinviano ai `<handNote>` del `teiHeader` (`#ink_1`, `#ink_2`, `#ink_3-dark`, `#pencil_1`, `#ink_4-external`).

---

## Layer 2 — mistico-dottrinale

Il lessico degli stati mistici è isolato da `<term ref="…">`, agganciato al vocabolario controllato del `teiHeader` (in MC‑2: **98** `term/@ref` che risolvono a **12** dei 17 stati dichiarati: *nudita-anima, bacio, matrimonio-spirituale, cella-secreta, contemplazione-infusa, trasformazione, deificazione, annichilimento, unione, quiete, oblivione-sonno, notte*).

```xml
<term ref="#matrimonio-spirituale">matrimonio spirituale</term>
```

Un `<term>` senza `@ref` marca un termine tecnico del lessico mistico non riconducibile a uno stato del vocabolario, come in MC‑1 (38 casi: *potenze*, *sposo*, *travagli*…); in MC‑2 il caso è uno solo (§76, *passioni*). Le 98 occorrenze indicate sopra sono quelle con `@ref`, su 99 `<term>` complessivi nel testo.

---

## Layer 3 — intertestuale

In MC‑2 le citazioni esplicite in `<cit>` sono **2**: *Gal 2,20* (cap. VII) e *Ps 88,2* (cap. IX), con `<bibl corresp="#bible-vulgate">`; le brevi formule latine incassate (*secretum meum mihi*, *mirabilia magna*, cap. VIII) sono `<quote xml:lang="lat">` nude (5 `quote` complessive).

```xml
<cit><quote xml:lang="lat">Misericordias Domini, in eternum cantabo</quote>
     <bibl corresp="#bible-vulgate">Ps 88,2</bibl></cit>
```

---

## Principi editoriali

1. **Unità di riferimento = paragrafo** (`<p n="…">`); non si usa `<seg>`.
2. **Trascrizione diplomatico-conservativa a due livelli**: nessuna normalizzazione oltre quella dichiarata e reversibile via `<choice>`; anche accenti e minimi tratti ortografici sono marcati con `orig`/`reg` (cfr. `editorialDecl` e [`Nota-al-testo.md`](Nota-al-testo.md)).
3. **Apparato in situ** (parallel segmentation).
4. **Fedeltà materiale**: `@hand`/`@resp` su `<del>`/`<add>` e su `<retrace>`; `@place` sulle `<add>` fuori da `<subst>`; `<pb>`/`<lb>`/`<fw>`. Edizione **facs-free**: nessun `@facs`.
5. **Aggancio controllato**: `term/@ref` e `cit`/`bibl` puntano solo a identificatori dichiarati nel `teiHeader`.

---

## Validazione

Header e testo sono file separati uniti via XInclude: la validazione ha senso **solo sul documento risolto** (header + text).

```bash
xmllint --noout --xinclude castello-anima-text.xml
xmllint --nofixup-base-uris --xinclude castello-anima-text.xml > resolved.xml
jing castello-anima-odd.rng resolved.xml
```

Il master risolto pronto all’uso è in [`../data/release/castello-anima-MC2-completed.xml`](../data/release/castello-anima-MC2-completed.xml).

## In sintesi

`castello-anima-text.xml` è il **contenuto trascritto** del Libro III, capp. VI–X (cc. 168r–183v, §§73–195, 120 effettivi), codificato secondo il modello leggero a tre layer e verificato contro lo schema ODD di progetto. Descrive il *testo*; il suo complementare [`Header-README.md`](Header-README.md) descrive il *modello*.

---
## Licenza
Creative Commons Attribution 4.0 International (**CC BY 4.0**).

---

## 👤 Curatore
**Luciano Longo**
- Contatti: <luciano.longo@dedalus.com>
- ORCID: <https://orcid.org/0009-0005-7557-7546>
- GitHub: <https://github.com/luciano-longo77>
- Website: <https://luciano-longo77.github.io>
