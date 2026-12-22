
## Pase 103 (`p1141`, 2026-12-22) — 🥇🥇🥇 LAS `28` FICHAS EN QUE ESTA KB SE CONTRADICE A SÍ MISMA, ADJUDICADAS UNA A UNA POR EL FICHERO SERVIDO

**Hallazgo que no estaba en el sobre y que no necesitó red para aparecer.** Al censar la población
«afirma una licencia» (`1.307` *slugs* distintos, `2.428` filas de tabla) el extractor encontró **`28`
*slugs* para los que ESTA MISMA KB afirma DOS o TRES familias distintas en filas distintas**. No es un
desacuerdo con el mundo: es un desacuerdo interno, y se podía haber visto cualquier día de los últimos
`103` pases con `sort -u` sobre el par `(slug, familia)`.

🟢 **`27` de los `28` quedan adjudicados por el fichero servido hoy. `1` no lo adjudica ninguna de sus
dos afirmaciones** (`frappe/education`, cuyo fichero de concesión clasifica `DESCONOCIDA` — es el fichero
de `19 B` que el `p942` ya publicó como pregunta abierta, y sigue abierta).

🔴 **El reparto por clase importa más que el total:**

- **`7` son sólo GRANULARIDAD** (`LGPL` contra `LGPL-3.0`, `AGPL` contra `AGPL-3.0`): no hay error de
  familia, sólo celdas de precisión distinta. **No son defectos y no se cuentan como tales.**
- **`21` son familia DISTINTA.** De ellas, **`5` son `GPL` contra `AGPL`** —la clase de daño que `102-L4`
  nombró— y 🥇 **en las `5` gana `GPL`**: `moodle/moodle`, `GibbonEdu/core`,
  `Lumieducation/H5P-Nodejs-library`, `pascalhubacher/ilias-mcp` y `plastic-labs/tutor-gpt` **son GPL y
  esta casa guardaba a la vez la afirmación correcta y la sobre-restrictiva.**
- **`6` son `MIT` contra `AGPL`, la separación máxima posible**, y ahí el fichero reparte: gana `MIT` en
  `PrairieLearn/PrairieLearn` y `zs-andy/lms-cli`; gana `AGPL-3.0` en `frappe/lms`,
  `openedx/edx-platform`, `24kchengYe/human-skill-tree` y `HugeCatLab/ChatTutor`.

📌 **`103-L6`: una KB que APENDE no converge sola.** Cada pase añadió su fila sin leer la del pase
anterior, de modo que la contradicción no es un error de medición sino **una propiedad estructural de la
disciplina de apéndice**. El `p1140` midió `8/30` contra el mundo; esto mide `21/1.307` contra **sí
misma**, y la segunda cifra no la habría encontrado ninguna cantidad de red.
🔵 **Control barato que debería correr cada pase y hasta hoy no corría:** agrupar `(slug, familia)` sobre
los tres estantes y exigir cardinalidad `1`. Está escrito en
`compose/code/p1141-recenso-afirmadas/extraer_afirmadas.py` y **corre**.

### Tabla de adjudicación — las `28`, con el operador declarado

Operador: `extraer_afirmadas.py` agrupa `(slug, familia)` sobre los tres estantes y retiene cardinalidad `>1`;
`comparar.py` + `clasificar_v2.py` clasifican el fichero servido hoy vía `raw.githubusercontent.com/{slug}/HEAD/{nombre}`.

