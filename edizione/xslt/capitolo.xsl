<?xml version="1.0" encoding="UTF-8"?>
<!-- Una pagina HTML per capitolo dal master di un rilascio, dentro la cornice di edizione/modelli/pagina.html.
     Sorgente: Micro-commits/MC-n/data/release/castello-anima-MCn-completed.xml
     Uscita:   mc-n/cap-N.html (e mc-1/proemio.html) sotto _site/ (parametro $uscita)
     Il foglio legge il TEI e non aggiunge normalizzazioni al testo. Unica resa di stampa: l'apostrofo diritto
     del TEI (') esce ovunque tipografico (’), nelle pagine di MC-1 come in quelle di MC-2; il TEI non cambia. Classi:
       int = solo vista interpretativa; dip = solo vista diplomatica; senza classe = entrambe;
       lezione = il testo di un paragrafo, che lettura.js affianca a una sua copia nella vista «A fronte».
     Ogni app, lem, rdg, term, del, add, supplied, gap e unclear del TEI compare nella pagina una sola volta:
     lo controlla edizione/strumenti/controlla_tei_html.py. -->
<xsl:stylesheet version="3.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    xmlns:map="http://www.w3.org/2005/xpath-functions/map"
    xmlns:f="urn:castello:funzioni"
    xpath-default-namespace="http://www.tei-c.org/ns/1.0"
    exclude-result-prefixes="#all">

  <xsl:param name="uscita" as="xs:string" select="string(resolve-uri('../../_site/', static-base-uri()))"/>

  <xsl:output name="testo" method="text" encoding="UTF-8"/>
  <xsl:strip-space elements="choice app subst cit div argument"/>
  <xsl:key name="id" match="*[@xml:id]" use="@xml:id"/>

  <!-- Un elemento del testo non previsto qui sotto ferma la generazione, invece di sparire in silenzio. -->
  <xsl:mode on-no-match="fail"/>
  <xsl:template match="text()"><xsl:value-of select="."/></xsl:template>

  <!-- Rilasci pubblicati, in ordine: da qui la colonna dei capitoli e i collegamenti fra un rilascio e l'altro. -->
  <xsl:variable name="rilasci" select="'MC-1', 'MC-2'"/>
  <xsl:variable name="tutti" select="$rilasci ! doc(resolve-uri('../../Micro-commits/' || . || '/data/release/castello-anima-'
      || translate(., '-', '') || '-completed.xml', static-base-uri()))//body//div[@type = ('preface', 'chapter')]"/>
  <xsl:variable name="mc" select="f:rilascio(/)"/>
  <xsl:variable name="modello" select="f:leggi('../modelli/pagina.html')"/>
  <xsl:variable name="cff" select="f:leggi('../../CITATION.cff')"/>
  <xsl:variable name="sito" select="analyze-string(f:leggi('../../sitemap.xml'), '&lt;loc>(https://[^&lt;]+/)site/&lt;/loc>')//*:group/string()"/>
  <xsl:variable name="skos" select="f:leggi('../../vocab/castello-edizione-vocab.ttl')"/>
  <xsl:variable name="base-skos" select="analyze-string($skos, '@prefix ed:\s+&lt;([^>]+)>')//*:group/string()"/>
  <xsl:variable name="capitoli" select="//body//div[@type = ('preface', 'chapter')]"/>

  <xsl:variable name="mani" select="map{
      'ink_1': 'Teresa, inchiostro 1 (bruno)',
      'ink_2': 'Teresa, inchiostro 2 (bruno, seconda campagna)',
      'ink_3-dark': 'Teresa, inchiostro 3 (più scuro, campagna tarda T3)',
      'pencil_1': 'Teresa, matita',
      'ink_4-external': 'mano esterna'}"/>
  <xsl:variable name="luoghi" select="map{
      'supralinear': 'interlinea superiore',
      'above': 'sopra il rigo',
      'margin-right': 'margine destro',
      'margin-left': 'margine sinistro',
      'margin': 'margine',
      'bottom': 'margine inferiore',
      'inline': 'nel rigo',
      'specchio': 'nello specchio di scrittura'}"/>
  <!-- Eccezioni: luogo delle aggiunte che MC-1, già depositato, codifica in rdg senza @place. Chiave: xml:id del paragrafo.
       Fonte: trascrizione e apparato di Luciano Longo (III_5.docx),
       III,V,14 «ciò … terzo»: «aggiunta sul margine sinistro»; III,V,16 «Ciò … all’obedienza»: «nello specchio di scrittura».
       Per la prima concorda 3_edizione(1).docx, III,V,13: «agg. sul marg. sin.»; per la seconda quel file non dà il luogo. -->
  <xsl:variable name="luoghi-documentati" select="map{
      'III-cap5-p64': 'margin-left',
      'III-cap5-p65': 'specchio'}"/>
  <xsl:variable name="cause" select="map{'hole': 'foro della carta (hole)', 'abrasion': 'abrasione (abrasion)'}"/>
  <xsl:variable name="certezze" select="map{'high': 'alta (high)', 'medium': 'media (medium)', 'low': 'bassa (low)'}"/>

  <xsl:function name="f:leggi" as="xs:string">
    <xsl:param name="percorso" as="xs:string"/>
    <xsl:sequence select="replace(unparsed-text(resolve-uri($percorso, static-base-uri())), '\r', '')"/>
  </xsl:function>

  <xsl:function name="f:rilascio" as="xs:string">
    <xsl:param name="nodo" as="node()"/>
    <xsl:sequence select="analyze-string(root($nodo)//titlePart[@type = 'sub'], 'micro-commit\s+(MC-\d+)')//*:group/string()"/>
  </xsl:function>

  <!-- Indirizzo della pagina di un capitolo, dalla radice del sito. -->
  <xsl:function name="f:pagina" as="xs:string">
    <xsl:param name="cap" as="element(div)"/>
    <xsl:sequence select="lower-case(f:rilascio($cap)) || '/' || (if ($cap/@type = 'preface') then 'proemio' else 'cap-' || $cap/@n) || '.html'"/>
  </xsl:function>

  <!-- Nome (skos:prefLabel) di uno stato; un identificativo che non è un concetto del vocabolario è un errore. -->
  <xsl:function name="f:voce" as="xs:string">
    <xsl:param name="stato" as="xs:string"/>
    <xsl:variable name="concetto" select="tokenize($skos, '\n\s*\n')[matches(., '^ed:' || $stato || '\s+a\s+skos:Concept')]"/>
    <xsl:sequence select="(analyze-string($concetto, 'skos:prefLabel\s+&quot;([^&quot;]+)&quot;@it')//*:group/string(),
        error(xs:QName('f:voce'), 'stato assente o senza prefLabel in castello-edizione-vocab.ttl: ' || $stato))[1]"/>
  </xsl:function>

  <!-- Etichette distinte per una serie di valori; un valore senza etichetta è un errore. -->
  <xsl:function name="f:etichette" as="xs:string">
    <xsl:param name="valori" as="xs:string*"/>
    <xsl:param name="mappa" as="map(*)"/>
    <xsl:sequence select="string-join(distinct-values($valori) !
        ($mappa(.), error(xs:QName('f:etichetta'), 'valore senza etichetta: ' || .))[1], '; ')"/>
  </xsl:function>

  <xsl:function name="f:luogo" as="xs:string?">
    <xsl:param name="intervento" as="element()"/>
    <xsl:sequence select="($intervento/@place/string(),
        $intervento[self::add][parent::rdg]/ancestor::p[1]/@xml:id ! $luoghi-documentati(.))[1]"/>
  </xsl:function>

  <!-- Le aggiunte a margine si rendono in blocco sotto il paragrafo (cornice.css) e nel rigo resta il rinvio;
       quelle di una sola parola (nel livello interpretativo) restano invece nel rigo. -->
  <xsl:function name="f:una-parola" as="xs:boolean">
    <xsl:param name="add" as="element(add)"/>
    <xsl:sequence select="not(matches(normalize-space(string-join($add//text()[not(ancestor::orig | ancestor::sic | ancestor::abbr | ancestor::del)])), '\s')
        or $add//lb[not(@break = 'no')][not(ancestor::orig | ancestor::sic | ancestor::abbr)])"/>
  </xsl:function>
  <xsl:function name="f:a-margine" as="xs:boolean">
    <xsl:param name="add" as="element(add)"/>
    <xsl:sequence select="matches(f:luogo($add), '^(margin|top$|bottom$)') and not($add/ancestor::add) and not(f:una-parola($add))"/>
  </xsl:function>

  <!-- ===== pagina ===== -->
  <xsl:template match="/">
    <xsl:variable name="doi" select="analyze-string($cff,
        'value: &quot;([^&quot;]+)&quot;\n\s+description: &quot;DOI della versione ' || $mc || '&quot;')//*:group[@nr = '1']/string()"/>
    <!-- Il titolo dei rilasci è lo stesso: cambia solo la sigla fra parentesi. -->
    <xsl:variable name="titolo" select="translate(analyze-string($cff, '^title: &quot;(.+) \(MC-\d+\)&quot;$', 'm')//*:group/string(), '''', '’')"/>
    <xsl:if test="count($doi) ne 1 or count($titolo) ne 1 or count($sito) ne 1">
      <xsl:message terminate="yes" select="'titolo o DOI della versione ' || $mc || ' (CITATION.cff) o indirizzo del sito (sitemap.xml) non trovati'"/>
    </xsl:if>
    <xsl:variable name="mesi" select="'gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'"/>
    <!-- MC-1: data della scheda Zenodo del DOI 10.5281/zenodo.22058563; il TEI depositato reca il 16 agosto 2026. -->
    <xsl:variable name="giorno" select="xs:date((map{'MC-1': '2026-08-22'}($mc), //publicationStmt/date/@when)[1])"/>
    <xsl:for-each select="$capitoli">
      <xsl:variable name="corpo" as="element()+">
        <xsl:call-template name="corpo">
          <!-- citazione di un paragrafo: si completa in p con il numero e l'ancora -->
          <xsl:with-param name="cita-inizio" tunnel="yes" select="normalize-space(//titleStmt/author/name[@type = 'religious']) || ', ' || $titolo
              || ', a cura di Luciano Longo, rilascio ' || $mc || ', ' || year-from-date($giorno) || ', '
              || (if (@type = 'preface') then 'proemio' else 'cap. ' || f:romano(@n)) || ', § '"/>
          <xsl:with-param name="cita-fine" tunnel="yes" select="'. DOI: ' || $doi || '. ' || $sito || f:pagina(.) || '#'"/>
        </xsl:call-template>
      </xsl:variable>
      <xsl:variable name="valori" select="map{
          'title': string-join(('III', @n), ', ') || '. ' || head,
          'radice': '../',
          'tipo': 'lettura',
          'nav-testo': 'page',
          'rilascio': 'Rilascio &lt;strong>' || $mc || '&lt;/strong> · ' || 'proemio e '[$capitoli/@type = 'preface']
              || 'capitoli ' || f:romano($capitoli[@n][1]/@n) || '–'
              || f:romano($capitoli[last()]/@n) || ' · ms. Palermo, Bibl. Comunale, 2 Qq E 29',
          'citazione': 'Longo, Luciano (a cura di), &lt;em>' || $titolo || ' (' || $mc || ')&lt;/em>, ' || day-from-date($giorno) || ' '
              || $mesi[month-from-date($giorno)] || ' ' || year-from-date($giorno) || '. DOI di versione: &lt;a href=&quot;https://doi.org/'
              || $doi || '&quot;>' || $doi || '&lt;/a>.',
          'versione': $mc,
          'body': serialize($corpo, map{'method': 'html', 'version': '5', 'indent': false()})}"/>
      <xsl:result-document href="{$uscita}{f:pagina(.)}" format="testo">
        <xsl:analyze-string select="$modello" regex="\$([a-z\-]+)\$">
          <xsl:matching-substring>
            <!-- Le voci di navigazione non correnti restano "false"; ogni altra variabile mancante è un errore. -->
            <!-- L'apostrofo tipografico si mette qui, una volta sola, per testo, note e schede. -->
            <xsl:value-of select="translate(($valori(regex-group(1)), 'false'[starts-with(regex-group(1), 'nav-')],
                error(xs:QName('f:variabile'), 'variabile senza valore: ' || regex-group(1)))[1], '''', '’')"/>
          </xsl:matching-substring>
          <xsl:non-matching-substring><xsl:value-of select="."/></xsl:non-matching-substring>
        </xsl:analyze-string>
      </xsl:result-document>
    </xsl:for-each>
  </xsl:template>

  <xsl:function name="f:romano" as="xs:string">
    <xsl:param name="n"/>
    <xsl:sequence select="format-integer(xs:integer($n), 'I')"/>
  </xsl:function>

  <xsl:template name="corpo">
    <xsl:variable name="cap" select="."/>
    <xsl:variable name="carte" select="((.//pb[. &lt;&lt; $cap/head] | preceding::pb)[last()] | .//pb)/@n"/>
    <nav class="indice" aria-label="Capitoli del rilascio">
      <xsl:for-each-group select="$tutti" group-adjacent="f:rilascio(.)">
        <p class="etichetta"><xsl:value-of select="current-grouping-key()"/> · capitoli</p>
        <ol>
          <xsl:for-each select="current-group()">
            <li><a href="../{f:pagina(.)}">
              <xsl:if test="f:pagina(.) = f:pagina($cap)"><xsl:attribute name="aria-current" select="'page'"/></xsl:if>
              <xsl:value-of select="if (@type = 'preface') then head else f:romano(@n)"/>
            </a></li>
          </xsl:for-each>
        </ol>
      </xsl:for-each-group>
    </nav>
    <article class="capitolo" data-vista="interpretativa">
      <p class="luogo">Libro III · <xsl:value-of select="if (count($carte) = 1) then 'c. ' || $carte else 'cc. ' || $carte[1] || '–' || $carte[last()]"/></p>
      <!-- intestazioni e titolo del libro stanno prima della sua prima divisione -->
      <xsl:apply-templates select="preceding-sibling::*[not(self::pb)][not(self::div) and not(preceding-sibling::div)][not($cap/preceding-sibling::div)]"/>
      <h1><xsl:apply-templates select="head/node()"/></h1>
      <xsl:apply-templates select="argument"/>
      <div class="comandi">
        <!-- senza JavaScript resta la sola vista interpretativa: i comandi li scopre lettura.js -->
        <div class="viste" role="group" aria-label="Livello di trascrizione" hidden="hidden">
          <button type="button" data-vista="interpretativa" aria-pressed="true">Interpretativa</button>
          <button type="button" data-vista="diplomatica" aria-pressed="false">Diplomatica</button>
          <button type="button" data-vista="fronte" aria-pressed="false">A fronte</button>
        </div>
        <ul class="legenda" aria-label="Legenda dei fenomeni">
          <li><span class="stato">stato mistico</span></li>
          <li><span class="variante">variante</span></li>
          <li><span class="citazione">citazione</span></li>
          <li><span class="aggiunta">aggiunta</span></li>
          <li><span class="integrazione">integrazione</span></li>
          <li><span class="lacuna">[.]</span> lacuna</li>
          <li class="int"><span class="segno"></span> testo cancellato</li>
          <li class="dip"><span class="cancellatura">cancellatura</span></li>
          <li><xsl:if test="not(.//lem//unclear[not(ancestor::del)])"><xsl:attribute name="class" select="'dip'"/></xsl:if><span class="incerta">lettura incerta</span></li>
          <li class="dip"><span class="ripasso">rivergatura</span></li>
        </ul>
        <p class="colonne" aria-hidden="true"><span>Diplomatica</span><span>Interpretativa</span></p>
      </div>
      <div class="testo">
        <xsl:apply-templates select="* except (head, argument, pb[. &lt;&lt; $cap/head])"/>
      </div>
      <xsl:if test=".//note">
        <section class="note" aria-labelledby="titolo-note">
          <h2 id="titolo-note">Note</h2>
          <ul>
            <xsl:for-each select=".//note">
              <li><a href="#{ancestor::p/@xml:id}">§ <xsl:value-of select="ancestor::p/@n"/></a><xsl:text> </xsl:text><xsl:apply-templates/></li>
            </xsl:for-each>
          </ul>
        </section>
      </xsl:if>
      <!-- capitoli vicini, anche attraverso i rilasci -->
      <xsl:variable name="posto" select="index-of($tutti ! f:pagina(.), f:pagina(.))"/>
      <xsl:variable name="prima" select="$tutti[position() = $posto - 1]"/>
      <xsl:variable name="dopo" select="$tutti[position() = $posto + 1]"/>
      <nav class="vicini" aria-label="Capitoli vicini">
        <xsl:if test="$prima"><a rel="prev" href="../{f:pagina($prima)}">← <xsl:value-of select="f:vicino($prima)"/></a></xsl:if>
        <xsl:if test="$dopo"><a rel="next" href="../{f:pagina($dopo)}"><xsl:value-of select="f:vicino($dopo)"/> →</a></xsl:if>
      </nav>
    </article>
    <aside class="pannello" aria-label="Fenomeno selezionato" hidden="hidden">
      <div class="riquadro" id="fenomeno" tabindex="-1"></div>
    </aside>
    <script src="../assets/lettura.js"></script>
  </xsl:template>

  <xsl:function name="f:vicino" as="xs:string">
    <xsl:param name="cap" as="element(div)"/>
    <xsl:sequence select="normalize-space($cap/head) || (' (' || f:rilascio($cap) || ')')[f:rilascio($cap) ne $mc]"/>
  </xsl:function>

  <!-- ===== struttura ===== -->
  <xsl:template match="div[@type = 'book']/head"><p class="argomento"><span class="lezione"><xsl:apply-templates/></span></p></xsl:template>
  <xsl:template match="fw[@type = 'header']" priority="1"><p class="intestazione"><span class="lezione"><xsl:apply-templates/></span></p></xsl:template>
  <xsl:template match="div[@type = 'section']"><xsl:apply-templates/></xsl:template>
  <xsl:template match="div[@type = 'section']/head"><h2><span class="lezione"><xsl:apply-templates/></span></h2></xsl:template>
  <xsl:template match="argument"><xsl:apply-templates/></xsl:template>
  <xsl:template match="argument/p"><p class="argomento"><span class="lezione"><xsl:apply-templates/></span></p></xsl:template>

  <xsl:template match="p">
    <xsl:param name="cita-inizio" tunnel="yes"/>
    <xsl:param name="cita-fine" tunnel="yes"/>
    <p id="{@xml:id}" data-cita="{$cita-inizio || @n || $cita-fine || @xml:id}">
      <a class="par" href="#{@xml:id}" aria-label="Paragrafo {@n}">§ <xsl:value-of select="@n"/></a>
      <span class="lezione">
      <xsl:apply-templates/>
      <xsl:for-each select=".//add[f:a-margine(.)]">
        <span class="aggiunta" data-place="{f:luogo(.)}" data-rinvio="{f:lettera(.)}">
          <xsl:choose>
            <!-- MC-1 (§§ 47 e 64): l'aggiunta sta in rdg e la lezione accolta in lem, quindi ogni vista ha la sua -->
            <xsl:when test="ancestor::rdg">
              <span class="int"><xsl:apply-templates select="ancestor::app[1]/lem/node()"/></span>
              <span class="dip"><xsl:apply-templates/></span>
            </xsl:when>
            <xsl:otherwise><xsl:apply-templates/></xsl:otherwise>
          </xsl:choose>
        </span>
      </xsl:for-each>
      </span>
    </p>
  </xsl:template>

  <!-- lettera del rinvio, progressiva nel paragrafo -->
  <xsl:function name="f:lettera" as="xs:string">
    <xsl:param name="add" as="element(add)"/>
    <xsl:sequence select="format-integer(count($add/ancestor::p[1]//add[f:a-margine(.)][. &lt;&lt; $add]) + 1, 'a')"/>
  </xsl:function>

  <xsl:template match="pb"><span class="carta" data-carta="{@n}"></span></xsl:template>
  <xsl:template match="fw"><span class="richiamo dip"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="note"/>
  <xsl:template match="lb">
    <xsl:if test="not(@break = 'no')"><xsl:text> </xsl:text></xsl:if>
    <br class="dip"/>
  </xsl:template>

  <!-- ===== due livelli ===== -->
  <xsl:template match="choice">
    <span class="int"><xsl:apply-templates select="(reg, corr, expan)/node()"/></span>
    <span class="dip"><xsl:apply-templates select="(orig, sic, abbr)/node()"/></span>
  </xsl:template>

  <!-- ===== apparato genetico =====
       Interpretativa: la lezione di lem. Diplomatica: ciò che sta sulla carta, cioè rdg con le sue correzioni,
       oppure lem quando è lem a portare l'aggiunta della campagna tarda. -->
  <xsl:template match="app">
    <xsl:variable name="interventi" select="descendant::add | descendant::del"/>
    <xsl:variable name="operazioni" select="'sostituzione'[current()//subst],
        'aggiunta'[current()//add[not(parent::subst)]], 'cancellatura'[current()//del[not(parent::subst)]]"/>
    <span class="variante" data-operazione="{string-join($operazioni, '; ')}"
        data-mano="{f:etichette($interventi/@hand ! substring-after(., '#'), $mani)}"
        data-luogo="{f:etichette($interventi ! f:luogo(.), $luoghi)}">
      <xsl:choose>
        <xsl:when test="lem//add">
          <span class="lem"><xsl:apply-templates select="lem/node()"/></span>
          <span class="rdg" hidden="hidden"><xsl:apply-templates select="rdg/node()"/></span>
        </xsl:when>
        <xsl:when test="rdg/add[f:a-margine(.)]">
          <xsl:if test="rdg/node() except rdg/add"><xsl:message terminate="yes" select="'aggiunta a margine che non occupa tutta rdg: § ' || ancestor::p/@n"/></xsl:if>
          <span class="lem"><xsl:apply-templates select="rdg/node()"/></span>
          <span class="rdg" hidden="hidden"><xsl:apply-templates select="rdg/node()"/></span>
        </xsl:when>
        <xsl:otherwise>
          <span class="lem int">
            <xsl:apply-templates select="lem/node()"/>
            <xsl:if test="not(lem/node())"><span class="segno" role="img" aria-label="testo cancellato"></span></xsl:if>
          </span>
          <span class="rdg dip"><xsl:apply-templates select="rdg/node()"/></span>
        </xsl:otherwise>
      </xsl:choose>
    </span>
  </xsl:template>
  <xsl:template match="subst"><xsl:apply-templates/></xsl:template>
  <xsl:template match="del"><span class="cancellatura"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="add"><span class="aggiunta" data-place="{@place}"><xsl:apply-templates/></span></xsl:template>
  <!-- senza data-place cornice.css la lascia nel rigo; il margine è detto in data-luogo della variante -->
  <xsl:template match="add[not(@place) or (matches(@place, '^(margin|top$|bottom$)') and f:una-parola(.))]" priority="1"><span class="aggiunta"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="add[f:a-margine(.)]" priority="2">
    <span class="rinvio" data-rinvio="{f:lettera(.)}" role="img" aria-label="aggiunta a margine {f:lettera(.)}, sotto il paragrafo"></span>
  </xsl:template>

  <!-- ===== guasti e fenomeni materiali ===== -->
  <xsl:template match="gap">
    <span class="lacuna">[<xsl:value-of select="if (@quantity and starts-with(@unit, 'char')) then string-join((1 to @quantity) ! '.') else '…'"/>]</span>
  </xsl:template>
  <xsl:template match="unclear"><span class="incerta"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="unclear[not(node())]" priority="1"><span class="lacuna illeggibile">[?]</span></xsl:template>
  <xsl:template match="supplied">
    <span class="integrazione" data-causa="{f:etichette(@reason, $cause)}" data-certezza="{f:etichette(@cert, $certezze)}"><xsl:apply-templates/></span>
  </xsl:template>
  <xsl:template match="retrace"><span class="ripasso"><xsl:apply-templates/></span></xsl:template>

  <!-- ===== stati mistici e citazioni ===== -->
  <xsl:template match="term"><span class="termine"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="term[@ref]" priority="1">
    <xsl:variable name="stato" select="substring-after(@ref, '#')"/>
    <span class="stato" data-stato="{$stato}" data-voce="{f:voce($stato)}" data-uri="{$base-skos || $stato}" data-pagina="../vocab/index.html?c={$stato}" data-definizione="{normalize-space(key('id', $stato)/catDesc)}"><xsl:apply-templates/></span>
  </xsl:template>

  <!-- ===== rinvii, nomi e parole latine fuori da quote (MC-1) ===== -->
  <xsl:template match="ref"><span class="riferimento"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="name"><span class="nome"><xsl:apply-templates/></span></xsl:template>
  <xsl:template match="foreign[@xml:lang = 'lat']"><i lang="la"><xsl:apply-templates/></i></xsl:template>

  <xsl:template match="cit"><xsl:apply-templates select="quote"/></xsl:template>
  <xsl:template match="quote">
    <xsl:variable name="bibl" select="parent::cit/bibl"/>
    <span class="citazione" lang="{if (@xml:lang = 'lat') then 'la' else @xml:lang}">
      <xsl:if test="$bibl">
        <xsl:attribute name="data-fonte" select="normalize-space($bibl) || ' (' || normalize-space(key('id', substring-after($bibl/@corresp, '#'))/title) || ')'"/>
      </xsl:if>
      <xsl:variable name="nota" select="parent::cit/following-sibling::node()[1][self::note[@type = 'source']]"/>
      <xsl:if test="$nota"><xsl:attribute name="data-nota" select="normalize-space($nota)"/></xsl:if>
      <xsl:apply-templates/>
    </span>
  </xsl:template>
</xsl:stylesheet>
