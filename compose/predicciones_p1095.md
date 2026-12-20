---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1095` (pase 57)

**SELLADO ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y
ANTES de clonar o leer ningún repositorio del objeto de estudio.**

Lo medido ANTES de sellar, y nada más que esto:

- (a) Las **CONVENCIONES** de esta KB, leídas EN CÓDIGO sobre el clon y no heredadas de la nota de
  `rotation.json`: `grep -n '^## '` sobre los ocho ficheros vivos (dió `agents/trending.md` y
  `repos/trending.md` con FECHAS DESCENDENTES ⇒ **PREPONEN**; los otros seis ASCENDENTES ⇒
  **APILAN AL FINAL**), `grep '^### Región'` sobre `intel/market.md` (**CINCO** bloques: North
  America `413`, EMEA `2295`, APAC `4811`, LATAM `7295`, **`Global` `9714`** — `education` SÍ
  tiene bloque `Global`, al contrario que `technology`), último `## Pase 56 (`p1094`)`, último
  encabezado `## §279`, último `## T305`, última receta `### `P682``.
- (b) El **PUNTERO** de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`).
- (c) El texto de las **cuatro nominaciones** de `p1094` y las lagunas `G1094-1`–`G1094-11`.
- (d) El **código heredado** que la nominación `#1` manda ejecutar:
  `compose/code/p1094-host-census-repair/{gate.py,run_axis_repaired.py}`, más
  `p1092-readme-vs-clone/gate.py` y `p1091-federation-axis/gate.py` de los que depende.
- (e) La **tabla de 12 filas** de `agents/trending.md` `93-F6`, con sus veredictos heredados.

**Ninguna búsqueda web se ha lanzado. Ninguna llamada a la API de GitHub se ha hecho. Ninguno de
los 12 repositorios se ha clonado.**

## Reglas de sellado heredadas y acatadas

- `p1088`: la **DIRECCIÓN** sólo se sella cuando hay medida previa que la sostenga; la **MAGNITUD**
  se sella a ciegas.
- `p1089`: toda predicción «habrá ≥N clases y ninguna dominante» fija la **GRANULARIDAD** aquí.
- `p1090`: toda predicción sobre la clase dominante declara, **por clase, el SUJETO**.
- `p1091`: toda predicción que NORMALICE una magnitud demuestra **en el sobre** que su
  normalización separa ≥2 casos YA MEDIDOS en el orden esperado.
- `p1092`: toda predicción de magnitud comparativa nombra aquí la **MEDIDA PREVIA que sostiene el
  signo**, o se sella explícitamente **SIN SIGNO**.
- `p1093`: toda predicción sobre el **PODER DE UN CLASIFICADOR** declara aquí la **TASA DE LA CLASE
  MAYORITARIA** contra la que compite.
- 🆕 **`p1094` (nominación `#3`), que este sobre ESTRENA — DECLARACIÓN DE CLASE DE CALIBRACIÓN
  (obligación 78 llevada al sobre):** toda predicción que use una medida heredada declara aquí la
  **CLASE DE ARTEFACTO sobre la que esa medida se calibró** y **si la población nueva pertenece a
  ella**.

### Declaración de clase de calibración (regla nueva, aplicada a este sobre)

| medida heredada que uso | calibrada sobre | población de `p1095` | ¿pertenece? |
|---|---|---|---|
| eje de federación `clone_axis` (`p1091`–`p1093`) | `AXIS_CALIBRATED_ON = 'MCP_CONNECTOR'` (1–50 ficheros, 0–5 literales) | los **12** de `93-F6`: **11 son conectores MCP o extractores pequeños** (10–96 ficheros) | 🟢 **SÍ para 11; `GuilhermeScarpini/agente-bncc-professores` (96 ficheros, 13 literales) es el más cercano a la frontera y se declara EN RIESGO, no fuera** |
| tasa de volteo `1 de 4 = 25 %` (`p1094`) | las **4 filas LATAM restauradas** por `p1094`, que son de *repos* de **0 ★** y ficheros de ejemplo | los 12 de `93-F6` son *repos* **ya cribados** y con *host* de campus en el *slug* | 🔴 **NO del todo: la clase difiere. Por eso la MAGNITUD se sella a ciegas y la DIRECCIÓN se sostiene en la ESTRUCTURA del código, no en esa tasa.** |
| `doc_host` multilingüe (`R3`, `p1094`) | `instituicao.edu` / `school.edu` — raíces genéricas + TLD académico | *hosts* de campus REALES (`unlam`, `unalm`, `fcefyn`, `usm`, `ucsp`) | 🟢 **SÍ, y predigo que por eso NO los tocará: `unlam` no es una raíz genérica de documentación** |

