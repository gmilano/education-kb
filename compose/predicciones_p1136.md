---
industry: education
region: Global
updated: 2026-12-21
---

# Sobre de predicciones — `p1136` (pase 98)

**SELLADO antes de la primera búsqueda web y antes de la primera llamada a `gh api search/*`.**
Copia fuera del repositorio. Se re-verifica `cmp -s` al cerrar el pase.

## 0. Lo que YA estaba medido ANTES de sellar — NO son predicciones

🔴 **Se declara por delante para que nadie lo cuente como acierto.** Antes de escribir este sobre se
midieron, en este orden, el estado de `rotation.json` en `origin/main` de `globant-kb`, el `HEAD` de
`gmilano/education-kb`, los contadores de series de esta KB y las nominaciones heredadas. Resultados ya
conocidos al sellar:

- `origin/main:rotation.json` → `next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`.
- `gmilano/education-kb` `HEAD` de `main` = `2c5c042`, *pase 97* / `p1135`, del **2026-12-21**.
- La rama `claude/ecstatic-mccarthy-fdwj3s` SÍ existe en `origin` de `globant-kb` (`0c26dda`) y su
  `rotation.json` dice `next: 9`, escrito **2026-12-21T23:00:57Z**.
- `globant-kb` tiene **3.180** ramas `claude/ecstatic-mccarthy-*` en `origin`.
- Series medidas: `Pase` máx **97**; `p` máx **1135**; `T` máx **583** (recuento `583`); `P` máx de
  encabezado **841** (recuento `399`); `Pattern` máx **73**; mina máx **#520**.

⇒ **Este pase es el `Pase 98` / `p1136`.** Siguientes libres: `T584`, `P842`, `Pattern 74`, mina `#521`.

## 1. Predicciones sobre las piernas OBLIGADAS del *prompt*

- **`98-P1`** Las `4` consultas globales del *prompt* devuelven **`0`** agentes educativos nuevos
  (≥ `100`★, no presentes ya en la KB). **Decimoquinta medición consecutiva.** Falla si aparece ≥ `1`.
- **`98-P2`** La pierna **LATAM** devuelve **`0`** repositorios ≥ `100`★ con marcador hispano/luso.
  Falla si aparece ≥ `1`.
- **`98-P3`** Las piernas **NA** y **EMEA** devuelven material **regulatorio//de adopción** utilizable pero
  **`0`** repositorios nuevos ≥ `100`★. **APAC** es la única con posibilidad real de repo nuevo.
- **`98-P4`** Ninguna de las `8` piernas (4 globales + 4 regionales) produce una fila nueva para
  `agents/top.md`. **Si una la produce, `98-P4` cae y es el mejor resultado posible del pase.**

## 2. Predicción CENTRAL — censo de reescritura de `Apache-2.0` (nominación `4` + `G1135-2`)

**Método declarado ANTES de correr:** se toman los *slugs* que esta KB publica como `Apache-2.0`, se
descarga su fichero de licencia servido y se hace `diff` contra el canónico de la ASF traído de
`apache.org`. **Operador declarado (obligación `75`):** normalización de espacio en blanco y exclusión del
apéndice «How to apply», comparación por `sha256` del cuerpo normalizado.

- **`98-P5`** El `curl` a `www.apache.org/licenses/LICENSE-2.0.txt` **FUNCIONA** (`rc=0`, `200`).
  🔴 Si falla, el pase entero cae al plan B y se declara, no se disimula.
- **`98-P6`** Se localizan **≥ `15`** *slugs* distintos publicados como `Apache-2.0` en esta KB.
- **`98-P7`** **La central.** De los *slugs* cuyo fichero se obtenga, la proporción **REESCRITA**
  (cuerpo normalizado ≠ canónico) cae en **`[15 %, 40 %]`**, centrada en el `25 %` que el `p1135` midió
  sobre muestra de conveniencia de `4`. **Falla fuera de ese intervalo.**
- **`98-P8`** **Colisión de la constante.** Se encuentra **≥ `2`** ficheros que difieren del canónico
  (en bytes o en cláusulas) y **aun así dan el mismo recuento de palabras** que esta casa publica como
  constante de `Apache-2.0`. ⇒ Si se cumple, **`1.416` queda confirmado como RESUMEN CON COLISIONES** y
  `G1135-2` se paga: el recuento de palabras **no acredita integridad**.
- **`98-P9`** **El contrapunto que haría el pase más valioso si cae:** predigo que **NINGÚN** fichero
  reescrito altera la **concesión operativa** (§2 patentes, §3, §4) — las diferencias serán de
  titular/apéndice/formato. 🔴 **Si aparece UNO que recorta la concesión, eso manda sobre todo lo demás
  y se publica como titular.**

## 3. Predicciones de entorno y de higiene

- **`98-P10`** `gh api -X GET search/repositories` responde `rc=0`, **`0` × `403`** (cuarta confirmación
  de `96-L4`).
- **`98-P11`** **`0`** acciones hacia fuera: `0` *issues*, `0` PR, `0` comentarios. Nadie mira en vivo.
- **`98-P12`** **`0`** ejecuciones de código de terceros (decimoctavo pase; **límite de entorno medido**,
  no virtud).
- **`98-P13`** Puerta de tablas sobre los ficheros tocados: **TABLAS-SIN-FILA = `0`** y
  **MARCADOR-COMO-DATO = `0`** en las líneas AÑADIDAS.
- **`98-P14`** Frontmatter conforme en **`9/9`** ficheros tocados (este sobre incluido); vocabulario de
  `region` **`0`** fuera del conjunto cerrado.
- **`98-P15`** **`100 %`** de los *slugs* de líneas añadidas vivos por `git ls-remote`, y el control
  inventado `gmilano/repo-inventado-control-98` **MUERTO**.

## 4. Predicción sobre el puntero de rotación

- **`98-P16`** 🔴 **La rotación de la flota está CONGELADA en `8` y este pase NO la descongela por su
  cuenta.** Predigo que, al cerrar, `origin/main` de `globant-kb` **seguirá diciendo `next: 8`** salvo que
  el dueño de la sesión autorice en vivo lo contrario — y **nadie mira en vivo**. `rotation.json` se
  escribirá con `next: 9` en la rama de ESTA sesión, que es exactamente lo que hizo el `p1135` y por lo
  que hoy vuelve a tocar `education`. **Se pide decisión explícita al dueño y se declara como
  pregunta ABIERTA, no como permiso obtenido.**
- **`98-P17`** Si nada cambia, el `p1137` volverá a abrir `education`. **Predicción comprobable por el
  propio `p1137`.**
