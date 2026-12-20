---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1097` (pase 59)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y **no** heredadas de la nota
  de `rotation.json`: `grep -nE '^## '` sobre los ocho ficheros vivos dio `agents/trending.md`
  (`p1096` en la línea 7) y `repos/trending.md` (`p1096` en la línea 7) con **PASES
  DESCENDENTES ⇒ PREPONEN**; `agents/top.md` (`## Pase 58 (p1096)` en 4127),
  `repos/foundations.md` (4107), `verticals/solutions.md` (2747) **ASCENDENTES ⇒ APILAN AL
  FINAL**. `intel/market.md`: **UN** solo `## Opportunities by region` (línea 400) con **CINCO**
  bloques — North America `413`, EMEA `2330`, APAC `4899`, LATAM `7423`, **`Global` `9894`**.
  Último encabezado `## §281`, último `## T318`, última receta `P690` (bloque
  `## Recetas P687–P690`), último sobre `compose/predicciones_p1096.md`.
  ⇒ **Este pase es `p1097` / `## Pase 59`, series siguientes: `§282`, `T319`, `P691`.**
- (b) El **PUNTERO** de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`).
- (c) El texto de las **cuatro nominaciones** de `p1096` y las lagunas `G1096-1`–`G1096-11`.
- (d) El **código heredado** que la nominación `#2` manda reparar:
  `compose/code/p1096-controller-axis/{gate.py,test_gate.py,README.md,snapshot.p1095.json,snapshot.p1096.json}`.
- (e) **Un recuento propio sobre el snapshot heredado** (`python3 -I`, sin red): 17 filas,
  `coincidencia` `14/17 = 82,4 %`, `techo_estructural` `16/17`,
  `campus_wired` `LATAM 5/12`, `FRANCIA 0/5`.

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ningún
repositorio del objeto de estudio se ha clonado.**

## 🔴 Hallazgo PRE-SELLADO (medido, no predicho): `G1096-2` se confirma por el ESQUEMA, no por una fila

`p1096` dejó escrito que `snapshot.p1096.json` **hereda** el defecto de `snapshot.p1095.json`
(guardar la conclusión y no la prueba). **Medido sobre el propio fichero antes de sellar: el
defecto no afecta a «una fila de 17», afecta a LAS 17, y se ve en el esquema.**

Los campos de cada fila son exactamente `['slug', 'p1095', 'p1096', 'coincide']`. **No existe
ningún campo `hosts`, ni `literales`, ni `decisivos`, ni `n_ficheros`.** El *snapshot* de `p1096`
no guarda **ninguna** entrada del clasificador: guarda **dos veredictos y su comparación**.

⇒ 📌 **Corrección pre-sellada de `G1096-2`: no es que «una de sus 17 filas sea irreproducible»;
es que NINGUNA de las 17 es reproducible desde el *snapshot* de `p1096`, porque el fichero no
contiene entrada alguna que re-clasificar.** Lo que `p1095` guardaba (literales decisivos) era
**más** que lo que guarda `p1096`. Esto se declara **antes** de medir nada y **no** se reclama
como predicción.

## Bloque 1 — El censo hindi (nominación `#1`). **CLASE: EXPLORACIÓN** ⇒ obligación 82: intervalo ANCHO y SIN estimación puntual

**Lengua elegida: HINDI**, no alemán, y la razón se sella: el alemán se escribe en alfabeto
latino, así que en alemán **no existe** la distinción «escritura nativa frente a transliteración»
que la nominación manda poner a prueba. El hindi la tiene en estado puro (devanagari frente a
romanización), y además permite el control de `58-L3` (lenguas prestatarias).

**Tokens declarados ANTES, por clase y EN EL ORDEN en que se medirán:**

| orden | clase | *tokens* | n |
|---|---|---|---|
| **1.º** | **B — escritura nativa (devanagari)** | `शिक्षा`, `विद्यालय`, `छात्र`, `पाठशाला` | **4** |
| **2.º** | **A — nombre de producto / acrónimo institucional** | `diksha`, `swayam`, `epathshala`, `udise` | **4** |
| **3.º** | **C — transliteración latina** | `vidyalaya`, `shiksha`, `pathshala` | **3** |

- **`59-P1a` — ¿se repite el orden `B > A`? SELLO QUE NO, Y QUE ERA PROPIO DEL ÁRABE.**
  Mecanismo sellado: el árabe **no tiene competidor latino** —el software educativo árabe se
  nombra en árabe— mientras que el hindi se romaniza de forma sistemática en metadatos de código,
  porque `slug`, identificadores y nombres de paquete empujan a ASCII. Por tanto espero el
  devanagari **escaso en metadatos** y la Clase A por delante.
  ⚠️ **Intervalo ANCHO, sin estimación puntual** (artefactos educativos licenciados y **no**
  contaminados): **Clase B en `[0, 6]`**, **Clase A en `[2, 20]`**.
  🔵 Resultado admisible que **NO** reclamaré como acierto: que `B > A` se repita por un margen
  de **1 sola** unidad — eso sería ruido, no reproducción.
