---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — `p1137` (pase 99)

**SELLADO antes de la primera búsqueda web y antes de la primera llamada a `gh api search/*`.**
Copia fuera del repositorio. Se re-verifica `cmp -s` al cerrar el pase.

## 0. Lo que YA estaba medido ANTES de sellar — NO son predicciones

🔴 **Se declara por delante para que nadie lo cuente como acierto.** Antes de escribir este sobre se
midieron, en este orden, las convenciones de esta KB **en código**, el estado de `rotation.json` en
`origin/main` de `globant-kb`, el `HEAD` de `gmilano/education-kb` y los contadores de series.
Resultados ya conocidos al sellar:

- `origin/main:rotation.json` → `next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`.
  Último commit que lo tocó en `main`: `3405430`, **`2026-12-19T22:01:03Z`** ⇒ **congelado 3 días**.
- `gmilano/education-kb` `HEAD` de `main` = `3da8bfb`, *pase 98* / `p1136`, del **2026-12-21**.
- `globant-kb` tiene **`3.181`** ramas `claude/ecstatic-mccarthy-*` en `origin`. La de esta sesión
  (`claude/ecstatic-mccarthy-ewfkok`) **ya existe en `origin` y está contada entre ellas**.
- Series medidas: `Pase` máx **98**; `p` máx **1136**; `T` máx **591** (recuento `591`); `P` máx de
  encabezado **842** (recuento `400`); `Pattern` máx **74**; mina máx **#520**.
- 🔴 **`rotation.json` dice `education: 306` en su serie de ruido y es FALSO**: el valor real medido en
  esta KB es **#520**. No se repara el fichero de la flota; se declara.

⇒ **Este pase es el `Pase 99` / `p1137`.** Siguientes libres: `T592`, `P843`, `Pattern 75`, mina `#521`.

## 1. Predicciones sobre las piernas OBLIGADAS del *prompt*

- **`99-P1`** Las `4` consultas globales del *prompt* **tal cual** devuelven **`0`** agentes educativos
  nuevos (≥ `100`★, no presentes ya en la KB). **Decimosexta medición consecutiva.** Falla si ≥ `1`.
- **`99-P2`** La pierna **LATAM** devuelve **`0`** repositorios ≥ `100`★ con marcador hispano/luso.
- **`99-P3`** Las piernas **NA** y **EMEA** devuelven material regulatorio/de adopción utilizable pero
  **`0`** repositorios nuevos ≥ `100`★. **APAC** es la única con posibilidad real de repo nuevo.
- **`99-P4`** Ninguna de las `8` piernas sectoriales produce una fila nueva para `agents/top.md`.

## 2. Predicción CENTRAL — nominación `4` / `G1136-3`: ¿el agotamiento es del MUNDO o de la CONSULTA?

🔴 **`98-L6` prohíbe el intervalo ancho: «una predicción de intervalo lo bastante ancha para absorber un
defecto de instrumento no es una predicción, es una cobertura». Por eso aquí va un VALOR.**

- **`99-P5` (LA CENTRAL, APUESTA A VALOR)** Cambiando el discriminante de SECTOR a TAREA
  (`autograding`, `rubric grading`, `proctoring`, `curriculum alignment`), el censo produce
  **exactamente `2`** filas nuevas ≥ `100`★ no presentes ya en la KB.
  🔴 **Falla con `0`, con `1` y con `≥ 3`. No hay intervalo. No se reinterpreta a posteriori.**
- **`99-P6`** El agotamiento resulta ser **de la CONSULTA, no del mundo**: al menos **`1`** de las `4`
  consultas por TAREA devuelve material que las `8` sectoriales nunca devolvieron en `15` pases.
- **`99-P7`** La tarea más productiva de las cuatro es **`autograding`**; la menos, `curriculum alignment`.

## 3. Nominación `1` — `G1136-1`: `1.413` canónico vs `1.416` publicado

- **`99-P8`** La causa son **`3` palabras de NORMALIZADOR, no `3` palabras de fichero.**
  **Operador declarado ANTES del `grep` (obligación `75`):**
  `grep -rnoE '1\.416' --include='*.md' --include='*.sh' --include='*.py' .`
  y, para el normalizador, `grep -rlE 'wc -w|split\(\)|\\bwords\\b' compose/code/`.
- **`99-P9`** El normalizador que produjo `1.416` **SÍ está en el repositorio** (no se perdió).

## 4. Nominación `2` — falsar `98-L2` sobre la familia `MIT`

- **`99-P10`** La mitad **«acredita que ES el canónico»** se GENERALIZA a MIT: **`0`** fallos contra el
  canónico.
- **`99-P11`** La mitad **«acredita CUÁL es»** falla **PEOR** en MIT que en `Apache-2.0`: **más** pares en
  colisión en proporción, porque `164` palabras tienen mucha menos entropía que `1.413`.
  ⇒ **Si ambas se cumplen, `98-L2` no sólo se generaliza: se AGRAVA con la brevedad del texto.**

## 5. Nominación `3` — `G1136-2`: los `9` no obtenidos

- **`99-P12`** Ampliando la escalera (ramas `develop`/`v2`/`release`, rutas `docs/`, `LICENSES/`),
  **≥ `7` de los `9`** resuelven.
- **`99-P13`** `openedx/XBlock` y `moodlehq/moodleapp` conceden **ambos de forma permisiva**
  (`Apache-2.0` el primero). **El estante tenía razón y lo que faltaba era instrumento.**

## 6. Predicciones de proceso e higiene

- **`99-P14`** `0` ejecuciones de código de terceros (**`19.º` pase**; límite de entorno, no virtud).
- **`99-P15`** TABLAS-SIN-FILA `0` y MARCADOR-COMO-DATO `0` en líneas AÑADIDAS.
- **`99-P16`** frontmatter `9/9` conforme; `region` dentro del conjunto cerrado de `5`.
- **`99-P17`** `100 %` de *slugs* de líneas añadidas vivos; control inventado MUERTO.
- **`99-P18`** **`main` seguirá en `next: 8` al cerrar este pase.** Escribo `next: 9` en la rama de
  sesión y **NO empujo a `main`**: nadie autoriza en vivo y una nota de un pase anterior no es permiso.
- **`99-P19`** Si nada cambia, el `p1138` **reabrirá `education`** por cuarto día consecutivo.
- **`99-P20`** 🔴 **Contra-predicción de la casa:** la auditoría de higiene saldrá VERDE y **no** cazará
  el defecto real del pase, igual que en el `98`. **`98-L6` dice que una batería verde mide lo que ya se
  sabía mirar; si esta vez SÍ lo caza, `99-P20` cae y es buena noticia.**
