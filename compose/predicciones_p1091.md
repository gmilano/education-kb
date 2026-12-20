---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1091` (pase 53)

**SELLADO ANTES de la primera búsqueda web y ANTES de la primera medida de código del objeto
de estudio.** Lo único medido antes de sellar son las CONVENCIONES de esta KB (numeración,
orden de apilado, puntero de rotación), que no son el objeto de estudio.

**Reglas de sellado heredadas y acatadas:**
- `p1088`: la **DIRECCIÓN** sólo se sella cuando hay medida previa que la sostenga; la
  **MAGNITUD** se sella a ciegas.
- `p1089` (nominación `#3`): toda predicción de la forma «habrá ≥N clases y ninguna dominante»
  fija la **GRANULARIDAD** aquí, antes de medir, o se cumple sola.
- `p1090` (nominación `#3`, **NUEVA y que este sobre estrena**): toda predicción sobre «la clase
  dominante» declara, **para cada clase, el SUJETO al que se atribuye**. `52-P2` falló porque
  fijó las clases pero no a qué colgaban (plataforma vs instancia).

## Tarea central: pagar `G1090-1` por su mitad CARA

`p1090` midió la segunda pregunta de portabilidad («¿funcionará contra MI instancia?») en las
**11** filas de grado `∀` y dejó **12** sin medir. De esas 12, las baratas son las cableadas por
`q1` (donde la pregunta es redundante) y las caras son los **registros multi-instancia**, donde
no lo es. Este pase mide **`smlfg/ilias-cli`** y **`nialvape/utn-mcp`**.

**Por qué es la celda decisiva:** es la única donde `52-L1` («`∀` no significa portable»)
puede **refutarse**. Si un registro de 30 campus también codea particularidades de uno solo,
entonces la federación **no protege**.

### Granularidad fijada ANTES de medir — las MISMAS cinco clases de `p1090`

Se reutilizan sin cambiar ni una letra, para que las cifras sean comparables fila a fila con
las 11 ya publicadas. Una **particularidad de instancia** sólo cuenta si vive en **código
ejecutable** (no README, no comentario, no *fixture* de test):

- **(a) SELECTOR** — selector HTML/CSS/DOM o *scraping* atado a un tema o versión concreta.
- **(b) RUTA** — forma de la RUTA URL más allá del *host* (segmentos propios de una instalación).
- **(c) IDP** — flujo de autenticación/SSO atado a un proveedor de identidad concreto.
- **(d) LOCALE** — idioma, formato de fecha o cadena traducida usada como valor de control.
- **(e) IDENTIFICADOR** — formato de matrícula, código de curso o *id* propio de la institución.

### SUJETO de cada clase, declarado aquí (corolario de `p1090` #3)

🔴 **Esta es la parte que `52-P2` se saltó.** Para cada clase, a qué entidad se le atribuye el
acierto cuando aparece:

| clase | SUJETO al que se atribuye | por qué no es el otro |
|---|---|---|
| **(a) SELECTOR** | la **INSTANCIA** (tema/versión desplegada) | un selector sobrevive al cambio de plataforma sólo si el tema es el mismo; es propiedad del despliegue |
| **(b) RUTA** | la **PLATAFORMA** | la forma de la ruta la fija el producto (Moodle vs ILIAS), no el campus |
| **(c) IDP** | la **FEDERACIÓN** (ni instancia ni plataforma) | SWITCH-AAI agrupa 28 IdP sobre plataformas distintas: el sujeto es el consorcio |
| **(d) LOCALE** | la **INSTANCIA** | el idioma de la cadena de control lo elige quien instala |
| **(e) IDENTIFICADOR** | la **INSTITUCIÓN** | el formato de matrícula es del organismo, y sobrevive a la migración de plataforma |

**Dominancia** = número de filas con ≥1 acierto en esa clase, y se publica **junto al sujeto**.

## Predicciones

