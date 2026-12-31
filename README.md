# Edizione Critica Digitale *Il Castello dell'anima* (Libro III)
## Introduzione

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) ![DSE](https://img.shields.io/badge/DSE-Digital_Scholarly_Editing-8B0000) ![CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-7b2d3b) [![Validate MC](https://github.com/luciano-longo77/castello-dell-anima-edizione/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-dell-anima-edizione/actions/workflows/validate.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22058562.svg)](https://doi.org/10.5281/zenodo.22058562)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0 

## Indice

- [Obiettivo principale](#obiettivo-principale)
- [Fase 1: Edizione critica del III libro](#fase-1-edizione-critica-del-iii-libro)
  - [Introduzione al progetto](#introduzione-al-progetto)
    - [Contesto storico e teologico](#contesto-storico-e-teologico)
    - [Struttura del trattato](#struttura-del-trattato)
  - [Edizione digitale del III libro](#edizione-digitale-del-iii-libro)
    - [Trascrizione e digitalizzazione](#trascrizione-e-digitalizzazione)
    - [Elementi TEI utilizzati nella trascrizione](#elementi-tei-utilizzati-nella-trascrizione)
    - [Criteri editoriali](#criteri-editoriali)
    - [Apparato critico](#apparato-critico)
    - [Strutturazione del testo](#strutturazione-del-testo)
    - [Note filologiche](#note-filologiche)
  - [Analisi delle correzioni e aggiunte](#analisi-delle-correzioni-e-aggiunte)
  - [Pubblicazione open access](#pubblicazione-open-access-archiviazione-e-citazione)
- [Workflow TEI](#workflow-tei)
- [Conclusione](#conclusione)
- [Struttura del repository](#struttura-del-repository)

## Obiettivo principale

Realizzare un’**edizione critica digitale** del **III libro** del *Castello dell’anima* di suor Teresa di San Geronimo, con particolare attenzione alla dimensione genetica, alle dinamiche correttive e alle modalità di autocontrollo dottrinale presenti nell’autografo.

L’edizione si fonda sull’assunto metodologico che il manoscritto autografo *Palermo, Biblioteca Comunale, ms. 2 Qq E 29*  costituisca l’**unica tradizione diretta dell’opera**. Tutti i fenomeni grafici, materiali e linguistici sono pertanto trattati come potenzialmente rilevanti sul piano filologico, storico e interpretativo.

## Fase 1: Edizione critica del III libro
## Introduzione al progetto
### Contesto storico e teologico

Il Castello dell’anima articola il percorso di perfezione spirituale secondo tre stadi progressivi:

- anime incipienti
- anime proficienti
- anime perfette

**Suor Teresa di San Geronimo** (Anna La Longa, 1670–post 1703), terziaria carmelitana palermitana, sviluppa la propria riflessione mistica in un contesto caratterizzato da forte sorveglianza dottrinale. A partire dalla fine del Seicento, temi quali l’**unione mistica**, la **quiete** e l’**otium delle potenze** erano considerati suscettibili di equivoci teologici e frequentemente associati al sospetto di quietismo.

Nel **III libro** a queste tensioni si possono ricondurre:

- aggiunte marginali e interlineari;
- riscritture e precisazioni dottrinali;
- dichiarazioni esplicite di adesione all’ortodossia cattolica.

### Struttura del trattato

Il **III libro** è dedicato allo stadio delle **anime perfette** ed è l’oggetto dell’edizione critica, con attenzione specifica alla stratificazione scrittoria e ai processi di revisione autoriale.

## Edizione digitale del III libro
### Trascrizione e digitalizzazione

Il lavoro editoriale si articola in due passaggi principali:

1. **Trascrizione diplomatico-conservativa a due livelli** del manoscritto autografo. Il *livello documentario* conserva integralmente la patina linguistica del testo (oscillazioni diacritiche, grafiche e sintattiche, considerate parte costitutiva del dato autografo); accanto ad esso, un *livello editoriale* — regolarizzazione grafica, scioglimento delle abbreviazioni, correzione degli errori materiali — è codificato **in parallelo** tramite `<choice>` (`<orig>`/`<reg>`, `<abbr>`/`<expan>`, `<sic>`/`<corr>`), reversibile e attribuito (`@resp`/`@cert`), **senza mai sostituire** la lezione documentaria. Le due lezioni coesistono sullo stesso piano: la scelta del livello è demandata alla lettura o all'elaborazione a valle.

2. **Codifica in XML‑TEI** (P5), finalizzata alla strutturazione, interrogabilità e versionabilità del testo; i livelli interpretativi e normalizzanti restano distinti dal testo base.

### Elementi TEI utilizzati nella trascrizione

La codifica si articola in **tre layer** — filologico‑grafico, mistico‑dottrinale, intertestuale — che poggiano su una **trascrizione a due livelli** (diplomatico ⇄ interpretativo) resa con `<choice>`:

 ```xml
<!-- Layer filologico-grafico: trascrizione a due livelli -->

<choice>
<orig>à</orig>
<reg>a</reg>
</choice>  --> grafia originale ⇄ regolarizzata

<choice>
<abbr>dunq</abbr>
<expan>dunque</expan>
</choice>  --> abbreviazione ⇄ scioglimento

<choice>
<sic>ad</sic>
<corr>al</corr>
</choice>   --> lezione erronea ⇄ correzione editoriale

<add>        aggiunte marginali o interlineari
<del>        cancellazioni
<subst>      sostituzione (del + add come evento unico)
<retrace>    rivergatura a inchiostro (ripasso di una lezione già presente; testo invariato, ≠ add/subst)
<unclear>    grafia indecifrabile
<gap>        lacune o abrasioni
<supplied>   integrazioni su guasto meccanico

<!-- Layer mistico-dottrinale: lessico agganciato al vocabolario degli stati -->
stato mistico
<term ref="#unione">unione</term>                    

<!-- Layer intertestuale: rimandi e citazioni -->
rimando a fonte
<ref target="#avila-castello">castello dell'anima</ref>   

citazione con fonte
<cit>
<quote xml:lang="lat">…</quote>
<bibl/>
</cit>   
                
```

La trascrizione a **due livelli**, in cui la *lezione diplomatica* e la sua *regolarizzazione* coesistono via `<choice>`, non va confusa con un'eventuale trascrizione ampiamente regolarizzata a soli fini di leggibilità o di elaborazione computazionale: quest'ultima sarebbe un livello *derivato* e non fa parte del testo dell'edizione.

### Criteri editoriali
L’edizione adotta un approccio diplomatico‑conservativo, che:

* preserva integralmente la patina linguistica dell’autografo;
* conserva oscillazioni grafiche, diacritiche e morfosintattiche;
* non opera alcuna normalizzazione tacita;
* scioglie le abbreviazioni materiali esclusivamente per la leggibilità del testo.

Le irregolarità linguistiche (italiano regionale siciliano, sintassi semicolta, interferenze latine) sono assunte come dati storici e sociolinguistici dell’autografo e non vengono corrette o interpretate nel testo base.

#### Mani scriventi
Le mani scriventi sono descritte mediante un apparato dedicato:

```xml
<handDesc>
  <handNote xml:id="ink_1">...</handNote>
  <handNote xml:id="ink_2">...</handNote>
  <handNote xml:id="ink_3-dark">...</handNote>
  <handNote xml:id="pencil_1">...</handNote>
  <handNote xml:id="ink_4-external">...</handNote>
</handDesc>
```

Le mani descritte sono **cinque**, quattro autografe di Teresa e una esterna:

- `ink_1` e `ink_2` (inchiostro bruno);
- `ink_3-dark` (inchiostro scuro);
- `pencil_1` (matita);
- `ink_4-external` (mano esterna).

#### Apparato critico

```xml
<app>
  <lem wit="#txt-c">lezione critica costituita</lem>
  <rdg wit="#txt-b0"><subst><del hand="#ink_1" resp="#s-teresa">prima lezione</del><add hand="#ink_1" resp="#s-teresa">lezione corretta</add></subst></rdg>
  <!-- correzione immediata: una sola <rdg> con <subst>, senza @varSeq;
       @varSeq si aggiunge solo quando concorrono più letture di campagne distinte -->

</app>

<listWit>
  <witness xml:id="txt-b0">Testo base</witness>
  <witness xml:id="txt-b1">Interventi immediati</witness>
  <witness xml:id="txt-1">Riscrittura su testo base</witness>
  <witness xml:id="txt-2">Interventi correttivi‑glossativi</witness>
  <witness xml:id="txt-3">Interventi correttivi successivi</witness>
  <witness xml:id="txt-4">Interventi glossativi esterni</witness>
  <witness xml:id="txt-c" resp="#editor">Testo critico costituito (lemma)</witness>
</listWit>
```

Le `witness` dichiarate sono **sette**: i sei livelli genetici (Tb0, Tb1, T1–T4) più il livello costituito **Tc** (`txt-c`, `@resp="#editor"`), che `<lem wit="#txt-c">` richiama come lezione dell'edizione.

### Strutturazione del testo

```xml
<div type="book" n="3">
  <div type="chapter" n="1">
    <head>Capitolo primo</head>

    <argument>
        <p>Si tratta della dispositione che lascia
            nell'anima la <term ref="#notte">notte dello spirito</term>.
        </p>
    </argument>

    <p n="3" xml:id="III-cap1-p3">Quando più un'anima è ragionata di
      <term><choice><orig>Croce</orig><reg resp="#editor">croce</reg></choice></term>,
      e <term>travagli</term>
        <choice>
          <orig>altri tanto</orig>
          <reg resp="#editor">altritanto</reg>
        </choice>
        è più sicuro lo stato suo (...)</p>
  </div>
</div>
```

L'unità testuale di riferimento è il paragrafo **`<p n="…">`**, mentre il lessico mistico è isolato da **`<term ref="…">`**. Nell'autografo i paragrafi sono numerati dall'autrice in modo continuo per tutto il libro; `@n` riproduce questa numerazione con i salti d'autrice conservati (§§98–99 nel cap. VI; §177 nel cap. IX); l'edizione a stampa (Casapullo 2015) numera invece i paragrafi per capitolo. Nel Libro III il proemio ha i §§ 1–2, il cap. I i §§ 3–12, e così via: il primo paragrafo del cap. I è perciò `n="3"`, non `n="1"`.

### Note filologiche
L’edizione include:

* note materiali e indicazioni di fonte:
  
  ```xml
  <note type="material">...</note>
  <note type="source">...</note>
  ```
* identificazione delle mani scriventi (@hand);
* analisi delle strategie di mitigazione dottrinale.
  
## Analisi delle correzioni e aggiunte
Le modifiche testuali sono classificate come:

* varianti sostitutive;
* aggiunte marginali o interlineari;
* cancellazioni;
* rivergature a inchiostro (`<retrace>`): ripasso di una lezione già presente (testo invariato), distinto dalle aggiunte e dalle sostituzioni.

La posizione materiale delle modifiche è indicata tramite attributi di localizzazione e correlata alla foliazione originale.

## Pubblicazione open access, archiviazione e citazione
L’edizione è pubblicata in **open access** nei seguenti formati:

* XML/TEI (dati primari)
* HTML (interfaccia di consultazione)

**Archiviazione (Zenodo, DOI).** Ogni release a micro-commit (MC-1, MC-2, …) è archiviata su **Zenodo**, che le assegna un **DOI** citabile e versionato (un DOI per versione, più un *concept DOI* per l’insieme dell’opera). I metadati di citazione sono in [`CITATION.cff`](CITATION.cff) e [`.zenodo.json`](.zenodo.json).

Per questa edizione: **concept DOI** (rimanda sempre all’ultima versione) `10.5281/zenodo.22058562`; **DOI della versione MC-1** `10.5281/zenodo.22058563`; **DOI della versione MC-2** `10.5281/zenodo.25730216`.

**Come citare (citazione consigliata):**

> Longo, Luciano (a cura di), *Il Castello dell’anima, Libro III — Edizione critica digitale TEI (MC-2)*, 2026, CC BY 4.0. DOI: 10.5281/zenodo.25730216.

L’edizione digitale si fonda sull’autografo unico (Palermo, BCP, ms. 2 Qq E 29) e si affianca all’edizione a stampa di riferimento: R. Casapullo (a cura di), *Il Castello dell’anima*, Alessandria, Edizioni dell’Orso, 2015 (L. Longo per il Libro III).


## Workflow TEI
1. Ricognizione materiale del manoscritto (`<msDesc>`)
2. Trascrizione diplomatico‑conservativa
3. Definizione delle mani (`<handDesc>`)
4. Strutturazione del testo (`<div>`, `<p>`) e trascrizione a due livelli (`<choice>`)
5. Codifica delle varianti d'autrice in apparato (`<app>`, `<lem>`, `<rdg>` con `<subst>`) e delle rivergature a inchiostro (`<retrace>`)
6. Segnaletica materiale: foliazione e cambi-riga (`<pb>`, `<lb>`, `<fw>`) — senza `@facs` (immagini non autorizzate)
7. Revisione filologica e validazione XML
8. Pubblicazione e documentazione metodologica

## Conclusione
L’edizione critica digitale del III libro del *Castello dell’anima* mira a restituire il testo come processo stratificato, influenzato dal contesto storico‑dottrinale e dalle pratiche di autocontrollo. La sperimentazione computazionale è tenuta separata dall’edizione critica e non interviene sul testo.

## Struttura del repository

Il repository è organizzato su due piani: i **modelli TEI generici** dell'edizione (`tei-model/`) e i **micro-commit** che rilasciano il testo capitolo per capitolo (`Micro-commits/`, MC-1…MC-8). La validazione automatica del modello leggero è in `.github/workflows/`. L'annotazione multiassiale sperimentale (indice d'impatto, `seg`/`@ana`, standOff) e l'elaborazione computazionale/IA non fanno parte di questa edizione.

**Gerarchia di autorità.** La fonte autorevole dell'edizione è il **TEI conforme allo schema ODD** (`data/*.xml` validati); lo schema (`.odd` → `.rng`) è normativo, la documentazione lo *descrive*, e i viewer HTML in `output/`/`tool/` sono **artefatti derivati**, non rappresentazioni normative del testo.

**Consultazione.** Una **piattaforma web** unica (`site/`, con barra di navigazione condivisa) raccoglie tutte le viste — testo dell'edizione, teiHeader, cartulazione, stati mistici, vocabolario SKOS, modelli e sorgenti TEI — e rende consultabili in linea i documenti `.md` dell'edizione. La radice di GitHub Pages (`index.html`) reindirizza alla piattaforma; resta un punto d'accesso di sola consultazione, mentre la fonte autorevole rimane il TEI.

```text
.
├── README.md                     # Questo documento: edizione critica + guida al repository
├── LICENSE                       # Creative Commons Attribution 4.0 (CC BY 4.0)
├── CITATION.cff                  # Metadati di citazione (autore, ORCID, versione)
├── .zenodo.json                  # Metadati per il deposito Zenodo (DOI)
├── .nojekyll                     # Pubblicazione via GitHub Pages senza Jekyll
├── index.html                    # Reindirizzamento alla piattaforma (radice di GitHub Pages)
├── sitemap.xml                   # Mappa del sito per i motori di ricerca
├── site/                         # Piattaforma web di consultazione (barra di navigazione unica)
│   ├── index.html                #   frontespizio e indice delle viste
│   ├── docs.html                 #   lettore dei documenti .md del repository
│   ├── sources.html              #   visualizzatore dei sorgenti TEI/ODD/RNG
│   ├── stati-mistici.html        #   ricerca degli stati mistici (MC-1 + MC-2)
│   ├── platform.css              #   foglio di stile condiviso
│   └── platform.js               #   navigazione, parser Markdown, evidenziatore XML
├── scripts/                      # Utilità del repository
│   └── validate.sh               #   validazione + regressione in un comando (CI in locale)
├── .github/workflows/            # CI di validazione del modello leggero
│   ├── validate.yml              #   NFC → XInclude → jing → guardie → Schematron → regressione → artefatti
│   ├── changelog.yml             #   fatti automatici dall'XML (sola lettura)
│   ├── veste.yml                 #   pagine della nuova veste (ramo veste; artefatto, non pubblica)
│   ├── guardia_nfc.py
│   ├── guardia_puntatori.py
│   ├── guardia_apparato.py
│   ├── guardia_schematron.py     #   regole Schematron dell'ODD (Saxon)
│   └── README.md
├── tei-model/                    # Modelli TEI generici dell'edizione (3 layer, 2 livelli)
│   ├── README.md                 #   modello a 3 layer + diagramma d'insieme
│   ├── header/                   #   teiHeader-model.xml + README + diagramma + output/
│   └── text/                     #   text-model.xml + README + diagramma + output/
├── vocab/                        # Vocabolario SKOS degli stati mistici (17 stati)
│   ├── castello-edizione-vocab.ttl   #   base w3id/castello-edizione-vocab
│   └── index.html                    #   viewer navigabile (.../vocab/)
├── w3id/                         # URI permanenti w3id (guida alla pubblicazione)
│   └── README.md
├── edizione/                     # Nuova veste, in lavorazione sul ramo veste: il sito pubblico resta site/
│   ├── xslt/                     #   capitolo.xsl (dal master TEI alle pagine dei capitoli)
│   ├── modelli/                  #   modello di pagina e pagina di prova
│   ├── assets/                   #   stile, script e caratteri (licenza SIL OFL 1.1)
│   └── strumenti/                #   generazione delle pagine, controllo TEI-HTML, contrasti
└── Micro-commits/                # I micro-commit dell'edizione (MC-1…MC-8)
    ├── README.md                 #   piano editoriale e roadmap
    ├── MC-1/                     #   Commit 1 — Libro III, capp. I–V
    │   ├── README.md             #     introduzione sintetica e cartulazione del MC
    │   ├── data/                 #     fonte autorevole: TEI-Header.xml, castello-anima-text.xml, ODD/RNG
    │   │   └── release/          #       master risolto (XInclude), XSLT di pubblicazione, checksum
    │   ├── docs/                 #     documentazione critica (introduzione, cartulazione, autorità e decisioni editoriali)
    │   ├── tests/                #     suite di regressione (gli input errati devono essere respinti)
    │   ├── output/               #     prototipi di visualizzazione (lettura, teiHeader, cartulazione)
    │   └── tool/                 #     viewer-stati-mistici.html (ricerca degli stati mistici)
    └── MC-2/                     #   Commit 2 — Libro III, capp. VI–X (nucleo sponsale)
        ├── README.md             #     introduzione sintetica e cartulazione del MC
        ├── data/                 #     fonte autorevole: TEI-Header.xml, castello-anima-text.xml, ODD/RNG
        │   └── release/          #       master risolto (XInclude), XSLT, checksum (SHA256SUMS.txt)
        ├── docs/                 #     documentazione critica (introduzione, nota al testo, cartulazione, autorità, decisioni)
        ├── tests/                #     suite di regressione (gli input errati devono essere respinti)
        ├── output/               #     viste di visualizzazione (lettura, teiHeader, cartulazione)
        └── tool/                 #     viewer-stati-mistici.html (ricerca degli stati mistici), changelog.py
```

## Vocabolario SKOS degli stati mistici

I 17 stati-mistici dell'edizione sono pubblicati in **SKOS** in [`vocab/castello-edizione-vocab.ttl`](vocab/castello-edizione-vocab.ttl) (base URI `https://w3id.org/castello-edizione-vocab/`, dereferenziabile via w3id — vedi [`w3id/README.md`](w3id/README.md)). Sono allineati al repo gemello **[`castello-anima-TEI-IA`](https://github.com/luciano-longo77/castello-anima-TEI-IA)**: le corrispondenze SKOS (`closeMatch`/`narrowMatch`/`relatedMatch`) sono in [`vocab/alignments-castello-anima-edizione.ttl`](https://github.com/luciano-longo77/castello-anima-TEI-IA/blob/main/vocab/alignments-castello-anima-edizione.ttl) del gemello.

📖 **[Sfoglia il vocabolario](https://luciano-longo77.github.io/castello-dell-anima-edizione/vocab/)** — viewer navigabile dei 17 stati: indice con ricerca, scheda per concetto (URI, definizione, ruolo) e rimando agli allineamenti col vocabolario gemello.

## 📖 Leggi l'edizione (MC-1)

- **[Testo dell'edizione](https://luciano-longo77.github.io/castello-dell-anima-edizione/Micro-commits/MC-1/output/castello-anima-lettura.html)** — lettura a fronte (diplomatico ⇄ interpretativo), apparato genetico, stati mistici, ricerca.
- **[Descrizione dell'edizione (teiHeader)](https://luciano-longo77.github.io/castello-dell-anima-edizione/Micro-commits/MC-1/output/castello-anima-teiHeader.html)** — metadati completi del `teiHeader`.

## 📖 Leggi l'edizione (MC-2)

- **[Testo dell'edizione](https://luciano-longo77.github.io/castello-dell-anima-edizione/Micro-commits/MC-2/output/castello-anima-lettura.html)** — lettura a fronte (diplomatico ⇄ interpretativo), apparato genetico, stati mistici, ricerca.
- **[Descrizione dell'edizione (teiHeader)](https://luciano-longo77.github.io/castello-dell-anima-edizione/Micro-commits/MC-2/output/castello-anima-teiHeader.html)** — metadati completi del `teiHeader`.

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
