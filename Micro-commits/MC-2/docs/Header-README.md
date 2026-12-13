# (MC2) Micro‑progetto di Edizione Critica Digitale
## `teiHeader` - Libro III, Capitoli VI–X
**Edizione critica digitale del *Castello dell’anima*** **ms. Palermo, BCP, 2 Qq E 29**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)](https://creativecommons.org/licenses/by/4.0/)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Micro-commit](https://img.shields.io/badge/Micro--commit-MC2-informational)
![Libro III](https://img.shields.io/badge/Libro%20III-capp.%20VI%E2%80%93X-blue)
![Manoscritto](https://img.shields.io/badge/ms.-Palermo%2C%20BCP%202%20Qq%20E%2029-8b4513)
![Status](https://img.shields.io/badge/status-validato-brightgreen)

## A cosa serve questo documento

Questo file spiega **cosa contiene il `teiHeader`**, **come è organizzato** e **quali obiettivi persegue** nel micro‑commit MC2 (Libro III, capp. VI–X). È guida di lettura per chi apre il file XML e promemoria di coerenza con MC1 (di cui MC2 **estende** la cartulazione e la numerazione dei §§, mantenendo invariati modello, schema e vocabolari).

Il `teiHeader` è distinto dal file dati del `<text>`: descrive *il modello*, non il contenuto trascritto. I due file restano **separati** e uniti via `<xi:include href="TEI-Header.xml" xpointer="element(/1/1)"/>`, così l’header è modellato una sola volta e i puntatori del testo risolvono a validazione.

## Perché un `teiHeader` così esteso

Il `teiHeader` è deliberatamente ricco perché sostiene due funzioni insieme:

1. **Funzione descrittiva**: chi ha scritto cosa, quando, su quale supporto, con quali mani, sotto quale licenza (il `msDesc` dell’autografo resta quello dell’opera intera: non cambia fra MC1 e MC2).
2. **Funzione interpretativa (leggera)**: dichiarare il **vocabolario controllato degli stati mistici** (`<classDecl>`) e le **fonti** (`<listBibl>`), bersagli di `term/@ref` e dei rimandi intertestuali.

## Struttura del `teiHeader` e cosa fa ciascuna sezione

### `fileDesc`
Metadati editoriali in senso stretto: titolo, autrice, curatore, licenza, e la descrizione del manoscritto (`sourceDesc/msDesc`) — identificazione archivistica (Palermo, BCP, 2 Qq E 29), contenuto dei tre libri con incipit/explicit, descrizione fisica, e `handDesc` con le **cinque mani/fasi** (quattro autografe di Teresa: `ink_1`, `ink_2`, `ink_3-dark` — mano T3 delle rivergature `<retrace>` e delle glosse — e `pencil_1`; più la mano esterna `ink_4-external`), corrispondenti alla stratificazione genetica Tb0–T4.

### `encodingDesc`
- `projectDesc`: obiettivi del modello (tre layer; due livelli; apparato genetico).
- `editorialDecl`: criteri editoriali. In MC2 sono resi espliciti: **normalizzazione tacita** (non marcata) di accentazione e grafia minima (accento grave/acuto, *j/i*, scempie/doppie di modesto rilievo), che seguono la grafia diplomatica; marcate con `orig`/`reg`, `abbr`/`expan`, `app` solo le normalizzazioni di rilievo. Regola **«lezione = interpretativa»**. Rapporto operativo dei testimoni‑cardine (`lem @wit="#txt-c"` = testo costituito; `rdg @wit="#txt-b0"` = stato base). Distinzione delle due funzioni delle `reg` (grafiche vs sostanziali).
- `tagsDecl`: il "tag set core" (vedi sotto).
- `classDecl`: il **vocabolario controllato degli stati mistici** (`taxonomy xml:id="stati-mistici"`), bersaglio di `term/@ref`.

### `profileDesc`
Lingua del testo (italiano regionale siciliano di fine Seicento) e persone/organizzazioni (autrice, fonti dottrinali — Ávila, Giovanni della Croce, Molinos —, direttore spirituale, editore, istituzioni storiche).

### `revisionDesc`
Cronologia degli interventi editoriali, ciascuno classificato con la tassonomia `fase` (`#fase-modellazione`, `#fase-trascrizione`, `#fase-apparato`, `#fase-revisione`, `#fase-validazione`). In MC2 include le `<change>` per la codifica dei capp. VI–X e per le decisioni editoriali.

## Il tag set core

Il `tagsDecl` è il tag set **minimo** del progetto, invariato rispetto a MC1:

- **Struttura**: `div` (incluso `type="section"` per i capitoli a doppia rubrica), `head`, `argument`, `p` (`@n`/`@xml:id`; facs-free), `lb` (`@break="no"`), `fw`, `text`, `body`, `front`.
- **Front matter / testimoni**: `listWit`/`witness` (sette **stati testuali di un unico autografo**, incluso `txt-c` `@resp="#editor"`), `listPerson`/`person`, `listBibl`, `titlePage`/`docTitle`/`titlePart`/`docAuthor`.
- **Trascrizione a due livelli**: `choice` con `orig`/`reg`, `abbr`/`expan`, `sic`/`corr` (quest’ultimo non usato in MC2: 0 casi).
- **Apparato genetico**: `app`/`lem` (`@wit="#txt-c"`) / `rdg` (`@wit="#txt-b0"`; `@varSeq` solo con ≥2 `rdg`), con `del`/`add`/`subst` dentro e `retrace` fuori; `unclear`/`gap`/`supplied`.
- **Lessico mistico**: `term` con `@ref`.
- **Intertesto**: `cit`/`quote`/`bibl`, `ref` (`@target`).

Fuori dal tag set restano gli elementi dell’annotazione multiassiale (`figure`, `interp`, `rs`, `span`/`link`), rimossi dall’ODD.

## Il vocabolario controllato degli stati e le fonti

Il `classDecl` dichiara i **17 stati mistici** come `taxonomy xml:id="stati-mistici"`. In MC2 risultano **attestati 12** stati (gli altri dai capp. precedenti/successivi):

| Categoria (`xml:id`) | Attestato in MC2 |
|---|:--:|
| `nudita-anima`, `bacio` | ✓ (cap. VI) |
| `matrimonio-spirituale` | ✓ (VII–X) |
| `trasformazione`, `unione` | ✓ |
| `cella-secreta`, `contemplazione-infusa` | ✓ (VIII–X) |
| `annichilimento`, `deificazione` | ✓ (IX–X) |
| `notte`, `quiete`, `oblivione-sonno` | ✓ |
| `silentio`, `otio`, `scordanza`, `indifferenza`, `purga` | — (attestati in MC1) |

Le **fonti** (`<listBibl type="fontes">`): Vulgata (`#bible-vulgate`, bersaglio di *Gal 2,20* e *Ps 88,2*), Molinos (`#molinos-guida`), Ávila (`#avila-castello`). Resta il `<listBibl type="studi">` con la bibliografia critica, e la tassonomia di lavoro `fase`.

## Validazione e schema

Modello formalizzato con metodologia ODD:
- **`castello-anima-odd.odd`** — la specifica (documentazione, moduli, confine del tag set, Schematron). In MC2 l’etichetta interna è aggiornata a «MC-2, capp. VI–X»; le **regole** sono invariate rispetto a MC1.
- **`castello-anima-odd.rng`** — lo schema compilato (RELAX NG + Schematron), invariato. Il file dati lo dichiara con due PI:

```xml
<?xml-model href="castello-anima-odd.rng" type="application/xml"
    schematypens="http://relaxng.org/ns/structure/1.0"?>
<?xml-model href="castello-anima-odd.rng" type="application/xml"
    schematypens="http://purl.oclc.org/dsdl/schematron"?>
```

## In sintesi

Il `teiHeader` di MC2 estende quello di MC1 (stessa modellazione, cartulazione 168r–183v, §§73–195) e ne dichiara in forma verificabile e citabile le scelte: tag set a tre layer, trascrizione a due livelli con normalizzazione tacita dichiarata, vocabolario controllato degli stati, esclusione dell’annotazione multiassiale, licenza CC BY 4.0.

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
