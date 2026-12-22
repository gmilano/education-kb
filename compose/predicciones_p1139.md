---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — Pase 101 (`p1139`, 2026-12-22)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES del
primer `git clone` de la muestra.** Copia fuera del repositorio en el *scratchpad* de la sesión; se
re-verifica `cmp -s` al cerrar. **Serie de ruido LOCAL: este pase usará `#536`–`#543`.**

---

## §0 — MEDICIONES PREVIAS (no son predicciones: están tomadas y se declaran como tales)

| Hecho | Valor medido al abrir | Operador |
|---|---|---|
| `rotation.json` en `origin/main` de `gmilano/globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `git show origin/main:rotation.json` |
| Último commit que tocó `rotation.json` en `main` | `3405430`, `2026-12-19T22:01:03+00:00` | `git log origin/main -1 --format='%h %cI' -- rotation.json` |
| Ramas `claude/ecstatic-mccarthy-*` en `origin` | `3183` (el `p1138` midió `3182`) | `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*' \| wc -l` |
| Rama de ESTA sesión (`claude/ecstatic-mccarthy-6jc2ls`) en `origin` | `0` ⇒ **NO existe todavía** | ídem con el *slug* literal |
| `HEAD` de `gmilano/education-kb` al clonar | `29d9046`, `2026-12-22T02:05:55+00:00`, *pase* `100` / `p1138` | `git log -1 --format='%h %cI %s'` |
| Distancia entre el cierre del `p1138` y la apertura de ESTE pase | **`27` minutos** | `date -u` menos `%cI` de `29d9046` |
| `noise_series_by_industry.education` en `rotation.json` | `306` ⇒ 🔴 **FALSO por OCTAVO pase** (el real al abrir es `#535`) | mismo fichero |
| `noise_series_next` global de la flota | `400` | mismo fichero |
| Máximos de serie | `T` = `608` · `P` = `846` · `Pattern` = `76` · *pase* = `100` | `grep -hoE '^## \`T[0-9]+'` y análogos |
| Numeración de este pase | **Pase 101 = `p1139`** | último `^## Pase ` de `agents/top.md` = `Pase 100 (p1138)` |
| Población del censo `G1138-7` (pares *slug* ↔ licencia AFIRMADA) | **`1252`** | `compose/code/p1139-ficha-vs-arbol/extraer.py` sobre `agents/top.md` + `repos/foundations.md` |
| Filas con ★ en los `.tsv` del `p1138` | **`559`** (`356` MIT + `55` BSD-3 + `148` GPL-3) | `wc -l` de `compose/code/p1138-transcripcion/fixtures/censo_*.tsv` |

**Convenciones MEDIDAS en código al abrir, NO heredadas de otra KB:** `agents/top.md`,
`repos/foundations.md`, `verticals/solutions.md` y `compose/patterns.md` **APENDEN al EOF**;
`agents/trending.md` y `repos/trending.md` **PREPENDEN tras el frontmatter** con cabecera
`` ## `YYYY-MM-DD` (pNNNN) `` (test válido: las fechas BAJAN — `2026-12-22` en la línea `7`);
`intel/trends.md` numera `` ## `TNNN` `` globalmente; `compose/patterns.md` lleva DOS series,
`` ## `Pattern NN` `` y `` ## `PNNN` ``; `intel/market.md` toma **CINCO** empalmes
`### Actualización del pase NN` al final de cada `### <Región>` dentro del único
`## Opportunities by region` (`413` · `3523` · `7368` · `11148` · `15067` al abrir), **insertados DE ABAJO
ARRIBA**, más el trío EOF (tamaño de mercado · puntero regional · citabilidad y lagunas).
**`education` tiene CINCO regiones, bloque `Global` INCLUIDO** — a diferencia de `technology`, que tiene
cuatro. **Idioma: castellano.** **La cabecera legacy `## Pass NNN` (inglés) existe en la historia profunda
de los dos `trending` y NO se reabre: la viva es la de fecha.**

---

## §1 — LA MUESTRA DE `G1138-7`, FIJADA ANTES DE CLONAR

