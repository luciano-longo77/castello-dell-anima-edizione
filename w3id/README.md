# w3id — URI permanenti per il vocabolario SKOS dell'edizione

Il vocabolario degli **stati-mistici** di questa edizione usa la base URI
**`https://w3id.org/castello-edizione-vocab/`**. w3id.org fornisce un redirect permanente
indipendente dall'host reale (GitHub Pages, Zenodo, un dominio proprio…): gli URI dei
concetti restano stabili anche se cambia dove il `.ttl` è pubblicato.

## Passi

1. **Pubblica il `.ttl`** (host immediato): abilita **GitHub Pages** (Settings → Pages →
   deploy da `main`). Il file sarà a
   `https://luciano-longo77.github.io/castello-dell-anima-edizione/vocab/castello-edizione-vocab.ttl`.
2. **Registrazione su w3id** (persistenza): la PR a [`perma-id/w3id.org`](https://github.com/perma-id/w3id.org),
   con la cartella `castello-edizione-vocab/` e il file `.htaccess`, è stata accettata;
   `https://w3id.org/castello-edizione-vocab/…` reindirizza all'host Pages e gli URI sono dereferenziabili.

## Allineamento col gemello TEI-IA

Le corrispondenze SKOS fra questo vocabolario e quello del repo `castello-anima-TEI-IA`
(`https://w3id.org/castello-anima-vocab/`) sono in
[`vocab/alignments-castello-anima-edizione.ttl`](https://github.com/luciano-longo77/castello-anima-TEI-IA/blob/main/vocab/alignments-castello-anima-edizione.ttl)
di quel repo: 4 `closeMatch`, 2 `narrowMatch`, 4 `relatedMatch`.

## Nota tecnica

Il redirect è **`303 See Other`**, come richiede il Linked Data canonico (distingue il *concetto*
dal *documento* che lo descrive). Il `.ttl` è generato con la base `w3id` all'interno.
