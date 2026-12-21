---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1117` (pase 79)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com`, a `api.github.com` o a cualquier dominio de investigación de esta
pasada.** Lo único ejecutado antes de sellar es `git clone --depth 1` (el clon de trabajo de
`education-kb`), la lectura del `rotation.json` ya presente en el clon de `globant-kb`, y `grep`,
`sed`, `find`, `wc`, `ls` y `git log` sobre ficheros YA presentes en los clones — **coste de red de
investigación cero**.

🔵 **Convenciones medidas EN CÓDIGO antes de sellar, no heredadas de la prosa:** último `## Pase 78`
en `agents/top.md`; último encabezado `T441` y `§301` en `intel/trends.md`; `P770` y `Pattern 52` en
`compose/patterns.md`; `agents/trending.md` y `repos/trending.md` con las fechas BAJANDO desde el
primer `^## ` (`1116 › 1115 › 1114 › 1113`); `## Opportunities by region` único con CINCO tramos
(`North America` 413, `EMEA` 2897, `APAC` 6118, `LATAM` 9240, `Global` 12453). Serie de ruido LOCAL
en `#392`. Puerta en `compose/code/p1117-*/`.

⚠️ **Corrección de una advertencia heredada, medida y no supuesta:** el `p1116` dejó escrito que
«`/tmp` no sobrevive entre llamadas de `Bash`». **Es FALSO en esta sesión:** `/tmp/education-kb`
sobrevivió a `7` llamadas consecutivas y se verificó con `ls -d`. Se sella la corrección ANTES de
usarla.

---

## La predicción central

### `79-P1` — la auditoría profunda de `chamilo` y `Koha`, CON EL UMBRAL DECLARADO ANTES

La nominación `1` del `p1116` pide auditar los dos árboles que quedaron indeterminados. El censo
vigente es **`1` restricción oculta en `8` árboles** (la de `Sakai`).

**Predigo: `0` de `2` esconden una restricción no comercial que su raíz no declare** ⇒ la tasa pasa a
**`1` de `10`** y la afirmación «auditar la raíz basta para los NÚCLEOS DE LMS» se mantiene.

🔴 **Cláusula de refutación, escrita antes de medir y no negociable después:**

- Si **`≥ 2` de `2`** esconden algo ⇒ tasa `3/10` = `30 %` ⇒ **RETIRO la afirmación sin matizarla.**
- Si **exactamente `1` de `2`** ⇒ tasa `2/10` = `20 %` ⇒ **la afirmación queda DEGRADADA a «la raíz
  basta en `4` de cada `5` núcleos», y se publica con la tasa pegada, nunca sola.**
- 🔵 **`Sakai` no cuenta como núcleo de LMS exculpatorio: es exactamente un núcleo de LMS, y por eso
  la afirmación ya nació herida.**

---

## Predicciones de método e instrumento

### `79-P2` — el coste del operador barato

`git clone --filter=blob:none --no-checkout` sobre `chamilo/chamilo-lms` y `Koha-Community/Koha`:
**`.git` combinado `< 20.000.000 B`**, y **`≤ 5 %`** del tamaño de un `--depth 1` con *checkout* de
los mismos dos árboles. (`78-L1` midió `1,5 %` sobre `GibbonEdu/core`.)

### `79-P3` — el patrón de licencias por SUFIJO no pierde ficheros

El patrón corregido en `#387` (sufijo, no prefijo) encuentra en `chamilo` + `Koha` **`≥ 1` fichero de
concesión cuyo nombre base NO empieza por `LICENSE`/`COPYING`/`NOTICE`**, del tipo
`<artefacto>.license.txt`. Si da `0`, **digo que `#387` fue una mina de `n = 1` sobre `Sakai` y no una
clase de defecto** — exactamente como `78-P5` obligó a decir de `#385`.

### `79-P4` — el falso positivo de contenido reaparece

El censo por CONTENIDO (`grep -rli 'noncommercial\|non-commercial\|NC 4.0'`) dará **`≥ 1` falso
positivo** del tipo ya catalogado (`F1` texto GPL argumentando, `F2` catálogo de licencias
seleccionables, `F3` cadena de interfaz traducida), y **lo nombro antes de descartarlo**.

### `79-P5` — el control negativo que SÍ discrimina

`raw.githubusercontent.com` separa los brazos otra vez: **`≥ 8` slugs reales × `HTTP 200`** frente a
**`2/2` slugs inventados × `HTTP 404`**. 🔴 **Y NO se usa `gh api search/repositories` como censo de
vivacidad: `#390` midió que un cuerpo `422` leído con `--jq` informa MUERTO un repo vivo.**

### `79-P6` — los dos canales rechazados siguen rechazados, y siguen mintiendo con `exit 0`

`gh api users/{login}` y `gh api repos/{o}/{r}/contents/` fuera de ámbito: **`HTTP 403` los dos, y
`exit 0` los dos.** (`62-L4`, reconfirmado en `78-P13`.)

