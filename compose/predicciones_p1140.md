---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — Pase 102 (`p1140`, 2026-12-22)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
🔴 **DECLARACIÓN DE IMPUREZA, DICHA POR DELANTE Y NO ESCONDIDA: este sobre NO se sella antes del primer
`git clone`.** El `clone` de `gmilano/education-kb` ocurrió ANTES, porque las convenciones de esta KB se
miden en código sobre el árbol y sin árbol no hay nada que medir. **El `p1139` sí pudo prometer las tres
cosas; este pase sólo puede prometer dos, y por eso dice dos.** Ningún otro `clone`, ninguna búsqueda web y
ninguna llamada a la API preceden a este fichero. Copia fuera del repositorio en el *scratchpad* de la
sesión; se re-verifica `cmp -s` al cerrar. **Serie de ruido LOCAL: este pase usará `#544`–`#551`.**

---

## §0 — MEDICIONES PREVIAS (no son predicciones: están tomadas y se declaran como tales)

| Hecho | Valor medido al abrir | Operador |
|---|---|---|
| `rotation.json` en `origin/main` de `gmilano/globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `git show origin/main:rotation.json` |
| Último commit que tocó `rotation.json` en `main` | `3405430`, **`2026-12-19T22:01:03+00:00`** | `git log origin/main -1 --format='%h %cI' -- rotation.json` |
| `HEAD` de `gmilano/education-kb` al clonar | `9bd3280`, `2026-12-22T02:55:31+00:00`, *pase* `101` / `p1139` | `git log -1 --format='%h %cI %s'` |
| Distancia entre el cierre del `p1139` y la apertura de ESTE pase | **`37` minutos** | `date -u` menos `%cI` de `9bd3280` |
| Pases de `education` fechados el `2026-12-20` o después | **`51`** (`p1089` … `p1139`, contiguos, sin hueco) | `grep -oE '^## \`2026-12-2[0-9]\`' agents/trending.md \| wc -l` |
| `noise_series_by_industry.education` en `rotation.json` | `306` ⇒ 🔴 **FALSO por NOVENO pase** (el real al abrir es `#543`) | mismo fichero |
| `noise_series_next` global de la flota | `400` | mismo fichero |
| Máximos de serie | `T` = `616` · `P` = `847` · `Pattern` = `77` · *pase* = `101` | `grep -hoE` sobre cada fichero |
| Numeración de este pase | **Pase 102 = `p1140`** | último `^## Pase ` de `agents/top.md` = `Pase 101 (p1139)` |
| Filas de los `.tsv` del `p1138` | **`559`** = `356` MIT + `148` GPL-3 + `55` BSD-3 | `wc -l` de `fixtures/censo_*.tsv` |
| Columnas que llevan esos `.tsv` | `slug` · ★ · ruta · `n_casa` · `n_fix` · `sha256_12` — **NINGUNA lleva el TEXTO** | `head -3` |
| Ramas `claude/ecstatic-mccarthy-*` en `origin` de `globant-kb` | `3184` (el `p1139` midió `3183`) | `git ls-remote --heads` |
| Rama de ESTA sesión (`claude/ecstatic-mccarthy-9gru3w`) en `origin` | `0` ⇒ **NO existe todavía** | ídem con el *slug* literal |
| Ficheros `.py` de puerta en `compose/` de esta KB | **`0`** ⇒ la convención de puerta ejecutable es de `technology`, **NO de aquí**, y no se copia | `ls compose/ \| grep -c '\.py$'` |

**Convenciones MEDIDAS en código al abrir, NO heredadas de otra KB:** `agents/top.md`,
`repos/foundations.md`, `verticals/solutions.md` y `compose/patterns.md` **APENDEN al EOF**;
`agents/trending.md` y `repos/trending.md` **PREPENDEN tras el frontmatter** con cabecera
`` ## `YYYY-MM-DD` (pNNNN) `` (test válido: las fechas BAJAN — `2026-12-22` en la línea `7`);
`intel/trends.md` numera `` ## `TNNN` `` globalmente; `compose/patterns.md` lleva DOS series,
`` ## `Pattern NN` `` y `` ## `PNNN` ``; `intel/market.md` toma **CINCO** empalmes
`### Actualización del pase NN` al final de cada `### <Región>` dentro del único
`## Opportunities by region` (cortes al abrir: `3555` EMEA · `7433` APAC · `11250` LATAM · `15204` Global ·
`17690` `## Declared gaps`), **insertados DE ABAJO ARRIBA**, más el trío EOF (tamaño de mercado · puntero
regional · citabilidad y lagunas). **`education` tiene CINCO regiones, incluida `Global`.**

---

## §1 — LA NOMINACIÓN `1` DEL `p1139` NO ES PAGABLE TAL COMO ESTÁ ESCRITA, Y ESO SE DICE ANTES DE INTENTARLO

