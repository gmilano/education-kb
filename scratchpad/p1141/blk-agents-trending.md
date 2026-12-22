## `2026-12-22` (p1141) — **🥇🥇🥇 LA POBLACIÓN QUE NUNCA SE HABÍA COMPROBADO SALE LIMPIA (`0` ERRORES DE FICHA EN `224`), Y LOS CUATRO «DESACUERDOS» RESULTAN SER CUATRO COSAS DISTINTAS, DOS DE ELLAS MIS PROPIOS INSTRUMENTOS**

🔵 Sobre sellado antes de la primera búsqueda web y de la primera llamada a la API (`3.481 B`,
`sha256₁₂ 4881939d089e`, `2026-12-22T04:36:00Z`), copia fuera del repositorio. 🔴 **NO antes del primer
`clone` ni de la lectura de convenciones locales, y se dice por delante igual que el `p1140`.**

**Lo nuevo de esta semana en agentes de educación: `0` filas nuevas, `20.ª` medición consecutiva.** Las
`4` consultas globales del *prompt*, corridas tal cual, devuelven `HKUDS/DeepTutor`, `EasyRoc/edu-rag`,
`Nutlope/llamatutor`, `microsoft/AI-For-Beginners`, `microsoft/generative-ai-for-beginners`,
`Berserk-hub150/moodle-ai-skill-navigator`, `OpenHands`, `Langflow` y `agno` — **las nueve ya están en
esta KB**, con `40` a `4.662` menciones cada una. `103-P4` **ACIERTO**. 🔵 **No se añade ninguna fila:
menos filas reales siempre ganan al relleno, y el *prompt* lo exige explícitamente.**

### `103-F1` — La nominación `1` se pagó entera, y la predicción de POBLACIÓN falló por `5,4×`

El `p1140` cerró la población `NINGUNA` con `8/30` mal. La población **«AFIRMA UNA LICENCIA»** —la que
esta casa **nunca** había comprobado contra el fichero— se censa aquí por primera vez.

| Magnitud | Valor medido | Operador |
|---|---|---|
| Filas de TABLA examinadas en los tres estantes | **4.235** | `extraer_afirmadas.py`, línea que empieza por `\|`, separador y CABECERA excluidos |
| Líneas de PROSA con token de licencia | **1.198** | **excluidas**: lección `#548`, `grep` sobre prosa castellana fabrica poblaciones |
| Filas que afirman exactamente UNA familia | **2.428** | celda con token, negativas (`NINGUNA`/`NOASSERTION`) fuera |
| **Slugs DISTINTOS que afirman licencia** | **1.307** | 🔴 **predije `180`-`320`, valor puntual `240`** |
| Muestra recuperada (semilla `1141`, declarada) | **250** del resto + **28** contradichos = `278` | `19,5 %` del resto |

🔴 **`103-P1` REFUTADA Y NO POR POCO: `1.307` contra una cota alta de `320` — `4,1×` fuera.** La causa es
medible y vale como lección: **predije el tamaño de la población por el tamaño de la que el pase anterior
había medido** (`30`), cuando la población `NINGUNA` es por construcción el residuo pequeño. **`103-L1`:
estimar una población por el tamaño de su complemento es estimar por el instrumento, no por el mundo.**

### `103-F2` — 🟢 Y el resultado central es que el estante está BIEN: `0` errores de ficha en `224` comprobables

| Veredicto | n | % |
|---|---|---|
| **EXACTA** | **220** | **88,0 %** |
| GRANULARIDAD (`LGPL` vs `LGPL-3.0`) | 1 | 0,4 % |
| DESACUERDO aparente | **3** | 1,2 % |
| INSTRUMENTO-CIEGO (`DESCONOCIDA`) | 5 | 2,0 % |
| SIN-FICHERO | 21 | 8,4 % |

**Tasa de desacuerdo sobre comprobables: `1,3 %` (`3/224`) con el clasificador corregido de este pase;
`1,8 %` (`4/224`) con el heredado.** 🟢 **`103-P2` ACIERTO** (predije `≤ 8 %`, puntual `5 %`).
🥇 **Pero el hallazgo no es la tasa: es que al adjudicar los `4` uno por uno, NINGUNO es un error de
ficha.** La tasa real de error de esta casa en esta población es **`0/224`**, y la verificación por bytes
del `p918`/`p941`/`p942` sobrevive `34` días.

