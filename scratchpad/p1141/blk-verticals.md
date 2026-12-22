
## 🔴 PASE 103 (`p1141`) — UNA FILA DE PLATAFORMA DECÍA `MIT` SOBRE UN FICHERO QUE HOY ES `AGPL-3.0`, Y LAS SEIS GRANDES SIGUEN DONDE EL `p1140` LAS DEJÓ

🔴 **Corregida en sitio:** la ficha de [`SJRiz/pytogether`](https://github.com/SJRiz/pytogether) de este
fichero publicaba `MIT (1.073 B, 7d90ce36bb2a)`; el fichero servido hoy es **`AGPL-3.0` (34.523 B,
`0d96a4ff68ad`)**. **Estaba duplicada en `repos/foundations.md` con el mismo valor equivocado**, y es el
caso que mejor enseña por qué duplicar una ficha entre estantes duplica también el error.

🟢 **El plantel de plataformas no se mueve, y esta vez con adjudicación fila a fila.** El re-censo de la
población «afirma licencia» confirma contra el fichero servido hoy:

| Plataforma | Esta casa afirmaba | Fichero servido hoy | Veredicto |
|---|---|---|---|
| [`moodle/moodle`](https://github.com/moodle/moodle) | `GPL-3.0` **y** `AGPL-3.0` en filas distintas | `GPL-3.0` | 🟢 gana `GPL-3.0`; la celda `AGPL` era sobre-restrictiva |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `AGPL` / `AGPL-3.0` | `AGPL-3.0` | 🟢 sólo granularidad |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | `AGPL-3.0` **y** `MIT` | `AGPL-3.0` | 🟢 gana `AGPL-3.0`; la celda `MIT` era la peligrosa |
| [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | `Apache-2.0` **y** `ECL-2.0` | `ECL-2.0` | 🟢 gana `ECL-2.0` — cuarta vez que el aplanamiento a «Apache» aparece |
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | `AGPL-3.0`, `GPL-2.0` **y** `LGPL-3.0` | `GPL-2.0` | 🟢 gana `GPL-2.0` |
| [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | `AGPL-3.0` **y** `GPL-3.0` | `GPL-3.0` | 🟢 gana `GPL-3.0` |
| [`frappe/education`](https://github.com/frappe/education) | `AGPL-3.0` **y** `GPL-3.0` | `DESCONOCIDA` | 🔴 **no la adjudica ninguna** — el fichero de `19 B` del `p942` sigue sin resolver |
| [`odoo/odoo`](https://github.com/odoo/odoo) · [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` | 🟢 sólo granularidad |

📌 **Para la mesa de propuesta, la lectura es la de siempre y ahora con número:** **ninguna de las
plataformas grandes de este vertical es permisiva**, la pierna de plataforma MIT/Apache vuelve a no
nombrar ninguna a escala de ancla (`20.º` pase), y la arquitectura que sigue siendo correcta es
**mantener la capa de IA FUERA del proceso del LMS e integrar por LTI 1.3 / REST**, de modo que la
obligación copyleft se quede del lado de la plataforma. Ver `compose/patterns.md` **`P497`** y **`P850`**.
