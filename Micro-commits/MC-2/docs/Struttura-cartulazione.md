# (MC2) Micro‑progetto di Edizione Critica Digitale
## MC 2: Struttura dei capitoli e della cartulazione (ms. 2 Qq E 29)
### Libro III, capp. VI–X (cc 168r – 183v)
**Edizione critica digitale del *Castello dell’anima***

![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?logo=creativecommons)
![TEI P5](https://img.shields.io/badge/TEI-P5-blueviolet?logo=xml)
![Manoscritto: BCP 2 Qq E 29](https://img.shields.io/badge/ms.-2%20Qq%20E%2029-8B0000)
![Carte: 168r–183v](https://img.shields.io/badge/carte-168r–183v-556B2F)

### 1. Preliminari

Fascia di carte coperta dal MC2, dalla carta 168r alla carta 183v, senza interruzioni.

Tematicamente il MC2 sviluppa il **matrimonio spirituale**: dalla *nudità* e dal *bacio* che lo preparano (cap. VI), alla sua *consumazione* (cap. VII), alla *cella secreta* dove dimora lo sposo (cap. VIII), al *passaggio* dell’anima nella cella di Dio e allo *stato di solitudine* (cap. IX), fino al *soggillo* con cui Dio sigilla l’anima come sua sposa (cap. X).

> **Numerazione dei paragrafi.** Vale la **numerazione continua d’autrice**, che prosegue senza azzerarsi quella di MC‑1 (chiuso a §72): i §§ corrono da §73 a §195 (cap. VI §§73–107; VII §§108–131; VIII §§132–160; IX §§161–182; X §§183–195). **In cap. IX la numerazione d’autrice salta il §177** (dopo il §176 segue direttamente il §178): non è un errore di trascrizione ma un **salto d’autrice**, che l’edizione conserva senza rinumerare e senza introdurre «bis».

> **Carte-cerniera.** Il `<pb>` è reso nel capitolo dove la carta *inizia*; le carte condivise ai confini compaiono quindi una sola volta:
> - **168r** — condivisa con la fine di **MC‑1 (cap. V)**: in MC2 è la carta d’avvio del cap. VI (primo `pb` del micro‑commit).
> - **179v** — cerniera **VIII↔IX**: il cap. VIII prosegue fino a 179v, il cap. IX vi comincia (§161); `pb n="179v"` reso in cap. VIII.
> - **182r** — cerniera **IX↔X**: il cap. IX si chiude su 182r, dove subito comincia il cap. X; `pb n="182r"` reso in cap. IX.
> I confini VI/VII (172v → 173r) e VII/VIII (175r → 175v) cadono invece su limiti di carta/facciata non condivisi.

| Foglio | recto | verso |
|:--:|:--:|:--:|
| 168 | 168r | 168v |
| 169 | 169r | 169v |
| 170 | 170r | 170v |
| 171 | 171r | 171v |
| 172 | 172r | 172v |
| 173 | 173r | 173v |
| 174 | 174r | 174v |
| 175 | 175r | 175v |
| 176 | 176r | 176v |
| 177 | 177r | 177v |
| 178 | 178r | 178v |
| 179 | 179r | 179v |
| 180 | 180r | 180v |
| 181 | 181r | 181v |
| 182 | 182r | 182v |
| 183 | 183r | 183v |

### 2. Struttura capitolare dettagliata
Di seguito la struttura esatta, con indicazione precisa delle carte per ogni capitolo e dei punti di passaggio.

#### 2.1. Capitolo sesto – *Si tratta della nudità dell’anima, e del bacio che poi ne siegue*
**Estensione materiale**
* **Inizio:** c. 168r (carta d’avvio del MC2; condivisa con la fine del cap. V di MC‑1)
* **Continua:** cc. 168v, 169r–v, 170r–v, 171r–v, 172r
* **Fine:** c. 172v
* **Paragrafi:** §§ 73–107 (35 paragrafi)

#### 2.2. Capitolo settimo – *Matrimonio spirituale, che Dio fa con l’anima*
**Estensione materiale**
* **Inizio:** c. 173r
* **Continua:** cc. 173v, 174r–v
* **Fine:** c. 175r
* **Paragrafi:** §§ 108–131 (24 paragrafi)

#### 2.3. Capitolo ottavo – *Si tratta della Cella secreta, che l’anima tiene nel fondo suo in questo stato di matrimonio spirituale*
**Estensione materiale**
* **Inizio:** c. 175v
* **Continua:** cc. 176r–v, 177r–v, 178r–v, 179r
* **Fine:** c. 179v (carta condivisa col cap. IX)
* **Paragrafi:** §§ 132–160 (29 paragrafi)

#### 2.4. Capitolo nono – *Si tratta del passaggio, che fa l’anima dalla sua Cella à quella di Dio suo sposo*
**Estensione materiale**
* **Inizio:** c. 179v (carta condivisa col cap. VIII)
* **Continua:** cc. 180r–v, 181r–v
* **Fine:** c. 182r (carta condivisa col cap. X)
* **Paragrafi:** §§ 161–182, **con salto d’autrice del §177** (21 paragrafi effettivi)

Il capitolo contiene una **rubrica interna d’autrice**, *«Stato di solitudine, che passa l’anima in questo tempo»*, che apre dopo il §169. Si articola perciò in due sezioni, a numerazione d’autrice continua:
* **IX.a** – *passaggio alla cella di Dio*: §§ 161–169 (cc. 179v–180v);
* **IX.b** – *Stato di solitudine*: §§ 170–182 (−177) (cc. 180v–182r).

> **Nota di codifica (coerente con MC‑1).** Il capitolo resta **un solo `<div>` di capitolo**; la rubrica interna è resa con una **sotto‑sezione `<div>`** annidata dotata di proprio `<head>`, *senza* rinumerare i paragrafi (i `<p n="…">` conservano i numeri d’autrice 161…182, 177 escluso). Da verificare che il `valList` di `div/@type` nell’ODD ammetta il valore usato per la sotto‑sezione; se chiuso, si aggiunge il valore in un ritocco minimo dell’ODD.

#### 2.5. Capitolo decimo – *Si tratta del soggillo, che Dio pone all’anima doppo sposatosela con lui*
**Estensione materiale**
* **Inizio:** c. 182r (carta condivisa col cap. IX)
* **Continua:** cc. 182v, 183r
* **Fine:** c. 183v
* **Paragrafi:** §§ 183–195 (13 paragrafi)

### 2.6. Tabella topografica Libro III, 6–10

| Capitolo | Stato mistico | Carte |
| :--- | :--- | :--- |
| **VI** | Nudità e bacio (soglia del matrimonio spirituale) | 168r – 172v |
| **VII** | Matrimonio spirituale (liquefazione / consumazione) | 173r – 175r |
| **VIII** | Cella secreta | 175v – 179v |
| **IX** | Passaggio alla cella di Dio / Stato di solitudine | 179v – 182r |
| **X** | Soggillo (sigillo del nome di Gesù) | 182r – 183v |

**Totale MC2:** §§ 73–195 (122 paragrafi effettivi, essendo assente il §177), cc. 168r–183v.

### 3. Note per la codifica (invarianti MC2, coerenti con MC‑1)
* **Testo immutato:** nessuna modernizzazione né lezione inventata; le regolarizzazioni restano reversibili via `<choice>` (orig/reg, sic/corr, abbr/expan).
* **Trascrizione a due livelli** su `<p>` come unità; cambi‑riga con `<lb/>` e `@break="no"` a metà parola.
* **Apparato genetico** in `app/lem/rdg` (`@varSeq` solo con ≥2 `rdg` concorrenti), con `del/add/subst` dentro il `rdg`; integrazioni `gap/unclear/supplied`.
* **Rivergature «con inchiostro diverso»** (frequenti nelle glosse marginali di questi capitoli) rese con `<retrace hand="#ink_3-dark" resp="#s-teresa">`, testo invariato, **fuori** da `<app>` — come da `guardia.config.json` del MC2.
* **Lessico mistico‑dottrinale** agganciato con `term/@ref` al vocabolario `stati-mistici`.
* **Intertesto** con `cit/quote/bibl` e `ref` (p. es. in cap. IX la citazione *«Misericordias Domini in eternum cantabo»*, Ps. 88,2).
* **Salto d’autrice §177** (cap. IX) conservato; **nessun capitolo «bis»**.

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
