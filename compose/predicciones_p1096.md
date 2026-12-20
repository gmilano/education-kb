---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1096` (pase 58)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y **no** heredadas de la nota
  de `rotation.json`: `grep -nE '^## '` sobre los ocho ficheros vivos dio `agents/trending.md`
  (`p1095` en la línea 7) y `repos/trending.md` (`p1095` en la línea 7) con **FECHAS
  DESCENDENTES ⇒ PREPONEN**; `agents/top.md` (`## Pase 57 (p1095)` en 4084),
  `repos/foundations.md` (4086), `verticals/solutions.md` (2722) **ASCENDENTES ⇒ APILAN AL
  FINAL**. `intel/market.md`: **UN** solo `## Opportunities by region` (línea 400) con **CINCO**
  bloques — North America `413`, EMEA `2304`, APAC `4831`, LATAM `7324`, **`Global` `9764`**.
  Último encabezado `## §280`, último `## T312`, última receta `### P686` (bloque
  `## Recetas P683–P686`), último sobre `compose/predicciones_p1095.md`.
  ⇒ **Este pase es `p1096` / `## Pase 58`, series siguientes: `§281`, `T313`, `P687`.**
- (b) El **PUNTERO** de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`).
- (c) El texto de las **cuatro nominaciones** de `p1095` y las lagunas `G1095-1`–`G1095-11`.
- (d) El **código heredado** que la nominación `#1` manda re-medir:
  `compose/code/p1095-portability-vs-hostcount/{gate.py,test_gate.py,README.md,snapshot.p1095.json}`.
- (e) **Un recuento propio sobre el snapshot heredado** (`python3 -I`, sin red): 17 filas,
  `CAMPUS_WIRED` **7/17 = 41,2 %**, `AUTHOR_API` 3, `NATIONAL_ENDPOINT` 3, `NO_HOST` 3,
  `VENDOR_TOOLING` 1.

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ningún
repositorio del objeto de estudio se ha clonado.**

## 🔴 Hallazgo PRE-SELLADO (medido, no predicho): la obligación 79 NO está pagada del todo

`p1095` escribió que `snapshot.p1095.json` permite a un segundo instrumento re-clasificar las 17
filas **sin volver a clonar**. **Medido sobre el propio fichero: es falso para una fila de las 17.**

`classify_portability(hosts, slug)` consume la lista **COMPLETA** de literales con su bandera
`in_production`. El snapshot guarda sólo `decisivos` (los literales que GANARON el veredicto) y
`n_hosts` (el recuento). Hay **exactamente una clase de equivalencia degenerada**:

| campos del snapshot | filas | veredicto heredado |
|---|---|---|
| `decisivos = []`, `n_hosts = 1` | `FernandoAlmeidaPinto/enem-extractor` | `VENDOR_TOOLING` |
| `decisivos = []`, `n_hosts = 1` | `HAL-XP/mcp-pronotes` | `NO_HOST` |

Los literales que produjeron `VENDOR_TOOLING` (`astral.sh`, `docs.astral.sh`,
`pymupdf.readthedocs.io`, `python-pillow.org`) **fueron descartados antes de escribir
`decisivos`**, y los que produjeron `NO_HOST` (plantilla) también. **Un instrumento alimentado
sólo por el snapshot ve `[]` en ambas y no puede emitir dos veredictos distintos.**

⇒ 📌 **El techo de coincidencia de un segundo instrumento SNAPSHOT-ONLY es `16/17`, y lo fija el
instrumento, no el mundo.** Esto se declara **aquí**, antes de medir, precisamente porque es la
clase de error que `57-L1` nombró: *un instrumento que no puede alcanzar un resultado no lo
refuta cuando no lo produce.*

## Reglas de sellado heredadas y acatadas

- `p1088`: la **DIRECCIÓN** sólo se sella cuando hay medida previa que la sostenga; la **MAGNITUD**
  se sella a ciegas.
- `p1089`: toda predicción «habrá ≥N clases y ninguna dominante» fija la **GRANULARIDAD** aquí.
- `p1090`: toda predicción sobre la clase dominante declara, **por clase, el SUJETO**.
- `p1091`: toda predicción que NORMALICE una magnitud demuestra **en el sobre** que su
  normalización separa ≥2 casos YA MEDIDOS en el orden esperado.
- `p1092`: toda predicción de magnitud comparativa nombra aquí la **MEDIDA PREVIA que sostiene el
  signo**, o se sella explícitamente **SIN SIGNO**.
- `p1093`: toda predicción sobre el **PODER DE UN CLASIFICADOR** declara aquí la **TASA DE LA CLASE
  MAYORITARIA** contra la que compite ⇒ **`CAMPUS_WIRED` = 7/17 = 41,2 %** (recontado arriba, no
  copiado de la nominación).
- `p1094` (obligación 78): toda predicción que use una medida heredada declara aquí la **CLASE DE
  ARTEFACTO sobre la que esa medida se calibró** y si la población nueva pertenece a ella.