### `79-P7` — el canal primario institucional sigue cerrado

**`≥ 4` de `4`** dominios institucionales atacados serán rechazados (`connect_rejected` / `HTTP 403`
/ `ENOTFOUND`). ⇒ **ninguna cifra regional de este pase estará verificada en primaria, y todas se
etiquetan.** (`G1116-1`.)

---

## Predicciones sobre el mundo

### `79-P8` — APAC por país: Corea, Japón, Singapur

La consulta POR PAÍS (no por región) dará **`≥ 2` de `3`** con instrumento de nombre Y fecha.
🔵 **Nombro el más probable antes de buscar: COREA** (la KB ya afirma que su *AI Basic Act* está en
vigor, y esa celda está sin verificar desde hace pases).
🔴 **Cláusula: si da `0` de `3`, el cero deja de ser «laguna del censo» y se publica como cero DEL
MUNDO para esos tres países** — es la mitad de `G1116-2` que el `p1116` dejó explícitamente abierta.

### `79-P9` — `T426` aguanta `4/4`

APAC pone el CÓDIGO, NA la REGLA SUBNACIONAL, EMEA la ÚNICA OBLIGACIÓN SUPRANACIONAL, LATAM el
DESPLIEGUE. Cuarto pase consecutivo.

### `79-P10` — LATAM no da cero

Cuarto pase consecutivo con al menos un instrumento LATAM con nombre y fecha.

### `79-P11` — agentes nuevos

**`≥ 2`** agentes de educación nuevos con **`≥ 100★`** y la concesión **leída en bytes hoy**. (El
`p1114` rompió una racha de `57` pases; el `p1115` y el `p1116` dieron `≥ 2`. Si da `< 2`, digo que la
racha de tres se acabó y no lo escondo entre los aciertos.)

### `79-P12` — la constante MIT

Los ficheros `MIT` nuevos que se lean medirán **`1.060`–`1.080 B`**. (`p1116`: `1.067`–`1.069 B`
sobre tres ficheros.) 🔵 **Y el que se salga del rango NO será `MIT`**, como pasó con
`open-tutor-ai-CE` (`1.531 B` ⇒ `BSD-3-Clause`).

### `79-P13` — `Sakai` y los artefactos de Sun

**`≥ 1`** de los `4` `artifactId` de Sun aparecerá en un `pom.xml` del árbol actual ⇒ **no es residuo
histórico, está en el *build*.** 🔴 **Si da `0` en los `4`, el hallazgo del `p1116` pasa de «bloquea un
encargo» a «documenta un árbol», y lo digo con esas palabras.**
⚠️ **Riesgo declarado: `Sakai` NO está en el clon de esta sesión** (el `p1116` lo clonó en su propia
pasada). Si re-clonarlo no cabe en el presupuesto, **`79-P13` NO PUNTÚA y se declara no intentada, no
pendiente por imposibilidad** — la honestidad que `G1116-5` y `G1116-6` ya obligan.

---

## Predicciones sobre la propia pasada

### `79-P14` — tamaño de mercado

**NO se abre ninguna fuente de tamaño de mercado nueva** y por tanto **`79-P14` NO PUNTÚA**: se
declara ANTES, no se cobra DESPUÉS. El canal primario está cerrado (`G1116-1`) y la nominación `4`
del `p1116` dice explícitamente que prometerlo sin canal nuevo es prometerlo por segunda vez.
🔴 **Las cifras `1,08×` / `7,30×` son HEREDADAS del `p1115` y no se usan como hallazgo.**

### `79-P15` — minas

**`≥ 3`** minas en la serie local `#392`+, y **`≥ 2`** serán defecto de MI PROPIO instrumento, no del
mundo. 🔵 **Bajo el umbral a propósito respecto al `≥ 4` del `p1116`: ese pase dio `7` porque tocó
tres operadores nuevos de `git`; este pase reutiliza operadores YA medidos, así que predecir `≥ 4`
sería predecir que mis instrumentos empeoran sin razón.**

### `79-P16` — la puerta

`compose/code/p1117-*/gate.py` + `test_gate.py` + *snapshot* se escriben Y SE EJECUTAN, con **`≥ 10`**
asertos y **`≥ 3`** controles NEGATIVOS que reproducen en rojo un fallo conocido (`#387` prefijo,
`#390` cuerpo `422`, `#391` control que no discrimina).

### `79-P17` — el puntero de la flota

`rotation.json` seguirá en `next: 8` al abrir, **decimotercer pase parado**, y este pase **NO lo
empujará a `main`**: la política de rama de la sesión lo prohíbe sin permiso explícito y **nadie mira
esta ejecución en vivo**. Se escribirá en la rama de sesión y se declarará.
🔴 **Predicción incómoda y la hago igual: el `p1116` dijo que la decisión era del dueño; si nadie la
toma, el `p1118` escribirá esta misma línea por decimocuarta vez.**