| id | predicción | dirección sellada por | falsador |
|---|---|---|---|
| `P1091-1` | 🎯 **La central.** De los **2** registros multi-instancia, **al menos 1** codea ≥1 particularidad de instancia en código ejecutable. **La federación NO da cero.** | medida previa: `p1090` midió 6/11 `∀` rotas, y `p1086` ya vio que estos dos son lo más embarcable del plano — «más embarcable» no es «limpio» | **0 de 2** aciertan |
| `P1091-2` | La clase que aparezca en los registros federados colgará del **SUJETO «PLATAFORMA» o «INSTITUCIÓN»** —es decir **(b) RUTA** o **(e) IDENTIFICADOR**— y **NO** del sujeto «INSTANCIA» ((a)/(d)). Razón: un registro que sirve 30 campus no puede permitirse un selector de tema. | dirección por `p1090`: el único parseo leído hasta el fondo (`ajax.py:69`) era de ruta/parseo, no de tema | domina (a) o (d) |
| `P1091-3` | **Normalizado por instancias servidas**, los registros federados puntúan **MEJOR** que las filas de institución única de `p1090`. En crudo pueden empatar; **la predicción es sobre la razón particularidades/instancia**. | `p1086`, `p1087` | igual o peor normalizado |
| `P1091-4` | 🔬 **Canal nuevo, OPERADOR DECLARADO ANTES DE CONTAR:** `GET search/repositories?q=<término>` sin cualificadores, igual que `p1090`. Para `canvas mcp` predigo **contaminación ≥50 %** por el homógrafo HTML5-`<canvas>`, **peor que `moodle mcp`** y del orden de `blackboard mcp` (85 %). | `p1090` midió 85 % en `blackboard mcp`; `canvas` tiene homógrafo más común | contaminación <50 % |
| `P1091-5` | La **búsqueda web** de esta KB devuelve **0 *slugs* nuevos** y la **API de GitHub ≥5**. El canal web sigue saturado. | `p1090`: 0 por web contra ~30 por API | la web aporta ≥1 nuevo |
| `P1091-6` | EMEA vuelve a tener la capa **regulatoria** más densa y **LATAM** la más pobre en fuente primaria. | 52 pases | se invierte |
| `P1091-7` | `eur-lex.europa.eu`, `education.ec.europa.eu` y `rm.coe.int` **siguen sin resolver** (**40.º pase consecutivo**), con control positivo verde en el mismo instante; **y el control conocido-falso devuelve el MISMO `403`**, así que el canal sigue sin distinguir «no existe» de «no permitido». | 39 pases; `p1090` midió el `403` idéntico | resuelven, o el canal discrimina |
| `P1091-8` | La puerta `compose/code/p1091-*/` **caza ≥1 defecto de mi propio instrumento** antes de que se escriba ningún fichero de la KB. | `p1089`, `p1090`, `technology` 62 | 0 defectos |
| `P1091-9` | Las filas del censo **siguen VIVAS** por `git ls-remote` y el conocido-falso `gmilano/known-false-control-p1091-does-not-exist` sale **MUERTO**. | `p1090` 23/23 | ≥1 muerta sin causa |
| `P1091-10` | `noise_series_next` **no se toca**: queda en `400`. Este pase no censa tokens de ruido nuevos. | decisión, no predicción | se toca |
| `P1091-11` | 🔴 **Predicción sobre el ENTORNO, no sobre el mundo:** si este pase empuja `rotation.json` sólo a su rama de sesión, `origin/main` se queda en `next: 8` y **el disparo siguiente repetirá `education` por QUINTA vez**. | **observado CUATRO veces** (`p1087`, `p1088`, `p1089`, `p1090`) | el disparo siguiente procesa `automotive` |
| `P1091-12` | De las filas **nuevas** que este pase publique, **≥1 no tiene fichero de licencia en la raíz** del clon. | `p1090`: `erchosky/classroom-mcp` y otras | 0 sin licencia |

🔴 **Lo que este sobre NO predice, dicho aquí para que no se lea como acierto luego:** nada
sobre texto legal o informe de mercado en **fuente primaria** (`G1090-4`, límite del entorno y
no de política); nada sobre **recuentos de estrellas** como tracción real (`G1090-2`, sigue sin
segundo canal); y nada sobre el **censo CJK sistemático** (`G1090-5`), que este pase **NO abre**
porque la nominación `#1` consume el presupuesto de lectura de código.

🔵 **Compromiso de honestidad del marcador:** cada predicción se resuelve como ACIERTO,
PARCIAL o **FALLO DECLARADO**, y un PARCIAL dice **qué mitad falló**.
