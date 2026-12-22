---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — Pase 108 (`p1146`, 2026-12-22)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
🔴 **DECLARACIÓN DE IMPUREZA, POR DELANTE Y SIN ESCONDERLA: este sobre NO se sella antes del primer
`git clone`.** El `clone` de `gmilano/education-kb` ocurrió ANTES, porque las convenciones de esta casa se
miden en código sobre el árbol y sin árbol no hay nada que medir — misma impureza declarada por el `p1140`
al `p1145`, y por la misma razón. **Tampoco precede a los `grep` locales de §0, ni a los `git ls-remote` /
`git show` sobre `gmilano/globant-kb`, que son lecturas del puntero de rotación y del propio árbol.**
**Ninguna búsqueda web y ninguna llamada a la API de GitHub preceden a este fichero.** Copia fuera del
repositorio en el *scratchpad* de la sesión; se re-verifica `cmp -s` al cerrar.
**Serie de ruido LOCAL: este pase usará `#585`–`#592`.**

---

## §0 — MEDICIONES PREVIAS (no son predicciones: están tomadas y se declaran como tales)

| Hecho | Valor medido al abrir | Operador |
|---|---|---|
| `rotation.json` en `origin/main` de `gmilano/globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `git show origin/main:rotation.json` |
| Último *commit* que tocó `rotation.json` en `main` | `3405430`, **`2026-12-19T22:01:03+00:00`** | `git log origin/main -1 --format='%h %cI' -- rotation.json` |
| **Antigüedad del puntero al abrir este pase** | **`2` días `12` horas `35` min** (`2026-12-22T10:36:18Z`) | `date -u` menos `%cI` |
| `HEAD` de `gmilano/education-kb` al clonar | `7a03001`, **`2026-12-22T09:54:41+00:00`**, *pase* `107` / `p1145` | `git log -1 --format='%h %cI %s'` |
| Distancia entre el cierre del `p1145` y la apertura de ESTE pase | **`41` minutos** | ídem |
| Pases de `education` fechados el `2026-12-20` o después | **`57`** (el `p1145` midió `56`) | `grep -cE '^## .2026-12-2[0-9].' agents/trending.md` |
| Secciones de pase totales en `agents/trending.md` | **`205`** | `grep -cE '^## .2026-' agents/trending.md` |
| Ramas `claude/ecstatic-mccarthy-*` en `origin` de `globant-kb` | **`3191`** (`p1145` midió `3190`; `p1144`, `3189`; `p1143`, `3188`) | `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*' \| wc -l` |
| Ramas TOTALES en `origin` de `globant-kb` | **`3193`** | `git ls-remote --heads origin \| wc -l` |
| Tendencias `T` distintas | **`664`**, máximo `T664` ⇒ siguiente libre **`T665`** | `grep -hoE '^#{2,4} .?T[0-9]+' intel/trends.md \| grep -oE '[0-9]+' \| sort -n -u \| wc -l` |
| Recetas `P` distintas | **`416`**, máximo de ENCABEZADO **`P858`** ⇒ siguiente libre **`P859`** | `grep -ohE '^#{2,5} .?P[0-9]+' compose/patterns.md \| grep -oE '[0-9]+' \| sort -n -u \| wc -l` |
| Serie hermana `Pattern` | máximo **`Pattern 83`** ⇒ siguiente libre **`Pattern 84`** | `grep -ohE '^#+ *.?Pattern [0-9]+' compose/patterns.md \| grep -oE '[0-9]+' \| sort -n \| tail -1` |
| Serie de ruido LOCAL | máximo **`#584`** ⇒ siguiente libre **`#585`** | `grep -hoE '#5[0-9][0-9]' <5 ficheros> \| sort -n \| tail -1` |

🔴 **El puntero de rotación se mide al abrir por SEXTO pase consecutivo y sigue congelado. Este pase NO
hereda el número: lo vuelve a medir y lo publica arriba.**

---

## §1 — PREDICCIONES (a valor, falsables, selladas)

### `108-P1` — las `4` consultas globales del *prompt*, `25.ª` corrida
**Predigo `0` agentes nuevos adoptables**, y que los devueltos serán un subconjunto de los `12` ya
censados (`OpenHands`, `Flowise`, `Langflow`, `browser-use`, `Dify`, `DeepTutor`, `llamatutor`,
`AI-For-Beginners`, `OpenEduCat`, `ChinaTextbook`, `hermes-agent`, `moodle-ai-skill-navigator`).
**Confianza ALTA.** Si sale `≥1` alta, la predicción FALLA y el agotamiento declarado por `24` pases
queda matizado.

### `108-P2` — nominación `1`: `G1145-1`, el cruce `permitted × local` de `exams.csv`
`p1145` midió `1.189` fichas, `597` `permitted` (`50,2 %`), `108` `verified` (`9,1 %`).
🎯 **PREDIGO A VALOR: de las `597` `permitted`, las que además tengan `availability == local` serán
`≤ 150`, y lo más probable entre `90` y `130`.** Razón: `983` de `1.189` están `indexed` y sólo `108`
`verified`; un corpus que se indexa más deprisa de lo que se descarga tiene el `local_path` vacío en la
mayoría de sus fichas. **Si salen `>150`, FALLO; si salen `0`, también FALLO** (sería un esquema sin esa
columna poblada, no un filtro).

