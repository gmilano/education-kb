---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1099` (pase 61)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y **no** heredadas de la
  nota de `rotation.json` ni de la nota de cierre de `p1098`: `grep -n '^## '` sobre los ocho
  ficheros vivos da `agents/trending.md` y `repos/trending.md` con `p1098` **en la línea 7** y los
  pases **DESCENDIENDO ⇒ PREPONEN**; `agents/top.md` (`## Pase 60 (p1098)` en 4280),
  `repos/foundations.md` (4227), `verticals/solutions.md` (2818), `intel/trends.md`
  (`## §283` el último ENCABEZADO) y `compose/patterns.md` (`## Recetas P695–P698`, 9597)
  **ASCENDENTES ⇒ APILAN AL FINAL**. `intel/market.md`: **UN** solo `## Opportunities by region`
  (línea 400) con **CINCO** bloques — North America `413`, EMEA `2385`, APAC `5024`,
  LATAM `7605`, **`Global` `10145`**.
  ⇒ **Este pase es `p1099` / `## Pase 61`, series siguientes: `§284`, `T331`, `P699`.**
- (b) El **PUNTERO** de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`),
  verificado contra `origin/main` (`34054303`, `next: 8`, `last_industry: technology`).
  🔴 **Y medido además un hecho que NINGÚN pase anterior anotó: ver el hallazgo pre-sellado 2.**
- (c) El texto de las **cuatro nominaciones** de `p1098` y las lagunas `G1098-1`–`G1098-12`.
- (d) El **código heredado**: `compose/code/p1095-portability-vs-hostcount/gate.py` (del que se
  lee `classify_portability` LETRA A LETRA), `p1096-controller-axis/`, `p1097-hindi-script-census/`
  y `p1098-german-umlaut-fold/`.
- (e) **Recuentos propios sobre el *snapshot* heredado** (`python3 -I`, sin red):
  `snapshot17.p1098.json` lleva `17` filas con `13` campos, de las que `12` son LATAM y `5`
  francesas; el reparto `p1095_snapshot` de las 12 LATAM reproduce **`CAMPUS_WIRED` 5 ·
  `NATIONAL_ENDPOINT` 2 · `AUTHOR_API` 2 · `NO_HOST` 2 · `VENDOR_TOOLING` 1 = 5/12 = 41,7 %**.

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ningún
repositorio del objeto de estudio se ha clonado.**

## 🔴 Hallazgo PRE-SELLADO 1 (medido y DEMOSTRADO, no predicho): el remedio que pide la nominación `#1` NO PUEDE mover el `41,7 %`, y se sabe sin ejecutarlo

`G1098-2` pide re-medir el `41,7 %` con «un clasificador que **cuente** (`campus_prod /
total_decisivos`) en vez de umbralizar». **Medido antes de sellar sobre la entrada de ese mismo
`41,7 %` (el operador de `p1095`, campo `decisivos_snapshot`):**

| `|decisivos_snapshot|` | filas LATAM | ¿puede una razón diferir de una existencia? |
|---|---|---|
| `0` | 3 | 🔴 **NO** — ambas reglas devuelven la clase de vacío |
| `1` | 7 | 🔴 **NO** — `1/1 = 100 %` supera CUALQUIER umbral en `(0,1]` |
| `≥2` | 2 | 🟢 sí, en principio |

⇒ **10 de las 12 filas son INMUNES por aritmética, no por el mundo: sobre un conjunto de talla
`≤1`, «¿existe algún `campus_prod`?» y «¿qué fracción son `campus_prod`?» son LA MISMA FUNCIÓN.**
Y las 2 filas que podrían moverse están **CLAVADAS** por su contenido, leído antes de sellar:
`blasestevez/unlam-mcp` tiene `3/3` decisivos de campus (`miel` · `intraconsulta` · `alumno2`,
todos `.unlam.edu.ar`) ⇒ razón `1,00`, no se mueve bajo ningún umbral; `EduardoMilani8/mcp-enem`
tiene `2` decisivos y **ninguno** de campus (es `AUTHOR_API`) ⇒ no puede entrar en `CAMPUS_WIRED`
contando.

📌 **La nominación `#1` está MAL ESPECIFICADA, y el error no es suyo: es de `T330`.** `T330`
demostró que `classify_portability` satura **bajo el operador de inventario completo de `p1098`**
(`CAMPUS_WIRED` 15/17) y de ahí se dedujo una deuda contra una cifra que se midió **bajo OTRO
operador**. Es exactamente la confusión de pares que `G1098-1` prohíbe hacer en la dirección
contraria.

## 🔴 Hallazgo PRE-SELLADO 2 (medido, no predicho): `education` lleva SEIS pases en el mismo día porque el puntero de la flota NO AVANZA, y este pase es el sexto

Medido sobre los dos clones, antes de cualquier búsqueda:

| evidencia | valor |
|---|---|
| Pases de `education` fechados `2026-12-20` | **`p1094` (56) · `p1095` (57) · `p1096` (58) · `p1097` (59) · `p1098` (60)** = **CINCO**, y éste es el **SEXTO** |
| `HEAD` de `education-kb` | `1827f8d`, **`2026-12-20 10:09:07 +0000`** — 23 min antes de abrirse este pase |
| `rotation.json` en `origin/main` de `globant-kb` | **`next: 8`** (⇒ `education`), `last_industry: technology`, `last_updated: 2026-12-19` |
| Último *commit* de `rotation.json` | `3405430` «processed **technology** (pase 62), next is education» |
| *Commits* de `rotation.json` hechos por un pase de `education` | **CERO** |

