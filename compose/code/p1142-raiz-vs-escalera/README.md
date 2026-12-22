---
industry: education
region: Global
updated: 2026-12-22
---

# `p1142` / pase 104 — El árbol de raíz contra la escalera de 15 nombres

Cierra `G1141-5` y descompone `SIN-FICHERO` por CAUSA, no por síntoma.

| Guion | Qué hace | Cómo se corre |
|---|---|---|
| `sondear_raiz.sh` | `git clone --depth 1 --filter=blob:none --no-checkout` de los `16` repos de `fixtures/slugs16.txt` y `git ls-tree --name-only HEAD`. **Sólo lista NOMBRES; no ejecuta nada del árbol clonado.** | `bash sondear_raiz.sh` → `fixtures/raiz.tsv` |
| `reprobe.sh` | MISMA escalera de `15` nombres y MISMOS `278` *slugs* que el `p1141`, pero con `xargs -P 3` en vez de `-P 10` y un reintento por nombre. **Es un control del CANAL, no una medición del mundo.** | `bash reprobe.sh` → `fixtures/reprobe.tsv` |

`fixtures/canal.tsv` compara `HEAD` contra la rama por defecto sobre el nombre exacto hallado en el árbol:
los `10` dan `200` por los dos caminos, de modo que **ni el nombre ni la referencia explican el `404` del
`p1141`**.

`fixtures/afirmadas_5ficheros.tsv` es la nominación `2`: el extractor del `p1141`
(`../p1141-recenso-afirmadas/extraer_afirmadas.py`) corrido sobre los CINCO ficheros que nunca se habían
agrupado.

🔴 **Defecto propio declarado:** la primera detección de nombres de licencia de este pase anclaba
`^(LICEN|COPY|…)` y **perdió `MIT-LICENSE`** en `DFE-Digital/dfe-analytics`. Se re-corrió por SUBCADENA
insensible a mayúsculas. El fallo está en el historial del pase y no se borra.
