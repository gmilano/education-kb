---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1098` (pase 60)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y **no** heredadas de la
  nota de `rotation.json`: `grep -n '^## '` sobre los ocho ficheros vivos dio
  `agents/trending.md` y `repos/trending.md` con `p1097` **en la línea 7** y los pases
  **DESCENDIENDO ⇒ PREPONEN**; `agents/top.md` (`## Pase 59 (p1097)` en 4227),
  `repos/foundations.md` (4178), `verticals/solutions.md` (2785) **ASCENDENTES ⇒ APILAN AL
  FINAL**. `intel/market.md`: **UN** solo `## Opportunities by region` (línea 400) con **CINCO**
  bloques — North America `413`, EMEA `2354`, APAC `4950`, LATAM `7504`, **`Global` `10007`**.
  Último encabezado `## §282`, último `## T324`, última receta `P694`, último sobre
  `compose/predicciones_p1097.md`.
  ⇒ **Este pase es `p1098` / `## Pase 60`, series siguientes: `§283`, `T325`, `P695`.**
- (b) El **PUNTERO** de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`),
  verificado además contra `origin/main` (`34054303`, `next: 8`, `last_industry: technology`).
- (c) El texto de las **cuatro nominaciones** de `p1097` y las lagunas `G1097-1`–`G1097-11`.
- (d) El **código heredado**: `compose/code/p1095-portability-vs-hostcount/`,
  `compose/code/p1096-controller-axis/` y `compose/code/p1097-hindi-script-census/`.
- (e) **Recuentos propios sobre los *snapshots* heredados** (`python3 -I`, sin red):
  `snapshot.p1097.json` lleva `372` filas con `13` campos; las **`22`** filas
  reutilizables-y-licenciadas (`B` 2 + `A` 7 + `C` 13) salen **`22/22` con `via: adjudicado`**.

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ningún
repositorio del objeto de estudio se ha clonado.**

## 🔴 Hallazgo PRE-SELLADO (medido, no predicho): la premisa (a) de la nominación `#1` es FALSA

La nominación `#1` de `p1097` dice literalmente que «la entrada completa de las 17 **ya está
extraída** (`snapshot.p1097.json` y el extractor de este pase)». **Medido antes de sellar: no lo
está, y no está en ningún fichero del repositorio.**

| fichero | qué guarda de las 17 | ¿entrada completa? |
|---|---|---|
| `p1096-controller-axis/snapshot.p1096.json` | `filas` con **4 campos**: `slug`, `p1095`, `p1096`, `coincide` | 🔴 **NO — sólo veredictos** |
| `p1095-portability-vs-hostcount/snapshot.p1095.json` | `decisivos` + `n_hosts` por fila | 🔴 **NO — sólo los decisivos** |
| `p1097-hindi-script-census/snapshot.p1097.json` | `372` filas del censo **hindi** | 🔴 **NO — es OTRA población** |

`grep -rln grafo-bncc-matematica` da **11 ficheros y ninguno lleva la entrada**: los tres
*snapshots* de arriba y ocho ficheros de prosa. ⇒ 📌 **El «372/372 veredictos re-derivados sin
red» de `§282` es cierto PERO es del censo hindi; `p1097` lo escribió al lado de la deuda de las
17 y la nominación lo leyó como si cubriera las 17. La obligación 79 sigue IMPAGADA para esta
población.**

⚠️ **Consecuencia de coste, declarada antes de medir: `G1097-1` NO cuesta «una tarde» de trabajo
local. Exige RE-CLONAR las 17 y re-extraer los literales con su bandera `in_production`.** Este
pase lo va a hacer por red y va a **COMMITEAR la entrada completa**, para que la deuda no pueda
repetirse por tercera vez.

## Bloque 1 — `G1097-1` + `G1097-3` (nominación `#1`). **CLASE: RE-MEDICIÓN** ⇒ estimación puntual admisible

**Obligación 83 — UNA sola condición de fallo, declarada aquí:**