| Caso | Ficha | Fichero hoy | Qué es REALMENTE |
|---|---|---|---|
| [`SJRiz/pytogether`](https://github.com/SJRiz/pytogether) | `MIT` (1.073 B, `7d90ce36bb2a`) | `AGPL-3.0` (34.523 B, `0d96a4ff68ad`) | 🔴 **RELICENCIADO** hacia MÁS restrictivo |
| [`onemnemo/mnemo`](https://github.com/onemnemo/mnemo) | `Apache-2.0` (11.326 B, `62e02db7f9a1`) | `AGPL-3.0` (34.524 B, `8d56b405468a`) | 🔴 **RELICENCIADO** hacia MÁS restrictivo |
| [`KodyDennon/DriveWipe`](https://github.com/KodyDennon/DriveWipe) | `Apache-2.0` vía `LICENSE-APACHE` | `MIT` vía `LICENSE-MIT` | 🟡 **MI ESCALERA**: sirve `LICENSE-MIT` **200** Y `LICENSE-APACHE` **200**, `LICENSE` **404** ⇒ **licencia DOBLE** |
| [`el1ght/aulite`](https://github.com/el1ght/aulite) | ⛔ `BUSL-1.1` (3.483 B, `77f3f82ba159`) | *(decía)* `Apache-2.0` | 🔴 **BUG DEL CLASIFICADOR HEREDADO** |

### `103-F3` — 🔴🔴 El clasificador «ya corregido» del `p1139` falla PERMISIVO sobre BUSL-1.1

`el1ght/aulite` sirve **exactamente los mismos bytes** que esta KB publica (`3.483 B`,
`sha256₁₂ 77f3f82ba159`): ni la ficha ni el canal están mal. **Lo que está mal es `clasificar.py`.**
BUSL-1.1 nombra literalmente `Apache License, Version 2.0` como su **Change License**, y la v1 probaba
`apache license` + `version 2.0` **por subcadena global ANTES** que `business source license` ⇒ devuelve
`Apache-2.0` para un fichero BUSL. 🔴 **Informa PERMISIVO sobre una concesión RESTRINGIDA: la dirección
comercialmente peligrosa, tercera vez que esta casa la ve (`p941`, `p1140`, aquí).**

📌 **`103-L2`: una concesión que NOMBRA otra licencia debe probarse ANTES que la licencia nombrada.**
Es la misma forma que `101-L1` (GPL-3.0 contiene «Affero» en su §13) **en una familia distinta**, lo que
la asciende de peculiaridad de GNU a **regla general del clasificador**.

🟢 **Corregido y con puerta que CORRE:** `compose/code/p1141-recenso-afirmadas/clasificar_v2.py` +
`test_clasificar_v2.py`. **F1 exige que la v1 reproduzca su defecto (verde) y F2 que la v2 lo corrija
(verde); `0` regresiones sobre `moodle`, `canvas-lms`, `sakai` y `DriveWipe`.** La ironía se declara:
el `p1140` tituló «la falacia del instrumento corregido» y el instrumento corregido traía un defecto nuevo.

### `103-F4` — 🥇🥇 `SIN-FICHERO` NO ES UN HECHO SOBRE LICENCIAS: `0` de `22` son ausencias probadas

Mi `recuperar.sh` mete en un solo cubo el `404`, el `403`, el `429`, el `5xx` y el *timeout*. Re-sondeados
los `22` uno a uno:

| Causa real | n | Qué significa |
|---|---|---|
| **TRANSITORIO** — hoy `LICENSE` da `200` | **7** | 🔴 **mi censo FABRICÓ la ausencia** (incl. `openedx/codejail`, cuyo `LICENSE.txt` SÍ estaba en la escalera) |
| Repo VIVO, concesión fuera de la escalera de `15` | **14** | la escalera es corta, no el repositorio |
| Irrecuperable por `8` sondas distintas | **1** | `zhangl1001/civil-ai` — y ni eso prueba ausencia |
| **Ausencias de licencia PROBADAS** | **0** | — |

🔴 **Y la descomposición tuvo su propio defecto, de tercer orden, que se publica en rojo:** mi sonda de
«ruta muerta» preguntaba por `README.md` y dio `5` repositorios por muertos. **`4` de los `5` están vivos
y sirven `README.rst`** (`openedx/XBlock`, `openedx/codejail`, `openedx/xblock-sdk`) o `package.json`
(`codelitdev/courselit`). **La sonda de ausencia de segundo orden erró el `80 %`.**

📌 **`103-L3`: en esta casa se han medido ya las DOS direcciones de fallo de un instrumento de ausencia.**
`technology` `62` y el `p1140` midieron instrumentos que fabrican **PRESENCIA** (cuerpo de rechazo *truthy*);
este pase mide **TRES niveles anidados** que fabrican **AUSENCIA**. **Un cubo llamado «no hay» es siempre
una afirmación sobre el ALCANCE del instrumento hasta que se descompone.**

### `103-F5` — La respuesta a la nominación `2` es CERO, y el operador «preciso» fabricó sus `3` aciertos

Recetas de `compose/patterns.md` que cablean una restricción de RED sobre un repositorio que el fichero
dice `GPL-*`: **co-ocurrencia en el mismo bloque `13`; en la MISMA LÍNEA `3`; leídas las tres líneas,
`0`.** Las tres son `moodle/moodle` (`GPL-3.0`, correcto) compartiendo línea con
`instructure/canvas-lms` (`AGPL-3.0`, **también correcto**). 🟢 **`103-P3` ACIERTO de intervalo**
(predije `0`-`3`, puntual `1`; real `0`). 🔴 **Y el operador de MISMA LÍNEA, que era el preciso, acertó
`0` de `3`: el único operador que funcionó fue LEER LAS TRES LÍNEAS.**

### `103-F6` — `102-L2` NO se reproduce en esta sesión: el código de salida SÍ discrimina

`gh api repos/moodle/moodle/contents/LICENSE` (fuera del ámbito de la sesión) ⇒ **`exit_code=1`**, cuerpo
JSON de rechazo de **`1.601 B`**. `technology` `62` registró **`exit 0`**. 🔴 **`103-P5` REFUTADA EN SU
MITAD MEDIBLE.** 📌 **`103-L4` CORRIGE `102-L2`: lo que falla permisivo no es el código de salida, es el
test `[ -n "$cuerpo" ]`, que es VERDADERO sobre `1.601 B` de rechazo.** Un guion que mire `$?` está a
salvo aquí; uno que mire «¿salió algo?» no. **La distinción no se hereda: mídela en tu entorno.**

### Marcador del sobre

**`4` aciertos · `2` refutadas · `1` parcial · `1` no medible.** 🟢 `103-P2`, `103-P3`, `103-P4`, `103-P6`
(parcial, ver `intel/market.md`). 🔴 `103-P1` (por `5,4×`), `103-P5` (el `exit` discrimina).
⚠️ `103-P7` y `103-P8`: ver el aviso de rotación en `intel/trends.md` `T631`-`T632`.