### `108-P3` — nominación `2`: ¿se cae el `0` de LATAM con un token COMÚN?
`107-L1` dice que un `0` regional es propiedad del VOLUMEN del token. EMEA se cayó con `Matura` (`2.848`).
🎯 **PREDIGO que LATAM TAMBIÉN se cae: `≥4` altas** (repos de materia educativa, no censados, con
concesión leída en bytes) **entre `prova`, `simulado`, `olimpíada` y `concurso público`.**
🎯 **Y predigo los `total_count` a valor:** `prova` **`>2.000`** (palabra común portuguesa e italiana);
`simulado` **entre `300` y `1.500`**; `olimpíada` **entre `150` y `800`**; `concurso público` **`<300`**.
**Si LATAM NO se cae, `107-L1` queda ACOTADA A EMEA y se dice así, sin rescatarla.**

### `108-P4` — atribución del ruido de los tokens LATAM, declarada ANTES de consultar
🎯 **Predigo que `prova` es el MÁS contaminado de los cuatro y que `≥4` de sus `6` primeros por estrellas
NO son educación**, por dos vías simultáneas: *«prova»* = **prueba/test en portugués e italiano** (suites
de test, *proof-of-concept*, demos) y `prova` como nombre de producto. 🎯 **Y predigo que el token más
limpio de los cuatro será `simulado`** (uso casi exclusivamente escolar en Brasil), **no `olimpíada`**,
que debe colisionar con los **Juegos Olímpicos** y con olimpiadas de programación no escolares.

### `108-P5` — nominación `3`: `G1145-3`, atribución de `baccalaureat` (`434`)
🎯 **Predigo `≥3` de los `6` primeros por estrellas EN PLANO** (materia educativa francófona real), es
decir **más limpio que `EBAU` (`0/6`) y que `Bagrut` (`0/6`)** y comparable a `Tawjihi` (`3/6`).
Razón: `baccalaureat` es un token largo, específico y sin homógrafo de producto conocido.
🔴 **Riesgo declarado: la grafía sin tilde puede partir la población contra `baccalauréat`.**

### `108-P6` — las tres lagunas regionales heredadas
🎯 **Predigo que las tres siguen ABIERTAS y lo digo antes de buscar:** `G1142-4` (APAC sin norma
localizada citable de `2026`, sería el `10.º` pase), `G1144-2` (LATAM sin ley nacional de IA en educación
aprobada en `2026`, `3.er` pase) y `G1142-3` (África sin cifra de `2026`, `10.º` pase).
**Un acierto aquí NO es información** —es la cuarta vez que se predice lo mismo— **y por eso se declara
como control, no como hallazgo.**

### `108-P7` — deriva de contadores
🎯 **Predigo DERIVA CERO** en `intel/trends.md` y `compose/patterns.md`, **por la misma causa que el
`p1145`: este pase MIDIÓ los tres contadores al abrir (§0) en vez de heredarlos del banner.**
El banner vivo de `compose/patterns.md` dice `408` / `P851` y lo dejó el `p1141`: **ya hay deriva
heredada de `8` recetas y `7` en el máximo**, que este pase corrige con el valor medido (`416` / `P858`).

### `108-P8` — el puntero de rotación
🎯 **Predigo que este pase NO puede moverlo en `main`** (el entorno restringe el *push* a la rama
`claude/ecstatic-mccarthy-j5yyd2` y **un disparador programado no es permiso explícito**), y que al
cerrar seguirá en `next: 8` en `origin/main`. ⇒ **Se escribirá en la rama y se escalará al dueño por
`6.ª` vez.** **Esto no es un hallazgo: es una predicción sobre MI PROPIO alcance, y se sella para que no
pueda contarse después como decisión tomada en caliente.**

---

## §2 — LO QUE ESTE PASE NO VA A INTENTAR (declarado por delante)

- ⛔ **Fuentes primarias fuera de GitHub** (`#541`/`#550`): la política de red bloquea TERCEROS; se
  publicará como *snippet* con la fuente nombrada, nunca como byte-verificado.
- ⛔ **`gh api users/{login}`**: rechazado en esta sesión ⇒ ninguna atribución regional por localización
  del dueño.
- ⛔ **Ejecución de código de terceros** (`23.º` pase). **Leer no es ejecutar, y la diferencia se dirá.**
- ⛔ **Acciones hacia fuera** (*issues*, PR, comentarios) sin autorización en vivo: **`0`**, y el caso
  volverá a ser real (los `6`+ repos sin fichero de licencia de `107-F1`).
- ⛔ **Reabrir lo SATURADO:** `NEET`, `ENEM`, `Common Core`, `vestibular`, `Abitur`, `FAFSA`, `EBAU`,
  `Bagrut`, las `19` fichas `GNU`, `OpenEduCat`, `frappe/education`, `Koha`.
