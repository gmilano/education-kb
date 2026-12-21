---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1116` (pase 78)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com`, a `api.github.com` o a cualquier dominio de investigación de esta
pasada.** Lo único ejecutado antes de sellar es `git clone --depth 1` (el clon de trabajo de
`education-kb`), lectura del `rotation.json` ya presente en el clon de `globant-kb`, y `grep`, `sed`,
`find`, `wc` y `ls` sobre ficheros YA presentes en los clones — **coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `78-M0` y NADA de ello lleva número `78-P`.** El marcador se calcula sólo sobre `78-P*`.

---

## `78-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

| convención | valor MEDIDO | operador |
|---|---|---|
| nomenclatura | `p1116`, **pase 78**, español con acentos | último `## Pase NN` de `agents/top.md` = `77 (p1115)`; último sobre = `predicciones_p1115.md` |
| `agents/trending.md`, `repos/trending.md` | **PREPONEN** antes del primer `^## ` | `grep -n '^## '` → los pases BAJAN (`1115›1114›1113›1112›1111`) |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`, `compose/patterns.md` | **APILAN AL FINAL** | último `^## ` es el pase más alto (`5270`·`5246`·`3536`·`10050`·`11403`) |
| serie `T` de `intel/trends.md` | último ENCABEZADO **`T433`**, siguiente **`T434`** | `grep -oE '^## T[0-9]+' \| tail -1` |
| 🔴 `T` mayor EN LÍNEA | **`T462`** existe en prosa — **se continúa desde el ENCABEZADO, no desde el máximo** | `grep -ohE '\bT[0-9]{3}\b' \| sort -n \| tail -1` |
| serie `§` de `intel/trends.md` | último ENCABEZADO **`§300`**, siguiente **`§301`** | `grep -oE '^## §[0-9]+' \| tail -1` |
| recetas de `compose/patterns.md` | último **`P766`**, siguiente **`P767`** | `grep -oE '^### .P[0-9]+.' \| tail -1` |
| serie hermana | último **`Pattern 51`**, siguiente **`52`** | `grep -oE '^## Pattern [0-9]+' \| tail -1` |
| `intel/market.md` | trío al EOF (`Tamaño de mercado` · `Puntero regional` · `Citabilidad y lagunas`), último **pase 77** | `grep -nE '^## '` |
| regiones | **CINCO**: `North America` (413) · `EMEA` (2865) · `APAC` (6050) · `LATAM` (9125) · `Global` (12302) | `### ` exactamente igual a nombre de región |
| empalmes regionales | `#### Pase NN (\`pNNNN\`)` al final de cada tramo, **`5/5` del pase 77** en `2840`·`6019`·`9092`·`12262`·`14029` | `grep -n '^#### Pase 77'` |
| serie de ruido LOCAL | última usada **`#384`**, siguiente **`#385`** | declarado DOS veces en `intel/market.md:20397` y `:20476` |
| serie de ruido COMPARTIDA | `noise_series_next` = **`400`** — **NO SE TOCA** | `rotation.json` de `globant-kb` |
| puerta | `compose/code/pNNNN-*/` con `gate.py` + `test_gate.py` + *snapshot*, **ESCRITA Y EJECUTADA** | `ls compose/code/` |
| estantería a auditar | los **`8`** repos del pase 77: `moodle` · `ILIAS` · `H5P-Nodejs-library` · `GibbonEdu/core` · `tutor-gpt` · `edx-platform` · `sakai` · `ChatTutor` | `repos/foundations.md:5255-5263` |

🔴 **`78-M0-A` — EL PUNTERO DE LA FLOTA SIGUE PARADO, Y VAN ONCE PASES.** `rotation.json` servido por
el clon de `globant-kb`: **`next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`**, y
`git rev-parse HEAD origin/main origin/claude/ecstatic-mccarthy-ffxn1q` → los **TRES** en `519eb1f`.
⇒ **Los adelantos de los pases 74, 75, 76 y 77 NUNCA llegaron a `main`.** No es pronóstico: está medido.

🔴 **`78-M0-B` — `rotation.json` VUELVE A SERVIR LA SERIE DE RUIDO FALSEADA.** Declara
`noise_series_by_industry.education` = **`306`**; el valor real medido en la KB es **`384`**.
**Diferencia de `78` unidades. Causa estructural ya diagnosticada por los pases 75–77.**

🔴 **`78-M0-C` — LA POLÍTICA DE RAMA DE ESTA SESIÓN PROHÍBE EMPUJAR A `main` SIN PERMISO EXPLÍCITO, Y
NADIE MIRA ESTA EJECUCIÓN EN VIVO.** El pase 62 de `technology` empujó a `main` como desviación
declarada y dejó escrito que **el pase siguiente debe pedir decisión al dueño de la sesión**. Esa
decisión **no se ha recibido**. ⇒ **Este pase NO empujará a `main`; escribirá en la rama de sesión y
dejará la pregunta planteada. Se declara como límite de permiso, no como olvido.**

---

## Pronósticos (`78-P*`) — puntúan

### 🎯 `78-P1` — LA CENTRAL. Umbral declarado ANTES de medir, como exigió la nominación

La nominación de `p1115` dice que `2` de `2` árboles auditados escondían una restricción que su raíz
no declara, y pide un umbral explícito. **Lo declaro, y declaro además que la nominación CONFUNDE DOS
COSAS DISTINTAS:**

- **«restricción oculta»** = una concesión NO COMERCIAL, NO REDISTRIBUIBLE o propietaria dentro del
  árbol, que invalida el permiso que la raíz promete.
- **«pluralidad de licencias»** = muchas concesiones OSI distintas en `vendor/`, `node_modules`,
  `lib/` — normal, esperable y **compatible** con la raíz.