- 🆕 **`p1095` (nominación `#3`) — OBLIGACIÓN 81, PRUEBA DE ALCANZABILIDAD, que este sobre
  ESTRENA:** toda predicción sobre el RESULTADO de re-medir algo demuestra **aquí** que el
  instrumento **puede alcanzar** ese resultado, **nombrando cuántas unidades están a un paso del
  umbral**. (`p1095` falló sus dos predicciones centrales por no tenerla.)

---

## Bloque 1 — Segundo instrumento sobre `G1095-1` (nominación `#1`)

**Clase de calibración declarada (obligación 78).** El instrumento de `p1095` se calibró sobre
*conectores MCP de educación de LATAM y Francia, de 1 a 96 ficheros*. **Mi segundo instrumento se
calibra sobre LA MISMA población**, así que la comparación es dentro de dominio para ambos; lo que
NO comparten es el **código** ni el **eje de decisión**: el de `p1095` pregunta *«¿qué ES este
literal?»* por listas de sufijos y marcadores académicos; el mío preguntará *«¿QUIÉN CONTROLA el
nombre DNS y cuántos clientes distintos lo comparten?»* por **titularidad del dominio registrable**.

### 🆕 PRUEBA DE ALCANZABILIDAD (obligación 81) — las unidades a un paso del umbral

De las 17 filas, **4 pueden moverse** bajo un eje de titularidad, y se nombran **una por una, con
el literal exacto que las pone al borde**:

| fila | literal decisivo | por qué está a UN PASO | dirección si se mueve |
|---|---|---|---|
| `muitomou/moodle-mcp-aula-usm` | `aula.usm.cl` | **no lleva marcador académico** (`.cl` a secas, sin `.edu.`): el eje de `p1095` lo salvó por otra regla | `CAMPUS_WIRED → AUTHOR_API` |
| `sairo-cyber/pronoteConnect` | `data.geopf.fr` | **residual YA DECLARADO en `G1095-2`**: es la Géoplateforme del Estado francés, y `_STATE_HOST` cubre `.gouv.fr` pero no `geopf.fr` | `CAMPUS_WIRED → NATIONAL_ENDPOINT` |
| `thomasgreissler/pronote-mcp` | `psn.monlycee.net` | es el **ENT de toda Île-de-France**, no un campus: un eje de titularidad lo lee como endpoint **regional compartido** | `CAMPUS_WIRED → NATIONAL_ENDPOINT` |
| `FernandoAlmeidaPinto/enem-extractor` | `[]` (degenerado) | **inalcanzable por construcción**, demostrado arriba | `VENDOR_TOOLING → NO_HOST` (forzoso) |

Las **13 restantes** no están a un paso: 6 llevan marcador académico institucional explícito
(`.edu.ar`, `.edu.pe`, `unlam`, `unc`, `ucsp`, `lamolina`), 3 son `.gov.br`/`.gouv.fr` inequívocos,
3 tienen `decisivos = []` con `n_hosts = 0` o veredicto `NO_HOST` coincidente, y
`mathiasextremo/api-territoire-mcp` casa nombre con el *slug* bajo **ambos** ejes.

⇒ **El instrumento PUEDE alcanzar cualquier valor de coincidencia entre `13/17` y `16/17`. No
puede alcanzar `17/17`** (degeneración) **ni bajar de `13/17`** sin un defecto propio.

### Predicciones

- **`58-P1a`** — **Coincidencia total: `14/17`.** Intervalo declarado **`13/17`–`15/17`**
  (76,5 %–88,2 %). 🔴 **`16/17` y `17/17` quedan FUERA del intervalo que yo mismo declaro**, y
  `17/17` es además imposible.
- **`58-P1b`** — **Las filas que discrepan serán, nominalmente:** `FernandoAlmeidaPinto/enem-extractor`
  (forzosa), `sairo-cyber/pronoteConnect` y `thomasgreissler/pronote-mcp`. **`aula.usm.cl`
  coincidirá** pese a estar al borde.
- **`58-P1c`** — **`55-L5` corregida al 41,7 % SE SOSTIENE: el segundo instrumento devolverá
  `5/12` `CAMPUS_WIRED` en LATAM** (misma cifra, código distinto). **Signo sostenido por medida
  previa** (`p1092`): las 5 filas LATAM `CAMPUS_WIRED` llevan las 5 un subdominio de un dominio
  universitario registrable, que es exactamente lo que mi eje de titularidad premia.
- **`58-P1d`** — **La cifra FRANCESA sí se mueve, y a la baja: `2/5 → 1/5` (40 % → 20 %)**,
  cerrando `G1095-2` **en la dirección que su propio autor declaró**. Si además cae
  `psn.monlycee.net`, Francia queda en **`0/5`**; eso lo doy como **resultado ALTERNATIVO
  admisible y NO como acierto** de `58-P1d`.