- **`60-P1a`** — re-derivado el lado de `p1095` desde la entrada completa re-extraída, la
  coincidencia `p1095` vs `p1096` sale **`14/17`**. 🔴 **CONDICIÓN DE FALLO ÚNICA: cualquier valor
  distinto de `14/17` me hace perder esta predicción.** No me escudo en el techo `16/17`: ese
  techo es de un instrumento *snapshot-only*, y este pase re-clona, así que **no aplica**.
- **`60-P1b`** — la fila `reinaldoef-lp/grafo-bncc-matematica` **sigue siendo la que no
  reproduce** bajo la precedencia que este pase declare por escrito.
- **`60-P1c`** — la precedencia que resuelve el empate es **`autoridad_publica` ANTES que
  `autor_del_repo`**: un *host* del Estado decide la clase aunque el autor cablee también el suyo.
- **`60-P1d`** — de las 17, **`17/17` siguen vivas** al re-clonar (ninguna caída), igual que en
  `p1097`.

## Bloque 2 — Censo ALEMÁN (nominación `#2`). **CLASE: EXPLORACIÓN** ⇒ obligación 82: intervalo ANCHO y SIN estimación puntual

🔴 **CORRECCIÓN PRE-SELLADA A LA PREMISA DE LA NOMINACIÓN `#2`.** La nominación afirma que en
alemán «la Clase C no existe» porque el alemán «ya está en alfabeto latino». **Medido sobre la
regla de nombres de GitHub, no sobre el mundo: los *slugs* de GitHub admiten sólo
`[A-Za-z0-9._-]`, así que `schüler` NO PUEDE aparecer en un nombre de repositorio y `schueler`
SÍ.** ⇒ **El alemán sí tiene tercera clase: el PLEGADO DE DIÉRESIS (`ü`→`ue`), que es el análogo
funcional exacto de la transliteración hindi — la forma que la comunidad TECLEA cuando el canal no
admite la nativa.** La nominación pedía el caso que separa «gana la transliteración» de «gana lo
que la comunidad teclea»; **el caso existe, pero el eje que lo separa es el CANAL (slug frente a
descripción), no la lengua.**

*Tokens* declarados por clase y en orden de medición, **antes de medir**:

| orden | clase | *tokens* | n |
|---|---|---|---|
| **1.º** | **B — ortografía nativa CON diéresis** | `schüler`, `prüfung`, `schülerverwaltung` | **3** |
| **2.º** | **A — nombre de producto / acrónimo institucional** | `logineo`, `webuntis`, `iserv`, `mebis`, `lernsax` | **5** |
| **3.º** | **C — plegado ASCII de las MISMAS palabras de B** | `schueler`, `pruefung`, `schuelerverwaltung` | **3** |
| **4.º** | **D — control: palabra alemana SIN diéresis (B≡C por construcción)** | `grundschule`, `unterricht`, `lehrer` | **3** |

**La Clase D es el control que aísla el efecto del plegado.** Si B y C difieren por algo que no
sea la diéresis, D lo delata.

**Las dos lecturas en competencia, y qué predice cada una (se refutará al menos una):**

- **Lectura 1 — «gana la TRANSLITERACIÓN» (`T319` al pie):** gana **C**, porque C es a `schüler` lo
  que `vidyalaya` es a `विद्यालय`.
- **Lectura 2 — «gana la clase que la COMUNIDAD TECLEA» (`59-L1`):** gana **B**, porque el
  teclado alemán produce `ü` de forma nativa y quien escribe en alemán no pliega.

- **`60-P2a`** — **gana `C` en filas BRUTAS**, y gana por el mecanismo del canal: C alcanza *slug*
  **y** descripción, B sólo descripción. **Intervalo ANCHO: `C` entre `1,5×` y `12×` las filas de
  `B`.** ⇒ **Si acierto, la Lectura 1 sobrevive en BRUTO pero por una razón que NO es la
  transliteración, y `59-L1` queda refinada, no refutada.**
