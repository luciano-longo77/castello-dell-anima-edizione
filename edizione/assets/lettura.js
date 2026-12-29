/* Pagina di capitolo: scambio delle viste, pannello del fenomeno e citazione dei paragrafi.
   Il pannello non contiene dati propri: copia ciò che capitolo.xsl ha scritto nella pagina. */
(() => {
  const articolo = document.querySelector(".capitolo");
  const pannello = document.querySelector(".pannello");
  const riquadro = document.getElementById("fenomeno");
  const FENOMENI = ".variante, .stato, .citazione, .integrazione, .aggiunta[data-rinvio]";
  let aperto = null;

  /* viste: per «A fronte» ogni lezione ha accanto una copia diplomatica, nascosta nelle altre due viste */
  const lezioni = [...articolo.querySelectorAll(".lezione")];
  for (const lezione of lezioni) {
    const fronte = lezione.cloneNode(true);
    fronte.classList.add("a-fronte");
    fronte.dataset.vista = "diplomatica";
    lezione.before(fronte);
  }
  const barra = articolo.querySelector(".comandi");
  const legenda = barra.querySelector(".legenda");
  const viste = barra.querySelector(".viste");
  viste.hidden = false;
  viste.addEventListener("click", (e) => {
    const scelto = e.target.closest("button");
    if (!scelto) return;
    // il paragrafo che si sta leggendo resta dov'è anche se quelli sopra cambiano altezza
    const fissa = barra.getBoundingClientRect();
    const letto = fissa.top <= 0 && [...articolo.querySelectorAll(".testo p[id]")].find((p) => p.getBoundingClientRect().bottom > fissa.bottom);
    const quota = letto && letto.getBoundingClientRect().top;
    const { vista } = scelto.dataset;
    articolo.dataset.vista = vista;
    for (const lezione of lezioni) lezione.dataset.vista = vista === "fronte" ? "interpretativa" : vista;
    for (const b of viste.children) b.setAttribute("aria-pressed", b === scelto);
    if (letto) scrollBy(0, letto.getBoundingClientRect().top - quota);
    if (aperto && !aperto.getClientRects().length) chiudi(); // il suo comando non c'è in questa vista
  });

  /* barra fissa: cornice.css usa la sua altezza perché non copra il paragrafo a cui porta un collegamento */
  const misura = () => {
    document.documentElement.style.setProperty("--altezza-barra", `${barra.offsetHeight}px`);
    if (legenda.scrollWidth > legenda.clientWidth) legenda.tabIndex = 0; // su schermo stretto scorre: anche da tastiera
    else legenda.removeAttribute("tabindex");
  };
  new ResizeObserver(misura).observe(barra);
  misura();
  document.querySelector(":target")?.scrollIntoView();

  /* pannello */
  const crea = (nome, testo, classe) => {
    const el = document.createElement(nome);
    if (testo) el.textContent = testo;
    if (classe) el.className = classe;
    return el;
  };

  // Copia una lezione in una vista data, con le aggiunte a margine al posto del loro rinvio.
  const copia = (nome, origine, vista) => {
    const el = crea(nome);
    el.dataset.vista = vista;
    el.append(...origine.cloneNode(true).childNodes);
    for (const rinvio of el.querySelectorAll(".rinvio")) {
      const nota = origine.closest(".lezione").querySelector(`.aggiunta[data-rinvio="${rinvio.dataset.rinvio}"]`);
      const testo = crea("span", "", "aggiunta");
      testo.append(...nota.cloneNode(true).childNodes);
      rinvio.replaceWith(testo);
    }
    return el;
  };

  const scheda = (titolo, classe, intestazione, voci, testo) => {
    const parte = document.createDocumentFragment();
    const corpo = crea("div");
    const dl = crea("dl");
    for (const [nome, valore] of voci) {
      if (!valore) continue;
      dl.append(crea("dt", nome), typeof valore === "string" ? crea("dd", valore) : valore);
    }
    corpo.append(...[intestazione, testo && crea("p", testo), dl].filter(Boolean));
    parte.append(crea("h2", titolo, `etichetta ${classe}`), corpo);
    return parte;
  };

  const collegamento = (testo, indirizzo) => {
    const dd = crea("dd", "", "indirizzo");
    const a = crea("a", testo);
    a.href = indirizzo;
    dd.append(a);
    return dd;
  };

  // Strato di base: il testo prima dell'intervento, cioè rdg senza le aggiunte e con le cancellature in tondo.
  const strato = (rdg) => {
    const base = copia("dd", rdg, "diplomatica");
    for (const a of base.querySelectorAll(".aggiunta")) a.remove();
    for (const c of base.querySelectorAll(".cancellatura")) c.replaceWith(...c.childNodes);
    return base.textContent.trim() ? base : "assente";
  };
  // Aggiunte e cancellature, che stanno in rdg oppure in lem, vanno ciascuna in una riga propria.
  const interventi = (classe, lem, rdg) => {
    for (const origine of [rdg, lem]) {
      const trovati = [...copia("dd", origine, "diplomatica").querySelectorAll(classe)].filter((x) => !x.parentElement.closest(classe));
      if (!trovati.length) continue;
      const riga = crea("dd");
      riga.dataset.vista = "diplomatica";
      trovati.forEach((x, k) => riga.append(k ? "; " : "", x));
      return riga;
    }
    return null;
  };

  const descrivi = (el) => {
    const d = el.dataset;
    if (el.matches(".stato")) {
      return scheda("Stato mistico", "di-stato", copia("h3", el, "interpretativa"), [
        ["Concetto SKOS", collegamento(d.uri, d.uri)],
        ["Vocabolario", collegamento(d.voce, d.pagina)],
      ], d.definizione);
    }
    if (el.matches(".citazione")) {
      const titolo = copia("h3", el, "interpretativa");
      titolo.lang = el.lang;
      return scheda("Citazione", "", titolo, [["Fonte", d.fonte || "non indicata nella codifica"]], d.nota);
    }
    if (el.matches(".integrazione")) {
      return scheda("Integrazione dell’editore", "", copia("h3", el, "interpretativa"), [["Causa", d.causa], ["Certezza", d.certezza]]);
    }
    const lem = el.querySelector(".lem");
    const rdg = el.querySelector(".rdg");
    return scheda("Variante", "di-variante", null, [
      ["Testo finale (Tc)", lem.querySelector(".segno") ? "nessun testo" : copia("dd", lem, "interpretativa")],
      ["Strato di base (Tb0)", strato(rdg)],
      ["Cancellatura", interventi(".cancellatura", lem, rdg)],
      ["Aggiunta", interventi(".aggiunta", lem, rdg)],
      ["Tipo", d.operazione],
      ["Mano", d.mano],
      ["Luogo", d.luogo],
    ]);
  };

  // I fenomeni di un comando: lui stesso, quelli che contiene e quelli delle sue aggiunte a margine,
  // purché visibili nella vista corrente (lem e rdg possono portare la stessa integrazione).
  // L'aggiunta a margine vale come la variante a cui appartiene.
  const fenomeni = (comando) => {
    const par = comando.closest(".lezione");
    const el = comando.matches(".aggiunta")
      ? par.querySelector(`.rinvio[data-rinvio="${comando.dataset.rinvio}"]`).closest(".variante")
      : comando;
    const margini = [...el.querySelectorAll(".lem .rinvio")]
      .map((r) => par.querySelector(`.aggiunta[data-rinvio="${r.dataset.rinvio}"]`));
    return [el, ...[el, ...margini].flatMap((x) => [...x.querySelectorAll(FENOMENI)]).filter((x) => x.getClientRects().length)];
  };

  const invito = () => riquadro.replaceChildren(
    crea("p", "Scegli una parola segnata nel testo per leggerne la scheda. Da tastiera: Tab per raggiungerla, Invio o Spazio per aprirla, Esc per chiuderla.", "invito"));

  const chiudi = () => {
    if (!aperto) return;
    const precedente = aperto;
    aperto = null;
    precedente.setAttribute("aria-expanded", "false");
    pannello.classList.remove("aperto");
    invito();
    precedente.focus();
  };

  const apri = (comando, schede) => {
    if (aperto === comando) { chiudi(); return; }
    if (aperto) aperto.setAttribute("aria-expanded", "false");
    aperto = comando;
    comando.setAttribute("aria-expanded", "true");
    const tasto = crea("button", "Chiudi", "chiudi");
    tasto.type = "button";
    tasto.addEventListener("click", chiudi);
    riquadro.replaceChildren(...schede, tasto);
    pannello.classList.add("aperto");
    riquadro.scrollTop = 0;
    if (getComputedStyle(pannello).position === "fixed") { // in fondo allo schermo: non copra la parola scelta
      const coperto = comando.getBoundingClientRect().bottom + 16 - pannello.getBoundingClientRect().top;
      if (coperto > 0) scrollBy(0, coperto);
    }
    riquadro.focus();
  };

  // Un comando può contenere altri fenomeni (una variante dentro uno stato): tutti nella stessa scheda.
  const apriFenomeno = (el) => apri(el, fenomeni(el).map(descrivi));

  /* citazione: il testo lo scrive capitolo.xsl in data-cita */
  const cita = (tasto) => {
    const testo = tasto.closest("p").dataset.cita;
    const corpo = crea("div");
    const citazione = crea("p", testo, "citazione-paragrafo");
    const esito = crea("p");
    esito.setAttribute("role", "status");
    corpo.append(citazione, esito);
    apri(tasto, [crea("h2", "Citare il paragrafo", "etichetta"), corpo]);
    if (aperto !== tasto) return; // il secondo clic chiude
    const nonCopiata = () => {
      getSelection().selectAllChildren(citazione);
      esito.textContent = "Copia non riuscita: il testo è selezionato, copialo da tastiera.";
    };
    if (!navigator.clipboard) { nonCopiata(); return; }
    navigator.clipboard.writeText(testo).then(() => { esito.textContent = "Citazione copiata negli appunti."; }, nonCopiata);
  };
  for (const par of articolo.querySelectorAll("p[data-cita]")) {
    const tasto = crea("button", "Cita", "cita");
    tasto.type = "button";
    tasto.setAttribute("aria-label", `Cita il paragrafo ${par.querySelector(".par").textContent.replace("§ ", "")}`);
    tasto.setAttribute("aria-expanded", "false");
    tasto.setAttribute("aria-controls", "fenomeno");
    tasto.addEventListener("click", () => cita(tasto));
    par.querySelector(".par").after(tasto);
  }

  pannello.hidden = false;
  invito();
  for (const el of articolo.querySelectorAll(FENOMENI)) {
    if (el.closest(".legenda") || el.parentElement.closest(FENOMENI)) continue;
    el.setAttribute("role", "button");
    el.setAttribute("aria-expanded", "false");
    el.setAttribute("aria-controls", "fenomeno");
    el.tabIndex = 0;
    el.addEventListener("click", () => apriFenomeno(el));
    el.addEventListener("keydown", (e) => {
      if (e.key !== "Enter" && e.key !== " ") return;
      e.preventDefault();
      apriFenomeno(el);
    });
  }
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") chiudi(); });
})();