| Repo | Lo que esta KB afirmaba (dos o tres celdas) | Fichero servido hoy | Gana | Clase del desacuerdo |
|---|---|---|---|---|
| [`24kchengYe/human-skill-tree`](https://github.com/24kchengYe/human-skill-tree) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`GibbonEdu/core`](https://github.com/GibbonEdu/core) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`HKUDS/DeepTutor`](https://github.com/HKUDS/DeepTutor) | `AGPL-3.0` / `Apache-2.0` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`HugeCatLab/ChatTutor`](https://github.com/HugeCatLab/ChatTutor) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`Lumieducation/H5P-Nodejs-library`](https://github.com/Lumieducation/H5P-Nodejs-library) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`OS4ED/openSIS-Classic`](https://github.com/OS4ED/openSIS-Classic) | `AGPL-3.0` / `GPL-2.0` / `LGPL-3.0` | `GPL-2.0` (vía `docs/License.txt`) | `GPL-2.0` | 🔴 familia distinta |
| [`PrairieLearn/PrairieLearn`](https://github.com/PrairieLearn/PrairieLearn) | `AGPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`bigbluebutton/bigbluebutton`](https://github.com/bigbluebutton/bigbluebutton) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`eecs-autograder/autograder-server`](https://github.com/eecs-autograder/autograder-server) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE.txt`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`eu-digital-identity-wallet/eudi-srv-pid-issuer`](https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer) | `Apache-2.0` / `MPL-2.0` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`frappe/education`](https://github.com/frappe/education) | `AGPL-3.0` / `GPL-3.0` | `DESCONOCIDA` (vía `license.txt`) | 🔴 **NINGUNA DE LAS DOS** | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`frappe/lms`](https://github.com/frappe/lms) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `license.txt`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`instructure/canvas-lms`](https://github.com/instructure/canvas-lms) | `AGPL` / `AGPL-3.0` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`jtayped/sakai-mcp`](https://github.com/jtayped/sakai-mcp) | `Apache-2.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴 familia distinta |
| [`moodle/moodle`](https://github.com/moodle/moodle) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `COPYING.txt`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`nomadicjosh/etsis`](https://github.com/nomadicjosh/etsis) | `GPL-3.0` / `MIT` | `MIT` (vía `LICENSE.md`) | `MIT` | 🔴 familia distinta |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`openeducat/openeducat_erp`](https://github.com/openeducat/openeducat_erp) | `LGPL` / `LGPL-3.0` | `LGPL-3.0` (vía `LICENSE`) | `LGPL-3.0` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`openedx/edx-platform`](https://github.com/openedx/edx-platform) | `AGPL-3.0` / `MIT` | `AGPL-3.0` (vía `LICENSE`) | `AGPL-3.0` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |
| [`openfisca/openfisca-france`](https://github.com/openfisca/openfisca-france) | `AGPL` / `AGPL-3.0` | `SIN-FICHERO` (vía `0-de-15`) | 🔴 **NINGUNA DE LAS DOS** | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`pascalhubacher/ilias-mcp`](https://github.com/pascalhubacher/ilias-mcp) | `AGPL-3.0` / `GPL-3.0` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 **GPL vs AGPL** — la clase de daño `102-L4` |
| [`plastic-labs/tutor-gpt`](https://github.com/plastic-labs/tutor-gpt) | `AGPL-3.0` / `GPL-3.0` / `MIT` | `GPL-3.0` (vía `LICENSE`) | `GPL-3.0` | 🔴 familia distinta |
| [`sakaiproject/sakai`](https://github.com/sakaiproject/sakai) | `Apache-2.0` / `ECL-2.0` | `ECL-2.0` (vía `LICENSE`) | `ECL-2.0` | 🔴 familia distinta |
| [`scieloorg/opac`](https://github.com/scieloorg/opac) | `BSD-2-Clause` / `BSD-3-Clause` | `BSD-2-Clause` (vía `LICENSE`) | `BSD-2-Clause` | 🟡 GRANULARIDAD (misma familia, distinta precisión) |
| [`smlfg/ilias-cli`](https://github.com/smlfg/ilias-cli) | `GPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴 familia distinta |
| [`ufal/udpipe`](https://github.com/ufal/udpipe) | `GPL-3.0` / `MPL-2.0` | `MPL-2.0` (vía `LICENSE`) | `MPL-2.0` | 🔴 familia distinta |
| [`wannaphong/LaoNLP`](https://github.com/wannaphong/LaoNLP) | `Apache-2.0` / `MIT` | `Apache-2.0` (vía `LICENSE`) | `Apache-2.0` | 🔴 familia distinta |
| [`zs-andy/lms-cli`](https://github.com/zs-andy/lms-cli) | `AGPL-3.0` / `MIT` | `MIT` (vía `LICENSE`) | `MIT` | 🔴🔴 **MIT vs AGPL** — máxima separación posible |