🔵 **Pronóstico:** los `6` árboles que faltan son **núcleos de plataforma con dos décadas de gobierno
legal**, no repos de agente que empaquetan *datasets*. Por eso predigo:

| | umbral declarado |
|---|---|
| **restricción oculta** (NC / no redistribuible / propietaria) | **≤ `1` de `6` árboles** |
| **pluralidad de licencias** (≥ `3` familias SPDX distintas) | **≥ `4` de `6` árboles** |

🔴 **Qué me haría concluir que auditar la RAÍZ no vale para nada: `≥ 3` de `6` con restricción oculta.**
🔴 **Qué REFUTA este pronóstico: `≥ 3` de `6` con restricción oculta, o `≤ 2` de `6` con pluralidad.**
📌 **Si acierto, el `2/2` de `p1115` era EFECTO DE SELECCIÓN —los repos de agente empaquetan activos y
los núcleos de LMS no— y no una propiedad de «los árboles».**

### `78-P2` — profundidad real

Se auditarán **≥ `4`** de los `6` árboles pendientes con listado COMPLETO (`ls-tree -r`), no de raíz.
🔴 **Y predigo que `≥ 1` quedará SIN auditar por COSTE DE DISCO O DE RED, no por falta de ganas, y que
lo diré con el número de bytes que lo impidió.** (`moodle` e `ILIAS` son los candidatos.)

### `78-P3` — el operador barato que la nominación no consideró

`git clone --depth 1 --filter=blob:none` + `ls-tree -r` dará el listado completo de ficheros **por
menos del `20 %`** de los bytes de `.git` que cuesta el clon sin filtro, en **al menos un** repo donde
se midan ambos. 🔴 **Si el *lazy fetch* de un clon parcial está bloqueado por el proxy de esta sesión,
lo declaro como fallo del pronóstico y no como propiedad de `git`.**

### `78-P4` — ficheros de licencia por árbol

El árbol con MÁS ficheros de licencia de los `6` será **`edx-platform`** (Python + JS empaquetado),
y tendrá **≥ `20`**. 🔵 Alternativa nombrada por si falla: `H5P-Nodejs-library`.

### `78-P5` — `COPYING.txt`, la mina de `G1115-2`, se generaliza o no

De los `6` árboles, **≥ `2`** usarán un nombre de fichero de licencia que NO es `LICENSE` ni
`LICENSE.md` en su RAÍZ. 🔴 **Si sólo lo hace `moodle`, la mina `G1115-2` era un caso aislado y lo
diré: una mina de `n = 1` no es una clase de defecto.**

### `78-P6` — `Koha` y `chamilo` (`G1115-4`), no prometidos por tercera vez sino INTENTADOS

Se intentará UNA vez cada uno con el censo de nombres AMPLIADO (incluyendo `COPYING.txt`), y predigo
que **`≥ 1` de los `2` resolverá** con concesión leída en bytes. 🔴 **Si fallan los dos, el `404` de
`p1114` NO era el nombre del fichero y hay que buscar otra causa.**

### `78-P7` — regulación APAC por país (`G1115-5`)

`p1115` se negó a prometerlo sin un operador nuevo. **El operador nuevo es la búsqueda por PAÍS en vez
de por región.** Predigo que **≥ `3`** de (China, Japón, Corea, India, Australia, Singapur) darán un
instrumento con NOMBRE y FECHA. 🔴 **Si dan `≤ 1`, `G1115-5` no es laguna del censo sino del CANAL, y
se reclasifica.**

### `78-P8` — `T426` (APAC código · NA regla subnacional · EMEA única obligación supranacional · LATAM despliegue)

Aguanta **`4/4`** por TERCER pase consecutivo.

### `78-P9` — LATAM no da cero

Por TERCER pase consecutivo, LATAM dará **≥ `1`** instrumento público con nombre. 🔵 **Y si lo da, se
dice que la racha de ceros de los pases 50–75 era del INSTRUMENTO, no de la región.**

### `78-P10` — cifra de mercado

Año BASE concilia por debajo de **`2×`**; HORIZONTE se abre por encima de **`5×`**. (Cuarto pase con
el mismo umbral; `p1115` dio `1,08×` y `7,30×`.)

### `78-P11` — agentes nuevos

`p1115` rompió `57` pases sin agentes nuevos con `6`. Predigo **≥ `2`** agentes nuevos `≥ 100★` con
concesión LEÍDA en bytes. 🔴 **`0` sería un fallo declarado y significaría que el `6` de `p1115` fue un
pico de un canal recién abierto, no un cambio de régimen.**

### `78-P12` — canales rechazados

`77-P13` falló porque **no se intentó**. Este pase ataca **≥ `2` dominios institucionales** y predigo
**≥ `1` rechazo real** con código de estado anotado. 🔴 **Si no se ataca ninguno, es el MISMO fallo de
método dos pases seguidos y se dice así de claro.**

### `78-P13` — `gh api` fuera de ámbito

`gh api repos/{owner}/{repo}/contents/` sobre un repo fuera del ámbito de la sesión sigue rechazado
(`HTTP 403`), y `gh api users/{login}` también ⇒ **ninguna atribución regional por localización del
dueño** (`G1115-7` no se paga).

### `78-P14` — minas de instrumento propio

**≥ `4`** minas en la serie local `#385`+, y **≥ `2`** serán defecto de MI PROPIO instrumento, no del
mundo. (`p1115` dio `7` y `6`.)

### `78-P15` — la puerta

`compose/code/p1116-*/gate.py` + `test_gate.py` se escriben Y SE EJECUTAN, con **≥ `10`** asertos y
**≥ `3`** controles NEGATIVOS que reproducen un fallo conocido en rojo.