- **`58-P1e`** — **Batiré a la clase mayoritaria con holgura:** `41,2 %` es lo que lograría un
  clasificador constante; predigo `≥76,5 %`, es decir **≥1,85×**.

---

## Bloque 2 — Censo en ÁRABE por NOMBRE DE PRODUCTO (nominación `#2`)

**Obligación 77 con la vuelta de tuerca que el árabe obliga: NO son dos escrituras, son TRES
clases de *token*.** Se declaran **ANTES de probarlos**, y el recuento es cerrado: **12 *tokens*,
en 3 clases.**

**Clase A — NOMBRE DE PRODUCTO en escritura latina (6):** `madrasati`, `massar`,
`noor` (acotado con cualificador educativo), `alef education`, `edunet`, `ekb`
(Egyptian Knowledge Bank).
**Clase B — ESCRITURA ÁRABE (3):** `تعليم` (la traducción de diccionario, que va como CONTROL y
se espera que RINDA PEOR), `مدرسة`, `مدرستي`.
**Clase C — TRANSLITERACIÓN (3):** `taleem`, `ta3lim`, `madrasa`.

- **`58-P2a`** — **La Clase A rendirá más *slugs* educativos útiles que la Clase B**, repitiendo
  el patrón de `P685`. **Signo sostenido por medida previa** (`p1092`): `pronote` 1.032 frente a
  `éducation mcp` 241 (`57-P2b`), y `siakad` 4.698 frente a cero filas (`p1094`).
- **`58-P2b`** — **`noor` desnudo tendrá contaminación >90 %** (es nombre propio común, y `ENT`
  dio 100 % en `57-P2c`). **`massar` y `madrasati` quedarán por debajo del 60 %.**
- **`58-P2c`** — **GRANULARIDAD declarada (`p1089`): el censo árabe devolverá ≥3 clases de
  artefacto y ninguna superará el 60 %.** **SUJETO por clase (`p1090`):** las clases candidatas
  son *cliente/conector no oficial de un portal nacional*, *aplicación de contenido o memorización
  (Corán, vocabulario)*, *SIS o portal escolar auto-alojado*, y *material de curso*.
- **`58-P2d`** — 🔴 **SIN SIGNO, sellado explícitamente así (`p1092`): no tengo medida previa de
  cobertura de licencia en un canal árabe.** `p906` dice «fuera del inglés la norma es no tener
  licencia» (siete canales asiáticos) y el francés dio **100 %** (`G1095-5`), **así que mis dos
  precedentes apuntan en direcciones opuestas y no sello dirección.** Sí sello que **la mediré
  POR BYTES del clon** (obligación 67) y **no por API**.
- **`58-P2e`** — **≥1 de los 6 *tokens* de Clase A devolverá CERO repositorios educativos
  reutilizables**, y se publicará como **cero de instrumento declarado**, no como ausencia del
  mundo.

---

## Bloque 3 — Límites del entorno, declarados ANTES (no excusados al cerrar)

- **`58-P3a`** — **`0` ejecutados de terceros (20.º pase).** Límite del entorno. Se clonará y se
  leerá; **leer no es ejecutar, y la diferencia se dirá.**
- **`58-P3b`** — **Ninguna cifra de mercado se verificará contra su documento primario (45.º
  pase).** Toda cifra nueva se marcará **NO CITABLE** por cadena de custodia.
- **`58-P3c`** — **`G1094-7`/`G1095-6` («North America» = EE. UU. en exclusiva) seguirá ABIERTA
  por quinto pase**, y se declara aquí en vez de excusarse al cerrar. **Intentaré Canadá
  explícitamente**; predigo que **el barrido devolverá material canadiense de POLÍTICA pero
  ningún repositorio canadiense nuevo**.
- **`58-P3d`** — **`0` *issues*, `0` PR, `0` comentarios (16.º pase).** La nominación `#4` pide
  una acción hacia fuera; **NADIE MIRA ESTA EJECUCIÓN EN VIVO ⇒ se DECLARARÁ Y NO SE HARÁ.**
- **`58-P3e`** — 🆕 **`gmilano/education-kb` NO estará en el conjunto autorizado y hará falta
  `add_repo`**, como en las 12 industrias anteriores sin excepción.
- **`58-P3f`** — 🆕 **La política de rama de esta sesión prohíbe empujar a `main`.** `p1095` dejó
  dicho que el pase 62 de `technology` se desvió a conciencia y que **el pase siguiente debe pedir
  decisión explícita al dueño**. **Predigo que NO habrá respuesta** (nadie en vivo) ⇒ **empujaré a
  la rama de sesión y NO a `main`, y lo declararé.**

---

## Marcador que se publicará al cerrar

Se contará **acierto / parcial / fallo declarado** sobre `58-P1a`–`58-P1e`, `58-P2a`–`58-P2e` y
`58-P3a`–`58-P3f` (**16 predicciones**), y **las falladas se dirán sin maquillar**, con la causa
nombrada, como hizo `p1095` con las suyas.
