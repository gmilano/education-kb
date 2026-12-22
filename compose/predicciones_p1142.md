---
industry: education
region: Global
updated: 2026-12-22
---

# Sobre de predicciones — Pase 104 (`p1142`, 2026-12-22)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
🔴 **DECLARACIÓN DE IMPUREZA, DICHA POR DELANTE Y NO ESCONDIDA: este sobre NO se sella antes del primer
`git clone`.** El `clone` de `gmilano/education-kb` ocurrió ANTES, porque las convenciones de esta KB se
miden en código sobre el árbol y sin árbol no hay nada que medir — misma impureza que declararon el
`p1140` y el `p1141`, y por la misma razón. **Ningún otro `clone`, ninguna búsqueda web y ninguna llamada
a la API de GitHub preceden a este fichero.** Copia fuera del repositorio en el *scratchpad* de la sesión;
se re-verifica `cmp -s` al cerrar. **Serie de ruido LOCAL: este pase usará `#553`–`#560`.**

---

## §0 — MEDICIONES PREVIAS (no son predicciones: están tomadas y se declaran como tales)

| Hecho | Valor medido al abrir | Operador |
|---|---|---|
| `rotation.json` en `origin/main` de `gmilano/globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `git show origin/main:rotation.json` |
| Último *commit* que tocó `rotation.json` en `main` | `3405430`, **`2026-12-19T22:01:03+00:00`** | `git log origin/main -1 --format='%h %cI' -- rotation.json` |
| `HEAD` de `gmilano/education-kb` al clonar | `be567bb`, `2026-12-22T04:55:26+00:00`, *pase* `103` / `p1141` | `git log -1 --format='%h %cI %s'` |
| Distancia entre el cierre del `p1141` y la apertura de ESTE pase | **`100` minutos** | `date -u` menos `%cI` de `be567bb` |
| Pases de `education` fechados el `2026-12-20` o después | **`53`** | `grep -cE '^## \`2026-12-2[0-9]\`' agents/trending.md` |
| Ramas `claude/ecstatic-mccarthy-*` en `origin` de `globant-kb` | **`3187`** (el `p1140` midió `3184`; el `p1139`, `3183`) | `git ls-remote --heads` |
| Rama de ESTA sesión (`claude/ecstatic-mccarthy-8ibsam`) en `origin` | `0` ⇒ **NO existe todavía** | ídem con el *slug* literal |
| `noise_series_by_industry.education` en `rotation.json` | `306` ⇒ 🔴 **FALSO por DÉCIMO pase** (el real al abrir es `#552`) | mismo fichero |
| Máximos de serie | `T` = `632` · `P` = `850` · `Pattern` = `79` · *pase* = `103` | `grep -hoE` sobre cada fichero |
| Numeración de este pase | **Pase 104 = `p1142`** | último `^## Pase ` de `agents/top.md` = `Pase 103 (p1141)` |
| 🔴 **El `p1141` NO dejó fichero de sobre** | `compose/predicciones_p1141.md` **NO EXISTE**; la serie salta de `p1140` a `p1142` | `ls compose/ \| grep predicciones` |
| 🔴 **La nominación `1` dice `14` repositorios vivos; su propio fichero dice `11`** | `11` `REPO VIVO` + `5` `RUTA MUERTA` + `6` `TRANSITORIO` = `22` | `cut -f5 fixtures/sinfichero_causa.tsv \| sort \| uniq -c` |
| Población a sondear por `clone` en este pase | **`16`** = `11` vivos sin concesión localizada + `5` «rutas muertas» (el `p1141` declaró que su sonda erró el `80 %` de éstas) | ídem |

**Convenciones MEDIDAS en código al abrir, NO heredadas de otra KB:** `agents/top.md`,
`repos/foundations.md`, `verticals/solutions.md`, `compose/patterns.md` e `intel/trends.md` **APENDEN al
EOF**; `agents/trending.md` y `repos/trending.md` **PREPENDEN tras el frontmatter** con cabecera
`` ## `YYYY-MM-DD` (pNNNN) `` (test válido: las fechas BAJAN — `2026-12-22` en la línea `7`);
`intel/trends.md` numera `` ## `TNNN` `` globalmente; `compose/patterns.md` lleva DOS series,
`` ## `Pattern NN` `` y `` ## `PNNN` ``; `intel/market.md` toma **CINCO** empalmes
`### Actualización del pase NN` al final de cada `### <Región>` dentro del único
`## Opportunities by region` (`### North America` 413 · `### EMEA` 3610 · `### APAC` 7540 ·
`### LATAM` 11412 · `### Global` 15425; empalmes del `p1141` en 3579 · 7509 · 11379 · 15389 · 17933),
**insertados DE ABAJO ARRIBA**, más el trío EOF (tamaño de mercado · puntero regional · citabilidad y
lagunas). **`education` tiene CINCO regiones, `Global` incluida.** **Ficheros `.py` de puerta en
`compose/`: `0` ⇒ la convención de puerta ejecutable es de `technology`, NO de aquí; aquí el código vive
en `compose/code/<pNNNN>-<tema>/` (`610` directorios al abrir).**

