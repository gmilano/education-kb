---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — Pase 100 (`p1138`, 2026-12-22)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Copia fuera del repositorio en el *scratchpad* de la sesión; se re-verifica `cmp -s` al cerrar.
**Serie de ruido LOCAL: este pase usará `#528`–`#535`.**

---

## §0 — MEDICIONES PREVIAS (no son predicciones: están tomadas y se declaran como tales)

Tomadas antes de sellar, todas con operador declarado.

| Hecho | Valor medido al abrir | Operador |
|---|---|---|
| `rotation.json` en `origin/main` de `gmilano/globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `git show origin/main:rotation.json` |
| Último commit que tocó `rotation.json` en `main` | `3405430`, `2026-12-19T22:01:03+00:00` | `git log origin/main -1 --format='%h %cI' -- rotation.json` |
| Ramas `claude/ecstatic-mccarthy-*` en `origin` | `3182` | `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*' \| wc -l` |
| Rama de ESTA sesión (`claude/ecstatic-mccarthy-o04zjb`) en `origin` | `0` ⇒ **NO existe todavía** | ídem con el *slug* literal |
| `noise_series_next` global de la flota | `400` | mismo fichero |
| `noise_series_by_industry.education` | `306` ⇒ 🔴 **FALSO por séptimo pase** (el real al abrir es `#527`) | mismo fichero |
| Apariciones de `1.416` en este repositorio | **`198`** (el `p1137` publicó `179`) | `grep -rnoE '1[.,]416' --include='*.md' --include='*.sh' --include='*.py' . \| wc -l` |
| Máximos de serie | `T` = `599` · `P` = `844` · `Pattern` = `75` · mina = `#524` | `grep -hoE '^## \`T[0-9]+'` y análogos |
| Numeración de este pase | **Pase 100 = `p1138`** | último `^## Pase ` de `agents/top.md` = `Pase 99 (p1137)` |

**Convenciones MEDIDAS en código al abrir, no heredadas:** `agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md` y `compose/patterns.md` **APENDEN al EOF**; `agents/trending.md` y
`repos/trending.md` **PREPENDEN antes del primer `^## `** (test válido: las fechas BAJAN — comprobado:
`2026-12-22` en la línea `7`, `2026-07-02` al final); `intel/market.md` toma **CINCO** empalmes al final de
cada `### <Región>` dentro del único `## Opportunities by region` (`413` · `3490` · `7310` · `11063` ·
`14949` al abrir), **insertados DE ABAJO ARRIBA**, más el trío EOF. **`education` tiene CINCO regiones,
bloque `Global` INCLUIDO** — a diferencia de `technology`, que tiene cuatro. Idioma: **castellano**.

---

## §1 — PREDICCIÓN CENTRAL: `G1137-2`, ¿la fiabilidad del recuento crece con la longitud?

**Hipótesis bajo prueba (de `98-L2` + `99-L2`):** la tasa de fallo del recuento normalizado de palabras
(`NS`) como PRUEBA DE IDENTIDAD es **monótona decreciente en la longitud del texto**.
Puntos existentes: `MIT` (`NS` `164`) ⇒ `5` fallos / `142`; `Apache-2.0` (`NS` `1.413`) ⇒ `0` / `185`.
Puntos que añade este pase: **`BSD-3-Clause`** (corto) y **`GPL-3.0`** (largo).

🔴 **OPERADOR DECLARADO (obligación `75`), y es el MISMO que el del `p1137` salvo la familia:**
censo por `gh api search/repositories` con `topic:education|elearning|lms|learning license:bsd-3-clause`
(y `license:gpl-3.0`), más los discriminantes `tutor` y `quiz`, umbrales `100`–`500`★; descarga por
`raw.githubusercontent.com` con `curl -f`; **normalizador de la casa copiado LITERAL de
`compose/code/p1134-anclas/puerta.sh` líneas 13-14**; canónico de `spdx/license-list-data`.
**Fallo = el fichero da el `NS` canónico Y SIN EMBARGO su secuencia de palabras difiere del emisor**
(escalón `4` de `P843`, comparando SECUENCIA DE PALABRAS, nunca el `sha256` del normalizado — mina `#524`).

| # | Predicción | A VALOR (`98-L6`), no a intervalo |
|---|---|---|
| `100-P1` | `NS` canónico de `BSD-3-Clause` bajo el normalizador de la casa | **`210`** |
| `100-P2` | `NS` canónico de `GPL-3.0` bajo el normalizador de la casa | **`5.600`** |
| `100-P3` | Fallos de `BSD-3-Clause` en su `NS` canónico | **`2`**, y la TASA por debajo del `3,5 %` de `MIT` |
| `100-P4` | Fallos de `GPL-3.0` en su `NS` canónico | **`0`** |
| `100-P5` | La ley de la longitud SOBREVIVE con `4` puntos (tasa monótona decreciente) | **SÍ** |

🔴 **RIESGO PRE-REGISTRADO, y va en contra de mi propio `100-P4`:** el normalizador de la casa sólo borra
el apéndice de Apache (`/APPENDIX: How to apply/,$d`). **`GPL-3.0` lleva su propio apéndice —«*How to Apply
These Terms to Your New Programs*»— que ese `sed` NO toca**, y es el trozo que los proyectos personalizan
con el nombre del programa.

| # | Predicción | A VALOR |
|---|---|---|
| `100-P6` | El normalizador NO estrecha el apéndice de `GPL-3.0`, y aun así los proyectos lo sirven VERBATIM porque viene dentro del fichero canónico ⇒ `100-P4` AGUANTA | **AGUANTA** |

