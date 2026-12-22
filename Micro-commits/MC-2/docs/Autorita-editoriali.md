# (MC2) Micro‑progetto di Edizione Critica Digitale
## Mappa delle autorità editoriali — che cosa è dato, che cosa è intervento
**Edizione critica digitale del *Castello dell’anima*** **ms. Palermo, BCP, 2 Qq E 29**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)](https://creativecommons.org/licenses/by/4.0/)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Micro-commit](https://img.shields.io/badge/Micro--commit-MC2-informational)

## A cosa serve questo documento

In un'edizione genetico-documentaria il rischio maggiore non è tecnico ma **epistemologico**: confondere *ciò che è nel manoscritto* con *ciò che l'editore decide*. Questo documento rende **esplicito e verificabile** lo **statuto** di ogni elemento della marcatura — se registra un **dato materiale**, una **trascrizione**, un'**interpretazione**, una **costituzione** del testo o un'**annotazione**. È la chiave di lettura filologica dell'edizione; i criteri sono comuni a MC1 e MC2 (il modello non cambia).

Principio guida: **la marcatura si aggiunge, non sostituisce il documento.** Ogni intervento dell'editore è esplicito (`@resp`), reversibile (via `<choice>`) e distinto dal dato.

## I cinque livelli di autorità

```text
1. DOCUMENTO       ciò che è materialmente sulla carta        (osservazione)
      ↓
2. TRASCRIZIONE    come lo rappresentiamo, senza interpretare  (livello diplomatico)
      ↓
3. INTERPRETAZIONE come comprendiamo il fenomeno               (regolarizzazione, emendamento, mano)
      ↓
4. COSTITUZIONE    quale lezione scegliamo come testo da leggere (lemma dell'edizione)
      ↓
5. ANNOTAZIONE     strati aggiunti di lettura                  (stati mistici, intertesto)
```

I livelli 1–2 sono **conservativi** (il dato non è mai soppresso); i livelli 3–5 sono **editoriali/interpretativi** e sempre attribuiti.

## Prospetto: elemento → statuto → responsabilità

| Marcatura | Che cosa registra | Statuto epistemico | `@resp` |
|---|---|---|---|
| `pb`, `lb`, `fw` | foliazione, cambio-riga, richiami | **dato materiale** (osservazione) | — |
| `orig` (in `choice`) | grafia originale | **dato documentario** | — |
| `abbr` (in `choice`) | abbreviazione materiale | **dato documentario** | — |
| `sic` (in `choice`) | lezione del testimone *così com'è* | **dato documentario** | — |
| `add` · `del` · `subst` | aggiunta, cancellatura, sostituzione d'autrice | **fenomeno materiale** (osservazione) | `@hand` + `@resp` su `add`/`del` (`#s-teresa`; `#esterno` riservato a mani non autoriali) |
| `retrace` | rivergatura: ripasso a inchiostro, **testo invariato** | **fenomeno materiale** (osservazione) | `@hand="#ink_3-dark"` + `@resp="#s-teresa"` |
| `gap` · `unclear` | guasto / illeggibilità | **dato materiale** (osservazione) | — |
| `reg` (in `choice`) | regolarizzazione grafica; **oppure** lezione interpretativa accolta | **normalizzazione editoriale** | `#editor` (+ `@cert` se congetturale) |
| `expan` (in `choice`) | scioglimento di abbreviazione | **intervento editoriale** (espansione) | `#editor` |
| `corr` (in `choice`) | correzione di errore materiale | **intervento editoriale** (*emendatio*) | `#editor` (+ `@cert`) |
| `supplied` | integrazione di lacuna | **integrazione editoriale** | `#editor` (+ `@cert`) |
| `lem` (`@wit="#txt-c"`) | lezione accolta | **costituzione dell'edizione** | `#editor` (indiretto, via `@wit="#txt-c"`) |
| `term` (`@ref`) | aggancio a uno stato mistico | **annotazione interpretativa** | progetto |
| `ref` · `cit` · `quote` · `bibl` | rimando a fonte | **annotazione intertestuale** | progetto |

Regola di lettura: **tutto ciò che porta `@resp="#editor"` (o `@cert`) è intervento, non dato.**

> **Le due funzioni della `reg` (MC2).** La `reg` assolve due compiti distinti, tenuti separati nella revisione (cfr. [`censimento-reg.md`](censimento-reg.md)): (a) **normalizzazioni grafiche** reversibili (accenti di servizio, maiuscole, separazione/univerbazione, elisione) che non toccano la sostanza; (b) **lezioni sostanziali** accolte dalla trascrizione interpretativa (regola «lezione = interpretativa»), con la forma d'autrice sempre conservata in `<orig>` e senza ricorso a `sic`/`corr`.

## Il punto più delicato: stati genetici ≠ testimoni; e Tc è costituzione, non stato

La tradizione diretta è l'**autografo unico**. Perciò:

- **Tb0, Tb1, T1–T4** non sono *testimoni* di una tradizione plurima, ma **stati genetici** — campagne scrittorie del medesimo documento. L'uso di `<witness>`/`@wit` è un espediente tecnico per renderli interrogabili in apparato, **non** un'affermazione stemmatica.
- **Tc** (`#txt-c`, `@resp="#editor"`) **non è un ulteriore stato del manoscritto**: è la **lezione costituita dall'editore**. Per questo il `<listWit>` distingue esplicitamente il gruppo *stati genetici dell'autografo* dal *livello editoriale* (vedi [`Header-README.md`](Header-README.md)).

Di conseguenza, in `<app>`, il rapporto `lem (Tc) ↔ rdg (Tb0)` **non** è «lezione giusta vs variante sbagliata», ma **«forma costituita ↔ stato genetico che la precede»**.

## Che cosa la validazione garantisce (e che cosa no)

La CI verifica la **coerenza strutturale e referenziale** — ben formato, schema RELAX NG, puntatori risolti (`guardia_puntatori`), `retrace`/`@varSeq`/cartulazione conformi (`guardia_apparato`), regole Schematron dell'ODD (`guardia_schematron`). **Non** verifica la **correttezza filologica** delle scelte. Vale quindi:

> **validazione tecnica ≠ validazione filologica.** La prima è automatica e garantita; la seconda è responsabilità dell'editore ed è documentata qui, nei [`Decisioni-editoriali.md`](Decisioni-editoriali.md) e nella [`Nota-al-testo.md`](Nota-al-testo.md).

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
