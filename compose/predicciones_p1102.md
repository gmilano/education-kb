---
industry: education
region: Global
updated: 2026-12-20
---

# Sobre sellado — `p1102` (pase 64)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Lo único medido antes de sellar es el propio repositorio ya clonado (leer el repo no es buscar) y
`git ls-remote` sobre `globant-kb`, que la **obligación 85** exige hacer al abrir. Ambas cosas se
declaran aquí para que no se lean después como aciertos.

## Estado medido ANTES de sellar (NO son predicciones — no puntúan)

| hecho | valor medido | instrumento |
|---|---|---|
| Último pase cerrado | `p1101` (pase 63) | `grep -hoE 'p1[0-9]{3}'` sobre los 8 ficheros |
| Este pase | **`p1102` (pase 64)** | handoff de `intel/market.md:15965` |
| `refs/heads/main` de `globant-kb` al abrir | **`42772a469204`** | `git ls-remote` (obligación 85) |
| `rotation.json` en `main` al abrir | 🔴 **`next: 8`**, `last_industry: technology` | lectura del fichero |
| Serie de ruido local, máximo real | **`#305`** ⇒ siguiente **`#306`** | `grep` sobre todo el repo |
| `noise_series_by_industry.education` en `rotation.json` | **306** — 🟢 **COINCIDE con la medida** | lectura del fichero |
| Último ENCABEZADO `§` de `intel/trends.md` | **`§286`** ⇒ siguiente **`§287`** | `grep -hoE '^## §[0-9]+'` |
| Máximo `P` de encabezado en `compose/patterns.md` | **`P710`** ⇒ siguiente **`P711`** | `grep -ohE '^#{2,5}`?P[0-9]+'` |
| Serie `Pattern NN` (hermana, no se mezcla) | máximo **`Pattern 37`** ⇒ siguiente **38** | `grep -ohE '^#{2,5} Pattern [0-9]+'` |
| Identificadores `T` distintos / máximo | **349 / `T349`** ⇒ siguiente **`T350`** | `grep -hoE '^#{2,4}`?T[0-9]+'` |
| 🔴 Banner de recuento DENTRO de `intel/trends.md` | dice **293** y «siguiente `T294`» — **RANCIO EN 56** desde `p1090` | comparación de los dos anteriores |
| Bloques regionales bajo `## Opportunities by region` | **CINCO** (NA · EMEA · APAC · LATAM · **Global**) | `grep -nE '^### '` |

🔵 **El banner rancio de `intel/trends.md` se corrige en este pase y NO se cuenta como hallazgo:
estaba medido antes de sellar.** Es la novena vez que esa línea deriva y la causa es siempre la misma
—un pase que añade `T` y no vuelve a contar—, así que lo que sí es dato nuevo es la MAGNITUD: **once
pases (`p1091`-`p1101`) añadieron 56 identificadores sin que ninguno re-contara.**

## DEDUCCIONES (se siguen de lo ya medido; aciertan por construcción y se marcan APARTE — obligación 87)

- **`64-D1`** — `origin/main` de `globant-kb` seguirá leyendo **`next: 8`** al cerrar este pase, que
  será el **NOVENO** parado. Causa: la política de rama de esta sesión fija
  `claude/ecstatic-mccarthy-h19lph` y **no hay nadie en vivo** que autorice el empuje a `main`; este
  pase **no va a tomar la desviación** que `p1100` y `p1101` ya rechazaron.
- **`64-D2`** — Este pase escribirá en **castellano con acentos**, apilará al final en
  `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md` y
  `compose/patterns.md`, y **antepondrá** en `agents/trending.md` y `repos/trending.md`.

## PREDICCIONES / RIESGOS (pueden fallar; aquí se puntúa de verdad)

### Nominación 2 — localización mexicana de `openeducat` (`G1101-13`)

- **`64-P1`** — 🔴 **`grep -ri 'CURP'` sobre un clon somero de `openeducat` devolverá CERO
  coincidencias en definición de campo o modelo** (`.py` / `.xml` de vista o modelo).
  **Qué me hace perder:** una sola coincidencia en un `fields.Char`/`fields.*` o en una vista de
  formulario. **Una coincidencia SÓLO en `.po`, `README`, `CHANGELOG` o fichero de traducción NO me
  salva y se declarará como acierto parcial, no como acierto.**