📌 **Si `100-P6` falla, `100-P4` y `100-P5` caen con él, y el hallazgo será que la «ley de la longitud» es
en realidad una ley del ACOPLAMIENTO ENTRE NORMALIZADOR Y FAMILIA. Queda dicho ANTES de medir.**
📌 **Y si `BSD-3-Clause` falla MENOS que `Apache-2.0`, la ley cae por el otro lado. También queda dicho.**

---

## §2 — `G1137-4`: las dos concesiones sin fichero en la raíz (coste cero declarado)

`adlnet/SCORM-to-xAPI-Wrapper` y `kunaltyagi9/University-Management-System`.
**Operador: `git clone --depth 1` + `grep -ri 'licen[cs]e'` sobre el clon** (⚠️ el `p1137` dijo «coste cero
porque el clon existe»; **ese clon NO existe en esta sesión** — el contenedor es efímero y el clon hay que
rehacerlo. Se declara: el coste no es cero, son dos clones).

| # | Predicción | A VALOR |
|---|---|---|
| `100-P7` | De los `2`, cuántos tienen concesión localizable por `grep` en el clon | **`1`** |

---

## §3 — `G1137-6`: `P843` contra las concesiones que esta casa publica como PROPIAS

Nominación `4` del `p1137`. **Ámbito acotado y declarado: los `5` anclas `Apache-2.0` que el `p1137`
publica como lo más citable de la KB** (`openedx/XBlock`, `openedx/xblock-sdk`, `moodlehq/moodleapp`,
`contentauth/c2pa-rs`, `EsupPortail/esup-siscol`). **No es el corpus de `3.745`: se acota a propósito y se
dice, porque prometer el corpus entero y no entregarlo es peor que entregar `5` con veredicto.**

| # | Predicción | A VALOR |
|---|---|---|
| `100-P8` | De los `5`, cuántos pasan el escalón `2` (idénticos al emisor, `sha256₁₂ cfc7749b96f6`) | **`5`** |

---

## §4 — Censo de agentes y mapa de actores (`G1137-3`)

Las `4` consultas globales del *prompt* se correrán TAL CUAL (**`17.ª` medición**) por obligación del
*prompt*, declarando de antemano que el `p1137` las dio SATURADAS.

| # | Predicción | A VALOR |
|---|---|---|
| `100-P9` | Filas de agente NUEVAS ≥ `100`★ no presentes ya en esta KB, por las `4` consultas globales | **`0`** |
| `100-P10` | La pierna NA con discriminante de PRODUCTO (no de política) nombra proveedores comerciales | **`≥ 3` nombrados, y `0` con cuota de mercado citable** |

📌 **`100-P10` apuesta CONTRA `99-L4`, que predice homógrafos. Si salen homógrafos, `99-L4` se confirma
y `100-P10` falla. Queda dicho.**

---

## §5 — Regiones (`5` de `5`, bloque `Global` incluido)

| # | Predicción | A VALOR |
|---|---|---|
| `100-P11` | EMEA: `3.er` pase consecutivo en que lo que CRECE es voluntario, no vinculante | **SÍ** |
| `100-P12` | LATAM: filas de suministro de código abierto NUEVAS con marcador regional | **`0`**, con ≥ `1` cifra de gobierno/adopción nueva |
| `100-P13` | APAC: sigue comprando por MINISTERIO y no por usuario; `0` instrumentos vinculantes nuevos | **`0` vinculantes nuevos** |

---

## §6 — Higiene y el defecto de este pase

| # | Predicción | A VALOR |
|---|---|---|
| `100-P14` | Apariciones de `1.416` al CERRAR, mismo operador que en §0 (abrió en `198`) | **`≥ 205`** — 📌 **porque escribir la errata de `G1137-1` REINTRODUCE la cadena: pagar el hueco lo agranda bajo su propio contador** |
| `100-P15` | La puerta de higiene sale ROJA a la primera (`H3` ≥ `1`) | **ROJA** |
| `100-P16` | El defecto REAL del pase NO lo caza ningún aserto de la puerta, sino la desconfianza (`5.º` consecutivo) | **NO lo caza la puerta** |
| `100-P17` | Acciones hacia fuera (*issues*, PR, comentarios) | **`0`** — nadie mira esta ejecución en vivo |
| `100-P18` | `gmilano/education-kb` NO estaba en el conjunto autorizado y necesitó `add_repo` | **NECESITÓ `add_repo`** (ya ocurrido al abrir; se declara como medición, no como acierto) |

---

## §7 — LO QUE ESTE PASE NO VA A PROMETER (y por qué)

🔴 Fuente primaria fuera de GitHub (`G1132-1`, **límite de entorno medido**).
🔴 `opensource.org` (`G1137-5`, **`403 connect_rejected` del proxy**).
🔴 **Ejecución de código de terceros** (`20.º` pase; en `technology` 62 el clasificador de modo automático
lo DENEGÓ con motivo `[Undermining Oversight]`, y no se busca vía alternativa).
🔴 Empujar `main` de `globant-kb` sin autorización EN VIVO.
⛔ **No se reabre:** el eje TAREA (`99-L4`), el eje `topic:` + *push*, la pierna de plataforma LMS/SIS
(`16.º` pase), la cifra de mercado (`22.º` pase), `G1136-1` y `G1136-2`.
