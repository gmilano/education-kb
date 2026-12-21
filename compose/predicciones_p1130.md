---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1130` (pase 92)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Instrumento usado antes de sellar: **sólo `git`** (`git ls-remote`, `git log`, `git rev-list`) y lectura
de ficheros locales (`grep`, `sed`, `stat`). **Ninguna llamada a `search/repositories`, ninguna a
`raw.githubusercontent.com` y ninguna búsqueda web se ha hecho todavía.**

## Lo medido ANTES de sellar — declarado aquí para que **NO** se cobre como hallazgo del pase

(a) **El puntero de la flota, por `git`:** `rotation.json` en `origin/main` de `globant-kb` dice
`next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`, `noise_series_next: 400`; la punta de
`origin/main` es **`519eb1f`** ⇒ **DUODÉCIMA medición del mismo commit** (los pases `81`–`91` midieron las
once anteriores). **Vigésimo sexto pase consecutivo sobre `education`.**
(b) **Mi rama de sesión es `claude/ecstatic-mccarthy-psvw6w`**, está a **`0`/`0`** de `origin/main` y
**todavía NO existe en `origin`** (censo `0`): este pase la creará al empujar.
(c) **`claude/*` en `origin` de `globant-kb`: `3.174`** (el `p1129` midió `3.173`; el `+1` **no es mío**,
porque la mía aún no está empujada). La rama del `p1129`, `…t2pbmw`, **SÍ vive** (censo `1`); el control
inventado `…zzzzzz` **NO** (censo `0`) ⇒ el instrumento discrimina. **Quinta confirmación de `88-L1`.**
(d) **`education-kb` tiene `2` ramas en `origin`** (`main` **`0f86ff8`**, `master` `117e3e2`) y
**`main` es EXACTAMENTE el ingest del `p1129`** ⇒ esta KB se publica bien; lo que no avanza es
`rotation.json`.
(e) 🔴 **UN PASE HERMANO CORRIÓ HOY, `35` MINUTOS ANTES QUE ÉSTE, Y EL DISPARADOR NO LO SABE.** El único
commit de `education-kb` es `0f86ff8` *«ingest: education KB update 2026-12-21 (pase 91 / p1129)»*,
fechado **`2026-12-21T16:57:23Z`**; este pase arranca a las **`17:32Z`**. **El disparador leyó
`next: 8` porque el `p1129` —por política de rama— no adelantó el puntero.** Se declara aquí: **no es un
hallazgo de este pase, es su condición de partida.**
(f) **La numeración, MEDIDA y no heredada, con OPERADOR declarado:** `T531`→**`T532`** (operador:
`grep -hoE '^#{2,5} \`?T[0-9]+'`, máximo real `531`, y el banner **no** estaba rancio por primera vez en
`14` pases); `Pattern 67`→**`Pattern 68`** (operador: encabezado a cualquier profundidad);
`p1129`→**`p1130`**; pase `91`→**`92`**; ruido LOCAL siguiente **`#467`** (declarado libre por el `p1129`
y **no usado**).
(g) 🔴 **EL CONTADOR DE RECETAS NO TIENE UN MÁXIMO, TIENE DOS, Y LA DIFERENCIA NO ES DE PROFUNDIDAD NI DE
VIÑETA — ES DE PROPIEDAD. SE DECLARA ANTES DE SELLAR.** Bajo el operador de encabezado-a-cualquier-
profundidad el máximo es **`P818`** (el que el `p1129` escribió). Bajo *«cualquier token `` `PNNN` ``
en cualquier `.md` de la KB»* el máximo es **`P1065`**, y `P983`, `P1057`–`P1065` **existen como
REFERENCIAS a recetas de OTROS planos de la flota** (`` `P1065` (pass 254) ``), no como recetas de este
fichero. ⇒ **Este pase continúa la serie PROPIA en `P819` y publica el par de máximos con su operador.
No se cobra como hallazgo: estaba medido antes de sellar.**
(h) 🔴 **LA LAGUNA `G1129-2` DECLARA `4` REPOSITORIOS SIN FICHERO DE LICENCIA Y ESTA KB TIENE `5`.** El
quinto es **`Nutlope/llamatutor` (`2.056★`)**, fichado en `repos/foundations.md` con la misma marca
(`404` en `5` rutas). **Medido con `grep` antes de sellar ⇒ no es acierto del sobre.**
(i) El texto de las cinco nominaciones del `p1129` y los puntos de empalme de `intel/market.md`
(`### North America` `413`, `### EMEA` `3285`, `### APAC` `6906`, `### LATAM` `10435`, `### Global`
`14073`; `## Declared gaps` `16244`).

**Ninguna de esas nueve cosas se cobra como acierto de este pase.**

## `92-P1` — 🥇🥇🥇 LA CENTRAL: cuántos de los `24` declaran licencia FUERA del fichero de licencia

**La nominación `1` del `p1129` exige el número ANTES de mirar. Aquí está.**

**Población, fijada aquí y cerrada (`24` *slugs*).** **Grupo A — los `5` con ausencia MEDIDA de fichero
de licencia** (`404` en `5` rutas): `bigdata-ustc/Agent4Edu` (`105★`), `THU-MAIC/SimClass` (`21★`),
`EduAgentX-Remake/EduAgentX-BackEnd` (`31★`), `TapXWorld/ChinaTextbook` (`86.071★`, rama `master`),
`Nutlope/llamatutor` (`2.056★`). **Grupo B — `19` del estante CON concesión byte-leída**, como control:
`HKUDS/DeepTutor`, `lynote-ai/ai-study-agent`, `CAHLR/OATutor`, `GitHubDaily/AI-Course-Generator`,
`XueHua-s/ouchn-learn`, `KayvanShah1/VirtuTA`, `jmatias2411/Taller-AgenteIA`,
`forgemorrow/Chinese-Teaching-AI-Agent`, `microsoft/Agentic-Shiksha`, `AidanandMe/ai-literacy-guardian`,
`programadores-obreros/Agente-editor-inet`, `OrlandContreras/rag-agent-crew`, `LabSirius/TutorIA`,
`microsoft/generative-ai-for-beginners`, `datawhalechina/Agent-Learning-Hub`, `cxbxmxcx/Nexus`,
`1EdTech/openbadges-validator-core`, `opencast/opencast`, `oppia/oppia`.

**Instrumento, fijado antes de correr:** para cada *slug*, sobre la **rama por defecto real** que dé
`git ls-remote --symref`, leer por `raw.githubusercontent.com` hasta **`4` rutas**: `README.md`,
`package.json`, `pyproject.toml`, `setup.py`. Un *slug* **«declara licencia fuera del fichero»** si
aparece (i) un campo `"license"`/`license =` con valor no vacío en el manifiesto, **o** (ii) en el
`README` una sección o insignia que **nombre una licencia concreta** (`MIT`, `Apache`, `GPL`, `CC`…).
🔴 **Una frase genérica del tipo «open source» NO cuenta, y se dirá si aparece.**

**PREDICCIONES NUMÉRICAS, antes de mirar:**

| Predicción | Número dicho ahora |
|---|---|
| `92-P1a` — del **Grupo A** (`5`), cuántos declaran licencia fuera del fichero | **`1`** |
| `92-P1b` — del **Grupo B** (`19`), cuántos la declaran **además** en `README`/manifiesto | **`4`** |
| `92-P1c` — **total sobre los `24`** | **`5`** |
| `92-P1d` — ¿aparece ≥`1` manifiesto (`package.json`/`pyproject.toml`) **sin** campo de licencia? | **sí** |
| `92-P1e` — ¿aparece ≥`1` «open source» genérico sin nombrar licencia? | **sí** |

🔵 **Consecuencia declarada antes de verla, que es lo que la nominación pedía:** si `92-P1a` ≥ `3`,
**la puerta `P816` necesita un sexto paso** y esta KB ha publicado «sin licencia» donde había concesión
declarada en otro sitio. **Si `92-P1a` ≤ `1`, la marca «SIN FICHERO DE LICENCIA» de los `5` queda
CONFIRMADA como ausencia real de concesión reutilizable, y la laguna `G1129-2` se cierra con una
decisión en vez de con otra medida.**
🔴 **Límite declarado antes de correr: `raw.githubusercontent.com` puede responder `200` con un `README`
que menciona una licencia en prosa SIN conceder nada. Leer una insignia no es leer una concesión; el
informe dirá «declarada» y nunca «concedida».**

## `92-P2` — la constante de `Apache-2.0`, dicha antes de contarla

La nominación `3` pide correr el normalizador de `P817` (excluir líneas que empiezan por `copyright` y
las que contienen `all rights reserved`; **contar palabras**) sobre las concesiones `Apache-2.0` del
estante. **Población, fijada aquí (`8`):** `HKUDS/DeepTutor` (`11.408 B`), `cxbxmxcx/Nexus`
(`11.357 B`), `1EdTech/openbadges-validator-core` (`13.185 B`), `opencast/opencast` (`11.340 B`),
`oppia/oppia`, `OpenOLAT/OpenOLAT`, `Rwanda-AI-Network/SomaAI`, `IBMa/equal-access`.

| Predicción | Número dicho ahora |
|---|---|
| `92-P2a` — valor modal de palabras normalizadas de `Apache-2.0` | **entre `1.400` y `1.700`** |
| `92-P2b` — cuántos de los `8` comparten ese valor modal | **`6`** |
| `92-P2c` — ¿es `Apache-2.0` **invariante** bajo el normalizador de `P817`, como lo fue MIT (`164` en `10`/`11`)? | 🔴 **NO** |
| `92-P2d` — causa que predigo para la no invariancia | **el apéndice «How to apply the Apache License»**, que `P817` **no** excluye y `technology` `62-L6` **sí** excluía |

🔵 **Consecuencia declarada antes de verla:** si `92-P2c` acierta, **`91-L2` queda LIMITADA A MIT** y el
normalizador de `P817` necesita una cláusula de apéndice para ser transportable. **Si `Apache-2.0` sale
invariante, `91-L2` se GENERALIZA y mi predicción pierde — y el hallazgo vale más que el acierto.**

## `92-P3` — `G1129-3`: la decisión sobre `masakhane-io/masakhane-mt`, dicha antes de remedir

Predigo que `search/repositories` devolverá **`pushed_at` de `2022-06-14` sin mover** (`4` años y `6`
meses) y que **este pase lo BAJA de «ancla» a «histórico»**, manteniéndolo en el estante **con la fecha
delante** y sin presentarlo como activo. 🔵 **La decisión es editorial y lleva `23` pases sin tomarse;
este punto del sobre existe para que no se vuelva a aplazar.** 🔴 **Predigo además que NO encontraré
sustituto africano permisivo y activo en las piernas de este pase** — si aparece, la decisión cambia y
la predicción falla.

## `92-P4` — las cinco piernas obligadas del disparador (global + `4` regiones)

Predigo **`5`/`5` empalmes escritos** en `intel/market.md`. Por región: **NA** norma **subnacional** con
número y fecha; **EMEA** instrumento **supranacional** con número de reglamento; **LATAM** 🟢 **sin cero
por decimoquinta vez**; **APAC** 🔴 **predigo CERO norma vinculante por TERCER pase consecutivo**, y
predigo que **volverá a colarse un instrumento de Oriente Medio que es EMEA** (la mina `#466` del
`p1129`) — si se cuela, lo atribuyo a mano y lo digo.

## `92-P5` — la pierna de prosa que el disparador obliga y la nominación `5` prohíbe reabrir

El disparador **obliga** `top open source AI agents education 2026 github MIT`; la nominación `5` del
`p1129` la declara **medida y no virgen** (`8` mediciones, `0` *slugs* educativos nuevos). **Se corre UNA
vez para pagar la obligación del prompt y predigo `0` *slugs* educativos nuevos** (novena medición).
**Predigo también `0` agentes nuevos para el estante** ⇒ **vigésimo quinto pase de cero agéntico**, roto
una sola vez (`p1128`) y por vocabulario, no por mundo.

## `92-P6` — abstenciones, para que el sobre pueda perder por exceso

Predigo que este pase **NO** correrá `curl -sI` contra hosts no-GitHub (noveno pase: `G1128-1` lo mide
cerrado), **NO** reabrirá el vocabulario CJK ni ibérico, **NO** reabrirá `topic:ai-tutor`, **NO** volverá
a prometer `G1123-5`, `G1127-3` ni `G1129-4` como pagables, y **NO** promediará las cifras de mercado.
**Si corro cualquiera de las cinco, este punto falla.**

## `92-P7` — el puntero, y la decisión de rama dicha ANTES de tomarla

Predigo que al cerrar, `origin/main` de `globant-kb` **seguirá en `519eb1f`** y que **este pase NO lo
adelanta**, por la misma razón de entorno que los `25` anteriores: **las instrucciones de ESTA sesión
fijan `claude/ecstatic-mccarthy-psvw6w` y prohíben empujar a otra rama sin permiso explícito, y hoy no
hay nadie en vivo que pueda darlo.** 🔴 **El `p1129` dejó escrito que el pase `92` debe PEDIR esa
decisión en una sola pregunta accionable. Predigo que la pido, y que el informe final la lleva como
última línea.** 🔵 **Nótese la diferencia con `technology` `62`, que sí empujó a `main` y lo declaró como
desviación: este pase NO la repite.**
