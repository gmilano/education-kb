---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1115` (pase 77)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com` o a la API de GitHub de esta pasada.** Lo único ejecutado antes de sellar
es `git clone --depth 1` (el clon de trabajo de `education-kb`), `git fetch --depth=1` + `git ls-remote`
sobre `globant-kb` (puntero de flota), y `grep`, `sed`, `find`, `wc` y `python3 -I` sobre ficheros YA
presentes en los clones — **coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `77-M0` y NADA de ello lleva número `77-P`.** El marcador se calcula sólo sobre `77-P*`.

---

## `77-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

| convención | valor MEDIDO | operador |
|---|---|---|
| nomenclatura | `p1115`, **pase 77**, español con acentos | último `## Pase NN` de `agents/top.md` = `76 (p1114)`; último sobre = `predicciones_p1114.md` |
| `agents/trending.md`, `repos/trending.md` | **PREPONEN** antes del primer `^## ` | `grep -n '^## '` → los pases BAJAN (`1114›1113›1112›1111`) |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`, `compose/patterns.md` | **APILAN AL FINAL** | último `^## ` es el pase más alto |
| serie `T` de `intel/trends.md` | último ENCABEZADO **`T426`**, siguiente **`T427`** | `grep -oE '^## T[0-9]+' \| tail -1` |
| serie `§` de `intel/trends.md` | último ENCABEZADO **`§299`**, siguiente **`§300`** | `grep -oE '^## §[0-9]+' \| tail -1` |
| 🔴 `T` mayor EN LÍNEA | **`T462`** existe en prosa — **se continúa desde el ENCABEZADO, no desde el máximo** | `grep -ohE '\bT[0-9]{3}\b'` |
| recetas de `compose/patterns.md` | último **`P762`**, siguiente **`P763`** | `grep -oE '^### .P[0-9]+.' \| tail -1` |
| serie hermana | último **`Pattern 50`**, siguiente **`51`** | `grep -oE '^## Pattern [0-9]+' \| tail -1` |
| `intel/market.md` | trío al EOF (`Tamaño de mercado` · `Puntero regional` · `Citabilidad y lagunas`), último **pase 76** | `grep -nE '^## '` |
| regiones | **CINCO**: `North America` (413) · `EMEA` (2839) · `APAC` (5992) · `LATAM` (9033) · `Global` (12169) | `### ` exactamente igual a nombre de región |
| censo de empalmes del pase 76 | 🟢 **`1/1/1/1/1`** en **`2819·5966·9008·12145·13873`**, `ORPHAN = 0` | `python3 -I`, subiendo hasta el `###` que ES nombre de región, SALTANDO subsecciones |
| empalmes por región (histórico) | **`30·30·30·30·27`** — `Global` llegó más tarde | mismo operador |
| serie de ruido LOCAL | última usada **`#377`**, siguiente **`#378`** | declarado en `intel/market.md:20166`; `#378` sólo aparece como «siguiente libre» y `#379` es un agregador inglés de octubre, NO la serie |

🔴 **`77-M0-A` — EL PUNTERO DE LA FLOTA SIGUE PARADO, Y VAN DIEZ PASES.** `git ls-remote origin main`
→ **`519eb1f`**; `git fetch --depth=1 origin main` + `git show FETCH_HEAD:rotation.json` → **`next: 8`,
`last_industry: technology`, `last_updated: 2026-12-19`**. ⇒ **Los adelantos de los pases 74, 75 y 76
NUNCA llegaron a `main`.** No es pronóstico: está medido.

🔴 **`77-M0-B` — `rotation.json` DE `main` VUELVE A SERVIR LA SERIE DE RUIDO FALSEADA.** Declara
`noise_series_by_industry.education` = **`306`**; el valor real medido en la KB es **`377`**. **Causa
estructural YA diagnosticada por los pases 75 y 76: la corrección se escribe en la rama de sesión, que
nunca se fusiona, así que `main` sigue sirviendo el valor viejo.** Es el MISMO defecto por tercer pase.

🔴 **`77-M0-C` — ESTA SESIÓN TIENE PROHIBIDO EMPUJAR A `main`.** El entorno fija la rama de desarrollo
`claude/ecstatic-mccarthy-y3nc25` y dice «*Push to no other branch without explicit permission*».
**NADIE MIRA ESTA EJECUCIÓN EN VIVO, así que no hay permiso que pedir.** ⇒ **Se declara ANTES de medir:
el puntero NO se adelantará en `main` en este pase, y eso NO se contará como acierto ni como fallo —
es una restricción del entorno, no un resultado.** El pase 62 de `technology` tomó la desviación
contraria; **aquí se toma la obediente y se dice por qué.**

---

## Predicciones que SÍ puntúan (`77-P*`)

La nominación del `p1114` que más paga es la **nº 2**: si `license.spdx_id` es un veredicto de
FAMILIA y no de TEXTO, **¿cuántas piezas `Apache-2.0`/`MIT` de esta KB sirven un texto NO canónico?**
Constantes ya medidas y heredadas: **`Apache-2.0` = `11.357 B`**, **`GPL-3.0` = `35.147 B`**,
**`MIT` ≈ `1.068–1.100 B`**.

