# (MC2) Micro‑progetto di Edizione Critica Digitale
## `docs/` - Documentazione critica e metodologica del MC2
### Libro III, capp. VI–X · ms. Palermo, BCP, 2 Qq E 29

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)](https://creativecommons.org/licenses/by/4.0/)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Micro-commit](https://img.shields.io/badge/Micro--commit-MC2-informational)
![Carte: 168r–183v](https://img.shields.io/badge/carte-168r%E2%80%93183v-556B2F)

## A cosa serve questa cartella

La cartella **`docs/`** raccoglie la **documentazione critica e metodologica** del micro‑commit MC2 (capp. **VI–X** del Libro III), cioè il *perché* e il *come* delle scelte editoriali, distinti dai **dati** veri e propri.

Nel pacchetto del micro‑commit i piani restano separati:

| Cartella | Contenuto | Ruolo |
|---|---|---|
| `data/` | `TEI-Header.xml`, `castello-anima-text.xml`, `castello-anima-odd.odd`/`.rng`, `release/` | **fonte autorevole** (TEI validato a schema) |
| **`docs/`** | i documenti descritti qui sotto | **documentazione** (descrive, non normativa) |
| `output/` · `tool/` | viewer e schema-carte HTML | **artefatti derivati** (visualizzazione) |

In caso di divergenza fa fede il TEI conforme allo schema ODD in `data/`; questi documenti lo *descrivono*.

## I documenti

| File | Che cosa contiene |
|---|---|
| [`Introduzione-III,6-10.md`](Introduzione-III,6-10.md) | **Presentazione del MC2.** Contesto e profilo dei capp. VI–X (nudità/bacio, matrimonio spirituale, cella secreta, passaggio/solitudine, soggillo); politiche editoriali; tag set core; metadati e posizione nella roadmap MC1–MC8. |
| [`Struttura-cartulazione.md`](Struttura-cartulazione.md) | **Autorità sulla cartulazione.** Fascia materiale **168r–183v** (32 facciate), struttura capitolare dettagliata, tabella topografica; **numerazione continua d'autrice (`@n`) §§73–195**, con i salti d'autrice conservati (§§98–99 nel cap. VI; §177 nel cap. IX) e carte condivise ai confini (179v fra VIII e IX, 182r fra IX e X; 168r al confine con MC1). |
| [`Header-README.md`](Header-README.md) | **Guida al `teiHeader`.** Che cosa contiene e come è organizzato (`fileDesc`/`encodingDesc`/`profileDesc`/`revisionDesc`); tag set core, vocabolario controllato degli stati e fonti; validazione e schema. |
| [`teiText-README.md`](teiText-README.md) | **Guida al `<text>`.** Come è codificato il testo trascritto (`castello-anima-text.xml`): struttura `div`/`head`/`argument`/`p`/`pb`/`lb`/`fw` (con `div type="section"` per i capitoli a doppia rubrica, VI e IX), trascrizione a due livelli con `<choice>`, apparato genetico, `term/@ref` agli stati e intertesto; complementare di `Header-README.md`. |
| [`Autorita-editoriali.md`](Autorita-editoriali.md) | **Mappa delle autorità editoriali.** Lo *statuto* di ogni marcatura — dato materiale / trascrizione / interpretazione / costituzione / annotazione; i cinque livelli di autorità; il prospetto elemento→statuto→`@resp`; stati genetici ≠ testimoni e Tc = costituzione editoriale; validazione tecnica ≠ filologica. |
| [`Decisioni-editoriali.md`](Decisioni-editoriali.md) | **Registro delle decisioni editoriali** (*Editorial Decision Log*). Le scelte sostanziali del MC2 con motivazione e luogo (§): regola «lezione = interpretativa» (90 lezioni sostanziali, cfr. `censimento-reg.md`), nessuna normalizzazione tacita, soggillo→#matrimonio-spirituale, le due letture verificate sull'autografo (§192 *siane*, §183 *restano fuor di*). |

### Documenti di supporto già presenti

| File | Ruolo |
|---|---|
| [`Nota-al-testo.md`](Nota-al-testo.md) | criteri di trascrizione e costituzione del testo (prosa dell'`editorialDecl`) |
| [`censimento-reg.md`](censimento-reg.md) | censimento delle `reg`: normalizzazioni grafiche vs 90 lezioni sostanziali |
| [`CHANGELOG.md`](CHANGELOG.md) · [`CHANGELOG-auto.md`](CHANGELOG-auto.md) | registro curato delle modifiche · registro tecnico automatico (fatti dall'XML) |

## Il modello in breve (comune ai documenti)

- **Edizione leggera**: tre layer (filologico‑grafico, mistico‑dottrinale, intertestuale) su **due livelli** di trascrizione resi con `<choice>`; unità di riferimento il paragrafo `<p n="…">`, non il `<seg>`. Fuori scope l'annotazione interpretativa multiassiale (`seg/@ana`, indice d'impatto, standOff), che vive nel progetto gemello.
- **Apparato genetico**: `<lem wit="#txt-c">` e un'unica `<rdg wit="#txt-b0">` con `<del>`/`<add>`/`<subst>` **dentro** l'apparato; `@varSeq` solo quando concorrono ≥2 `<rdg>` (0 casi in MC2). Le rivergature a inchiostro (mano T3 `#ink_3-dark`) sono rese con `<retrace>`, fuori apparato.
- **Numerazione dei paragrafi**: nell'autografo i paragrafi sono numerati dall'autrice in modo continuo per tutto il libro; `@n` riproduce questa numerazione con i salti d'autrice conservati (§§98–99 nel cap. VI; §177 nel cap. IX); l'edizione a stampa (Casapullo 2015) numera invece i paragrafi per capitolo. In MC2: §§73–195 (VI §§73–107; VII §§108–131; VIII §§132–160; IX §§161–182; X §§183–195), **120 paragrafi effettivi**.
- **Regola «lezione = interpretativa»**: dove la trascrizione interpretativa diverge in una lezione, la forma d'autrice resta in `<orig>` e la lezione interpretativa è portata in `<reg>`, senza `sic`/`corr`.
- **Edizione facs-free**: `@facs` è previsto dallo schema ma non usato.

## Riferimenti

- README del micro‑commit: [`../README.md`](../README.md)
- Dati TEI: [`../data/`](../data/) · Schema: `castello-anima-odd.rng` · Release: [`../data/release/`](../data/release/)
- Modelli generici dell'edizione: [`../../../tei-model/`](../../../tei-model/)

---

## 👤 Curatore
**Luciano Longo**
- Contatti: <luciano.longo@dedalus.com>
- ORCID: <https://orcid.org/0009-0005-7557-7546>
- GitHub: <https://github.com/luciano-longo77>
- Website: <https://luciano-longo77.github.io>