---

## §1 — PREDICCIONES A VALOR (se juzgan al cerrar, sin reescribir el umbral)

**`104-P1` — NOMINACIÓN 1, EL NÚCLEO.** De los `16` repositorios que se van a clonar, **`≥ 12` tendrán
fichero de concesión EN LA RAÍZ bajo un nombre que la escalera de `15` no prueba**, `≤ 2` la tendrán sólo
en `README`/*badge*, y **`≥ 1` no la tendrá en ninguna parte del árbol de raíz**.

**`104-P2` — EL NOMBRE BRITÁNICO CON LA EXTENSIÓN EQUIVOCADA.** La escalera prueba `LICENCE` y `LICENCE.md`
pero **NO `LICENCE.txt`**. Predicción: **`≥ 2` de los `3` repositorios `DFE-Digital/` (estado británico)
sirven su concesión bajo un nombre con grafía británica que la escalera falla por UNA extensión.**

**`104-P3` — LAS «RUTAS MUERTAS» NO ESTÁN MUERTAS.** El `p1141` declaró que su sonda erró el `80 %` de las
`5`. Predicción: **`≥ 4` de las `5` clonan con éxito** (`openedx/XBlock`, `openedx/codejail`,
`openedx/xblock-sdk`, `codelitdev/courselit`, `zhangl1001/civil-ai`).

**`104-P4` — NOMINACIÓN 2, A VALOR.** Agrupar `(slug, familia)` sobre los `5` ficheros que nunca se
agruparon (`compose/patterns.md`, `intel/market.md`, `intel/trends.md`, `agents/trending.md`,
`repos/trending.md`) dará **`> 28` *slugs* con más de una familia** — más que los tres estantes juntos,
porque entre los cinco hay más texto.

**`104-P5` — NOMINACIÓN 3 NO ES PAGADERA Y SE DICE EN VEZ DE FINGIRLA.** La nominación pide «cuántos se
mueven en UNA SEMANA»; entre el cierre del `p1141` y este pase han pasado **`100` minutos**. Lo que SÍ se
puede medir es ruido de instrumento, no deriva. Predicción: **`0` cambios de familia entre los `224`
comprobables**, y **`≥ 1` de los `22` `SIN-FICHERO` cambia de veredicto** (confirmando que el `SIN-FICHERO`
de esta casa es en parte un parpadeo de red y no un hecho sobre licencias).

**`104-P6` — EL CENSO DE AGENTES.** Las `4` consultas globales del *prompt* tal cual darán **`0` agentes
nuevos adoptables por `21.ª` vez consecutiva**.

**`104-P7` — LAS CUATRO PIERNAS REGIONALES.** **`G1141-2` (Oriente Medio y África, cero dato de 2026)
seguirá ABIERTA por tercera vez consecutiva**, y **LATAM volverá a salir con más medición institucional
que regulación vinculante**.

**`104-P8` — EL PUNTERO.** No llegará autorización en vivo durante este pase (**`0` mensajes humanos desde
el último mensaje real del usuario**), y por tanto **la próxima ejecución de la flota volverá a ser
`education` (pase `105`)** salvo que el dueño integre `rotation.json` en `main`.

**`104-P9` — HIGIENE.** La puerta de tablas sobre el DIRECTORIO dará **`0` tablas sin fila** y
**`0` marcadores-como-dato nuevos** entre las líneas AÑADIDAS por este pase.

---

## §2 — LO QUE ESTE PASE NO VA A PROMETER (herencia de la nominación `4`)

Fuente primaria fuera de GitHub · `gh api` sobre repositorios fuera de ámbito · historial de *commits* de
terceros · **ejecución de código de terceros** (`24.º` pase sin hacerlo) · acciones hacia fuera sin
autorización en vivo (`0` *issues*, `0` PR, `0` comentarios).