- **`64-P2`** — **`grep -ri 'SIGED'` devolverá CERO coincidencias de cualquier clase.** Más fuerte
  que `64-P1` a propósito: `SIGED` es un acrónimo tan específico que no puede aparecer por azar.
- **`64-P3`** — Consecuencia que se firma por adelantado: **si `64-P1` y `64-P2` aciertan, la
  afirmación de la web de `openeducat` es MARKETING y así se publicará**, sin atenuarlo. Si falla
  cualquiera de las dos, **México recupera una vía tras `63-L3` y se dirá igual de claro.**
- **`64-P4`** — La licencia de `openeducat` leída POR BYTES será **`LGPL-3.0`** (lo que este fichero
  ya afirma en `verticals/solutions.md`), **no** una permisiva. **Pierdo si sale MIT/Apache/BSD.**

### Nominación 3 — el resto de Canadá

- **`64-P5`** — 🔴 **`gh api orgs/{login}` NO discriminará**: contra un `login` INVENTADO devolverá
  cuerpo con `exit 0` igual que contra uno real ⇒ **el censo de ORGANIZACIONES por API es imposible
  desde esta sesión**, por la misma ley que `technology` `62`-titular-4 (cuerpo de rechazo *truthy*).
  **Pierdo si el inventado falla y el real responde**, es decir, si el instrumento resulta
  específico. **El control inventado se declara ya: `gmilano/org-inventado-control-p1102`.**
- **`64-P6`** — **Ninguna provincia canadiense distinta de Columbia Británica publicará un sistema de
  información del alumnado bajo licencia permisiva.** Predicción FUERTE y la que más me puede costar.
  **Pierdo con UNO solo.**
- **`64-P7`** — De los `logins` provinciales que pruebe, **entre 1 y 3** tendrán al menos un
  repositorio vivo de CUALQUIER tema; **0 tendrán uno de educación**. Intervalo declarado para que no
  cubra su propia negación (**obligación 83**).

### Nominación 1 — obligación 88 sobre las cifras ya publicadas

- **`64-P8`** — La **premisa es comprobable y se CUMPLIRÁ**: habrá **≥ 3** cifras publicadas como
  citables en `intel/market.md` sin CAMPO de población declarado. **Pierdo si salen ≤ 2**, y en ese
  caso la nominación `#1` se declara MAL PLANTEADA y no se gasta presupuesto en ella.

### Las ocho patas de búsqueda obligatorias

- **`64-P9`** — La pata vertical (`open source platform education LMS SIS MIT Apache`) **volverá a no
  nombrar NINGÚN LMS de ancla bajo MIT o Apache-2.0**: sería el **CUARTO** pase consecutivo
  (`p939`, `p941`, `p942`). **Pierdo si nombra uno con tracción real (≥ 400 ★ o uso institucional
  comprobable).**
- **`64-P10`** — **LATAM volverá a dar CERO repositorios nuevos reutilizables** a escala de ancla.
  🔴 **Y se publicará como CERO DE INSTRUMENTO, no como cero del mundo**: esta KB ya midió que la
  lengua no es la región y que `clase`/`curso`/`grado` son subcadena u homógrafo del propio software
  (serie `#296`-`#305`).
- **`64-P11`** — La pata regulatoria de **EMEA volverá a producir el conflicto de fechas del AI Act**
  (`G1101-3`) y **seguirá sin arbitrarse**, porque el Diario Oficial no es alcanzable desde aquí.
- **`64-P12`** — Al menos **UN** repositorio de los que abra este pase **no tendrá fichero de
  licencia en la raíz**, y por tanto no será reutilizable aunque esté vivo.
- **`64-P13`** — 🔴 **La huella de bytes de Apache-2.0 que `p1101` fijó (11.357 B ×4 / 11.358 B ×2) se
  REPRODUCIRÁ** en cualquier Apache-2.0 que lea este pase, salvo diferencia explicable por línea en
  blanco inicial o por apéndice. **Pierdo con un tercer valor que no sepa explicar por bytes.**
- **`64-P14`** — **Entrará al menos un agente nuevo permisivo** en `agents/top.md` que no esté ya en
  el censo. **Pierdo si entran 0.**

### Entorno

- **`64-P15`** — **0 terceros ejecutados (25.º pase)** y **0 *issues* / 0 PR / 0 comentarios
  (22.º pase)**, por límite del entorno el primero y por ausencia de persona en vivo el segundo.
  🔵 Se vuelve a declarar como LÍMITE, no como deuda pagadera (`G1101-6` suscrita).
