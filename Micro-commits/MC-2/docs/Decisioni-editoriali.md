# (MC2) Micro‑progetto di Edizione Critica Digitale
## Registro delle decisioni editoriali — *Editorial Decision Log*
**Edizione critica digitale del *Castello dell'anima*** · **ms. Palermo, BCP, 2 Qq E 29**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)](https://creativecommons.org/licenses/by/4.0/)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Micro-commit](https://img.shields.io/badge/Micro--commit-MC2-informational)

## A cosa serve questo documento

Questo registro elenca le **decisioni editoriali sostanziali** prese nel MC‑2 (capp. VI–X), con motivazione e luogo (§). Completa i criteri generali di [`Autorita-editoriali.md`](Autorita-editoriali.md) (lo *statuto* di ogni marcatura) e la [`Nota-al-testo.md`](Nota-al-testo.md) (i criteri di trascrizione), dando conto delle scelte di MC‑2. Il censimento puntuale delle regolarizzazioni è in [`censimento-reg.md`](censimento-reg.md).

## Principi applicati

- **`orig` = forma del manoscritto** (dato documentario); **`reg` = regolarizzazione**. La morfologia e il lessico d'autrice non si modernizzano: resta la forma d'autrice.
- **Nessuna normalizzazione tacita**: anche accenti, *j/i* e maiuscole sono regolarizzati sul livello interpretativo con `orig`/`reg` (dichiarato nell'`editorialDecl`); doppie e scempie e oscillazioni vocaliche restano come in autografo.
- Il nesso latineggiante **`-ti-` (‑*tione*) non si normalizza** in ‑*zione*.
- Ogni integrazione o congettura editoriale è **esplicita e attribuita** (`@resp`, `@cert`); il dato non è mai soppresso.

## 1. Regola «lezione = interpretativa»

Dove la trascrizione interpretativa **diverge dalla diplomatica in una lezione** (parola o morfema diverso), la lezione interpretativa è portata nel livello `<reg>`, mentre la forma d'autrice resta in `<orig>`; **non** si usa `sic`/`corr`. In MC‑2 i casi **sostanziali** sono **93** (VI 41 · VII 7 · VIII 19 · IX 17 · X 9), distinti dalle 752 normalizzazioni grafiche e dalle 23 abbreviazioni: l'elenco completo per capitolo e § è in [`censimento-reg.md`](censimento-reg.md). Esempi: *mi→vi, bene→beve, diverso→diserto, intendire→insolite, alla→ella, «la grandezza»→«le grandezze»* (cap. IX); *gloria→gratia, poni→trovi, E→O, coi→voi, andano→andamo* (cap. X).

## 2. Letture verificate sull'autografo (correttive della trascrizione interpretativa)

Due luoghi del cap. X dove la trascrizione interpretativa di partenza recava un refuso, corretto dopo **riscontro diretto sul manoscritto**:

| § / luogo | Trascr. interpretativa (errata) | Lezione accolta (ms.) | Riscontro |
|---|---|---|---|
| X §192 (c. 183r) | *tiene* (con presunta correzione ‑e‑ su ‑a‑) | **siane** — nessuna correzione sul ms., al più lieve rivergatura a bassa certezza | autografo |
| X §183 (c. 182r) | *fior di* | **fuor di** (= *privi di*) | autografo |

Il **secondo giro di riscontro** sull'autografo ha corretto, sempre per lettura diretta del ms., un ulteriore gruppo di luoghi del livello diplomatico (la trascrizione di partenza leggeva o normalizzava male l'autografo): fra gli altri §76 «i primi m[ez]zi [de]l male» (non «volo») e «immodo» (non «innodo»), §129 «fiammieggiare» e «cossì», §131 «consomatione», §135 «sintimento», §152 «posesso» (×2), §190 «adormentate», oltre a dittografie rimosse (§97 «senza dubij», §139 «però», §143 «detto») e a lacune ridefinite (§80, §87 «pe[·]»), con §87 «siamo» (non «si») e «arrivati»; la lezione §80 *per dene[··]l → perdere il* e il «dubii» superstite di §97 sono poi marcati con `orig`/`reg`. Resta **come in autografo**, senza marcatura, §87 *sceglier[a]* (l'«a» integrata). Due ritocchi successivi: §149 *perciò* non è separazione ma parola spezzata a capo (`per<lb break="no"/>ciò`, tolta la `choice`); §76 *annichilatione* non è un buco ma una lettera illeggibile cancellata (`<del><gap reason="illegible"/></del>`), con il «per» aggiunto in interlinea. Un ultimo riscontro riguarda §114 (c. 173v), dove l'autografo legge «può dire con San Paolo Nico ego sed non ego, nimis vero in me Christus». La citazione di Gal 2,20 comincia con «Nico», che entra nel `<quote>`, e reca **«nimis»** dove la trascrizione aveva *vivit*. È la lezione d'autrice: resta in tutti e due i livelli, senza `choice`. Teresa cita a memoria, in forma deformata, e una nota di fonte (`note type="source"`, come in MC‑1) dà la lezione della Vulgata, «Vivo autem, iam non ego: vivit vero in me Christus». L'elenco completo è nel footer di [`censimento-reg.md`](censimento-reg.md).

## 3. Apparato genetico

- **Correzioni *currente calamo*** rese con `<subst>` (del+add) dentro la `rdg`: p. es. cap. X *impronta* (‑e‑→‑o‑, ×2), *buonissime*, *annichilatione* (‑e‑→‑i‑); cap. VII *liquiefatte* (prima stesura *liqueefatte*, ‑e‑→‑i‑, ×2); cap. IX *chiarezze* (‑a→‑e), *si* (‑e→‑i).
- **Rivergature** (mano tarda T3) rese con `<retrace hand="#ink_3-dark" resp="#s-teresa">`, **fuori** apparato, testo invariato (24 occorrenze in MC‑2).
- **`@varSeq`**: usato solo con ≥2 `<rdg>` concorrenti — in MC‑2 **0 casi**.
- **`<supplied>`**: 22 integrazioni editoriali su guasto (`@reason="hole"` e `@reason="abrasion"` ai §§76, 92 e 175, quest'ultimo su *d[e]l lambino*), con `@resp="#editor"` `@cert`; i guasti **non integrati** sono resi con `<gap>` (20 casi: `@reason="hole"` per i buchi di §80 e §87, `@reason="illegible"` altrove).

## 4. Lessico mistico — il «soggillo» (cap. X)

Il **soggillo** (il sigillo con cui Dio «soggilla» l'anima‑sposa, cap. X) è codificato come `term/@ref="#matrimonio-spirituale"`: è un momento/segno del matrimonio spirituale, non un nuovo stato. I **17 stati** del vocabolario restano invariati (non se ne introducono di nuovi).

## 5. Struttura — capitoli a doppia rubrica

I capp. **VI** e **IX** contengono due sotto‑sezioni con rubrica propria, rese con `<div type="section" n="a"/"b">`:
- **VI**: (a) *nudità dell'anima* §§73–100; (b) *bacio* §§101–107.
- **IX**: (a) *passaggio alla Cella di Dio* §§161–169; (b) *stato di solitudine* §§170–182.

I **salti d'autrice** nella numerazione (§§98–99 nel VI; §177 nel IX) sono conservati: 120 paragrafi effettivi su §§73–195.

## 6. Modello e paratesto

- **`listWit` a due gruppi**: *stati genetici dell'autografo* (Tb0–T4) vs *livello editoriale* (Tc). **Tc non è un testimone** ma la lezione costituita dall'editore.
- **ODD**: etichetta interna aggiornata a «MC-2, capp. VI–X»; la grammatica RELAX NG è **invariata** rispetto a MC‑1, mentre le regole Schematron passano da due a quattro: si aggiungono `stati-in-term` (`term/@ref` a una categoria di `#stati-mistici`) e `disciplina-retrace` (`@hand` e `@resp` presenti, fuori da `<app>`). Le quattro regole sono eseguite da `guardia_schematron.py`.
- **Release**: master risolto `data/release/castello-anima-MC2-completed.xml` (XInclude di header+text), XSLT e `makechecksums.sh` rietichettati per MC‑2.

---
## Licenza
Creative Commons Attribution 4.0 International (**CC BY 4.0**).

---

## 👤 Curatore
**Luciano Longo**
- Contatti: <luciano.longo@dedalus.com>
- ORCID: <https://orcid.org/0009-0005-7557-7546>
- GitHub: <https://github.com/luciano-longo77>