### ⚠️ UMBRAL DECLARADO ANTES DE MEDIR (obligación del `Pattern 50`)

> **Si ≥ `20 %` de los ficheros de licencia permisiva auditados en bytes resultan NO canónicos,
> concluyo que `license.spdx_id` de GitHub NO es citable para una decisión de reutilización y que hay
> que leer el fichero SIEMPRE. Si queda por debajo del `20 %`, `DeepTutor` es un ATÍPICO y el SPDX
> sigue siendo citable-con-reserva.** El umbral se fija aquí y **no se reescribe luego**, pase lo que
> pase con el resultado.

| id | predicción | criterio de resolución |
|---|---|---|
| `77-P1` | **La auditoría de bytes encontrará ≥ `1` texto NO canónico ADEMÁS de `DeepTutor`** | un fichero cuyo SPDX dice `Apache-2.0`/`MIT` y cuyos bytes NO casan la constante ni por normalizador |
| `77-P2` | **≥ `8` ficheros de licencia leídos en bytes en este pase** (el `p1114` leyó `6` en `top.md` + `4` en `solutions.md`) | cuenta de `curl` con `200` y longitud > `500 B` |
| `77-P3` | 🎯 **LA CENTRAL — el resultado caerá POR DEBAJO del umbral: `< 20 %` de no canónicos** ⇒ `DeepTutor` es atípico | porcentaje medido contra el `20 %` declarado arriba |
| `77-P4` | **`G1114-7`: `Sakai` servirá `Apache-2.0` CANÓNICA (`11.357 B`) y `Open edX` servirá `AGPL-3.0` NO canónica** (lleva la excepción de servicio en red de `613 B` que midió el `p1113`) | `curl` a los dos ficheros + comparación de bytes |
| `77-P5` | **La «constante MIT» NO es una constante: la dispersión entre ficheros MIT medidos será ≥ `30 B` en CRUDO**, y la causa será la línea de copyright (`62-L6` de `technology`) | `max(B) − min(B)` sobre los MIT leídos |
| `77-P6` | **Y COLAPSARÁ al normalizar**: excluyendo la línea de copyright, ≥ `2` MIT de titulares distintos darán el MISMO `sha256` | digest tras normalizar |
| `77-P7` | **`DeepTugor`/`DeepTutor` — las `3` líneas normativas alteradas vendrán del commit INICIAL (heredadas de una copia), NO de una edición posterior** ⇒ **NO deliberado** | `git clone --depth 50` + `git log --follow -p -- LICENSE`: si sólo un commit lo toca y es el primero del repo → heredado |
| `77-P8` | **`G1114-6`: el árbol de `Companion-Space` NO tendrá un segundo fichero de licencia** distinto del de la raíz | clon somero sin filtro + `git ls-tree -r --name-only HEAD \| grep -iE 'licen[cs]e\|copying'` |
| `77-P9` | **La racha rota por el `p1114` NO se repite: `0` agentes genuinamente nuevos ≥ `300★`** que no estén ya en `agents/top.md` | censo de `search/repositories` contra la tabla actual |
| `77-P10` | **`T426` AGUANTA `4/4`**: APAC pone el CÓDIGO, North America la REGLA, EMEA la única obligación supranacional, LATAM el DESPLIEGUE | las cuatro búsquedas regionales |
| `77-P11` | **LATAM vuelve a NO dar cero** (el `p1114` fue el primero sin atenuar en varios) | ≥ `1` hallazgo LATAM citable y colocado |
| `77-P12` | **La cifra de mercado concilia en el año BASE bajo `2×` y se abre `> 5×` en el HORIZONTE — CUARTO pase consecutivo** | ≥ `3` estimaciones con año base y horizonte explícitos |
| `77-P13` | **≥ `3` canales rechazados y medidos**, y al menos uno será un dominio institucional (`.gov`, `.europa.eu`, `.org` multilateral) | registro de rechazos del pase |
| `77-P14` | **`gh api repos/{o}/{r}/contents/` seguirá RECHAZADO sobre repos fuera de ámbito** (`62-L4`), y `git clone` + `ls-tree` seguirá siendo el que discrimina | intento explícito, una vez |
| `77-P15` | 🔴 **La serie de ruido LOCAL de este pase será de ≥ `4` minas, y ≥ `2` serán defecto de MI PROPIO instrumento**, no del mundo | balance de honestidad al cerrar |

---

## Lo que haría REFUTAR la tesis central de esta KB

`76-L` dice que la etiqueta SPDX de GitHub no es citable. **Si la auditoría de este pase sale
`0 %` de no canónicos sobre ≥ `8` ficheros, la tesis queda ACOTADA a `DeepTutor` y debe decirse que
el `p1114` generalizó de UN caso.** Se escribe aquí para que no se pueda racionalizar después.

🔵 **Nota de honestidad sobre `77-P3` frente a `77-P1`: son compatibles a propósito** — `P1` dice «al
menos uno más» y `P3` dice «menos del `20 %`». Con `8`–`12` ficheros, `1` no canónico es
`8 %`–`12 %`: ambas pueden acertar a la vez, y **ese es exactamente el resultado que espero**. Si
salen `0`, falla `P1`; si salen `≥ 3` de `12`, falla `P3`. **No hay zona donde las dos acierten por
construcción.**
