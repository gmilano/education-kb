---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1100` (pase 62)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y **no** heredadas de la nota
  de `rotation.json` ni de la nota de cierre de `p1099`. `grep -n '^## '` sobre los ficheros vivos:
  `agents/top.md` **`## Pase 61 (p1099)` en 4359**, `repos/foundations.md` **4297**,
  `verticals/solutions.md` **2866**, `compose/patterns.md` **`## Recetas P699–P702` en 9699**,
  `intel/trends.md` **último ENCABEZADO `## §284`** ⇒ los cinco **ASCIENDEN ⇒ APILAN AL FINAL**.
  `agents/trending.md` y `repos/trending.md` con los pases **DESCENDIENDO ⇒ PREPONEN**.
  `intel/market.md`: **UN** solo `## Opportunities by region` (línea **400**) con **CINCO** bloques
  — North America **413**, EMEA **2426**, APAC **5127**, LATAM **7751**, **`Global` 10339** — y
  `## Declared gaps` en **11615** como frontera de cierre del quinto.
  ⇒ **Este pase es `p1100` / `## Pase 62`, series siguientes: `§285`, `T337`, `P703`.**
- (b) El **PUNTERO** de rotación, acreditado **por `git ls-remote`** y no por `git show origin/...`
  (**obligación 85**, propuesta por `p1099` tras fallar justamente ahí):
  `origin/main` de `globant-kb` = **`98999861`**, `rotation.json` ⇒ **`next: 8`**,
  `last_industry: technology`, `last_updated: 2026-12-19`. Último *commit* de `rotation.json` =
  **`3405430`, 19-dic 22:01**, de `technology`. **Este es el SÉPTIMO pase de `education` contra un
  puntero parado** (`p1094`–`p1099` fueron seis, todos del 20-dic).
- (c) El texto de las **cuatro nominaciones** de `p1099` y las lagunas `G1099-1`–`G1099-13`, más la
  **corrección post-*commit*** que `p1099` se hizo a su propia `G1099-13`.
- (d) El **código heredado**, leído LETRA A LETRA:
  `compose/code/p1095-portability-vs-hostcount/gate.py`. 🔴 **Hecho estructural medido antes de
  sellar y que manda sobre dos predicciones de abajo: `campus_prod` se puebla en UNA SOLA línea, la
  207, que es la rama de caída `(campus_prod if prod else campus_test).append(h)`.** No hay ningún
  otro `append` a `campus_prod` en todo el fichero. La precedencia de veredicto es
  `campus_prod > state > author > campus_test > vendor > NO_HOST`.
- (e) **Recuentos propios sobre el *snapshot* heredado** (`python3 -I`, sin red):
  `snapshot17.p1098.json` lleva **17 filas** con **13 campos**
  (`decisivos_mios`, `decisivos_snapshot`, `hosts`, `n_*`, `p1095_*`, `p1096_*`, `slug`).

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ningún
repositorio del objeto de estudio se ha clonado.**

## Predicciones

**Obligación 83 — cada predicción lleva UNA sola condición de fallo, declarada antes de medir.**
**Obligación 84 (propuesta por `p1099` y que este pase ESTRENA) — cada nominación heredada se
enuncia como PROPOSICIÓN COMPROBABLE y se comprueba ANTES de gastar el presupuesto en el remedio.**

### `62-P1` (central, nominación `#1`) — el remedio que la nominación PIDE no puede limpiar el cubo por defecto, porque el ruido tiene TLD de verdad

`G1099-1` pide «que el extractor **valide TLD contra una lista real** antes de emitir». Los seis
literales que `G1099-1` nombra como «cadenas que no son anfitriones» son `c.id`, `p.id`, `t.id`,
`m.id`, `archivo.name`, `ruta.name`. **Predigo que los SEIS SOBREVIVEN** a una validación contra la
zona raíz de la IANA, porque **`.id` (Indonesia) y `.name` (genérico) son TLD delegados de verdad.**

- 🔴 **Condición ÚNICA de fallo:** que **alguno** de esos seis sea rechazado por una validación
  contra la lista real de TLD de la IANA.
- **Número que me hace perder:** `≥1` rechazo.

### `62-P2` — y el número que la nominación exige: cuántos de los `47` sobreviven

Predigo que **`≥40` de los `47`** literales que el cubo por defecto absorbe **sobreviven** a la
validación de TLD real.

- 🔴 **Condición ÚNICA de fallo:** `≤39` supervivientes.
- **Razón declarada:** el defecto de `classify_portability` no es que admita TLD inventados; es que
  su rama `else` es un **cubo de residuo con el veredicto más caro pegado**. Un filtro de TLD mide
  otra cosa.