⇒ 📌 **El puntero es CORRECTO y lo que falla es el paso 5: ningún pase de `education` ha escrito
nunca el puntero.** Las cinco pasadas de hoy no son cinco industrias: son `education` seis veces,
mientras `automotive` (índice 9) espera. **Causa medida, no supuesta:** la política de rama de
estas sesiones prohíbe empujar a `main` sin permiso, y `main` es justo el *ref* que lee la flota.

## Predicciones

**Obligación 83 — cada predicción lleva UNA sola condición de fallo, declarada antes de medir.**

### `61-P1` (central, nominación `#1`) — el `41,7 %` SOBREVIVE, y sobrevive por demostración

Un clasificador que cuente (`razón = |campus_prod| / |decisivos clasificables|`, veredicto
`CAMPUS_WIRED` si `razón ≥ u`) aplicado al **par comparable** (las 12 filas LATAM, operador de
`p1095`) devuelve **`5/12` = `41,7 %` EXACTO para TODO umbral `u ∈ (0, 1]`**.

- 🔴 **Condición ÚNICA de fallo:** que exista **algún** `u ∈ (0,1]` para el que el recuento
  `CAMPUS_WIRED` del par comparable **no** sea `5/12`.
- **Número que me hace perder:** cualquier recuento `≠ 5`.

### `61-P2` — el mismo clasificador SÍ muerde bajo el operador de `p1098`, y cae por debajo de la mitad

Sobre las mismas 12 filas pero con el operador de inventario completo (`decisivos_mios`), el
clasificador que cuenta con `u = 0,5` devuelve **`≤ 2` de 12** `CAMPUS_WIRED`.

- 🔴 **Condición ÚNICA de fallo:** `≥ 3` filas `CAMPUS_WIRED` con `u = 0,5` bajo `decisivos_mios`.
- **Razón declarada:** bajo ese operador los decisivos son 6-13 por fila y están contaminados de
  `vendor` (`img.shields.io`, `lobehub.com`) y de falsos positivos sintácticos (`c.id`, `p.id`,
  `t.id`, `m.id`, `archivo.name`, `ruta.name` — expresiones de código, no anfitriones), de modo
  que los 1-3 anfitriones de campus reales quedan en minoría.

### `61-P3` — la conclusión que se queda, si `P1` y `P2` salen a la vez

Si `61-P1` y `61-P2` aciertan **ambas**, entonces «umbral *vs* recuento» **no es una propiedad de
la REGLA DE DECISIÓN sino del OPERADOR que la alimenta**, y la deuda `G1098-2` queda **cerrada
por mal planteada** y **re-abierta como deuda contra el extractor**.

- 🔴 **Condición ÚNICA de fallo:** que los dos operadores devuelvan el **mismo** recuento
  `CAMPUS_WIRED` (en cuyo caso el operador no es la variable).

### `61-P4` (nominación `#2`) — las permisivas alemanas abiertas por bytes: predigo **CERO** cambios de veredicto

`60-P3a` predijo `1-6` cambios sobre las hindi y midió `0`. La nominación `#2` pide que, si vuelvo
a predecir «no es cero», diga por qué el alemán sería distinto del hindi. **No lo predigo: predigo
`0`, y digo POR QUÉ NO puede ser distinto.** El campo de licencia de `search/repositories` no es
una opinión de GitHub sobre el idioma del repo: es la salida de `licensee` corriendo sobre el
FICHERO. La lengua del `README` no entra en esa detección. ⇒ **Donde el campo SPDX viene NO vacío,
abrir por bytes confirma; la lengua es irrelevante por construcción del instrumento.**

- 🔴 **Condición ÚNICA de fallo:** `≥1` cambio de veredicto entre las abiertas con campo SPDX
  **no** vacío.
- ⚠️ **Lo que NO predigo:** las de campo SPDX **vacío** o `NOASSERTION` (ahí `62-L4` de
  `technology` dice «ábrelo», y `G1098-5` ya señala `python-webuntis` a 83★).

### `61-P5` (nominación `#3`) — qué forma predice `T327` sin plataforma dominante

`T327` deriva la forma del ecosistema de la CLASE de plataforma. Declaro antes de medir: **sin
plataforma dominante, `T327` predice que NO aparece capa de clientes agrupada** — ni el cúmulo
alemán de clientes de WebUntis/IServ (64 de 119) ni el árabe de extensiones — **sino repos de
DATO y de extracción dispersos, sin un *token* de producto que concentre el censo.**

- 🔴 **Condición ÚNICA de fallo:** encontrar en el país sin plataforma dominante un **cúmulo de
  capa de clientes de un solo producto que supere el 30 %** de las filas del estrato.

### `61-P6` (mercado y regiones, de la búsqueda que aún no se ha lanzado)

Predigo que la búsqueda de mercado `2026` devolverá, otra vez, **cifras de tercero mutuamente
incompatibles a horizonte largo y compatibles a año en curso** (es lo que `p1098` midió y lo que
`62-L5` de `technology` generaliza), y que **LATAM seguirá sin fuente primaria**.

- 🔴 **Condición ÚNICA de fallo:** que aparezca **una** fuente primaria (regulador, ministerio u
  organismo estadístico) **verificable desde esta sesión** con cifra de mercado edtech `2026`.

### `61-P7` — y la que me puede salir cara

Predigo que **`agents/top.md` NO gana ninguna fila de agente nuevo verificable por bytes en este
pase** (la capa agéntica de `education` lleva cuatro censos dando capas de clientes y extensiones,
no agentes).

- 🔴 **Condición ÚNICA de fallo:** `≥1` agente nuevo, con repo vivo y licencia leída por bytes,
  que entre en `agents/top.md` en este pase.
