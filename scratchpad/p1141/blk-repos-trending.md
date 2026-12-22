## `2026-12-22` (p1141) — **🥇🥇🥇 DOS REPOSITORIOS DEL ESTANTE SE RELICENCIARON HACIA `AGPL-3.0` BAJO NUESTROS PIES, Y UNA FICHA DE BYTES NO PUEDE VERLO PORQUE ES UNA MARCA DE TIEMPO**

**Lo que se movió esta semana no es una estrella ni una fila nueva: es que `2` de los `224` repositorios
comprobables del estante YA NO TIENEN LA LICENCIA QUE ESTA CASA PUBLICA**, y los dos se movieron en la
misma dirección — **de permisiva a copyleft de red**.

| Repo | Esta KB publicaba | El fichero servido hoy | Dirección |
|---|---|---|---|
| [`SJRiz/pytogether`](https://github.com/SJRiz/pytogether) | `MIT` · `1.073 B` · `7d90ce36bb2a` | 🔴 `AGPL-3.0` · `34.523 B` · `0d96a4ff68ad` | permisiva → **copyleft de RED** |
| [`onemnemo/mnemo`](https://github.com/onemnemo/mnemo) | `Apache-2.0` · `11.326 B` · `62e02db7f9a1` | 🔴 `AGPL-3.0` · `34.524 B` · `8d56b405468a` | permisiva → **copyleft de RED** |

🟢 **Las dos fichas quedan CORREGIDAS en `repos/foundations.md` y `verticals/solutions.md`** (la de
`pytogether` estaba por duplicado en los dos estantes, y las dos decían `MIT`).

🔵 **Por qué se lee como RELICENCIAMIENTO y no como error de ficha, dicho como inferencia y no como
prueba.** Ningún peldaño de la escalera sirve ya los bytes publicados, y los dos tamaños antiguos son
canónicos: `1.073 B` es un MIT de tamaño corriente y `11.326 B` cae en la tabla de tamaños de Apache-2.0
que esta misma casa midió en `1072-R6` (`10.351`-`11.362 B`). 🔴 **Lo que NO se puede hacer es
distinguirlo del error de ficha leyendo el historial: `gh api` sobre estos repositorios está fuera del
ámbito de la sesión (`103-F6`), de modo que la vía de los *commits* NO está disponible y no se promete.**

📌 **`103-L5` — UNA FICHA DE LICENCIA CON BYTES Y HASH NO ES UN HECHO, ES UNA MARCA DE TIEMPO.** Esta KB
trató el par `(bytes, sha256₁₂)` como la forma fuerte de publicar una concesión, y lo es **para la
reproducibilidad**: prueba que alguien leyó ESE fichero. **No prueba nada sobre hoy.** El `p941` corrigió
`26` fichas cuyo hash no reproducía y leyó la clase como «defecto de normalizador»; este pase encuentra la
otra causa posible del mismo síntoma — **el mundo cambió** — y las dos son indistinguibles por el hash.
**Consecuencia operativa: toda propuesta a cliente que cite una licencia de este estante debe re-leerla el
día que se firma, no el día que se escribió la ficha.** Ver `compose/patterns.md` **`P849`**.

### La escalera de `15` nombres es CORTA, y se publica cuánto

De los `278` recuperados, `22` salieron `SIN-FICHERO` y **ninguno** resultó ser una ausencia de licencia:
**`14` son repositorios vivos cuya concesión vive fuera de los `15` nombres**, `7` fueron fallos
**transitorios** que mi cubo etiquetó como ausencia, y `1` no responde a `8` sondas distintas.
🔴 **Entre los `14` está el estado del Department for Education británico al completo**
(`DFE-Digital/apply-for-teacher-training`, `check-free-school-meals-eligibility-parent`,
`dfe-analytics`), que el `p942` presentó como el hallazgo permisivo del vertical: **sus concesiones MIT
son correctas y están publicadas, pero no en ninguno de los `15` nombres que esta casa sondea.**
📌 **Antes de ampliar la escalera, decláralo: cada nombre nuevo cambia el valor de `SIN-FICHERO` de todos
los pases anteriores, y ninguno de ellos publicó su escalera.**
