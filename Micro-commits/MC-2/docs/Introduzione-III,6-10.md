# (MC2) Micro‑progetto di Edizione Critica Digitale
## Presentazione Micro‑Commit 2 (MC2). Libro III, Capitoli VI–X
### Il matrimonio spirituale e la sua consumazione (MC2)
**Edizione critica digitale del *Castello dell'anima*** **ms. Palermo, BCP, 2 Qq E 29** (**a cura di Luciano Longo**)

![Manoscritto: BCP 2 Qq E 29](https://img.shields.io/badge/ms.-2%20Qq%20E%2029-8B0000)
![Carte: 168r–183v](https://img.shields.io/badge/carte-168r–183v-556B2F)

**Fonte primaria:** Palermo, Biblioteca Comunale, ms. 2 Qq E 29 (autografo), *Il Castello dell'anima* di suor Teresa di San Geronimo (Anna La Longa), 1692–1694. **Edizione a stampa di riferimento:** R. Casapullo (a cura di), *Il Castello dell'anima*, Alessandria, Edizioni dell'Orso, 2015 (Libro III a cura di L. Longo).

> **Nota editoriale.** Il `teiHeader` completo e i criteri di trascrizione ([`Nota-al-testo.md`](Nota-al-testo.md)), le autorità editoriali ([`Autorita-editoriali.md`](Autorita-editoriali.md)) e il registro delle decisioni ([`Decisioni-editoriali.md`](Decisioni-editoriali.md)) sono documenti a parte. Questo documento presenta i contenuti dei capp. VI–X, la loro cornice storico‑spirituale e, in sintesi, le politiche editoriali (dettagliate altrove).

---

## Indice

- [Abstract](#abstract)
- [1. Contesto: l'autrice, il trattato, la soglia sponsale](#1-contesto-lautrice-il-trattato-la-soglia-sponsale)
- [2. I capitoli VI–X](#2-i-capitoli-vix)
  - [2.1. Capitolo VI. Nudità dell'anima e bacio](#21-capitolo-vi-nudità-dellanima-e-bacio)
  - [2.2. Capitolo VII. Il matrimonio spirituale](#22-capitolo-vii-il-matrimonio-spirituale)
  - [2.3. Capitolo VIII. La cella secreta](#23-capitolo-viii-la-cella-secreta)
  - [2.4. Capitolo IX. Il passaggio nella cella di Dio e la solitudine](#24-capitolo-ix-il-passaggio-nella-cella-di-dio-e-la-solitudine)
  - [2.5. Capitolo X. Il soggillo e la libertà di spirito](#25-capitolo-x-il-soggillo-e-la-libertà-di-spirito)
- [3. Politiche editoriali (sintesi)](#3-politiche-editoriali-sintesi)
- [4. Modellizzazione descrittiva dei capitoli](#4-modellizzazione-descrittiva-dei-capitoli)
- [5. Struttura del pacchetto del micro-commit](#5-struttura-del-pacchetto-del-microcommit)
- [6. Metadati](#6-metadati)
- [7. Risultati attesi](#7-risultati-attesi)
- [8. Roadmap](#8-roadmap)

---

### Abstract

Il **micro‑commit MC2** prosegue l'edizione critica digitale del Libro III del *Castello dell'anima* e ne codifica il cuore sponsale. Il Libro III è dedicato alle anime **perfette**, quelle giunte ai gradi più alti dell'orazione, e i **capitoli VI–X** compiono il passaggio qualitativo che l'autrice aveva annunciato e tenuto in sospeso nei capitoli precedenti: dall'**unione** al **matrimonio spirituale**, «lo più alto e soblime stato, che in questa vita si possa arrivare» (cap. VII, §108). L'itinerario è compatto e ascensionale:

- la **nudità** dell'anima come disposizione alle nozze, e il **bacio** che ne segue (VI);
- il **matrimonio spirituale** vero e proprio, in cui le due sostanze «si liquefanno insieme» nelle operazioni, non nell'essere (VII);
- la **cella secreta** nel fondo dell'anima, dove gli sposi dimorano e che resta ineffabile (VIII);
- il **passaggio** dalla cella dell'anima alla cella di Dio e lo **stato di solitudine** da sola a sola con Dio, fino all'**annichilatione** (IX);
- il **soggillo**, il sigillo con cui Dio marchia l'anima‑sposa rendendo le nozze indissolubili e donando una **totale libertà di spirito** (X).

Questi cinque capitoli presentano la densità mistico‑dottrinale massima dell'opera e, insieme, i punti più esposti al rischio di lettura quietista: l'autrice vi alterna affermazioni ardite e cautele prudenziali, tracciate anche materialmente dalle rivergature e dalle glosse della mano tarda (T3). La dominanza del lessico nuziale è misurabile: nel vocabolario controllato degli stati, `#matrimonio-spirituale` è la voce più ricorrente di tutto il micro‑commit (27 occorrenze su 98), davanti a `#unione` (21) e `#quiete` (11).

**Parole chiave:** Castello dell'anima; matrimonio spirituale; annichilimento; mistica secentesca; quietismo; edizione critica digitale TEI.

### 1. Contesto: l'autrice, il trattato, la soglia sponsale

Il *Castello dell'anima* è l'unico testo superstite di **Teresa di San Geronimo**, al secolo **Anna La Longa** (Palermo, notte di Natale 1670 – post 1703), terziaria carmelitana figlia di un commerciante di tabacco del quartiere dell'Albergheria. Iniziò a comporlo durante il soggiorno a Caltanissetta, dove si era trasferita nel 1691, e maturò attorno a sé una piccola cerchia di spirituali vicina agli Agostiniani palermitani di S. Nicolò da Tolentino. Dalla fine degli anni Novanta fu al centro di un lungo procedimento inquisitoriale per **quietismo**: incarcerata nel 1697, penitenziata nell'autodafè del 4 giugno 1703, condannata alle galere dell'Inquisizione e alla reclusione, con l'accusa di aver diffuso una «nueva mística» e di aver scritto con l'assistenza del diavolo. Gran parte della sua vasta produzione è perduta: il *Castello* resta la sola opera conservata, e proprio ad essa fu dedicata una sezione rilevante degli atti del processo.

Il trattato si presenta sul frontespizio come «diviso in tre Libri per l'anime Incipienti, Proicienti, e perfette»: una progressione in tre tappe che va dall'orazione vocale e dalla meditazione (incipienti) alla direzione dei proficienti, fino allo stato dei perfetti del Libro III, i quali «non [hanno] bisogno di una guida umana, dal momento che Dio stesso li guida». Rispetto al *Castello interiore* di Teresa d'Ávila, di cui l'autrice riprende il titolo e alcune idee generali, l'immagine è rovesciata, come ha osservato Casapullo: nella santa spagnola «il castello è l'anima stessa, e l'orazione è la porta»; nella versione di suor Teresa «il castello è l'orazione stessa, che l'anima costruisce dalle fondamenta fino al tetto, e nel cui centro ripara». Alla base del trattato sta la convinzione che alla contemplazione si giunga per **grazia infusa**, mentre «l'assidua pratica dell'orazione mentale, che privilegia la ricerca del vuoto interiore, consente a Dio di manifestarsi e di operare liberamente nell'anima»: è la soglia teorica su cui gli inquisitori lessero il rischio molinista. Casapullo ha mostrato infatti come il modello più diretto, costantemente sottaciuto tranne che per prenderne le distanze, sia la *Guía espiritual* di Miguel de Molinos, mentre il magistero dichiarato resta quello di Teresa d'Ávila e di «il mio Padre Beato Giovanni della Croce».

I capp. VI–X sono il vertice nuziale di questo Libro. La distinzione tra unione e matrimonio spirituale, che l'autrice aveva già enunciato poco prima («Io padre faccio grandissima distanza dallo stato d'unione, a quello del matrimonio spirituale… il quale è più assai stato soblime», riportato da Casapullo), qui diventa oggetto diretto. Il matrimonio spirituale non è un grado più intenso dell'unione, ma uno stato qualitativamente altro: **abituale** e **stabile**, non transitorio come l'estasi dello *sposalitio*, fondato nel «fondo» dell'anima, dove Dio opera senza mezzo di sensi e potenze. È anche il luogo in cui l'ortodossia dell'autrice è più sollecitata. L'affermazione che l'anima sia «divenuta un altro Dio» (cap. VIII, §155) o «verrebbe ad essere totalmente un Dio» (cap. VII, §118) è sempre corretta dall'interno, con una professione di fede immediata, «e ciò sarebbe una aperta erisia; questo però padre mi lo fa dir la fede» (§118), e con la messa a punto conclusiva del cap. X: l'annichilatione «non s'intende per la sostanza dell'anima… ma… in quanto, che tutte l'operationi dell'anima divengono divine» (§195). È la cifra dottrinale dell'intero micro‑commit, e il manoscritto la registra anche materialmente, nelle glosse e nelle rivergature a inchiostro bruno più scuro della mano T3, che, come nota Casapullo per questa parte del Libro III, servono «ad attenuare la portata di alcune affermazioni e a sfumarne certi aspetti compromettenti, facilmente attaccabili come proposizioni eterodosse».

### 2. I capitoli VI–X

#### 2.1. Capitolo VI. Nudità dell'anima e bacio
Il capitolo apre esplicitamente il tema: «In questi stati padre s'incomincia a trattare del matrimonio spirituale, e questa nudità… è la dispositione dello stato matrimoniale» (§73). La **nudità** è lo spogliamento totale dell'anima da ogni appoggio creato e da sé stessa: «andar morendo l'anima al tutto, e spogliarsi di quanto prima tenea, per vivere… con quella di Dio» (§75). Dio taglia dall'anima «certi falicelli tanto sottile, che come se fossero peli di capilli» (§76), gli ultimi residui del «proprio naturale», finché l'anima si vede «deviner pura come un lacidissimo christallo» (§77). Il capitolo ha due rubriche e due sotto‑sezioni (rese con `<div type="section">`): la *nudità* (a, §§73–100) e il *bacio* (b, §§101–107). Il **bacio** è il primo segno sponsale che segue la spoliazione, «per un contatto di sostanza con sostanza» (§102) che precede e prepara la consumazione del matrimonio. In questi paragrafi ricorre l'immagine del castello assediato: le passioni e il demonio possono agitare solo la «sopraficie» esterna, mentre nel «fondo» il castellano «dormisse… con la sua quiete» (§§83–84).

#### 2.2. Capitolo VII. Il matrimonio spirituale
È il capitolo‑chiave, «lo più alto e soblime stato, che in questa vita si possa arrivare» (§108). L'autrice ne definisce la differenza dall'unione con la celebre comparazione delle due statuette di cera: «nell'unione stammo solamente abbracciate, e nel matrimonio si liquefanno insieme» (§110), tanto che «le due sostanze si liquefacciano insieme… quanto pare, una sola sostanza» (§111). Lo stato è dichiarato indicibile e l'autrice vi appone il sigillo paolino «Nico ego sed non ego, nimis vero in me Christus» (§114, Gal 2,20). Ma è anche il capitolo in cui il discorso tocca il limite dottrinale: parlando della «confusione» e insieme della «divisione» delle due sostanze liquefatte, l'autrice arriva a dire che l'anima «trasformandosi in Dio s'annientò», per correggersi subito, «e ciò sarebbe una aperta erisia; questo però padre mi lo fa dir la fede… pare s'annientasse, e verrebbe ad essere totalmente un Dio» (§118). La **trasformazione** e la **deificazione** sono per **partecipazione**, non confusione delle sostanze: la potenza di peccare «resta nell'anima… ma come non vi fosse» (§§120–122). Il capitolo si chiude annunciando la *cella secreta*.

#### 2.3. Capitolo VIII. La cella secreta
Dal matrimonio nasce la **cella secreta**, «che l'anima tiene nel fondo suo in questo stato di matrimonio spirituale». È il capitolo più denso del micro‑commit, dominato dall'ineffabilità e dalla *reticentia*: «il nostro rozzo ingegno non può arrivare all'altezza d'un Dio… può dire l'anima *secretum meum mihi*» (§132); chi entra nella cella «muore, muorendo alla vita vecchia» e «non trova termini opportuni per saper dire ciò che vede» (§134). Qui l'autrice tenta la sua analisi più tecnica: l'anima è divisa «in quattro parte» (sensi, passioni, spirito e potenze, e il «fondo» dove è la cella dello sposo, §§142–143); nel matrimonio le potenze «non operano più» perché «Dio opera senza più mezzo di esse» (§§144–145), e la luce non viene più dalle potenze al fondo, ma dal fondo alle potenze (§§146–147). La cella è insieme luogo, il centro più profondo dove Dio «demora… come padrone ossoluto» (§157), e segreto incomunicabile: vi ritorna la similitudine di chi dimora «nel centro del Mare» ed è «sempre bagnato» (§159). È in questo stato di sicurezza che l'anima si sente «divenuta un altro Dio» (§155). Il capitolo si chiude con un gesto di silenzio, «non posso dire ciò che vi sta di dentro e per tanto mi taccio» (§160).

#### 2.4. Capitolo IX. Il passaggio nella cella di Dio e la solitudine
Il capitolo, anch'esso a due rubriche e due sotto‑sezioni, descrive un ulteriore passaggio: non più la cella *dell'anima* in cui Dio abita, ma il nascondersi dell'anima **nella** cella di Dio, «se prima Dio habitava nell'anima, poi l'anima habita in Dio» (§162). Ne risulta «una annichilatione totale, tanto quanto l'anima non se vede più se stessa, ma l'amato suo» (§162): l'anima si versa in Dio come «dentro una gran quantità di vino», sì che «l'anima si perde quanto non se vede più anche ella» (§163). La seconda sezione tratta lo **stato di solitudine** che l'anima attraversa da sola a sola con Dio. Qui l'intertesto biblico fa il suo ingresso con il *Misericordias Domini, in eternum cantabo* (§180, Ps 88,2). Il capitolo conferma la differenza qualitativa del matrimonio rispetto all'unione: all'anima «resta in questo stato… la capacetà di conoscere, se la tal cosa è travaglio, o no», ma non più quella di patire, «poiche si come Dio non è capace di patire, cossì anche quest'anima… devenuta un altro Dio» (§182).

#### 2.5. Capitolo X. Il soggillo e la libertà di spirito
Il micro‑commit si chiude con il **soggillo**: Dio, fatta l'anima «sua vera sposa», «la soggilla con il soggillo di egli stesso» (§184), impresso «sopra il cuore» con «le lettere, che formano il santissimo nome di Giesù». Il sigillo garantisce l'indissolubilità delle nozze: l'anima «non [può] più… voltare al mondo e prendire altro sposo» (§189). Da esso nasce una «catena» che «incatena l'amata con l'amato» e «caggiona nell'anima una totale **libertà di spirito**» (§190): l'anima abita nel mondo «senza più timor di creature», libera da quella «schiavitudine» che l'autrice rimprovera agli uomini e perfino ai religiosi del suo tempo. Qui il capitolo ricapitola esplicitamente i **tre gradi** dell'itinerario, saldandosi all'architettura dei tre Libri: l'anima «fu prima incipienti, e poi proficienti… in questo ultimo stato poi, ch'è d'anime perfette» gode di «una vera libertà di spirito» in «grado eroico» (§190), raggiungibile solo dopo «passar per la fatica». La libertà di spirito è «un compimento della gloria… in questo felice stato di matrimonio spirituale» (§193). Il capitolo chiude ribadendo la cautela dottrinale sull'**annichilatione**: non perdita della sostanza dell'anima, ma trasformazione delle sue operazioni in divine (§195). Nel lessico controllato degli stati il soggillo ricade sotto `#matrimonio-spirituale`.

### 3. Politiche editoriali (sintesi)

L'edizione digitale del Libro III, capp. VI–X, adotta un impianto **diplomatico‑conservativo a due livelli**, con lezione diplomatica e sua regolarizzazione compresenti via `<choice>`, e lo precisa nell'`editorialDecl` (descritto in [`Nota-al-testo.md`](Nota-al-testo.md)). Il censimento completo del livello interpretativo è in [`censimento-reg.md`](censimento-reg.md):

- **nessuna normalizzazione tacita**: doppie e scempie e oscillazioni vocaliche restano come in autografo;
- **normalizzazione marcata** con `orig`/`reg` per tutte le regolarizzazioni grafiche (accenti, alternanza *j/i*, maiuscole reverenziali, *à→a*, *ò→o*, *hò→ho*, *hà→ha*, separazione e univerbazione, elisione): **752** casi;
- **scioglimento delle abbreviazioni** con `abbr`/`expan`: **23** casi;
- **regola «lezione = interpretativa»**: dove la trascrizione interpretativa diverge in una vera lezione, la forma d'autrice resta in `<orig>` e la lezione interpretativa è portata in `<reg>`, senza `sic`/`corr`. Le **93 lezioni sostanziali** di MC2 sono censite, per capitolo e §, in [`censimento-reg.md`](censimento-reg.md).

Completano il modello l'**apparato genetico** `<app>`/`<lem wit="#txt-c">`/`<rdg wit="#txt-b0">` (101 voci), con `<del>`/`<add>`/`<subst>` dentro l'apparato (`@varSeq` solo con ≥2 `<rdg>`, 0 casi in MC2); le **rivergature** della mano tarda con `<retrace hand="#ink_3-dark">` fuori apparato (24 casi); i **guasti** materiali con `<gap>`/`<supplied>` (`@reason="hole"` o `"abrasion"`, 20 e 22 casi); il lessico mistico con `<term ref>` al vocabolario controllato degli stati (98 occorrenze, 12 stati distinti); l'intertesto con `<cit>`/`<quote>`/`<bibl>` (fra cui Gal 2,20 e Ps 88,2). Lo *statuto* di ogni marcatura è in [`Autorita-editoriali.md`](Autorita-editoriali.md), i casi singoli in [`Decisioni-editoriali.md`](Decisioni-editoriali.md), la codifica in [`teiText-README.md`](teiText-README.md).

Rispetto all'**edizione a stampa** (Casapullo 2015), che moltiplica gli interventi di regolarizzazione in funzione della leggibilità (modernizzazione di accenti e punteggiatura, univerbazione secondo l'uso moderno, scioglimento tacito delle abbreviazioni), questa edizione digitale privilegia la conservazione integrale e reversibile del dato linguistico e materiale. Le due sono complementari, non concorrenti.

### 4. Modellizzazione descrittiva dei capitoli

I capp. VI–X presentano tratti ricorrenti.

- **4.1. Struttura.** Avvii con «Hor…» e «Dico dunque…»; capitoli a doppia rubrica (VI e IX) resi con `<div type="section" n="a"/"b">`; §§73–195, per **120 paragrafi effettivi** su **32 facciate** (cc. 168r–183v). Nell'autografo i paragrafi sono numerati dall'autrice in modo continuo per tutto il libro; `@n` riproduce questa numerazione con i salti d'autrice conservati (§§98–99 nel cap. VI; §177 nel cap. IX); l'edizione a stampa (Casapullo 2015) numera invece i paragrafi per capitolo.
- **4.2. Asse simbolico.** Nuzialità (sposo e sposa, bacio, soggillo, catena); liquefazione e mescolanza (le due statuette di cera, la goccia che si perde nel vino); sigillo e impronta sul cuore; mare e «centro del Mare» della Divinità; fuoco e fiamma che incenerisce; luce del sole che rischiara il «fondo».
- **4.3. Lessico mistico tecnico.** Il vocabolario controllato marca 12 stati: `#matrimonio-spirituale`, `#unione`, `#quiete`, `#nudita-anima`, `#trasformazione`, `#annichilimento`, `#cella-secreta`, `#bacio`, `#oblivione-sonno`, `#contemplazione-infusa`, `#notte`, `#deificazione`.
- **4.4. Registro semicolto e cautela dottrinale.** Italiano regionale di Sicilia di fine Seicento, di tipo autodidatta e semicolto (oscillazioni *e/i* e *o/u*, *tenere* per 'avere', pronomi siciliani, cultismi deformati come *liberibitrio*, II, cap. XXI, §100 e III, cap. XXXIX, §6), con fitto ricorso a «comparationi» e similitudini, specie acquatiche, come «necessità» espressiva dichiarata dall'autrice stessa, «son donna, e senza lettere» (II, cap. VIII, §23); e, soprattutto, le glosse prudenziali e le rivergature della mano T3 (`#ink_3-dark`), tracce materiali dell'auto‑censura con cui l'autrice attenua le affermazioni più esposte.

### 5. Struttura del pacchetto del micro‑commit

- Documento descrittivo (questa Introduzione) e Nota al testo.
- Dati TEI: `castello-anima-text.xml` (capp. VI–X) e `TEI-Header.xml` (uniti via XInclude).
- Apparati: varianti genetiche, fenomeni materiali, note; censimento delle `reg`.
- Release: master risolto, XSLT, checksum (`data/release/`).
- Metadati e documentazione critica (`docs/`).

### 6. Metadati

- **Titolo:** Il Castello dell'anima, Libro III, capp. VI–X
- **Autrice:** Teresa di San Geronimo (Anna La Longa), 1670–post 1703
- **Datazione:** 1692–1694 (Libro III)
- **Manoscritto:** Palermo, Biblioteca Comunale, ms. 2 Qq E 29 (autografo)
- **Estensione:** cc. 168r–183v (32 facciate), §§73–195 (120 effettivi)
- **Modello:** TEI P5, tre layer (filologico‑grafico, mistico‑dottrinale, intertestuale) e due livelli via `<choice>`; schema ODD di progetto
- **Parole chiave:** matrimonio spirituale; annichilimento; cella secreta; soggillo; TEI; edizione critica digitale

### 7. Risultati attesi

- Edizione critica digitale validata del nucleo sponsale del Libro III.
- Base per l'analisi del lessico degli stati nel loro vertice nuziale.
- Continuità metodologica con il resto del progetto e preparazione dei micro‑commit successivi.

### 8. Roadmap

- **MC‑1:** capp. III.1–5. Stati d'unione e orazione di quiete (contemplazione infusa).
- **MC‑2:** capp. III.6–10. Nucleo sponsale: nudità e bacio, matrimonio spirituale, cella secreta, passaggio e solitudine, soggillo.
- **MC‑3:** capp. III.11–15.
- **MC‑4:** capp. III.16–20.
- **MC‑5:** capp. III.21–24.
- **MC‑6:** capp. III.25–29.
- **MC‑7:** capp. III.30–34.
- **MC‑8:** capp. III.35–fine.

## Licenza
Creative Commons Attribution 4.0 International (**CC BY 4.0**).

---

## 👤 Curatore
**Luciano Longo**
- Contatti: <luciano.longo@dedalus.com>
- ORCID: <https://orcid.org/0009-0005-7557-7546>
- GitHub: <https://github.com/luciano-longo77>
- Website: <https://luciano-longo77.github.io>
