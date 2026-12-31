# Changelog - MC-2

Registro delle modifiche del micro-commit **MC-2** dell'edizione critica digitale TEI P5 del
*Castello dell'anima*, Libro III (autografo di Teresa di San Geronimo / Anna La Longa, ms. Palermo
BCP 2 Qq E 29).

**Ambito MC-2:** capitoli **VI–X**, cc. **168r–183v** (32 facciate).
**Stato:** capp. VI–X codificati e validati — **MC-2 completo**; cartulazione 168r–183v (32/32 facciate).

Il formato segue [Keep a Changelog](https://keepachangelog.com/it-IT/1.1.0/), adattato al modello a
micro-commit FAIR. Le date corrispondono ai commit su `main`. Convenzioni di validazione:
NFC → `xmllint` (ben formato, `--xinclude`) → `jing` contro `castello-anima-odd.rng` (in CI) →
guardia puntatori → guardia apparato (retrace/varSeq/corr + cartulazione). La guardia **cartulazione**
resta rossa finché l'intero intervallo 168r–183v non è presente: è il gate atteso «MC incompleto».

---
## [2026-12-31] - verifica della documentazione: documenti di MC-2
### Fixed
- **`Introduzione-III,6-10.md`** §3: i valori di `@reason` sono distinti per elemento, `illegible` o `hole` per `<gap>` (20 casi), `hole` o `abrasion` per `<supplied>` (22 casi).
- **`teiText-README.md`**, layer 3: *mirabilia magna* ricorre ai capp. VII (§112) e VIII (§133), non solo nell'VIII.
- **`Nota-al-testo.md`** §6: per `<gap>` il criterio è `@quantity`/`@unit` quando l'estensione è determinabile; `@extent`, mai usato nei dati, non è più indicato.
- **`Introduzione-III,6-10.md`** §1: nel titolo del frontespizio si legge *Proficienti*, come nell'autografo e nell'edizione a stampa (era *Proicienti*); la citazione di Casapullo sulle aggiunte del Libro III riporta le parole esatte della fonte.
- **`Introduzione-III,6-10.md`** §1: il procedimento inquisitoriale è datato dal 1695, come in Casapullo e nell'intestazione TEI (era «dalla fine degli anni Novanta»); a Casapullo è riferita la funzione attenuativa delle sole glosse, non delle rivergature.
### Da correggere nel prossimo rilascio
- **`TEI-Header.xml`** (`biography-early`): l'intestazione dice «famiglia artigiana», mentre Casapullo indica il padre come commerciante di tabacco. Il dato è depositato e resta invariato in questa versione.

## [2026-12-31] - verifica della documentazione: documenti fuori dai micro-commit
### Changed
- **`README.md`** (radice): nell'albero dei file entrano `edizione/`, `veste.yml`, `sitemap.xml` e `tool/changelog.py` di MC-2. La nuova veste è indicata come in lavorazione sul ramo `veste`; il sito pubblico resta `site/`.
- **`Micro-commits/README.md`** §3: aggiunta la cartella `tests/`.
- **`.github/workflows/changelog.yml`** e **`.github/workflows/README.md`**: MC-2 si aggiunge a MC-1 fra i micro-commit depositati, esclusi dal log automatico (`DEPOSITATI`).
### Fixed
- **`README.md`** (radice): corretto l'elenco delle mani; la piattaforma rende consultabili i documenti dell'edizione, non tutti i `.md` del repository.
- **`Micro-commits/README.md`** §1: rientro della voce sulla trascrizione a due livelli.
- **`.github/workflows/README.md`**: le condizioni di avvio di `validate.yml` e `changelog.yml` sono quelle dei due file.
- **`tei-model/header/README.md`** e **`tei-model/text/README.md`**: il codice del latino è `la`, come nei modelli XML (era `lat`, che resta nei dati di MC-1 e MC-2).

## [2026-12-28] - deposito di MC-2 su Zenodo
### Added
- **Deposito su Zenodo**: la versione MC-2 (tag `MC-2` sul commit `e7337a2`) è depositata con il DOI di versione `10.5281/zenodo.25730216`. Il *concept DOI* dell'edizione resta `10.5281/zenodo.22058562`.
### Changed
- **`CITATION.cff`**, **`README.md`** (radice), **`Micro-commits/README.md`** e **`site/index.html`**: il DOI di versione di MC-2 prende il posto del segnaposto. In `CITATION.cff` si aggiunge agli identificatori già presenti.
- **`tei-model/header/README.md`**: la citazione BibTeX, che dichiara la versione MC-2, reca il DOI di versione `10.5281/zenodo.25730216` al posto del *concept DOI*.

## [2026-12-28] - revisione della prosa dei documenti
### Changed
- **`Introduzione-III,6-10.md`** (Abstract, §§1, 2.1–2.5 e 3): tolti i due punti che sospendevano la frase, sciolti i pronomi di rinvio, reso esplicito il soggetto dove era sottinteso.
- **`README.md`**, **`docs/README.md`**, **`Nota-al-testo.md`**, **`Decisioni-editoriali.md`**, **`Autorita-editoriali.md`**, **`Header-README.md`**, **`teiText-README.md`** e **`Struttura-cartulazione.md`**: stesse correzioni nelle parti in prosa; tabelle e comandi invariati.
- **`TEI-Header.xml`**: il secondo rinvio a GeoNames per Caltanissetta (`particDesc`) reca lo stesso identificativo del primo, `2525448` (era `2524219`); rigenerati il master, `teiHeader_viewer.html`, i visualizzatori degli stati e `SHA256SUMS.txt`.
- **`censimento-reg.md`**: *ha→a* ai §§76, 87 e 117, preposizione, passa dalle lezioni sostanziali alle normalizzazioni grafiche, come *hà→a* (sostanziali 93→**90**: VI 39, VII 6, VIII 19, IX 17, X 9; grafiche 752→**755**; `orig`/`reg` **845** invariati). Conteggi allineati nei documenti.
### Fixed
- **`castello-anima.xsl`** e **`castello-anima-lettura.html`**: il foglio di stile elabora anche i `<pb>` posti fuori dai paragrafi. La pagina di lettura mostra ora tutte le **32** carte (mancavano 168r, 169r, 173r e 175v); i paragrafi restano **120**.
- **`TEI-Header.xml`**, numerazione dei paragrafi: `projectDesc` e `refsDecl` la dicono dell'autrice, come già l'`editorialDecl` (prima: «editorialmente quando necessario»).
- **`TEI-Header.xml`**, `tagUsage`: i valori di `@reason` descritti sono quelli presenti nei dati, `hole` o `abrasion` per `supplied` (era `conjecture`), `illegible` o `hole` per `gap` (era solo `illegible`).
- **§137** (cap. VIII, c. 176r): l'abbreviazione è sciolta *Vostra Gratia* (era *Vostra Grazia*), come al §82 e secondo la regola di `Decisioni-editoriali.md` per cui il nesso *-ti-* non si normalizza.
- **`Micro-commits/README.md`**: il titolo della citazione suggerita è uniforme a quello di `.zenodo.json`, `CITATION.cff`, `README.md` e sito, senza «(MC-2)» perché il DOI è quello di concetto.
- **`scripts/validate.sh`**: l'intestazione precisa che lo script controlla il testo del micro-commit, non il master né `tei-model`.
- **`README.md`** (radice) e **`tests/run_regression.py`**: aggiunto `site/stati-mistici.html` all'albero dei file; senza jing i casi saltati sono tre, non due.
- Rigenerati il master, `castello-anima-lettura.html`, `castello-anima-teiHeader.html`, `teiHeader_viewer.html`, i visualizzatori degli stati e `SHA256SUMS.txt`.
### Note
- La revisione della prosa non cambia criteri, conteggi, luoghi e citazioni. Il testo trascritto cambia solo nello scioglimento del §137 e la pagina di lettura nelle quattro carte aggiunte, nello stesso scioglimento e nei passi del `teiHeader` che riporta. Lo schema è invariato.

## [2026-12-22] - preparazione del rilascio MC-2 (Zenodo, 28 dicembre 2026)
### Added
- **`guardia_schematron.py`** (`.github/workflows/`): esegue con Saxon le quattro regole Schematron dell'ODD, che `jing` non esegue. È chiamata da `scripts/validate.sh` e dalla CI, anche sul master. Sui dati dà lo stesso esito delle guardie Python; queste coprono in più `@wit`/`@hand`, la mano del `retrace`, `@varSeq`, `corr`, `subst` e la cartulazione. Quattro casi nuovi in `tests/run_regression.py` (uno positivo, tre negativi): 16 in tutto.
### Changed
- **`TEI-Header.xml`**: data di pubblicazione al 28 dicembre 2026 (era quella di MC-1, 16 agosto 2026); il `refsDecl` dichiara che i `pb` non recano `@facs`; nuova `<change>`.
- **§77** (cap. VI, c. 168v): *laci dissimo→lacidissimo* marcato con `orig`/`reg` (separazione/univerbazione, come in MC-1). Normalizzazioni grafiche 751→752, `orig`/`reg` 844→845, `choice` 867→868, allineate nei documenti.
- **Numerazione dei paragrafi**: nell'autografo è dell'autrice, continua per tutto il libro; `@n` la riproduce con i salti d'autrice conservati (§§98–99; §177), mentre l'edizione a stampa numera per capitolo. Corretti `Nota-al-testo.md` §7 e `TEI-Header.xml` (che la dicevano assente dal manoscritto), i `README.md`, `Struttura-cartulazione.md`, `teiText-README.md` e `Introduzione-III,6-10.md` §4.1.
- **`castello-anima-odd.odd`** §4: la prosa descrive tutte e quattro le regole Schematron e ne precisa il perimetro. Lo schema `.rng` è invariato.
- **Metadati di rilascio** portati a MC-2: `.zenodo.json` (descrizione in italiano e in inglese), `CITATION.cff`, `sitemap.xml`, citazione nel `README.md` e nel portale. Il DOI di versione è un segnaposto (`10.5281/zenodo.XXXXXXXX`) da riempire dopo il deposito.
- **c. 168r**: `README.md`, `Struttura-cartulazione.md` e portale dicono in modo esplicito che la carta è condivisa fra MC-1 (chiusa del cap. V, §§71–72) e MC-2 (avvio del cap. VI, §73).
- Rigenerati il master, le pagine di lettura, i visualizzatori e `SHA256SUMS.txt`.
### Fixed
- **`Introduzione-III,6-10.md`**: dodici luoghi riportati alla lettera dell'XML (§§73, 75, 111, 132, 134, 142–145, 182, 184, 190; *comparationi*). Nel §4.4 gli esempi tratti da luoghi esterni a MC-2 recano ora libro, capitolo e paragrafo (*liberibitrio*, II, XXI, §100 e III, XXXIX, §6; «son donna, e senza lettere», II, VIII, §23).
- **`Decisioni-editoriali.md`**: §192 è a c. 183r (non 182v); le regole Schematron di MC-2 sono quattro, due più di MC-1 (non «invariate»). Stessa correzione in `Header-README.md`, dove la tabella degli stati indica ora i capitoli effettivi.
- `Struttura-cartulazione.md`: rubrica del cap. IX con il punto e virgola dell'XML. `Nota-al-testo.md`: *fin, che→finché* e §9 sulla cartulazione, ormai completa.

## [2026-12-22] - visualizzatori degli stati: cambi di riga
### Fixed
- `tool/viewer-stati-mistici.html` e `site/stati-mistici.html`: la funzione `readText` ignorava `<lb/>` e attaccava le parole («del bacioche»); ora l'a capo vale uno spazio e `<lb break="no"/>` lascia unita la parola. Aggiornata la riga del visualizzatore in `SHA256SUMS.txt`. Dati TEI invariati.

## [2026-12-22] - aggiunte marginali nei criteri, visualizzatori degli stati aggiornati
### Changed
- `Nota-al-testo.md` §5 e `teiText-README.md`: le aggiunte marginali tarde stanno nel `lem`, con la `rdg` di Tb0 vuota, come già nella codifica. `tool/viewer-stati-mistici.html` e `site/stati-mistici.html`: la copia incorporata di MC-2, ferma a prima del 21 dicembre, è sostituita con il master attuale; aggiornata la riga del visualizzatore in `SHA256SUMS.txt`. Dati TEI invariati.

## [2026-12-22] - §183 e §192 secondo l'autografo, aggiunte in apparato, documenti allineati
### Changed
- **§183 *fuor*, §192 *siane***: tolte le due `choice` che nell'interpretativo davano *fior* e *tiene*, entrate con `b4d1c6d`; vale in tutti e due i livelli la lezione dell'autografo (`Decisioni-editoriali.md` §2).
- **§106 *à→è*, §140 *à→ha***: ridotte a una sola `choice` quelle annidate; i due livelli non cambiano.
- **Sette aggiunte portate in `app`/`lem`/`rdg`**: §169 *cui*, §174 *quasi*, §179 *volte* e *fà*, §188 *cioè… vuolere*, §190 *le* (mano tarda: `add` nel `lem`, `rdg` di Tb0 vuota, come §§87 e 119); §183 *imagine* (prima mano: `add` nella `rdg`, come §82). Nessun `add`, `del` o `subst` resta fuori dall'apparato.
- **`TEI-Header.xml`**: l'`editorialDecl` dichiara che non c'è normalizzazione tacita, come la *Nota al testo* §3; nuova `<change>` nel `revisionDesc`.
- **Conteggi**: `choice` da 871 a **867**, `orig`/`reg` da 848 a **844** (grafiche da 753 a **751**, lezioni sostanziali da 95 a **93**), `abbr`/`expan` **23**; `app`/`lem`/`rdg` da 94 a **101**; `add` **60**, `del` **76**, `subst` **30** e paragrafi **120** invariati. Il livello diplomatico non cambia.
- Allineati `README.md`, `docs/README.md`, `Nota-al-testo.md`, `censimento-reg.md`, `Introduzione-III,6-10.md`, `Decisioni-editoriali.md`, `teiText-README.md` e `Header-README.md`: conteggi, normalizzazione tacita, §114 secondo l'autografo, §153 *Dico*, `supplied` per abrasione ai §§76, 92 e 175.
- Rigenerati il master, `castello-anima-lettura.html`, `castello-anima-teiHeader.html`, `teiHeader_viewer.html` e `SHA256SUMS.txt`.

## [2026-12-22] - verifica di MC-2: percorso dell'ODD nel master, fine riga
### Fixed
- **Master di release** (`castello-anima-MC2-completed.xml`, riga 920): `schemaRef/@url` riportato a `../castello-anima-odd.odd`. Il percorso, già corretto in `bea2bed`, era tornato a `castello-anima-odd.odd` con la rigenerazione di `b4d1c6d`; da `data/release/` l'ODD sta nella cartella superiore. È l'unica differenza fra il master e il testo risolto via XInclude.
- `SHA256SUMS.txt`: aggiornata la sola riga del master.
### Added
- `.gitattributes` nella radice: fine riga LF per `*.sh` e `*.xml`, anche nelle copie di lavoro su Windows.
### Note
- Conteggi ricalcolati dall'XML: `choice` **871** (`orig`/`reg` **848**, `abbr`/`expan` **23**), `app`/`lem`/`rdg` **94**, `add` **60**, `del` **76**, `subst` **30**, paragrafi **120**; puntatori pendenti **0**. Testo e header invariati.

## [2026-12-21] - §114: citazione di Gal 2,20 riletta sull'autografo
### Changed
- **§114** (cap. VII, c. 173v): riscontro sull'autografo, che legge «può dire con San Paolo Nico ego sed non ego, nimis ve/ro in me Christus». «Nico» entra nel `<quote>`, cioè la citazione comincia con «Nico ego sed non ego» e «San Paolo» resta fuori. Nel `<quote>` *vivit* diventa **«nimis»** (`nimis ve<lb break="no"/>ro`), senza `choice`: è la lezione d'autrice e vale in tutti e due i livelli. Il `<bibl>` Gal 2,20 resta.
- Aggiunta una **nota di fonte** dopo il `</cit>`, sul modello di MC-1 (`<note type="source" place="foot">`, senza `@n`), con `resp="#editor"`: Teresa cita a memoria, in forma deformata; la Vulgata legge «Vivo autem, iam non ego: vivit vero in me Christus». Le note materiali e la loro numerazione non cambiano.
- **Conteggi**: `choice` e apparato invariati; `<note>` da 16 a **17** (16 materiali + 1 di fonte).
- Rigenerati il master di release, `castello-anima-lettura.html` e `SHA256SUMS.txt` (cambiano solo le righe del master e della lettura); aggiornato `Decisioni-editoriali.md` §2.

## [2026-12-21] - popover dell'apparato: riga che nomina l'operazione genetica
### Changed
- **`data/release/xslt/castello-anima.xsl`** (solo MC-2: l'XSL di MC-1 è un file distinto e **non** è toccato): il popover dell'apparato genetico ora apre con una **riga che nomina l'operazione**, ricavata dalla codifica — *Aggiunta* con la posizione da `@place` (interlinea superiore/inferiore, margine destro/sinistro/inferiore), *Cancellatura* (e *Cancellatura di lettere illeggibili* se contiene `gap`/`unclear`), *Sostituzione (cancellatura e aggiunta)* per `subst`, *Ripasso* per `retrace`; in ogni caso **mano e inchiostro** da `@hand` secondo le `handNote` della testata (es. «prima mano» per `#ink_1`, «inchiostro tardivo, più scuro» per `#ink_3-dark`). Se l'operazione contiene `supplied` o `gap` si aggiunge «integrazione editoriale per lacuna» o «lettere illeggibili cancellate».
- Verificato su cinque popover reali: **§76** (aggiunta marginale con «per» in interlinea e cancellatura illeggibile), **§118** (sostituzione *e→i*), **§129** (cancellatura di prima mano), **§82** (aggiunta in interlinea superiore), e il **ripasso** (retrace, p. es. §92/§135).
- Nessuna modifica ai dati: `castello-anima-text.xml` e il master invariati. Rigenerati `castello-anima-lettura.html` e `SHA256SUMS.txt`.
### Note
- Le etichette di mano/inchiostro sintetizzano le `handNote` della testata (`handDesc`); per pilotarle da un campo esplicito basterebbe aggiungere un `<label>` a ciascuna `handNote` e leggerlo dall'XSL.

## [2026-12-21] - ultimi due riscontri: perciò univerbato, annichilatione ricodificata
### Changed
- **§149 *perciò*** (cap. VIII, c. 177v): era una separazione `<choice><orig>per ciò</orig><reg>perciò</reg></choice>`, ma è una sola parola spezzata a fine riga; tolta la `choice` e codificato `per<lb break="no"/>ciò` (lo spazio nella diplomatica era un refuso). Una normalizzazione grafica in meno.
- **§76 *annichilatione*** (cap. VI, margine c. 168r): **rettifica** della decisione precedente. Non è un buco ma una **lettera illeggibile cancellata**, resa `l'annic<del hand="#ink_3-dark" resp="#s-teresa"><gap reason="illegible" quantity="1" unit="char"/></del>hilatione` al posto dell'integrazione `<supplied reason="hole">chi</supplied>`; inoltre il **«per» in interlinea superiore**, prima assente, è aggiunto con `<add hand="#ink_3-dark" resp="#s-teresa" place="supralinear">per</add>`. L'interpretativo legge «ciò è per l'annichilatione» (il nesso *-tione* non si tocca).
- **Conteggi** (da `4639f82`): `choice` da 872 a **871**, `orig`/`reg` da 849 a **848** (grafiche da 754 a **753**, lezioni sostanziali **95** invariate); `<supplied>` da 23 a **22**, `<gap>` da 19 a **20**, `<del>`/`<add>` +1 ciascuno; apparato `app`/`lem`/`rdg` **94**. Diplomatico (prima stesura) modificato solo a §149.
- Rigenerati il master di release, `castello-anima-lettura.html` e `SHA256SUMS.txt` (6/6); aggiornati `censimento-reg.md`, `Decisioni-editoriali.md`, `Introduzione-III,6-10.md`, `teiText-README.md`.

## [2026-12-21] - secondo giro: riscontri sull'autografo, chiusura delle marcature sospese
### Changed
- **Marcature chiuse** dopo il primo giro, sul confronto con l'edizione a stampa (Casapullo 2015) e sul riscontro diretto dell'autografo: §85 *dll'amato→dell'amato* (il secondo «amato» è il richiamo `fw type="catch"`, lasciato), §76 *ha→a* in «ha mortificarsi», §128 *quì→qui*; e tre nuovi `orig`/`reg` grafici — §82 *[n]e→né* (con il `<supplied reason="hole">` dentro `<orig>`), §76 *immodo→in modo* (separazione), §126 *un'esser→un essere* (apocope/elisione); §80 *per dene[··]l→perdere il* (lezione sostanziale) e §97 *dubij→dubii* (grafico).
- **§118 *liquiefatte*** (entrambe le occorrenze): correzione d'autrice di prima mano resa in apparato genetico — prima stesura *liqueefatte*, con la «e» corretta in «i»: `<app><lem wit="#txt-c">liquiefatte</lem><rdg wit="#txt-b0">liqu<subst><del>e</del><add>i</add></subst>efatte</rdg></app>`. Livello diplomatico (prima stesura) = *liqueefatte*.
- **Correzioni di lettura al livello diplomatico** (riscontro diretto sul ms.: si corregge il testo, non è `reg`): §76 «i primi m[ez]zi [de]l male» (non «volo»), spazio fra le due aggiunte marginali, «immodo» (non «innodo»), «siano» (non «siamo»), tolto il «che» dopo «poiche»; §80 «di [·]ra[·]ti» e la lacuna di due lettere in «dene[··]l» (non «r» integrata, poi marcata come lezione); §87 «pe[·]» (lacuna), «uni» prima di «inferno», «arrivati» (non «[?]rrivoti»), «siamo» (non «si»); §97 tolto il primo «senza dubij», con il «dubij» superstite poi marcato; §129 «fiammieggiare» e «cossì»; §131 «consomatione»; §135 «sintimento»; §139 tolto «però»; §143 tolto «detto»; §152 «posesso» (×2); §190 «adormentate». Restano **come in autografo**, senza marcatura, §87 *sceglier[a]* e §76 *annichilatione* (il `<supplied reason="hole">`: buco, non cancellatura).
- **Conteggi** (dal primo giro): `choice` da **866** a **872**; `orig`/`reg` da **843** a **849** (grafiche da 750 a **754**, lezioni sostanziali da 93 a **95**: entrano *dll'amato*, *ha→a* e *per dene→perdere il*, esce *siamo→siano* passato a errore di lettura); `abbr`/`expan` **23**; apparato `app`/`lem`/`rdg` da 93 a **94**; `<supplied>` da 25 a **23** (due «r» integrate diventano lacune), `<gap>` invariato a **19**. Diplomatico modificato solo nei luoghi qui elencati e in §118.
- Rigenerati il master di release (`castello-anima-MC2-completed.xml`), `castello-anima-lettura.html` e `SHA256SUMS.txt` (6/6); aggiornati `censimento-reg.md`, `Nota-al-testo.md`, `Introduzione-III,6-10.md`, `Decisioni-editoriali.md`, `teiText-README.md`.
### Note
- Controllo sui **tratti regionali** (dittongo -ie-, vocali *consoma-*/*sinti-*, scempie *posesso*/*adormentate*, *cossì*): **scheda chiusa senza interventi** — per tutti i 18 luoghi candidati l'edizione reca la stessa forma italiana dell'XML; nessuna correzione.

## [2026-12-21] - marcatura esplicita del livello interpretativo (niente normalizzazione tacita)
### Changed
- **Soppressa la normalizzazione tacita** (ex §3.1 della *Nota al testo*), in coerenza con MC-1: ogni regolarizzazione del livello interpretativo è ora marcata con `orig`/`reg` (`@resp="#editor"`). Marcati **450** nuovi `<choice>` nel testo (accenti, `quì`, omografi *ne/né, se/sé, si/sì, da/dà, e/è*, maiuscole, alternanza `j/i`, separazione/univerbazione) e corretti **3** `reg` già presenti. Il livello interpretativo passa da **416** a **866** `<choice>`: **843** `orig`/`reg` (**750** normalizzazioni grafiche, **93** lezioni sostanziali) e **23** `abbr`/`expan`; il livello diplomatico resta invariato parola per parola.
- `censimento-reg.md`: marcate **47** nuove lezioni di tipo (b) nelle tabelle per capitolo; il totale delle lezioni sostanziali per capitolo diventa così **VI 39, VII 7, VIII 19, IX 17, X 11** (= **93**), e i totali generali passano a **750** normalizzazioni grafiche e **93** lezioni sostanziali.
- `Nota-al-testo.md` §3 riformulato (niente regolarizzazione tacita; classe di separazione/univerbazione). Conteggi allineati in `Introduzione-III,6-10.md`, `Decisioni-editoriali.md` e `teiText-README.md`.
- Rigenerati il master di release (`castello-anima-MC2-completed.xml`), `castello-anima-lettura.html` e `SHA256SUMS.txt`.
### Note
- Restano da marcare a mano **4** luoghi che attraversano un `<supplied>` o un `<pb>` (§82 *ne→né*, §87 *scegliera→sceglierà*, §80 *per denerl→perdere il*, §85 *dll'amato amato→dell'amato*): a completamento, **870** `<choice>` / **847** `orig`/`reg`.

## [2026-12-21] - censimento esteso al cap. X
### Changed
- `censimento-reg.md`: aggiunta la sezione del **cap. X** (9 lezioni sostanziali) e aggiornati i totali di MC-2. Il livello interpretativo conta **393** `orig`/`reg` (di cui **347** normalizzazioni grafiche e **46** lezioni sostanziali) e **23** `abbr`/`expan`. Allineati ai nuovi totali anche `Introduzione-III,6-10.md`, `Decisioni-editoriali.md`, `Nota-al-testo.md` e `README.md`.

## [2026-12-13] - cap. X: MC-2 completo
### Added
- **Cap. X** «Capitolo decimo» - «Si tratta del soggillo, che Dio pone all'anima doppo sposatosela
  con lui» - §§ 183–195 (13 paragrafi), cc. 182r–183v, rubrica unica. Apre su 182r (facciata
  condivisa con la chiusa del cap. IX: nessun nuovo pb), nuove carte 182v, 183r, 183v (richiami: che, come, stato).
  - Genetico: correzioni currente calamo (impronta -e-→-o- ×2, buonissime, annichilatione),
    cancellature (un'anima⟨,⟩!, ⟨nella⟩, ⟨?⟩ ×2, illeggibile), aggiunte (imagine -a-, le, cioè…vuolere).
  - Stati: term/@ref a unione, matrimonio-spirituale, oblivione-sonno, contemplazione-infusa, quiete,
    annichilimento, trasformazione.
  - Lezione = interpretativa: E→O, coi→voi, poni→trovi, gloria→gratia, andano→andamo, guardano→guardamo,
    anche→onde, in catena→incatena, ecc.
  - Due letture verificate sull'autografo: §192 «tiene» → siane; §183 «fior di» → fuor di.
### Changed
- MC-2 completo: cartulazione 168r→183v (32/32); guardia cartulazione verde pieno. Totale 120 §.

## [2026-12-12] - nota al testo, uniformità delle section, pulizia del teiHeader
### Added
- **Nota al testo di MC-2** (`docs/Nota-al-testo.md`): versione discorsiva dei criteri di
  trascrizione e costituzione del testo (fonte e testimoni con rapporto `#txt-c`/`#txt-b0`, due
  livelli, normalizzazione tacita vs marcata, «lezione = interpretativa», apparato genetico, guasti,
  paratesto, intertesto, validazione), con rinvio all'`editorialDecl` come fonte formale.
### Changed
- **Uniformità delle `section`**: aggiunti gli `xml:id` alle sezioni interne del cap. VI
  (`III-cap6-a`, `III-cap6-b`), allineandole al cap. IX (`III-cap9-a`, `III-cap9-b`).
### Removed
- **`TEI-Header.xml`**: rimosso lo stub vuoto `<sourceDoc><note/></sourceDoc>` (non incluso nel
  documento assemblato - l'XInclude prende solo il `teiHeader` via `element(/1/1)` - e fonte di
  ambiguità in sede di audit). La descrizione dell'autografo resta nel `msDesc` entro `sourceDesc`,
  invariata; edizione text-based / facs-free.
  
## [2026-12-12] - documentazione ecdotica: txt-c/txt-b0 e censimento delle reg
### Added
- **Censimento delle `reg`** (`docs/censimento-reg.md`): revisione del livello interpretativo che
  separa le **299 normalizzazioni grafiche** e le **21 abbreviazioni** dalle **37 lezioni sostanziali**
  (cap. VI 2, VII 0, VIII 18, IX 17), elencate per capitolo e § con tipologia di prima mano.
- **`TEI-Header.xml` - `editorialDecl`**: documentato il **rapporto operativo fra i testimoni-cardine**
  nell'apparato - `lem @wit="#txt-c"` = lezione del testo critico costituito (Tc, resp. editore);
  `rdg @wit="#txt-b0"` = stato base dell'autografo (Tb0, prima stesura); Tc come costituzione editoriale
  sovrapposta agli stati genetici Tb0–T4, non ulteriore stato materiale.
### Changed
- **`editorialDecl` - `normalization`**: distinte esplicitamente le **due funzioni delle `reg`** -
  normalizzazioni grafiche reversibili vs lezioni sostanziali (regola «lezione = interpretativa»), con
  rimando al censimento.

## [2026-12-12] - cap. IX
### Added
- **Cap. IX** «Si tratta del passaggio, che fa l'anima dalla sua Cella a quella di Dio suo
  sposo» / «Stato di solitudine, che passa l'anima in questo tempo» - §§ 161–182 (21 paragrafi,
  con **salto d'autrice del § 177**, come i §§ 98–99 del cap. VI), cc. **179v–182r**, in **due
  sezioni** (`div type="section"` a/b, ciascuna con rubrica propria), 5 nuove facciate (180r, 180v,
  181r, 181v, 182r), 5 richiami (*tutta, E, vede, Qui, per*). Il capitolo apre su 179v (facciata
  condivisa con la chiusa del cap. VIII: nessun nuovo `pb`, per non duplicare la carta).
  - Genetico (apparato): rivergature T3 `<retrace hand="#ink_3-dark">` (*unito, questo*), correzioni
    *currente calamo* `<subst>` (secreta, perdersi, chiarezze -a→-e, si -e→-i), cancellature di
    lettere illeggibili (annic⟨.⟩hilatione, vi so⟨.⟩no, capitolo⟨.⟩, ⟨.⟩per lei, à ⟨ve⟩⟨c⟩ crescere),
    aggiunte interlinea/margine `<add>` (cui, quasi, volte, fà), `<supplied reason="abrasion">` su
    d[e]l lambino.
  - Stati (layer 2): `term/@ref` ad annichilimento, cella-secreta, contemplazione-infusa,
    deificazione, trasformazione, matrimonio-spirituale, notte, quiete, oblivione-sonno.
  - Intertesto (layer 3): `cit/quote/bibl` «Misericordias Domini, in eternum cantabo» → **Ps 88,2**
    (`#bible-vulgate`).
  - Regola «lezione = interpretativa»: le lezioni della trascrizione interpretativa sono portate
    nel livello `reg` (la forma d'autrice resta in `orig`): mi→vi, ritiramenti→ritiramento, bene→beve,
    diverso→diserto, intendire→insolite, alcuna→alcuno, tue→tre, alune→alcune, credre→credere,
    alla→ella, «la grandezza»→«le grandezze», vine→viene, fonir→finir, con→un, vedre→vedere,
    profondità→profundità, congirasse→congiorasse, «un altro»→«un'altro».
### Changed
- **Formattazione uniforme del modulo cap. IX**: `choice/app/subst/cit` espansi a più righe
  (indentazione a 3 spazi) a specchio dei capp. VI–VIII; **nessuna variazione di contenuto** (file
  identico a meno del solo whitespace).
- **Stato di validazione**: capp. VI–IX verdi su tutte le guardie (NFC, xmllint `--xinclude`,
  puntatori, apparato). Cartulazione presente 168r→182r (29/32 facciate); la guardia cartulazione
  resta in **avviso** «mancano 182v–183v» finché non si codifica il cap. X.

## [2026-12-11] - strumenti, automazione CI e cronologia del teiHeader
### Added
- **Automazione del changelog**: `tool/changelog.py` (estrattore deterministico dei fatti dall'XML +
  diff esaustivo) e GitHub Action `.github/workflows/changelog.yml` che, a ogni push sui testi/header,
  genera `docs/CHANGELOG-auto.md` (registro **tecnico** dei fatti, che non sostituisce questo file
  curato) e lo stato `docs/.changelog-state.json`. Trigger manuale `workflow_dispatch` per prova a
  comando; gli MC congelati (con DOI) si escludono via variabile `FROZEN`.
### Changed
- **Guardia apparato - cartulazione tollerante al parziale** (`guardia_apparato.py`): un MC in
  lavorazione (prefisso contiguo e corretto dell'intervallo atteso) passa **verde** con un avviso
  «mancano N facciate»; la guardia fallisce solo su errori reali di cartulazione (salti, duplicati,
  disordine, carte fuori intervallo). Sblocca la CI durante la costruzione incrementale dell'MC.
- **`TEI-Header.xml` - `revisionDesc`**: aggiunte le `<change>` per la codifica dei capp. VI (12‑05),
  VII (12‑09), VIII con rifiniture e decisioni editoriali (12‑11), con `@ana` alla tassonomia `fase`;
  corretta la `<change>` di avvio MC-2 rimuovendo l'inciso errato su «soggillo»/cap. X (termine non
  attestato nel testo).

## [2026-12-11] - cap. VIII + dichiarazione di normalizzazione
### Added
- **Cap. VIII** «Si tratta della Cella secreta…» - §§132–160, cc. 175v–179v (29 paragrafi, 9 facciate,
  8 richiami: *soblime, bile, alcuno, fondo, delisiandosi, rindimento, quella, ed*).
  - Genetico (apparato): rivergature T3 `<retrace hand="#ink_3-dark">`, correzioni *currente calamo*
    e→i `<subst>`, cancellature d'autrice (`<se>`, `<co>`, `<d>`, `<intende>`, «t..e», «s…», «che?»,
    virgole/spazi) in `app/lem/rdg`, buchi `<supplied reason="hole">` (v[i], spos[a], d[a]l,
    crede[r]abbe), correzioni di punteggiatura di T3 (virgola/punto-e-virgola → `?`/`!`) come
    `subst @hand="#ink_3-dark"`, aggiunte T3 a margine/interlinea `<add>`.
  - Lessico degli stati: `term/@ref` a #cella-secreta, #matrimonio-spirituale, #unione, #quiete, #notte.
  - Intertesto: latino `<quote xml:lang="lat">` (*secretum meum mihi*, *mirabilia magna*).
- Scheda Carta·Capitolo·§ del cap. VIII prodotta per il controllo di cartulazione.

### Changed
- **Lezione = interpretativa** (regola editoriale): dove la trascrizione interpretativa diverge dalla
  diplomatica, la lezione interpretativa è portata a testo nel livello `<reg>` (la forma d'autrice
  resta in `<orig>`), senza `sic/corr`. Punti allineati: §133 *tue*→tre; §134 *v'erra*→v'entra;
  §135 *minere*→vivere, *che che*→che; §137 *l'altra*→l'alta, *cessano*→cessato; §138 *agirarla*→agirar la;
  §139 *far la*→farla; §142 *pativa*→patisca; §144 (coda) *perche Dio opera senza mezzo di esse* →
  *e da qui nasce, che… voglio dire la sospensione dalle potenze, perché Dio opera senza più mezzo di esse*;
  §151 *fliglioli*→figlioli; §152 *dare*→dove, *tenere*→temere; §153 *Dio*→dico; §154 *restono*→restoro;
  §155 *dovevo*→dovemo, *stiamo*→stamo; §158 *potenza*→potenze, *mia*→vita, *danano*→donano;
  §160 *logode*→lo gode. Più `break="no"` su «all'ani|ma» (§138).
- **`TEI-Header.xml`** - `editorialDecl/<normalization>`: dichiarata la **normalizzazione tacita
  (non marcata)** di accentazione e grafia minima (accento grave/acuto, j/i, scempie/doppie di modesto
  rilievo), che seguono la grafia diplomatica; restano marcate con `orig/reg`, `abbr/expan` e `app`
  solo le normalizzazioni di rilievo sostanziale (grafie, abbreviazioni, separazioni di parola, lezioni
  interpretative). Vale per tutta l'edizione.

### Notes
- Non toccati per principio di fedeltà all'autografo: accentazione e grafia minima (diplomatiche,
  normalizzate tacitamente); nessun `sic/corr` (su autografo non esiste «errore di copia»).

## [2026-12-11] - rifiniture ecdotiche capp. VI–VII
### Changed
- Pass **`break="no"`**: 4 spezzature di parola a fine riga non marcate → *nella* (§81), *procurassero*
  (§83), *nei* (§128), *stato* (§129).
- **Separazione di parola / elisione d'apostrofo → `<choice><orig>/<reg>`** (forma d'autrice intatta in
  `<orig>`): *inche*→in che, *crucci voli*→cruccivoli, *per ciò*→perciò (×4), *l'ho mini*→l'homini,
  *quelche*→quel che (×2), *in alzarla*→inalzarla, *in quietar*→inquietar, *ne'i*→nei (×3), *de'i*→dei (×2),
  *un'essere*→un essere, *d'un'essere*→d'un essere (×2), *ad'una*→ad una, *un'al|tro*→un altro (§10),
  *E gli*→Egli, *con parerci*→conparerci. (Lasciato *un'altro stato* dove l'interpretativa tiene l'apostrofo.)
- **Intertesto**: `<bibl corresp="#bible-vulgate">Gal 2,20</bibl>` agganciato alla fonte in
  `listBibl type="fontes"`.
- **`gap/@extent`**: aggiunte `quantity="1" unit="char"` a 3 lacune illeggibili con estensione
  documentabile dalla fonte; le altre restano `<gap reason="illegible"/>` (lunghezza non misurabile).

### Notes
- §82: ripetizione d'autrice (dittografia) **mantenuta** come scritta - non è un errore.
- Due punti di marginalia danneggiata da ricollazionare sul ms. (di ⟨…⟩ ti; si ⟨…⟩ dovemo) lasciati
  `<gap>` senza misura.

## [2026-12-09] - cap. VII
### Added
- **Cap. VII** «Matrimonio spirituale, che Dio fa con l'anima» - §§108–131, cc. 173r–175r
  (24 paragrafi). Struttura `div/head/argument/p/pb/fw`, trascrizione a due livelli, apparato genetico,
  `term/@ref` agli stati, citazione paolina Gal 2,20 in `cit/quote/bibl`.

## [2026-12-05] - cap. VI
### Added
- **Cap. VI** «Si tratta della nudità dell'anima, e del bacio che poi ne siegue» - §§73–107,
  cc. 168r–172v. Collazione sull'autografo; fenomeni d'apparato confermati, voci spurie della fonte
  scartate.

## [2026-12-04] - documentazione
### Added
- `docs/Struttura-cartulazione.md` per MC-2 (cartulazione 168r–183v e conteggio paragrafi attesi).

## [2026-11-17] - infrastruttura: header e struttura cartelle
### Added
- `data/TEI-Header.xml` (listWit a 7 testimoni, mani, tassonomia `#stati-mistici`, `listBibl type="fontes"`,
  `editorialDecl` a due livelli).
- Struttura cartelle `data/ · docs/ · output/ · tests/ · tool/`.

## [2026-09-27] - infrastruttura: schema e guardie
### Added
- Schema di progetto `data/castello-anima-odd.odd` / `castello-anima-odd.rng`; regole Schematron per
  tassonomia degli stati e disciplina `retrace`.
- `data/guardia.config.json` (cartulazione `{from:168r, to:183v}`, `retrace_hands`, `retrace_resp`).
- `docs/docs.txt`.