- **`60-P2b`** — pero **en reutilizables-y-licenciadas la ventaja de `C` se ESTRECHA o se
  invierte**, porque la descripción en alemán nativo es señal de proyecto alemán real.
  **Intervalo ANCHO: `B` entre `0` y `8` reutilizables-licenciadas; `C` entre `0` y `14`.**
- **`60-P2c`** — **`A` vuelve a ser la clase MÁS CONTAMINADA**, como en hindi (`41,2 %`) y por la
  misma causa (`iserv` y `mebis` son homógrafos). **Intervalo ANCHO: contaminación de `A` entre
  `20 %` y `70 %`.**
- **`60-P2d`** — **el control `D` cae ENTRE `B` y `C` en filas brutas**, ni por encima de los dos
  ni por debajo de los dos.
- **`60-P2e`** — **al menos `1` de los 5 *tokens* de `A` es un homógrafo masivo no educativo**
  (`iserv` es el candidato declarado).

## Bloque 3 — Las 22 por BYTES (nominación `#3`). **CLASE: RE-MEDICIÓN**

- **`60-P3a`** — de las **22**, las que **CAMBIAN de veredicto** al abrirlas por bytes están entre
  **`1` y `6`**. **NO es cero** (lo dicen `T321`, `T322` y `T323`), y predigo el extremo bajo:
  **`2`**.
- **`60-P3b`** — **al menos una** de las 22 resulta tener fichero de licencia **ausente o de 0 B**
  pese a que la API declara una SPDX.
- **`60-P3c`** — **`skully-coder/shiksha-ai` sigue con `[YOUR NAME]` sin sustituir** (`T323`).
- **`60-P3d`** — **`22/22` siguen vivas** al clonar.

## Bloque 4 — Proceso (**RE-MEDICIÓN**, alta confianza)

- **`60-P4a`** — los 4 bloques regionales más `Global` reciben **`5` empalmes**
  `#### Pase 60 (p1098)`, insertados **DE ABAJO ARRIBA**.
- **`60-P4b`** — **LATAM no sale vacía**, pero su material será de TERCEROS citados y no de censo
  propio: el censo de este pase es alemán y cae en **EMEA**.
- **`60-P4c`** — **`education-kb` se empuja a su `main`** (rama por defecto, 59 pases así) y
  **`globant-kb` se empuja a la rama de sesión `claude/ecstatic-mccarthy-93juyj`, NO a `main`**.
  🔴 **`p1097` ya declaró que la desviación del pase 62 de `technology` NO se repite por no haber
  nadie en vivo a quien pedir permiso. SE MANTIENE.**
- **`60-P4d`** — la serie de ruido compartida (`noise_series_next` = `400`) **no se toca**: los
  pases `p1093`–`p1097` tampoco la usaron. Se declara en vez de inventar números.
- **`60-P4e`** — **0 terceros ejecutados (22.º pase)** y **0 *issues* / 0 PR / 0 comentarios
  (18.º pase)**: nadie mira esta ejecución en vivo ⇒ **declarado y NO hecho**.
- **`60-P4f`** — la puerta `compose/code/p1098-*/` se **escribe Y se ejecuta**, con **0 asertos en
  rojo exigido al cerrar**.

## Lo que este sobre NO predice, y se dice

No predice el contenido de `intel/trends.md` ni de `intel/market.md` por región: ese material sale
de búsqueda web, y sellar titulares de prensa sería sellar lo que ya se sabe. **Tampoco predice
nada sobre `G1097-11` más allá de las 22 nombradas (las otras 350 filas NO se tocan),
ni sobre `G1096-3` (los 386 *slugs* árabes), ni sobre francés, hindi o árabe fuera de lo
heredado.** No predice ninguna cifra de mercado: `G1097-8` (fuente primaria inalcanzable desde
esta sesión) sigue vigente y toda cifra se citará como de tercero.
