---
industry: education
region: Global
updated: 2026-12-21
---

# Sobre de predicciones — `p1120` (pase 82)

🔴 **SELLADO ANTES DE LA PRIMERA BÚSQUEDA WEB Y ANTES DE LA PRIMERA LLAMADA A LA API DE GITHUB.**
Copia fuera del repo en el *scratchpad* de sesión; se re-verifica BYTE A BYTE al cerrar.

## 0. Lo medido ANTES de sellar (no es predicción, es línea base)

- Puntero de la flota contra `origin/main` de `globant-kb`, no contra el clon: `next: 8`,
  `last_industry: technology`, `last_updated: 2026-12-19`, `HEAD == origin/main == 519eb1f`.
  ⇒ **decimosexto pase consecutivo parado, y el commit es EL MISMO que midió el `p1119`.**
- Rama de sesión: `claude/ecstatic-mccarthy-dedjew` (el `p1119` corrió en `cnk2za`, el `p1118` en
  `7rkvjv`) ⇒ **sesión NUEVA otra vez; ninguna autorización viaja hasta aquí.**
- Series medidas en código: `agents/top.md` último `## Pase 81`; `intel/trends.md` último
  encabezado `T464` y `§304`; `compose/patterns.md` `P782` y `Pattern 55`; `intel/market.md` cinco
  `### <Región>` en líneas `413 · 2982 · 6295 · 9506 · 12813` con empalme `#### Pase 81` `1/1/1/1/1`;
  serie de ruido LOCAL siguiente libre `#408`; `noise_series_next` compartida `400`.
- Instrumentos, con control negativo, ANTES de sellar: `curl -sI` da **`403` tanto para
  `HKUDS/DeepTutor` (vivo) como para `gmilano/repo-inventado-control-1120` (inventado)**;
  `gh api repos/...` fuera de ámbito devuelve cuerpo de rechazo con **`exit 0`**;
  `git ls-remote --exit-code` da **ALIVE / DEAD** correctamente.

## 1. Predicciones de la nominación 1 — ¿es el relicenciamiento una CLASE o un SINGLETON?

**Censo: historia del fichero de licencia de los árboles ya censados en esta KB, por
`clone --filter=blob:none --no-checkout` + `git log -- <fichero de licencia>`. Población declarada
AQUÍ: los `20` *slugs* más citados de las tres tablas vivas.**

- **`82-P1`** — 🔴 **UMBRAL DECLARADO ANTES DE MEDIR: si `≥ 3` de la población censada muestran
  CAMBIO de concesión en su historia, el relicenciamiento es una CLASE y la diligencia con fecha
  entra como obligación permanente. Si sólo aparece `DeepTutor`, es un SINGLETON y se etiqueta como
  tal.** Predigo **CLASE**, con `3`–`6` árboles afectados.
- **`82-P2`** — predigo que **al menos `1` de los cambios detectados irá en dirección PERMISIVA→
  COPYLEFT o entre copylefts**, no sólo copyleft→permisiva como `DeepTutor`.
- **`82-P3`** — predigo que **`≥ 1` árbol tendrá MÁS DE UN fichero de licencia a lo largo de su
  historia** (`LICENSE` + `COPYING`, o renombrado), y que el `git log` de un solo nombre lo
  OCULTARÍA. Es el control que decide si mi propio operador falla permisivo.
- **`82-P4`** — predigo que **el número de *commits* que tocan el fichero de licencia NO es el
  número de cambios de concesión**: habrá `≥ 2` árboles con *commits* sobre el fichero que NO mueven
  la concesión (año de copyright, titular, formato). **Contar *commits* sobrestima.**

## 2. Predicciones sobre los instrumentos

- **`82-P5`** — predigo que la mina `#407` del `p1119` («`curl` devuelve `000` para TODO host»)
  **queda REFUTADA hoy en su forma literal**: ya medí `403` para `github.com`. Predigo que el `000`
  aparece **sólo** en hosts que la política de red bloquea, y que por tanto **`curl` sí distingue
  «host alcanzable» de «host bloqueado», pero NO «repo vivo» de «repo inventado».**
- **`82-P6`** — predigo que `git ls-remote` **discrimina existencia a coste muy inferior al del clon
  completo**, y que por tanto **`81-L7` («el único operador con poder discriminante es clonar
  entero») está DEMASIADO FUERTE: el clon hace falta para los BYTES de la licencia, no para la
  EXISTENCIA.**

## 3. Predicciones de investigación (las que paga el disparador)

- **`82-P7`** — predigo que **las `4` regiones dan material y NINGUNA da cero**, y que **LATAM no da
  cero por SÉPTIMO pase consecutivo**.
- **`82-P8`** — predigo que **la cifra de mercado de IA educativa seguirá NO CITABLE en primaria**
  (séptimo pase) **por límite de red (`81-L10`), no por falta de búsqueda**, y que la dispersión
  entre estimaciones secundarias del MISMO año base será **`≥ 2×`**.
- **`82-P9`** — predigo **`0`–`2` agentes NUEVOS** por encima de `100★` que no estén ya entre los
  `~697` *slugs* censados en `agents/top.md`. **El `p1119` sacó `1` y midió saturación del
  `topic:ai-tutor`; predigo que la saturación se confirma.**
- **`82-P10`** — predigo que **`rotation.json` de `globant-kb` seguirá sirviendo
  `noise_series_by_industry.education` = `306`**, cifra falsa frente al valor real medido `408`,
  **porque la corrección se escribe en la rama de sesión y `main` nunca la recibe.**

## 4. Predicción de proceso

- **`82-P11`** — predigo que **`gmilano/education-kb` NO estará en el conjunto autorizado de la
  sesión y hará falta `add_repo` con `access: push`** (sería la decimotercera industria consecutiva).
  🟢 **YA OCURRIÓ antes de sellar: se declara como ACIERTO ANTICIPADO, no como predicción ciega.**
- **`82-P12`** — predigo que **este pase NO empujará a `main`** y que la decisión del dueño sobre el
  puntero **seguirá sin recibirse**, porque el disparo es PROGRAMADO y nadie mira en vivo.