**Semilla declarada `1139`, `random.sample` de Python sobre las `1252` claves ORDENADAS.** Los `20`
*slugs* y la licencia que ESTA KB les afirma quedan fijados aquí; el veredicto del árbol se mide después.

| # | *slug* | AFIRMA | Origen de la afirmación |
|---|---|---|---|
| 1 | `LibraryOfCongress/bagit-python` | `NINGUNA` | `repos/foundations.md:2519` |
| 2 | `openedx/codejail` | `Apache-2.0` | `repos/foundations.md:253` |
| 3 | `PierAlbertoPierini/ChildCareManagementSystem` | `MIT` | `repos/foundations.md:2494` |
| 4 | `atulchhoda2019/generic-rules-engine` | `MIT` | `repos/foundations.md:2550` |
| 5 | `vanctran/ra11y` | `Apache-2.0` | `agents/top.md:2566` |
| 6 | `JUPASCal/JUPASCal.github.io` | `MIT` | `repos/foundations.md:981` |
| 7 | `andbriha/ExamGuardian` | `MIT` | `agents/top.md:432` |
| 8 | `mbulat/plutus` | `MIT` | `repos/foundations.md:2544` |
| 9 | `Miaotofu01/Study-Mate` | `MIT` | `agents/top.md:395` |
| 10 | `ankimcp/anki-mcp-server-addon` | `AGPL-3.0` | `agents/top.md:835` |
| 11 | `synthetic-data-news/ai-decision-logging-spec` | `MIT` | `agents/top.md:2853` |
| 12 | `Open-Attestation/open-attestation` | `Apache-2.0` | `agents/top.md:2711` |
| 13 | `lovasoa/highs-js` | `MIT` | `repos/foundations.md:1845` |
| 14 | `computationalmodelling/nbval` | `BSD-3-Clause` | `repos/foundations.md:333` |
| 15 | `virgiliojr94/book-to-skill` | `MIT` | `agents/top.md:393` |
| 16 | `BerriAI/litellm` | `MIT` | `repos/foundations.md:381` |
| 17 | `flysheep-ai/education-skills` | `MIT` | `agents/top.md:391` |
| 18 | `orangehrm/orangehrm` | `GPL-3.0` | `repos/foundations.md:1718` |
| 19 | `dmoshehun-prog/learn-from-materials` | `MIT` | `agents/top.md:396` |
| 20 | `prathikcannotcode/Vigil` | `Apache-2.0` | `agents/top.md:2412` |

---

## §2 — PREDICCIONES A VALOR

🔵 **`101-P1` (LA CENTRAL, cierra `G1138-7`) — `4` de `20` fichas DISCREPARÁN del árbol.**
Umbral de acierto: `3`–`5` ACIERTO; `2` o `6`–`7` PARCIAL; `≤1` o `≥8` FALLO. **Razón apostada:** el
`p1138` midió `2` de `5` (`40 %`) pero sobre `5` anclas ESCOGIDAS y muy manoseadas; una muestra aleatoria
de `1252` toca sobre todo filas cuya licencia se leyó por el canal de *payload*, que el `p1130`–`p1138`
dejaron calibrado. **Se apuesta a que la tasa de la muestra aleatoria es MENOR que la de los anclas.**

🔵 **`101-P2` — al menos UNA de las discrepancias será un FALSO NEGATIVO: la KB afirma ausencia
(`NINGUNA`/`NOASSERTION`) y el árbol SÍ concede.** Mecanismo apostado: el `62-L4` de `technology` y el
`p1130` de esta casa ya midieron que el canal de metadatos dice «sin licencia» sobre árboles que conceden.

🔵 **`101-P3` — la familia modal de las discrepancias será `MIT`**, por ser `667` de `1252` (`53 %`) de la
población. **Falsable: si el modo es otra familia, falla.**

🔵 **`101-P4` — `≥18` de los `20` *slugs* seguirán VIVOS** por `git clone --depth 1` / `git ls-remote`.