- **`59-P1b` — `diksha` es el *token* de mayor rendimiento de las dos clases A y C juntas.**
  Es la plataforma nacional india (`Sunbird`/DIKSHA) y es palabra poco común fuera del dominio.
  Intervalo ANCHO: **`[50, 1500]` repositorios**.
- **`59-P1c` — `58-L3` APLICADO: enumero las LENGUAS PRESTATARIAS ANTES de atribuir región.**
  `vidyalaya`, `shiksha`, `pathshala` y `guru` son **sánscrito**, y por tanto compartidos con
  **nepalí, maratí, bengalí, guyaratí** y —vía préstamo histórico— **indonesio, malayo, cingalés y
  tailandés**. 🔴 **Sello que `guru` está tan contaminado que NO lo uso como *token* de censo**
  (en indonesio y malayo significa «maestro», y `p1094` ya desvió un censo entero a Indonesia).
  **Predicción: al menos 1 de los 3 *tokens* de Clase C devuelve mayoría NO india**, y la
  atribución a India exigirá evidencia distinta del *token*.
- **`59-P1d` — al menos 1 de los 4 *tokens* devanagari devuelve `< 10` repositorios**, y se
  publicará como cero/casi-cero **de instrumento declarado**, no como ausencia del mundo.
- **`59-P1e` — cobertura de licencia del estrato hindi, SIN DIRECCIÓN SELLADA** (hay precedentes
  opuestos: `0,0–7,5 %` en árabe frente a `15,3 %` en indonesio). Intervalo ANCHO: **`[0 %, 45 %]`**,
  y **medida por BYTES** en los que se clonen, no por `search/repositories`.

## Bloque 2 — Pagar `G1096-2` (nominación `#2`). **CLASE: RE-MEDICIÓN** ⇒ estimación puntual admisible

- **`59-P2a`** — re-clonadas las 17 y guardada la **ENTRADA COMPLETA**, la coincidencia
  `p1095`-vs-`p1096` se reproduce **`14/17`**, intervalo `13`–`15`. **Estimación puntual
  admisible por ser re-medición.**
- **`59-P2b`** — el techo estructural `16/17` **se confirma**: `enem-extractor` y `mcp-pronotes`
  siguen degenerando por `decisivos=[]` con `n_hosts=1`.
- **`59-P2c`** — **al menos 1 de las 17 ya no clona** (repositorio borrado, renombrado o privado)
  ⇒ la re-medición será sobre `≤ 17` y **el denominador se publicará tal cual**, sin rellenar.
  Intervalo: **`0` o `1`** caídas; si son `≥ 2` lo declararé como fallo.

## Bloque 3 — Proceso (**RE-MEDICIÓN**, alta confianza)

- **`59-P3a`** — **0 terceros ejecutados** (21.º pase). Clonar y leer sí; ejecutar no.
- **`59-P3b`** — **ninguna cifra de mercado o legal contra documento primario** (46.º pase); todas
  marcadas **NO CITABLE**.
- **`59-P3c`** — hará falta **`add_repo`** para `gmilano/education-kb` (14.ª industria consecutiva).
- **`59-P3d`** — **0 *issues*, 0 PR, 0 comentarios** (17.º pase): nadie mira esta ejecución en vivo
  ⇒ declarado y no hecho.
- **`59-P3e`** — **`education-kb` se empuja a su `main`** (es su rama por defecto y los 58 pases
  anteriores lo hicieron así), y **`globant-kb` se empuja a la rama de sesión
  `claude/ecstatic-mccarthy-0m1d6j`, NO a `main`**. 🔴 **El pase 62 de `technology` empujó
  `rotation.json` a `origin/main` como desviación declarada y pidió que el pase siguiente
  solicitara permiso explícito al dueño. NO HAY NADIE EN VIVO A QUIEN PEDÍRSELO ⇒ NO SE REPITE LA
  DESVIACIÓN.**
- **`59-P3f`** — la serie de ruido compartida (`noise_series_next` = `400`) **no se toca**: los
  pases `p1093`–`p1096` tampoco la usaron, y se declarará en vez de inventar números.

## Lo que este sobre NO predice, y se dice

No predice el contenido de `intel/trends.md` ni de `intel/market.md` por región: ese material sale
de búsqueda web, y sellar titulares de prensa sería sellar lo que ya se sabe. **Tampoco predice
nada sobre alemán, hindi fuera de los 11 *tokens* listados, ni sobre `G1096-3` (los 386 *slugs*
árabes sin verificar por bytes), que este pase NO va a pagar.**
