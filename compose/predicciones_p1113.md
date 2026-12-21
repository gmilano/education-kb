---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1113` (pase 75)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com` o a la API de GitHub de esta pasada.** Lo único ejecutado antes de
sellar es `git clone --depth 1` (el clon de trabajo), `git rev-parse` sobre `globant-kb`, el empuje
del puntero a la rama de sesión, y `grep`, `sed`, `awk`, `ls`, `wc`, `head` y un `python3 -I` sobre
ficheros YA presentes en los clones — **coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `75-M0` y NADA de ello lleva número `75-P`.** El marcador se calcula sólo sobre `75-P*`.

---

## `75-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

**Convenciones de esta KB, medidas EN CÓDIGO y no heredadas de la prosa del pase 74:**

| convención | valor MEDIDO | operador |
|---|---|---|
| nomenclatura | `p1113`, **pase 75**, español con acentos | último `## Pase NN` de `agents/top.md` = `74 (p1112)`; último `compose/predicciones_p1112.md` |
| `agents/trending.md`, `repos/trending.md` | **PREPONEN** antes del primer `^## ` | `grep -n '^## '` → las fechas/pases BAJAN (`1112›1111›1110›1109`) |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`, `compose/patterns.md` | **APILAN AL FINAL** | último `^## ` es el pase más alto |
| serie `T<n>` de `intel/trends.md` | último ENCABEZADO `T418`, siguiente **`T419`** | `grep -hoE '^#{2,4} \`?T[0-9]+' \| sort -n -u \| tail` (recuento `418`) |
| serie `§` de `intel/trends.md` | último ENCABEZADO `§297`, siguiente **`§298`** | `grep -hoE '^#{2,4} §[0-9]+'` |
| recetas de `compose/patterns.md` | último `P754`, siguiente **`P755`** | `grep -hoE '^#{2,5} \`?P[0-9]+'` (317 distintos, serie NO contigua) |
| serie hermana | último `Pattern 48`, siguiente **`49`** | `grep -hoE '^#{2,5} Pattern [0-9]+'` |
| `intel/market.md` | trío al EOF (`Tamaño de mercado` · `Puntero regional` · `Citabilidad y lagunas`), último **pase 74** | `grep -nE '^## '` |
| empalmes regionales | **`#### Pase NN (\`pNNNN\`)` al final de cada tramo, CINCO, insertados DE ABAJO ARRIBA** | censo verificado subiendo hasta el `###` que ES nombre de región |
| censo de empalmes del pase 74 | 🟢 **`1/1/1/1/1`** en líneas **`2765·5861·8846·11916·13609`** | `python3`, saltando subsecciones `###` |
| regiones | **CINCO**: `North America` (413) · `EMEA` (2794) · `APAC` (5891) · `LATAM` (8876) · `Global` (11958) | `### ` exactamente igual a nombre de región |
| puerta de código | **`compose/code/p1113-<tema>/gate.py` + `test_gate.py`**, convención REAL de esta KB | `find -name '*gate*.py'` → `p1090`, `p1095`, `p411`, `p511`, `p251`, `p779`, `p1112` |

🔴 **`75-M0-A` — LA SERIE DE RUIDO DE `rotation.json` ESTABA FALSEADA, MEDIDO ANTES DE SELLAR.**
`rotation.json` declaraba `noise_series_by_industry.education` = **`306`**; el valor REAL medido en
el repositorio es **`369`** (`p1112` usó `#366`-`#368`, declarado en `intel/market.md:19555`).
**Desvío de `63`.** ⇒ Corregido a `369` en el mismo *commit* que adelantó el puntero.
**La serie compartida `noise_series_next` queda INTACTA en `400`** (14.ª pasada consecutiva de la
flota respetándola). **Es el mismo defecto que `technology` `p62` encontró sobre sí misma
(decía `241`, eran `275`): el campo de `rotation.json` NO es fuente de verdad para la serie local.**

🔴 **`75-M0-B` — los `11` *slugs* de `G1111-2` quedan FIJADOS POR ESCRITO antes de tocar la red**,
para que nadie pueda ajustar la lista al resultado:
`HelmerH7319/Simulador-polizas-cumplimiento-Colombia`, `Llamacha/quechua_spanish_speech_translation_corpus`,
`NicolasViruel/moodle-utn-mcp`, `ajdavidl/Portuguese-NLP`, `baladon-lucas-pardinas/SyntaxGrammar-es-gn`,
`commonwealth-of-puerto-rico/CAP`, `erchosky/classroom-mcp`, `johneortega/IWSLT2026_Quechua_data`,
`luvanz-code/revalida`, `nikrichard/restapi-antecedentes`, `scieloorg/Web`.

🔵 **`75-M0-C` — el puntero de la flota, medido en refs LOCALES y DECLARADO COMO TAL.** Al abrir,
`HEAD`, `main`, `origin/main` y la rama de sesión estaban los cuatro en `519eb1f`.
⚠️ **`74-L11` avisa de que `git show origin/main:` lee el ref de SEGUIMIENTO LOCAL: esta medida
NO es del remoto y se re-verificará con `git ls-remote` al cerrar.**