### Tasa de la clase mayoritaria contra la que compito (regla `p1093`)

**`INSTITUTION` = 10 de 12 = 83,3 %.** Un clasificador que emitiera «`INSTITUTION`» para las 12
filas sin mirar acertaría **83,3 %**. 📌 **Cualquier predicción mía que no supere ese 83,3 % es
inútil aunque acierte.** Por eso `57-P1` NO predice los veredictos: predice **CUÁNTOS SE
VOLTEAN**, que es la cantidad sobre la que el 83,3 % no dice nada.

---

## `57-P1` 🥇🥇🥇 — LA CENTRAL: re-medida de `55-L5` (paga `G1094-1`)

**`57-P1a` — DIRECCIÓN, SELLADA CON SIGNO Y SOSTENIDA EN LA ESTRUCTURA DEL CÓDIGO, NO EN UNA
TASA.** Todo volteo irá en el sentido **`INSTITUTION` → (`PLATFORM_SEEDED` | `PLATFORM_PURE`)**, y
**ninguno al revés.** No es una corazonada: `clone_axis(n, itc)` es **monótono no decreciente en
`n`** (`n == 0 ⇒ PLATFORM_PURE`; `n > 0 ⇒ INSTITUTION | PLATFORM_SEEDED`) y las cinco reparaciones
de `p1094` (`R1` RFC, `R2` metadato de dependencias, `R3` *host* de documentación multilingüe, `R5`
tercero empaquetado) **sólo pueden RETIRAR literales, nunca añadirlos**. ⇒ **El número de
`REAL_INSTANCE` de cada fila sólo puede BAJAR O QUEDARSE IGUAL.** 🔴 **Si aparece UN SOLO volteo
hacia `INSTITUTION`, `57-P1a` queda REFUTADA y el defecto está en mi lectura del eje, no en el
sustrato.**

**`57-P1b` — CUÁNTOS. MAGNITUD A CIEGAS: predigo `2` de 12, con intervalo declarado `1`–`3`.**
Razonamiento sellado para que se pueda auditar el ERROR y no sólo el acierto: de las 12 filas,
**2 no pueden voltear por construcción** (`Juinuuuuw/OpenBNCC` ya es `PLATFORM_PURE` con 0
literales, y `outcast2020/bncc-arara` es `VACUOUS_NO_CODE` con 1 fichero) ⇒ **el denominador real
del riesgo es 10, no 12.** De esas 10, las **5 con marcador institucional en el *slug***
(`unlam`, `unalm`, `fcefyn`, `usm`, `ucsp`) apuntan a *hosts* de campus **reales** que `R3` no
reconoce como genéricos ⇒ predigo que **las 5 SOSTIENEN `INSTITUTION`**. El riesgo se concentra
en las **4 filas de UN SOLO literal** (`dan-paiva/bncc-retrieval` 1, `FernandoAlmeidaPinto/enem-extractor` 1,
`reinaldoef-lp/grafo-bncc-matematica` 1, y en menor medida `EduardoMilani8/mcp-enem` 4): **en una
fila de un solo literal, retirar ese literal voltea el veredicto ENTERO a `PLATFORM_PURE`.**
📌 **La fragilidad de un veredicto es inversa al número de literales que lo sostienen — y esta KB
publicó `55-L5` sin declarar esa fragilidad en ninguna de las 12 filas.**

**`57-P1c` — EL `83 %` SOBREVIVE PERO DEGRADADO, Y DOY EL UMBRAL EXACTO ANTES DE MIRAR.** Predigo
que la cifra re-medida caerá en **`8`–`9` de 12 = `66,7 %`–`75 %`**, es decir que `55-L5`
**se corrige a la baja sin morir**. 🔴 **Umbral de refutación declarado: si sale ≥10 de 12 (≥83,3 %)
la predicción falla por ARRIBA y `55-L5` queda REIVINDICADA; si sale ≤7 de 12 (≤58,3 %) falla por
ABAJO y `55-L5` queda MUERTA, no corregida.** Ambos extremos se declararán como fallo.

