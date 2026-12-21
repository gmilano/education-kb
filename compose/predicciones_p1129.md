---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1129` (pase 91)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Instrumento usado antes de sellar: **sólo `git`** (`git ls-remote`, `git log`) y lectura de ficheros
locales. **Ninguna llamada a `search/repositories` ni a ningún endpoint de la API se ha hecho todavía.**

## Lo medido ANTES de sellar — declarado aquí para que **NO** se cobre como hallazgo del pase

(a) **El puntero de la flota, por `git`:** `rotation.json` en `origin/main` de `globant-kb` dice
`next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`, `noise_series_next: 400`; la punta
de `origin/main` es **`519eb1f`** ⇒ **UNDÉCIMA medición del mismo commit** (pases `81`–`90` midieron los
diez anteriores). **Vigésimo quinto pase consecutivo sobre `education`.**
(b) **Mi rama de sesión es `claude/ecstatic-mccarthy-t2pbmw`** y está a **`0`/`0`** de `origin/main`.
(c) **`claude/*` en `origin` de `globant-kb`: `3.173`** (el `p1128` midió `3.172`). La rama del `p1128`,
`…93kzp8`, **SÍ vive** (censo `1`); el control inventado `…zzzzzz` **NO** (censo `0`) ⇒ el instrumento
discrimina. **Cuarto pase que confirma `88-L1`: el fallo es de INTEGRACIÓN, no de ejecución.**
(d) **`education-kb` tiene `2` ramas en `origin`** (`main` `e8a09ae`, `master` `117e3e2`) y el ingest del
`p1128` **SÍ está en `main`** ⇒ esta KB se publica bien; lo que no avanza es `rotation.json`.
(e) **La numeración, MEDIDA y no heredada — y tres banners estaban RANCIOS:** `T523`→**`T524`**
(el banner decía «siguiente `T507`», **17 corto**); `P814`→**`P815`** (el banner decía «siguiente
`P810`», **5 corto**, y el máximo real vive en VIÑETA, no en encabezado); `Pattern 66`→**`Pattern 67`**
(el banner decía `63`, **4 corto**); `p1128`→**`p1129`**; pase `90`→**`91`**; ruido LOCAL siguiente
**`#461`**.
(f) 🔴 **LA POBLACIÓN QUE LA NOMINACIÓN 1 DECLARA NO ES REPRODUCIBLE, Y ESTO SE DECLARA ANTES DE
SELLAR.** La nominación ordena correr `ls-remote` sobre *«los `713` slugs distintos que esta KB
publica»*. **Bajo tres operadores declarados, `713` no sale por ninguno:** `O1` (forma de enlace
Markdown, dos segmentos, reglas de nombre de GitHub, plegado por mayúsculas) ⇒ **`6.058`**;
`O2` (cualquier aparición de `github.com/owner/repo`) ⇒ **`6.673`**; `O3` (sólo **filas de tabla** de los
tres estantes) ⇒ **`1.390`** (`agents/top.md` `678`, `repos/foundations.md` `788`,
`verticals/solutions.md` `299`). **Extiende `62-L2` de `technology` y `88-L3` de esta casa: una
nominación que ordena un censo sin publicar su OPERADOR ordena un número que nadie puede reproducir.**
**No se cobra como acierto: estaba medido antes de sellar.**
(g) **Etapa A del instrumento de deduplicación, OFFLINE y ya corrida:** agrupando `O3` por el SEGUNDO
segmento plegado a minúsculas, **`27` nombres los comparte más de un dueño, con `68` *slugs* dentro.**
🔴 **Mi primer operador de agrupación estaba MAL (`grep -Ff` casa por SUBCADENA: el nombre `lms`
arrastraba `canvas-lms`, y daba `147` *slugs* y grupos de un solo miembro). Corregido a casado EXACTO
de campo ⇒ `68`. El error se publica porque es del mismo género que las minas que este pase va a medir.**
(h) El texto de las cinco nominaciones del `p1128` y la existencia de
`compose/code/p1128-symref-resurrect/{slugs.txt,symref.tsv}` con sus `11` *slugs*.

**Ninguna de esas ocho cosas se cobra como acierto de este pase.**

## `91-P1` — 🥇🥇🥇 LA CENTRAL: el número de pares duplicados por `HEAD`, dicho antes de la primera corrida de red

**Instrumento fijado aquí, antes de correr.** Etapa A (offline, YA corrida, ver (g)): agrupar `O3` por
nombre ⇒ `68` *slugs* candidatos en `27` grupos. Etapa B (red): `git ls-remote <url> HEAD` sobre
**(i)** esos `68`, **(ii)** los `11` del `p1128` reproducidos, **(iii)** una muestra de control de
**`60`** *slugs* NO candidatos tomada determinísticamente (`sort -u` + `awk 'NR%23==1'`) y **(iv)** un
control inventado `gmilano/repo-inventado-control-p1129`. Un «par duplicado» es **dos *slugs* distintos
cuyo `HEAD` es el MISMO `sha`**.

🔵 **LÍMITE DECLARADO ANTES DE VER EL RESULTADO: la Etapa A sólo puede encontrar duplicados que
COMPARTEN NOMBRE. Un renombrado que cambió dueño Y nombre es INVISIBLE para ella** — por eso entran los
`11` del `p1128`, que incluyen el par `openedx/edx-platform` ↔ `openedx/openedx-platform`, de nombres
distintos. **El resultado es una COTA INFERIOR y se publicará como tal, no como «el número de
duplicados de la KB».**

**NÚMEROS, antes de correr:**
- Entre los **`68` candidatos de estante**: **`2` pares** (rango admitido `1`–`4`). Los dos que nombro:
  **`All-Hands-AI/OpenHands` ↔ `OpenHands/OpenHands`** (renombrado de organización) y
  **`grobidOrg/grobid` ↔ `kermitt2/grobid`** (espejo de organización).
- Entre los **`11` del `p1128`**: **`2` pares más** (`openedx/edx-platform` ↔ `openedx/openedx-platform`;
  `1EdTech/openbadges-validator-core` ↔ `IMSGlobal/openbadges-validator-core`).
- **Total predicho: `4` pares.**
- En la **muestra de control de `60` no candidatos**: **`0` pares.**
- Los racimos `canvas-mcp` (`7`), `moodle-mcp` (`5`), `ilias-mcp` (`5`), `sakai-mcp` (`3`),
  `paperguard` (`4`): **predigo `0` pares en los cuatro racimos juntos** — son proyectos de estudiante
  independientes que comparten el nombre del LMS que atacan, no copias.
- **`Azure/Moodle` ↔ `moodle/moodle`: predigo que NO comparten `HEAD`** (plantilla de despliegue).

**CONDICIONES DE DERROTA, escritas antes:** si salen **`0`** pares, `90-L2` queda **confinada a las
anclas** y hay que decirlo. Si salen **`>4`** entre los `68`, el recuento de «repos retenidos» de esta
KB está **inflado** y hay que republicarlo. Si la muestra de control da **`>0`**, mi Etapa A está mal
diseñada y la cota inferior es mucho peor de lo que digo.

## `91-P2` — 🥇🥇 la pierna de vocabulario NO inglés (nominación 3), con los recuentos dichos antes

Operador: `gh api -X GET search/repositories` con `in:name,description` sobre cuatro términos.
**Predicción de `total_count`, por orden de magnitud y antes de correr:**

| Término | `total_count` predicho | ¿Dará fila NUEVA de agente? |
|---|---|---|
| `教育` (educación, ZH/JA) | `10³`–`10⁴` | 🟢 sí, `≥1` |
| `学习` (aprendizaje, ZH) | `10³`–`10⁴` | 🟢 sí, `≥1` |
| `aprendizaje` (ES) | `10²`–`10³` | 🟡 `≤1` |
| `educação` (PT-BR) | `10²`–`10³` | 🟡 `≤1` |

📌 **La predicción FUERTE, la que puede fallar: el canal CJK dará al menos `3×` el volumen del canal
ibérico, y `90-L1` («el cero era del vocabulario, no de la industria») se confirmará por el lado CJK y
quedará SIN confirmar por el lado LATAM.** Si el canal ibérico iguala o supera al CJK, `90-L1` hay que
releerla: no sería el vocabulario sino el ALFABETO.

## `91-P3` — 🥇 segundo testigo independiente de `88-L3` (nominación 2, `G1128-5`)

`88-L3` dice que una concesión puede CAMBIAR según la rama; su único testigo real es
`parkerj/eduTrac-SIS` ≡ `nomadicjosh/etsis` (`MIT` en `main`, `GPL-3.0` en `master`), contado dos veces.
**Predigo: SÍ se encuentra un segundo testigo, con probabilidad ~`60 %`, y NO será un LMS** sino un
repositorio pequeño cuya rama por defecto no es `main`. 🔴 **Y declaro la condición de fallo: si al
cerrar no hay testigo independiente BYTE-LEÍDO en dos ramas, `88-L3` se REBAJA a «observada una vez» y
se dice, en vez de dejarla como ley.**

## `91-P4` — el puntero de la flota, y la decisión declarada ANTES de tomarla

Predigo al cerrar: `origin/main` de `globant-kb` seguirá en **`519eb1f`**; `claude/*` ≥ **`3.173`**;
ramas de `education-kb` = **`2`**. 🔴 **Y la decisión, dicha antes: este pase TAMPOCO empuja
`rotation.json` a `main`.** Las instrucciones de entorno de ESTA sesión fijan
`claude/ecstatic-mccarthy-t2pbmw` y prohíben empujar a otra rama sin permiso explícito; **el disparo es
programado y no ha habido NINGUNA entrada humana**; una nota que un pase anterior se escribió a sí mismo
**no es un permiso**. ⇒ **`G1126-5` queda ABIERTA a propósito y se PIDE la decisión al dueño de la
sesión en el informe final.** 🔵 **Lo que este pase sí hará distinto: pedirla en una sola pregunta
accionable, no en un párrafo.**

## `91-P5` — las cinco piernas obligadas del prompt (global + `4` regiones)

Predigo **`5`/`5` empalmes escritos** y, por región: **NA** con norma subnacional con número;
**EMEA** con instrumento con número de reglamento; **LATAM** 🟢 **sin cero por decimocuarta vez**;
**APAC** 🔴 **predigo otra vez CERO norma vinculante y sólo marcos/foros** — el `p1128` lo midió así y
lo publicó como cero de pierna. Si APAC devuelve un instrumento vinculante con fecha, **esta predicción
falla y el hallazgo vale más que el acierto.**

## `91-P6` — la pierna de prosa obligada por el prompt, que la nominación 5 prohíbe reabrir

El prompt del disparador **obliga** la consulta `top open source AI agents education 2026 github MIT`;
la nominación 5 del `p1128` la declara **medida y no virgen** (`0` *slugs*, determinista, tres corridas).
**Se corre UNA vez para pagar la obligación del prompt y se predice `0` *slugs* nuevos** (séptima
medición). 🔵 **El conflicto se publica en vez de resolverse en silencio: el prompt ordena una pierna que
la propia KB midió agotada.**

## `91-P7` — abstenciones, para que el sobre pueda perder por exceso

Predigo que este pase **NO** correrá `curl -sI` (octavo pase sin bits útiles: la política de red bloquea
todo host no-GitHub), **NO** reabrirá `topic:ai-tutor` ni los *topics* del `p1126`, **NO** volverá a
prometer `G1123-5` ni `G1127-3` como pagables, y **NO** re-medirá la dispersión de la cifra de mercado
sin agrupar por frontera. **Si corro cualquiera de las cuatro, este punto falla.**