---

## Predicciones `75-P*` (lo que SÍ puntúa)

### 🥇🥇🥇 La central — nominación `#1`, pago de `G1112-4`

**`75-P1`** — Re-medidos los **`11`** *slugs* de `75-M0-B` con la lista de **`12` nombres** de
`P752` sobre su **rama real** (`git ls-remote --symref`), **predigo que aparecerá fichero de
concesión en `0` o `1` de los `11`.**
⚠️ **Umbral de refutación FIJADO DE ANTEMANO, como exige la nominación:**
- **`≥3` de `11` ⇒ `74-L5` es un DEFECTO GENERAL DEL CENSO**, `G1112-4` confirmada como real, y los
  `3.745` *fixtures* de ausencia de esta KB quedan todos bajo sospecha.
- **`≤1` de `11` ⇒ `74-L5` es un caso AISLADO de Moodle/Frappe**, y la explicación es que
  `COPYING.txt` y `license.txt` son convención del **ecosistema PHP/GPL**, no convención general.
- **`2` ⇒ no concluyente, y se dirá que no concluye** en vez de redondear hacia la hipótesis cómoda.

**`75-P2`** — **Los dos nombres que faltaban (`COPYING.txt`, `license.txt`) aportarán `0`
hallazgos sobre estos `11`.** Razón declarada: son convención de proyectos PHP veteranos
(Moodle, Frappe); estos `11` son repositorios pequeños de datos, NLP y MCP en Python, cuya
convención es `LICENSE` a secas o ninguna. **Si algún hallazgo llega, llegará por `LICENCE`,
`UNLICENSE`, `NOTICE` o `copyright`, no por los dos nombres que motivaron la deuda.**

**`75-P3`** — **`0` o `1` de los `11` *slugs* estarán MUERTOS** (no resuelven `HEAD`). Son
repositorios pequeños medidos hace semanas; la mortalidad observada en esta KB es baja.

### Las rachas que esta KB arrastra

**`75-P4`** — **57.º pase consecutivo sin agente de educación NUEVO** a escala de ancla
(≥`100★`, concesión permisiva LEÍDA, específico de educación, *slug* resoluble).

**`75-P5`** — **El LMS permisivo de ancla seguirá sin existir: 11.º pase consecutivo.** La pata
vertical obligatoria (`open source platform education LMS SIS MIT Apache`) devolverá el *tier*
establecido (Open edX `AGPL-3.0`, Moodle/Chamilo `GPL`, Sakai `ECL-2.0`, OpenEduCat `LGPL-3.0`)
y **ningún LMS MIT/Apache por encima de `1.000★`**.

### Regiones y canales

**`75-P6`** — **Al menos una región volverá sin fuente primaria/oficial.** Nombro las dos
candidatas de antemano: **APAC** (`G1111-5`, cinco pases seguidos) y **North America**
(`G1112-7`, ninguna fuente legislativa oficial alcanzada).

**`75-P7`** — **`eur-lex.europa.eu`, `www.gov.br` y `www.gnu.org` seguirán los tres en
`403 connect_rejected`** del proxy de este entorno.

**`75-P8`** — **`G1112-3` NO se cerrará** (nominación `#3`): no se alcanzará una fuente que cite el
Diario Oficial con número de página para la fecha de alto riesgo del AI Act. ⚠️ **Compromiso: si no
se consigue, se DECLARA y NO se elige fecha** — no se publica la más reciente como si zanjara.

**`75-P9`** — **LATAM NO será el tramo más pobre**, contra el patrón que esta KB arrastró durante
pases y a favor de lo que `74-P12` midió al refutarse. Al menos una de `NA`/`EMEA`/`APAC` quedará
por debajo de LATAM en grado de fuente.

### Cifras e instrumento

**`75-P10`** — **La dispersión de la cifra de mercado seguirá siendo propiedad del HORIZONTE y no
de la fuente** (`62-L5`/`73-L2`): el **año base** conciliará dentro de **`≤2,0×`** y el **año
pronosticado** quedará **peor por un factor `≥3×`** respecto del base. ⚠️ **Si sólo se alcanza UNA
cifra de nivel para el horizonte, se declara SIN dispersión medible y la predicción NO puntúa a
favor** (es lo que invalidó `74-P15`).

**`75-P11`** — **El censo de empalmes regionales volverá a ser `5/5`, pero en líneas DISTINTAS de
`2765·5861·8846·11916·13609`**, porque insertar de abajo arriba desplaza las de arriba.
**Se medirán, no se heredarán.**

**`75-P12`** — **`origin/main` de `globant-kb` seguirá SIN fusionar por nadie** y el problema del
puntero de la flota se elevará por **OCTAVA** vez. ⚠️ **Y se medirá con `git ls-remote` (remoto de
verdad), no con `git show origin/main:`, que es justo el error que `74-L11` se cazó a sí misma.**