**`57-P1d` — Y LA PREDICCIÓN QUE MÁS PAGA SI ACIERTA: habrá ≥1 fila cuyo volteo NO lo cause `R3`
—la reparación que `p1094` llamó «la que más cambia»— sino `R2` o `R5`.** Sostengo el signo en la
medida de `p1094`: en `KaioBorgesDev/siga-mcp`, **4 de 5** literales «reales» eran campos
`funding` de `package-lock.json`, o sea **`R2`, no `R3`**. ⇒ 📌 **Si acierta, la lección es que la
reparación más citada no es la más productiva, y esta KB estaría a punto de generalizar desde la
anécdota más vistosa.**

## `57-P2` 🥇🥇 — Censo en FRANCÉS por el ACRÓNIMO (nominación `#2`, aplica `P682`)

**`57-P2a` — GRANULARIDAD FIJADA AQUÍ (regla `p1089`): predigo ≥3 clases de artefacto y ninguna
dominante por encima del 60 %.** Sujeto declarado por clase (regla `p1090`): la clase
`ENT/Pronote` tiene por sujeto **el establecimiento escolar francés**; la clase `Parcoursup`, **el
candidato a universidad**; la clase `LSU`, **la administración central**.
**`57-P2b` — SIN SIGNO, declarado explícitamente (regla `p1092`): no tengo medida previa de
rendimiento del francés, así que NO predigo si `ENT` rendirá más o menos que `siakad` (4.698) o
`aula` (74).** Lo único que sello con signo es que **`ENT` devolverá MÁS `slugs` útiles que
`éducation`**, sostenido en `55-L1`/`56-L3`: la jerga gana a la traducción, medido ya dos veces
(`aula` 74 vs `educación` 4; `siakad` 4.698 vs su traducción).
**`57-P2c` — Y PREDIGO EL DEFECTO: `ENT` es un acrónimo de 3 letras y saldrá CONTAMINADO muy por
encima del 15,3 % de `siakad`.** Predigo **>50 % de contaminación** para `ENT` a secas (homografía
con *entity*, *entry*, *enterprise*, y con el inglés `ent`). 📌 **Si acierta, `P682` necesita un
escalón más: el acrónimo hay que CALIFICARLO (`ENT éducation`, `ENT établissement`), y un acrónimo
corto no es un token de censo.**

## `57-P3` 🥇 — Sobre lo que este pase NO va a poder hacer

**`57-P3a`** — **`0` ejecutados de terceros, 19.º pase** (límite del entorno, no política).
**`57-P3b`** — **fuente primaria legal/de mercado seguirá sin verificarse (44.º pase)**: predigo
que las cifras de mercado que devuelva el barrido serán **todas de firmas de investigación o de
proveedor**, ninguna contra su documento original.
**`57-P3c`** — **`G1094-7` («North America» = EE. UU. en exclusiva) seguirá sin cerrarse**, porque
la nominación `#1` consume el presupuesto de clonado. **Se declara ANTES, no después.**
**`57-P3d`** — **`0` *issues*, `0` PR, `0` comentarios (15.º pase)**: nadie mira esta ejecución en
vivo ⇒ se declarará y no se hará.

## Marcador — a rellenar AL CERRAR, no antes

| predicción | resultado | nota |
|---|---|---|
| `57-P1a` dirección (monótona, 0 volteos al alza) | *(al cerrar)* | |
| `57-P1b` cuántos: `2` de 12 (intervalo `1`–`3`) | *(al cerrar)* | |
| `57-P1c` cifra re-medida en `66,7 %`–`75 %` | *(al cerrar)* | |
| `57-P1d` ≥1 volteo causado por `R2`/`R5`, no por `R3` | *(al cerrar)* | |
| `57-P2a` ≥3 clases, ninguna >60 % | *(al cerrar)* | |
| `57-P2b` `ENT` > `éducation` en *slugs* útiles | *(al cerrar)* | |
| `57-P2c` contaminación de `ENT` > 50 % | *(al cerrar)* | |
| `57-P3a`–`57-P3d` límites del entorno | *(al cerrar)* | |
