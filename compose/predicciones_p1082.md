---
industry: education
region: Global
updated: 2026-12-12
---

# Predicciones del pase 44 (`p1082`) — SELLADAS ANTES DE LA PRIMERA BÚSQUEDA

**Plano elegido:** la **PROPAGACIÓN DE LA LICENCIA MUTADA** — nominación 1 de
`p1081`, que la declara «el hallazgo más barato y más grande que dejo abierto»:
`3` repos de terceros llevan vendorizado el Apache-2.0 mutado de
`HKUDS/DeepTutor`, `2` byte a byte. Se persigue (a) el ORIGEN del paraguas
«Alarm» (`G1080-7`, abierto desde dos pases), (b) el ALCANCE real de la
propagación al repetir el censo SIN el cualificador `path:`, y (c) el cierre de
las lagunas baratas `G1081-9` (el `license.txt` minúsculo de `frappe/lms`) y
`G1081-4` (SWAYAM).

**Regla heredada y mantenida:** al menos DOS predicciones han de poder FALLAR
contra algo YA MEDIDO Y PUBLICADO, no contra una impresión. Se señalan con 🎯.

**Regla NUEVA heredada de `technology` `pase 38`:** al sellar un ORDEN entre dos
poblaciones hay que exigir separación mínima (`2x`) o declararlo INTESTABLE. Un
orden entre poblaciones de tamaño casi igual es una moneda, no una predicción.
Se aplica a `P1082-8`.

---

## Las predicciones

- **`P1082-1`** 🎯 — **El paraguas «Alarm» TIENE un origen identificable y NO es
  un proyecto de educación.** Predigo que la frase `"Alarm is the umbrella
  trademark"` se rastrea hasta un proyecto de propósito general (infraestructura,
  datos o web) cuyo propio `NOTICE`/`LICENSE` la contiene como texto legítimo de
  SU marca, en `≤ 6` llamadas a `search/code`. *Puede fallar contra algo medido:*
  `p1081` midió que la frase exacta devuelve `3` y que `G1080-7` quedó
  «avanzado, no cerrado». Si los `3` únicos portadores son educativos y no
  aparece ningún origen externo, la predicción cae.

- **`P1082-2`** 🎯 — **Quitar `path:` ENSANCHA el censo de licencias de esta KB.**
  Predigo que al censar sin el cualificador aparecen **`≥ 2` ficheros de
  concesión que el censo anterior NO vio** (variantes `LICENSE-*.txt`,
  `license.txt` minúscula, `COPYING*`, `docs/License.txt`) sobre repos que esta
  KB YA publica. *Puede fallar contra algo medido:* `p1081` ya cazó dos de esa
  forma (`frappe/lms` en `license.txt`, `openSIS-Classic` en `docs/License.txt`),
  así que la predicción sólo acierta si hay DOS MÁS, no si se recuentan ésas.

- **`P1082-3`** 🎯 — **`G1081-9` se cierra y los `627 B` que le faltan a
  `frappe/lms` NO están en la concesión normativa.** Predigo que la diferencia
  entre sus `33.893 B` y la AGPL-3 canónica de `34.520 B` vive en el apéndice
  «How to Apply These Terms» y/o en el título y las líneas de copyright, y que
  las secciones `§0`–`§17` son byte a byte idénticas tras normalizar.
  *Puede fallar contra algo medido:* esta KB fijó la constante AGPL-3
  `34.520 B` / `57c8ff33c9c0` con DOS dueños independientes (`mastodon/mastodon`,
  `nextcloud/server`), y `technology` midió que el apéndice opcional de Apache
  pesa `1.048 B` normalizados. Si los `627 B` caen dentro del texto normativo, la
  predicción cae y `frappe/lms` deja de ser AGPL-3.

- **`P1082-4`** 🎯 — **El detector de GitHub vuelve a discrepar de los bytes, por
  QUINTA vez consecutiva.** Predigo `≥ 1` licencia cuyo `license.spdx_id`
  contradiga el fichero servido en el censo de este plano. *Puede fallar contra
  algo medido:* ocurrió en `p1078`, `p1079`, `p1080` y `p1081` (`4` de `7` en el
  último). Si `0` discrepan, la racha se rompe.

- **`P1082-5`** — **Cláusula de inmensurabilidad:** de `3` términos precisos del
  plano, **al menos `1`** devolverá exactamente `0` en `search/repositories`.
  📌 `p1081` fue la PRIMERA vez en cuatro industrias que la cláusula aguantó
  (`3` de `3`), y concluyó que **discrimina por la FORMA del término**: frases de
  cumplimiento de varias palabras SIN nombre de producto dentro. Mantengo esa
  forma a propósito, así que esta predicción pone a prueba la regla de forma, no
  la suerte.

- **`P1082-6`** — **Ninguna fuente primaria alcanzable, DECIMOSEXTA pasada
  consecutiva** (`G1081-1`). Una sonda por host, sin reintentos (regla de
  presupuesto de `media` `p99`).

- **`P1082-7`** — **`G1081-4` (SWAYAM) NO se resuelve.** `p1081` predijo
  resolverlo en `≤ 3` llamadas y FALLÓ. Predigo lo contrario: el host sigue
  bloqueado y no hay repo de despliegue del gobierno indio que nombre Open edX
  para SWAYAM, de modo que la laguna se cierra como **INMEDIBLE CON ESTE
  INSTRUMENTO** en vez de resuelta. Es una predicción deliberadamente pesimista:
  si se resuelve, mejor para la KB y peor para mí.

- **`P1082-8`** 🎯 — **La propagación de la licencia mutada NO tiene firma
  regional.** Predigo que los portadores NO se agrupan por región: ninguna región
  concentra `> 60 %`, y aparecen `≥ 3` orígenes nacionales distintos, porque
  vendorizar sigue la POPULARIDAD del repo de arriba, no la geografía.
  ⚠️ **Separación declarada: exijo `> 60 %` contra un reparto esperado de `25 %`,
  es decir `2,4x`, por encima del mínimo `2x` de la regla nueva.** *Puede fallar
  contra algo medido:* `technology` `pase 38` predijo que la licencia se reparte
  por región y FALLÓ (`P38-4`), concluyendo que «no se puede predecir la
  sociología de quién publica código»; aquí se pone a prueba si la PROPAGACIÓN
  sí es predecible donde la ELECCIÓN de licencia no lo era.

- **`P1082-9`** — **`G1081-6` NO se cierra.** Predigo que para `≥ 10` de las `14`
  plataformas que no son Moodle no existe cifra de instalaciones citable en
  ninguna región, y que la que exista será un proxy con denominador
  autoseleccionado, como el `≈ 24 %` de `stats.moodle.org` que midió `p1081`.

---

**Sellado el 2026-12-12 antes de ejecutar la primera `WebSearch` y antes de la
primera llamada a `search/code` o `search/repositories` del pase 44.**
La puntuación va en `compose/patterns.md`, sección
`## Predicciones del pase 44`.
