/* ============================================================
   Piattaforma web — logica condivisa
   - barra di navigazione
   - parser Markdown (sottoinsieme GFM) con risoluzione link
   - evidenziatore XML
   ============================================================ */
(function(){
"use strict";

/* ---------- Barra di navigazione ---------- */
const NAV = [
  {label:"Home", href:"index.html", key:"home"},
  {label:"Edizione", menu:[
    {label:"Testo dell'edizione (MC-1)", href:"../Micro-commits/MC-1/output/castello-anima-lettura.html"},
    {label:"Descrizione teiHeader (MC-1)", href:"../Micro-commits/MC-1/output/castello-anima-teiHeader.html"},
    {label:"Struttura del manoscritto (MC-1)", href:"../Micro-commits/MC-1/output/cartulazione/schema-carte.html"},
    {label:"Stati mistici (MC-1)", href:"../Micro-commits/MC-1/tool/viewer-stati-mistici.html"},
    {label:"Testo dell'edizione (MC-2)", href:"../Micro-commits/MC-2/output/castello-anima-lettura.html"},
    {label:"Descrizione teiHeader (MC-2)", href:"../Micro-commits/MC-2/output/castello-anima-teiHeader.html"},
    {label:"Struttura del manoscritto (MC-2)", href:"../Micro-commits/MC-2/output/cartulazione/schema-carte.html"},
    {label:"Stati mistici (MC-2)", href:"../Micro-commits/MC-2/tool/viewer-stati-mistici.html"},
    {label:"Stati mistici I–X (ricerca unificata)", href:"stati-mistici.html"},
    {label:"Vocabolario SKOS", href:"../vocab/"}
  ]},
  {label:"Modelli", menu:[
    {label:"Modello del teiHeader", href:"../tei-model/header/output/teiHeadermodel_viewer.html"},
    {label:"Modello del <text>", href:"../tei-model/text/output/textmodel_viewer.html"}
  ]},
  {label:"Documentazione", href:"docs.html", key:"docs"},
  {label:"Sorgenti TEI", href:"sources.html", key:"sources"}
];
function buildNav(active){
  const nav=document.createElement("nav"); nav.className="pnav";
  const brand=document.createElement("a"); brand.className="brand"; brand.href="index.html";
  brand.innerHTML='Il Castello dell’anima <span>· edizione digitale</span>';
  nav.appendChild(brand);
  const items=document.createElement("div"); items.className="pnav-items"; nav.appendChild(items);
  NAV.forEach(it=>{
    if(it.menu){
      const m=document.createElement("div"); m.className="menu";
      const btn=document.createElement("button"); btn.type="button"; btn.textContent=it.label;
      const drop=document.createElement("div"); drop.className="drop";
      it.menu.forEach(s=>{const a=document.createElement("a");a.href=s.href;a.textContent=s.label;drop.appendChild(a);});
      btn.addEventListener("click",e=>{e.stopPropagation();document.querySelectorAll(".pnav .menu.open").forEach(x=>{if(x!==m)x.classList.remove("open")});m.classList.toggle("open");});
      m.appendChild(btn); m.appendChild(drop); items.appendChild(m);
    } else {
      const a=document.createElement("a"); a.href=it.href; a.textContent=it.label;
      if(it.key===active) a.className="active";
      items.appendChild(a);
    }
  });
  document.addEventListener("click",()=>document.querySelectorAll(".pnav .menu.open").forEach(x=>x.classList.remove("open")));
  document.body.insertBefore(nav,document.body.firstChild);
}

/* ---------- utilità ---------- */
const esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
function dirname(p){const i=p.lastIndexOf("/");return i<0?"":p.slice(0,i);}
function resolvePath(base,rel){ // base=dir repo-relative, rel=link relativo → path repo-relative normalizzato
  if(/^([a-z]+:)?\/\//i.test(rel)||rel.startsWith("#")||rel.startsWith("mailto:")) return null; // esterno/anchor
  const parts=(base?base.split("/"):[]).concat(rel.split("/"));
  const out=[];
  for(const p of parts){ if(p===""||p===".")continue; if(p===".."){out.pop();} else out.push(p); }
  return out.join("/");
}

/* ---------- evidenziatore XML ---------- */
function highlightXML(x){ // x già HTML-escaped
  return x
    .replace(/(&lt;!--[\s\S]*?--&gt;)/g,'<span class="cm">$1</span>')
    .replace(/(&lt;\?[\s\S]*?\?&gt;)/g,'<span class="pi">$1</span>')
    .replace(/(&lt;\/?)([\w:.-]+)([\s\S]*?)(\/?&gt;)/g,(m,o,name,attrs,c)=>{
      const a=attrs.replace(/([\w:.-]+)=(&quot;.*?&quot;|&#39;.*?&#39;)/g,'<span class="at">$1</span>=<span class="vl">$2</span>');
      return '<span class="tg">'+o+name+'</span>'+a+'<span class="tg">'+c+'</span>';
    });
}

/* ---------- Markdown → HTML (sottoinsieme GFM) ---------- */
function inline(t,docDir){
  // codice inline prima di tutto
  const codes=[]; t=t.replace(/`([^`]+)`/g,(m,c)=>{codes.push(c);return ""+(codes.length-1)+"";});
  t=esc(t);
  // immagini ![alt](src)
  t=t.replace(/!\[([^\]]*)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g,(m,alt,src)=>{
    let s=src; const r=resolvePath(docDir,src); if(r!==null) s="../"+r;
    return '<img src="'+s+'" alt="'+alt+'">';
  });
  // link [testo](href)
  t=t.replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)/g,(m,txt,href)=>{
    let h=href, ext=/^([a-z]+:)?\/\//i.test(href)||href.startsWith("#")||href.startsWith("mailto:");
    if(!ext){
      const hash=href.indexOf("#"); const pure=hash<0?href:href.slice(0,hash); const frag=hash<0?"":href.slice(hash);
      const r=resolvePath(docDir,pure);
      if(r===null){h=href;}
      else if(/\.md$/i.test(pure)){h="docs.html?f="+encodeURIComponent(r)+frag;}
      else if(isDirLink(pure)){h=GH_TREE+r+frag; ext=true;} // Pages non elenca le cartelle: si aprono su GitHub
      else{h="../"+r+frag;}
    }
    const tgt=ext&&!h.startsWith("#")?' target="_blank" rel="noopener"':'';
    return '<a href="'+h+'"'+tgt+'>'+txt+'</a>';
  });
  // bold (anche con corsivo annidato), poi corsivo
  t=t.replace(/\*\*([\s\S]+?)\*\*/g,'<strong>$1</strong>')
     .replace(/\*([^*\n]+?)\*/g,'<em>$1</em>')
     .replace(/(^|[\s(>])_([^_\n]+?)_(?=[\s).,;:!?<]|$)/g,'$1<em>$2</em>');
  // ripristina codice inline
  t=t.replace(/(\d+)/g,(m,i)=>'<code>'+esc(codes[+i])+'</code>');
  return t;
}
const GH_TREE="https://github.com/luciano-longo77/castello-dell-anima-edizione/tree/main/";
// cartella = finisce con "/" o ultimo segmento senza estensione (GitHub reindirizza tree→blob per i file, es. LICENSE)
function isDirLink(p){const seg=p.split("/").pop(); return seg===""||seg==="."||seg===".."||seg.indexOf(".")<0;}
// id dei titoli come GitHub (github-slugger): testo reso, minuscole, via la punteggiatura, spazi → trattini
function slug(html){
  const txt=html.replace(/<[^>]*>/g,"").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,"&");
  return txt.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\p{Pc} -]/gu,"").replace(/ /g,"-");
}
function mdToHtml(src,docPath){
  const docDir=dirname(docPath||"");
  const seen={};
  src=src.replace(/\r\n?/g,"\n");
  const lines=src.split("\n"); let out=[]; let i=0;
  const isTableSep=s=>/^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$/.test(s);
  while(i<lines.length){
    let l=lines[i];
    // code fence
    const fence=l.match(/^\s{0,3}```\s*([\w-]*)\s*$/);
    if(fence){ i++; const buf=[]; while(i<lines.length&&!/^\s{0,3}```\s*$/.test(lines[i])){buf.push(lines[i]);i++;} i++;
      if(fence[1].toLowerCase()==="mermaid"){ out.push('<pre class="mermaid">'+esc(buf.join("\n"))+'</pre>'); continue; }
      out.push('<pre><code>'+esc(buf.join("\n"))+'</code></pre>'); continue; }
    // heading
    const h=l.match(/^(#{1,6})\s+(.*)$/);
    if(h){ const n=h[1].length, body=inline(h[2].trim(),docDir);
      const base=slug(inline(h[2].replace(/\s+#+\s*$/,"").trim(),docDir)), k=seen[base]||0; seen[base]=k+1;
      out.push('<h'+n+' id="'+esc(k?base+"-"+k:base)+'">'+body+'</h'+n+'>'); i++; continue; }
    // hr
    if(/^\s*([-*_])(\s*\1){2,}\s*$/.test(l)){ out.push('<hr>'); i++; continue; }
    // table (riga con | seguita da separatore)
    if(l.indexOf("|")>=0 && i+1<lines.length && isTableSep(lines[i+1])){
      const parseRow=r=>r.replace(/^\s*\|/,"").replace(/\|\s*$/,"").split("|").map(c=>c.trim());
      const head=parseRow(l); i+=2; const rows=[];
      while(i<lines.length && lines[i].indexOf("|")>=0 && lines[i].trim()!==""){rows.push(parseRow(lines[i]));i++;}
      let tb='<table><thead><tr>'+head.map(c=>'<th>'+inline(c,docDir)+'</th>').join("")+'</tr></thead><tbody>';
      rows.forEach(r=>{tb+='<tr>'+r.map(c=>'<td>'+inline(c,docDir)+'</td>').join("")+'</tr>';});
      out.push(tb+'</tbody></table>'); continue;
    }
    // blockquote
    if(/^\s*>\s?/.test(l)){ const buf=[]; while(i<lines.length&&/^\s*>\s?/.test(lines[i])){buf.push(lines[i].replace(/^\s*>\s?/,""));i++;}
      out.push('<blockquote>'+inline(buf.join(" ").trim(),docDir)+'</blockquote>'); continue; }
    // liste (con continuazione "lazy" su più righe)
    if(/^\s*([-*+]|\d+\.)\s+/.test(l)){
      const ordered=/^\s*\d+\.\s+/.test(l); const items=[];
      while(i<lines.length){
        const cur=lines[i];
        const ml=cur.match(/^\s*([-*+]|\d+\.)\s+(.*)$/);
        if(ml){ items.push(ml[2]); i++; continue; }
        if(cur.trim()==="") break;
        if(/^(#{1,6}\s|\s{0,3}```)/.test(cur)) break;
        if(items.length){ items[items.length-1]+=" "+cur.trim(); i++; } else break;
      }
      out.push('<'+(ordered?'ol':'ul')+'>'+items.map(x=>'<li>'+inline(x,docDir)+'</li>').join("")+'</'+(ordered?'ol':'ul')+'>'); continue;
    }
    // riga vuota
    if(l.trim()===""){ i++; continue; }
    // paragrafo (accumula fino a riga vuota o blocco)
    const buf=[l]; i++;
    while(i<lines.length && lines[i].trim()!=="" && !/^(#{1,6}\s|\s{0,3}```|\s*>|\s*([-*+]|\d+\.)\s)/.test(lines[i]) && !(lines[i].indexOf("|")>=0&&isTableSep(lines[i+1]||""))){buf.push(lines[i]);i++;}
    out.push('<p>'+inline(buf.join("\n").trim(),docDir)+'</p>');
  }
  return out.join("\n");
}

window.Platform={buildNav,mdToHtml,highlightXML,esc};
})();