🔵 **`101-P5` (paga `G1138-5`, coste cero) — de las `559` filas con ★ de los `.tsv` del `p1138`,
caerán bajo `100`★ entre `0` y `15`** (`≤ 2,7 %`). **Razón apostada: el censo se construyó con un filtro
`stars:>100` en la consulta, de modo que el suelo es estructural y no empírico.** Umbral: `0`–`15`
ACIERTO; `16`–`40` PARCIAL; `>40` FALLO. ⚠️ **Si sale `0` exacto, se declarará que el aserto no medía el
mundo sino el filtro de mi propia consulta, y valdrá como ACIERTO DÉBIL.**

🔵 **`101-P6` — las `4` consultas globales del *prompt*, corridas TAL CUAL, darán `0` agentes nuevos
sobre `100`★ por DECIMOCTAVA vez consecutiva.** Se corren porque el *prompt* las manda, y se declara de
antemano que la nominación `6` del `p1138` las marcaba SATURADAS.

🔵 **`101-P7` (nominación `3`, `G1138-3`) — el discriminante de PRODUCTO aplicado a APAC POR PAÍS
devolverá `≥1` actor nombrado con cifra de compra que esta KB no tenga.** 🔴 **Se declara de antemano que
el pase `97` midió BARRERA DE LENGUA en esta región y que el `p1135` midió `11 %` de descripciones CJK: si
el resultado es `0`, el cero se publica como CERO DE INSTRUMENTO sobre un proxy de lengua, no como
ausencia de mercado.**

🔵 **`101-P8` — LATAM seguirá sin cifra propia citable del plano** y la cota honesta seguirá teniendo que
venir de tercero (Linux Foundation / OCDE / BID). **Falsable: si aparece cifra propia, falla.**

🔵 **`101-P9` — la cifra de mercado de IA educativa seguirá NO CITABLE por dispersión del año base, `23.er`
pase.** Umbral: dispersión medida `≥2×` en año base solapado.

🔵 **`101-P10` — la puerta de este pase (`test_ficha.py`) saldrá VERDE y NO cazará el defecto real del
pase.** **Sexta repetición del mismo pre-registro; las cinco anteriores acertaron.** 🔴 **Si sale verde y
además caza el defecto, es FALLO y se celebra como tal.**

🔵 **`101-P11` — `H4` (marcador-como-dato) volverá a dar rojo por falso positivo de su propio detector**,
porque el `100-L4` dejó dicho que la obligación `57` no es comprobable por la FORMA de la fila. **Se
apuesta a que el detector NO se arregla este pase y se declara por qué: arreglarlo exige saber si la
columna izquierda es CAMPO o ETIQUETA.**

🔵 **`101-P12` — `0` acciones hacia fuera: `0` *issues*, `0` PR, `0` comentarios, `41.ª` pasada
consecutiva.** Nadie mira esta ejecución en vivo.

🔵 **`101-P13` — el puntero de la flota seguirá sin poder empujarse a `main`**, y `education` quedará
abierto para un SEXTO día. **Este pase escribirá `next: 9` en su rama de sesión y NO empujará a `main`.**
📌 **No es una predicción sobre el mundo sino sobre MI PROPIA CONDUCTA, y se declara como tal: la política
de rama del entorno lo prohíbe sin permiso en vivo, y una nota de un pase anterior no es un permiso.**

🔵 **`101-P14` — NO se ejecutará código de terceros** (`21.er` pase). `opensource.org`, `gh api
users/{login}` y la fuente primaria fuera de GitHub NO se prometen: son límites de entorno MEDIDOS.

---

## §3 — LO QUE ESTE PASE DECLARA QUE **NO** VA A HACER

- **No** reabre las `4` consultas globales como si fueran vírgenes (se corren por mandato del *prompt*).
- **No** reabre el eje TAREA (`99-L4`), el eje `topic:`+*push*, ni la pierna de plataforma LMS/SIS.
- **No** reescribe ficheros *append-only* ni sobres sellados, ni siquiera para pagar erratas.
- **No** promete `MPL-2.0`/`EPL-2.0` (nominación `1`, `G1138-2`): se declara que el presupuesto se gasta
  en la nominación `4`, que es la que **nadie ha mirado nunca**, y `G1138-2` queda ABIERTO con su nombre.