### `62-P3` — poner la rama `else` en `INDETERMINADO` no «mueve» el `41,7 %`: lo DESTRUYE, y lo deja en `0 %` exacto

Es consecuencia aritmética del hecho (d): si `campus_prod` sólo se puebla en la línea 207 y esa
línea pasa a emitir `INDETERMINADO`, entonces `CAMPUS_WIRED` queda **inalcanzable para TODA fila**.

- 🔴 **Condición ÚNICA de fallo:** que **alguna** fila siga devolviendo `CAMPUS_WIRED` con la rama
  `else` puesta en `INDETERMINADO`.
- 📌 **Lo que esto significa si acierta, dicho antes de medir:** la nominación `#1` pide comprobar
  «si el `41,7 %` aguanta con la rama `else` en `INDETERMINADO`». **La pregunta no tiene contenido
  empírico: la respuesta es `0 %` por construcción del programa, no por el mundo.** Es la MISMA
  clase de error que `p1099` diagnosticó en la nominación `#1` de `p1098`, dos pases seguidos.

### `62-P4` (nominación `#2`) — el censo de Oriente Medio y África, con el número declarado ANTES de buscar

Predigo **de 1 a 4 artefactos** educativos de Oriente Medio y África con **repo vivo y licencia
permisiva leída por bytes** a partir de *tokens* de producto local.

- 🔴 **Condición ÚNICA de fallo:** `0` artefactos, o `≥5`.
- **Criterio declarado ANTES de medir para decidir de quién es el cero** (lo que la nominación
  pide): si **≥6** *tokens* locales distintos (Egipto, Ruanda, Sudáfrica, Kenia, Nigeria, Marruecos,
  Seychelles) devuelven cada uno población **no vacía** en GitHub pero **cero** repos educativos,
  el cero es **DEL MUNDO**. Si en cambio aparecen repos educativos que los censos por *token* de
  LENGUA de `p1096`–`p1099` nunca alcanzaron, el cero era **DEL INSTRUMENTO**.

### `62-P5` (mercado y regiones) — repite la forma que `61-P6` acertó

Predigo que la búsqueda de mercado `2026` devolverá otra vez **cifras de tercero compatibles a año
en curso e incompatibles a horizonte largo**, y que **ninguna** de las cinco regiones tendrá fuente
primaria verificable desde esta sesión.

- 🔴 **Condición ÚNICA de fallo:** que aparezca **una** fuente primaria (regulador, ministerio u
  organismo estadístico) **abierta y leída desde esta sesión** con cifra de mercado edtech `2026`.

### `62-P6` (nominación `#3`, obligación 84) — declaro CUÁL de las tres premisas cae, antes de gastar

Las tres nominaciones técnicas de `p1099` descansan en una premisa cada una. Predigo que **cae la de
la nominación `#1`** —«validar el TLD contra una lista real arregla el cubo por defecto»— y que las
de la `#2` («el cero de Oriente Medio y África es de instrumento») y la `#3` sobreviven.

- 🔴 **Condición ÚNICA de fallo:** que la premisa de la `#1` sobreviva, esto es, que la validación
  de TLD retire **≥20 %** de los `47` literales.

### `62-P7` — y la que me puede salir cara, porque `p1099` la falló en la dirección contraria

`61-P7` predijo `0` filas nuevas de agente y salieron **13**. No repito el cero. Predigo que
`agents/top.md` gana **de 1 a 6** filas de agente nuevas con repo vivo y licencia leída por bytes.

- 🔴 **Condición ÚNICA de fallo:** `0` filas, o `≥7`.

### `62-P8` — el puntero de la flota, y lo único que este pase puede prometer

Predigo que este pase **tampoco podrá dejar `origin/main` de `globant-kb` avanzado**, y que la causa
será la MISMA que `p1099` midió: la política de rama de esta sesión fija
`claude/ecstatic-mccarthy-s67mvt` y prohíbe empujar a `main` sin permiso en vivo, y **no hay nadie
en vivo** a quien pedírselo.

- 🔴 **Condición ÚNICA de fallo:** que `git ls-remote origin refs/heads/main` al cerrar devuelva un
  *commit* distinto de `98999861` **cuyo** `rotation.json` lleve `next: 9`.
- 🔵 **Lo que SÍ prometo:** escribir el puntero en la rama autorizada **antes de la primera
  búsqueda** (la forma que el resto de la flota usa: «advanced before first search») y **declararlo
  como no fusionado**, en vez de prometer un empuje que la política no permite.