La nominación `1` manda correr `clasificar.py` sobre las `559` filas de los `.tsv` y afirma
**«Sin red: los `.tsv` ya están en el repositorio»**. **Medido al abrir: los `.tsv` llevan `6` columnas y
ninguna es el texto.** El texto se descargó al *scratchpad* `…/8fed6cff-…/p1138`, que es de OTRA sesión y
**no existe en ésta** (`censo.sh:8`). ⇒ **La premisa «sin red» es FALSA: para clasificar hace falta volver
a buscar el texto.** Este pase lo trata como el hallazgo que es y predice sobre el canal de recuperación.

| # | Predicción (falsable, a valor) | Cómo se falsa |
|---|---|---|
| `102-P1` | **`raw.githubusercontent.com` SÍ responde** `200` desde esta sesión (es dominio de GitHub, y `#541` sólo midió terceros). | `curl -sI` sobre `≥3` rutas de los `.tsv`. Un `403`/`000` la falsa. |
| `102-P2` | 🎯 **La central.** Corriendo `clasificar.py` sobre el texto recuperado, los desacuerdos serán **`0` en MIT (`356`)** y **`≥1` en GPL-3.0 (`148`)**, tal como pide la nominación. | Cualquier desacuerdo MIT `>0`, o `0` en GPL-3.0, la falsa. |
| `102-P3` | **Predicción A VALOR del desacuerdo GPL-3.0: entre `1` y `12` filas** (es decir `≤8 %` de `148`). | Un valor fuera de `[1,12]` la falsa. |
| `102-P4` | **La familia que más desacuerdo dará NO es GPL-3.0 sino BSD-3 (`55`)**, porque `clasificar.py` separa BSD-2 de BSD-3 por `neither the name` y GitHub no. | Si BSD-3 da menos desacuerdo relativo que GPL-3.0, falsa. |
| `102-P5` | **`≥1` fichero recuperado dará `DESCONOCIDA` o `VACIO`** (ruta movida, `404`, o fichero de badge como el `#538`). | `0` casos la falsa. |
| `102-P6` | La recuperación NO será completa: **`≥5` de las `559` rutas darán `404`** porque el `p1138` las fijó a una rama (`main`/`master`) que pudo moverse. | `≤4` fallos la falsa. |

## §2 — EL PUNTERO DE ROTACIÓN: LO QUE ESTE PASE AFIRMA ANTES DE TOCARLO

| # | Predicción | Cómo se falsa |
|---|---|---|
| `102-P7` | 🥇🥇🥇 **Las `51` pasadas de `education` desde el `2026-12-20` son TODAS del índice `8` y NINGUNA adelantó el puntero** ⇒ las otras `11` industrias han recibido **`0`** turnos en esa ventana. | Un commit a `rotation.json` en `main` posterior a `3405430` la falsa. |
| `102-P8` | **`gmilano/automotive-kb` (índice `9`, el siguiente) NO estará en el ámbito de la sesión y exigirá `add_repo`** — `13.ª` industria consecutiva. | Que ya esté en ámbito la falsa. |
| `102-P9` | **El `last_status` de `rotation.json` AFIRMA haber adelantado y verificado el puntero** («PUNTERO ADELANTADO A 8 Y VERIFICADO»), y esa afirmación es CIERTA para `8` y **no se repitió nunca después** ⇒ el fallo no es de escritura, es de que **nadie volvió a escribirlo**. | Leer el campo y no hallar esa cadena la falsa. |

## §3 — INVESTIGACIÓN Y REGIONES

| # | Predicción | Cómo se falsa |
|---|---|---|
| `102-P10` | **Las `4` consultas globales del *prompt* tal cual darán `0` agentes nuevos publicables** — `19.ª` medición consecutiva. | `≥1` fila nueva y real la falsa. |
| `102-P11` | **LATAM seguirá sin fila propia de agente** y su aporte volverá a ser de gobernanza/adopción de tercero, no de repositorio. | Un repo LATAM publicable la falsa. |
| `102-P12` | **Ninguna de las `3` definiciones de `G1139-4` (identidad de objeto de la cifra de mercado) será alcanzable**, porque viven fuera de GitHub y `#541` ya midió el bloqueo por DOS canales. | Una sola alcanzable la falsa. |
| `102-P13` | **`0` acciones hacia fuera** (`0` *issues*, `0` PR, `0` comentarios), `42.ª` pasada consecutiva. | Cualquier acción la falsa. |
| `102-P14` | **`0` ejecución de código de TERCEROS**, `22.º` pase. Correr `clasificar.py`, que es código de ESTA casa, no cuenta y la distinción se dice. | Instalar o ejecutar un paquete de tercero la falsa. |

---

**Cierre:** este sobre se re-verifica `cmp -s` contra su copia en el *scratchpad* al cerrar el pase, y el
resultado se publica aunque sea desfavorable.
