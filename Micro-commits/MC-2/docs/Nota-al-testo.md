# Nota al testo — MC-2

Criteri di trascrizione e costituzione del testo del micro-commit **MC-2** dell'edizione critica
digitale TEI P5 del *Castello dell'anima*, Libro III, di **Teresa di San Geronimo** (Anna La Longa),
autografo unico ms. **Palermo, Biblioteca Comunale, 2 Qq E 29**.

**Ambito MC-2:** capitoli **VI–X**, cc. **168r–183v**.
Questa nota è la versione discorsiva dei criteri; la fonte **formale e normativa** resta
l'`editorialDecl` del `teiHeader` (`data/TEI-Header.xml`), cui si rinvia per ogni dettaglio di
codifica. Si veda anche, per MC-1, `../../MC-1/docs/Decisioni-editoriali.md`.

---

## 1. Fonte e testimoni

La tradizione diretta è l'**autografo unico**: non vi è tradizione plurima. I testimoni dichiarati nel
`teiHeader` (`sourceDesc/listWit`) non sono codici diversi, ma **stati genetici** (campagne scrittorie)
del medesimo documento:

| `xml:id` | Livello |
|---|---|
| `txt-b0` | Tb0 — testo base (prima stesura) |
| `txt-b1` | Tb1 — interventi immediati |
| `txt-1`…`txt-3` | T1–T3 — riscritture e interventi correttivi-glossativi (T3 = `#ink_3-dark`) |
| `txt-4` | T4 — interventi glossativi esterni (`#esterno`) |
| `txt-c` | Tc — **testo critico costituito** dall'editore (`@resp="#editor"`), lemma dell'edizione |

**Rapporto `#txt-c` ↔ `#txt-b0`.** Nell'apparato, `lem @wit="#txt-c"` reca la lezione del testo
costituito (la forma accolta a testo); `rdg @wit="#txt-b0"` reca lo stato base dell'autografo. Tc non è
un ulteriore stato materiale del manoscritto, ma la costituzione editoriale **sovrapposta** agli stati
genetici Tb0–T4. Dove non c'è apparato, il testo a lettura coincide con l'ultima volontà grafica
dell'autrice.

---

## 2. Trascrizione a due livelli

La trascrizione è **diplomatico-conservativa a due livelli**, resi compresenti con `<choice>` senza che
l'uno sostituisca l'altro:

- `<orig>` — lezione **diplomatica** (grafia dell'autografo);
- `<reg>` — lezione **interpretativa** (regolarizzata), con `@resp="#editor"`.

Per le abbreviazioni, `<abbr>`/`<expan>`; per le espunzioni editoriali esplicite (rare,
sull'autografo non si parla di «errore di copia»), `<sic>`/`<corr>`.

---

## 3. Normalizzazione: tacita vs marcata

### 3.1 Normalizzata **tacitamente** (non marcata, dichiarata)
Accentazione e minimi tratti ortografici seguono la grafia diplomatica dell'autografo e si intendono
regolarizzati in modo non marcato sul livello interpretativo, per non appesantire la codifica:

- accento grave/acuto delle forme «corrette» (p. es. *poiché, né, sé, è, perché, benché, quì, sì*);
- alternanza *j/i*; scempie e doppie di modesto rilievo.

La forma accentata di servizio è quella della trascrizione interpretativa di base. Nessun intervento
tocca morfologia, lessico o sintassi dell'autografo.

### 3.2 Marcata con `<choice>`
Sono invece esplicitate (reversibili) tramite `orig`/`reg` — o `abbr`/`expan`:

- **maiuscole** (reverenziali e di nome comune): *Divina→divina, Divinità→divinità, Oceano→oceano,
  Mar→mar, Castello→castello, Creature→creature, Ò→O*;
- **accenti di servizio su monosillabi e forme grammaticali**: *à→a, ò→o, hò→ho, hà→ha, fà→fa, sò→so,
  nò→no, stà→sta, pùò→può*;
- **scioglimento delle abbreviazioni**: *dunq(ue)→dunque, d(etto)→detto, Contemplat(ion)e→contemplatione*;
- **separazione / univerbazione / elisione**: *de'i→dei, in nanzi→innanzi, per dè→perdè,
  saper ciò→saperciò, quelche→quel che, logode→lo gode*.

---

## 4. «Lezione = interpretativa» (lezioni sostanziali)

Dove la trascrizione interpretativa **diverge dalla diplomatica in una lezione** (parola o morfema
diverso), la lezione interpretativa è portata nel livello `<reg>`, mentre la forma d'autrice resta in
`<orig>`; **non** si ricorre a `sic`/`corr`. In MC-2 i casi sostanziali sono **46** (cap. VI 2, VII 0,
VIII 18, IX 17, X 9): l'elenco completo, distinto dalle sole normalizzazioni grafiche, è in
`censimento-reg.md`. Esempi: *mi→vi, bene→beve, diverso→diserto, intendire→insolite, tue→tre,
alcuna→alcuno, «la grandezza»→«le grandezze»*. Anche le forme non standard dell'interpretativa, quando
**verificate sull'autografo**, sono accolte in `reg` (cap. IX: *profondità→profundità §173,
congirasse→congiorasse §181, «un altro»→«un'altro» §182*): l'interpretativa è la guida.

---

## 5. Apparato genetico d'autrice

L'apparato è reso *in situ* (parallel segmentation), limitato ai fenomeni genetici e ai punti
teologicamente sensibili:

- `<app>` con **un** `<lem wit="#txt-c">` e **una sola** `<rdg wit="#txt-b0">`; `@varSeq` solo quando
  concorrono ≥2 `<rdg>`;
- dentro la lettura: `<del>` (cancellature), `<add>` (aggiunte interlineari/marginali), `<subst>`
  (sostituzione come evento unico), con `@place`, `@hand`, `@resp`;
- i blocchi marginali sono una `<rdg>` con `<add>` senza `<subst>`;
- **`<retrace>`** (rivergatura a inchiostro, testo invariato) è codificato **fuori** dall'apparato,
  con `@hand="#ink_3-dark"` (mano tarda T3) e `@resp="#s-teresa"`.

Le mani (`@hand`) rinviano ai `<handNote>` del `teiHeader`: `#ink_1`, `#ink_2`, `#ink_3-dark`,
`#pencil_1`, `#ink_4-external`.

---

## 6. Guasti materiali e fenomeni conservati

- `<gap>` per il perduto/illeggibile (`@reason="illegible"|"hole"`, con `@quantity/@unit` o `@extent`);
- `<supplied>` per l'integrazione editoriale su guasto (`@reason="hole"|"abrasion"`, `@resp="#editor"`,
  `@cert`); `<unclear>` per la lettura incerta;
- **dittografie** e **forme semicolte** d'autrice (oscillazioni vocaliche, ipercorrettismi, clitici,
  forme analogiche come *ponno, stasse*) sono **conservate** in `orig`; la dittografia è risolta in
  `reg` (p. es. *che che → che*) senza espunzione materiale.

---

## 7. Paratesto materiale, struttura, numerazione

- **Cartulazione**: `<pb n="…" xml:id="f…">`; i **richiami** a piè di carta sono `<fw type="catch">`;
  i cambi-riga sono `<lb/>` (confine di parola = spazio) e `<lb break="no"/>` (spezzatura di parola a
  fine rigo). Edizione **facs-free**: nessun `@facs`.
- **Struttura**: `<div type="chapter" n="…">` → `<head>`, `<argument>`, `<p n="…" xml:id="…">`; i
  capitoli con doppia rubrica interna usano `<div type="section" n="a"/"b">` (così cap. VI e cap. IX).
- **Numerazione dei paragrafi**: `@n` su `<p>` è **integrazione editoriale** (non presente nel ms.); i
  **salti d'autrice** nella numerazione sono conservati (cap. VI §§ 98–99; cap. IX § 177).
- Punteggiatura riprodotta fedelmente; maiuscola d'inizio capoverso conservata.

---

## 8. Intertesto

Citazioni e rimandi alle fonti dichiarate nel `teiHeader` (`listBibl type="fontes"`): le citazioni
esplicite in `<cit>`/`<quote xml:lang="lat">`/`<bibl corresp="#…">` (p. es. *Gal 2,20*;
*Ps 88,2* → `#bible-vulgate`); le brevi formule latine incassate come `<quote xml:lang="lat">` nude. Il
lessico degli stati mistici è agganciato con `<term ref="#…">` al vocabolario controllato
`stati-mistici` (layer 2).

---

## 9. Validazione

Catena di controllo per ogni capitolo:
**NFC** → `xmllint` (ben formato, `--xinclude`) → `jing` contro `castello-anima-odd.rng` (in CI) →
**guardia puntatori** (`@wit/@hand/@resp/@ref/@target/@ana`, `term`/`change` risolti) →
**guardia apparato** (retrace/`@varSeq`/`corr` + cartulazione). La guardia cartulazione resta in
**avviso** finché l'intervallo 168r–183v non è completo (gate atteso «MC incompleto»).

---

## Licenza e curatela

Edizione rilasciata con licenza **CC BY 4.0**.
Curatore: **Luciano Longo** — ORCID <https://orcid.org/0009-0005-7557-7546> —
GitHub <https://github.com/luciano-longo77>.
