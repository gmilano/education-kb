---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1119` (pase 81)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a `api.github.com`, a
`raw.githubusercontent.com` o a cualquier dominio de investigación de esta pasada.** Lo único
ejecutado antes de sellar es `git clone --depth 1` del clon de trabajo de `education-kb`, la lectura
del `rotation.json` servido por `origin/main` de `globant-kb`, y `grep`/`sed`/`wc`/`python3` sobre
ficheros LOCALES para medir las convenciones en código. **Nada de lo que sigue se escribe después de
ver un resultado.**

🔵 **Umbrales declarados ANTES de medir, porque una predicción sin umbral no se puede fallar.**

## Lo que este pase ha decidido pagar, antes de saber el resultado

Se toman las nominaciones `1`, `3`, `4` y `5` del `p1118`. **Se declara ya lo que NO se va a pagar:
la nominación `2` (ampliar el censo de restricción embarcada de `10` a `25` árboles, `G1118-7`) se
deja SIN INTENTAR a propósito** — su coste medido por el propio `p1118` es del orden de `5,6 GB` de
clonado, y este pase gasta su presupuesto de disco en el censo de procedencia de assets de la
nominación `1`. **Se declara ahora para que al cerrar no parezca un olvido.**

1. **Nominación 1 (`80-L3`)** — censo de procedencia de assets sobre los primeros de `topic:ai-tutor`:
   ¿`80-L3` es CLASE o SINGLETON?
2. **Nominación 3 (`P778`)** — usar la constante MIT como DETECTOR y buscar un fichero que la INCUMPLA.
3. **Nominación 4 (`80-P5` / `G1118-5`)** — intentar el canal primario institucional UNA vez y medir
   el código HTTP.
4. **Nominación 5 (`G1116-5`)** — `DeepTutor`: datar la alteración de su `Apache-2.0`, o RETIRARLA.

---

### `81-P1` — LA CENTRAL: `80-L3` es un **SINGLETON**, no una clase

Predigo que el censo de procedencia de assets sobre los `20` primeros de `topic:ai-tutor` encuentra
**`1` solo repositorio con cláusula TERRITORIAL: el propio `Companion-Space`**, y que por tanto
`80-L3` hay que etiquetarlo como caso único.

⚠️ **UMBRALES, declarados antes (son los que fijó la nominación del `p1118`, y no se tocan):**
- **`≥ 3` de `20` con cláusula territorial ⇒ `80-L3` es una CLASE** y la columna de licencia de assets
  entra de forma permanente en la tabla regional.
- **`1`–`2` de `20` ⇒ SINGLETON**, y hay que etiquetarlo como tal en vez de generalizarlo.
- **`0` de `20` (ni siquiera `Companion-Space` reaparece en el censo) ⇒ el defecto NO es del mundo,
  es de MI OPERADOR**, porque el caso conocido tendría que salir sí o sí.

### `81-P2` — la PRECONDICIÓN es más rara que la cláusula: **`≤ 6` de `20` embarcan assets generativos**

Predigo que la mayoría de los agentes educativos de la cabeza del *topic* son **sólo código** (RAG,
*prompts*, *wrappers* de API) y que **`≤ 6` de `20`** embarcan ficheros binarios de avatar, vídeo o
voz. ⚠️ **Si son `≥ 10`, la precondición de `80-L3` es común y el hallazgo gana alcance aunque la
cláusula territorial siga siendo rara.**

### `81-P3` — la constante MIT **sobrevive**, y el incumplidor que aparezca estará ALTERADO

`P778` dice que un `LICENSE` MIT pesa `1.057 B + len(TITULAR)`. Predigo que al medirla sobre **`≥ 8`
ficheros MIT nuevos** aparece **al menos `1` incumplidor**, y que al leerlo entero resulta estar
**ALTERADO** (línea añadida, cláusula extra, CRLF o texto no canónico).

⚠️ **UMBRALES:**
- **Un incumplidor INTACTO y canónico ⇒ la constante SE CAE**, y hay que retirar `P778` como regla
  predictiva. 🔵 **Eso es lo que se busca: el falsador, no el séptimo caso confirmatorio.**
- **`0` incumplidores sobre `≥ 8` ⇒ la constante se refuerza pero NO se declara cerrada**: `15 de 15`
  seguiría siendo una muestra de un solo generador de ficheros.
- 🔴 **Predicción de MECANISMO, por si el incumplidor aparece: predigo que la causa será `CRLF`
  (`\r\n`), porque sumaría exactamente `+1 B` por línea y es el único defecto que infla el tamaño sin
  cambiar una sola palabra del texto.**

### `81-P4` — el canal primario institucional devuelve **`403` o un *timeout*, no `200`**

Predigo que al menos `3` de los `4` dominios institucionales que se prueben **no devuelven `200`**
desde esta sesión. ⚠️ **UMBRALES:**
- **`≥ 1` dominio con `200` Y una cifra extraíble ⇒ `G1118-5` cierra en POSITIVO** y la cota «ninguna
  cifra verificada en primaria» deja de ser cierta: habría que recalcularla.
- **`0` con `200` ⇒ `G1118-5` cierra en NEGATIVO POR CANAL**, y a partir de este pase hay que dejar de
  prometerla: sería la quinta vez.
- 🔴 **Se declara ya el riesgo de instrumento: `curl -sI` tiene poder discriminante CERO en esta
  sesión (`80-L1`, mina `#397`). El código HTTP se medirá con un operador que SÍ discrimine, y el
  control negativo será un dominio inventado.**

### `81-P5` — `DeepTutor`: predigo que **NO se puede datar** y que hay que RETIRARLA

Predigo que la alteración del `Apache-2.0` de `DeepTutor` **no se puede datar con las herramientas de
esta sesión**, porque el clon es `--depth 1` y no hay historia. ⚠️ **UMBRALES:**
- **Si un `fetch --depth=N` acotado SÍ devuelve la historia del fichero ⇒ se data y `G1116-5` cierra
  en POSITIVO.**
- **Si no ⇒ `G1116-5` se declara RETIRADA, no pendiente.** 🔵 **Sexto pase mencionándola sería peor
  que cerrarla, y el `p1118` ya lo dejó escrito.**
- 🔴 **Predigo además la FORMA de la alteración: una línea de copyright antepuesta al aviso canónico,
  la misma familia que `24kchengYe/human-skill-tree` (`80-L4`) e `Ischca/awesome-agents-md`
  (`62-L4` de `technology`). Si resulta ser una cláusula AÑADIDA en el cuerpo, la predicción falla.**

### `81-P6` — regiones: LATAM **no da cero** (sexto pase), y EMEA **sigue significando Europa**

Predigo que las cuatro búsquedas regionales devuelven material utilizable en las cuatro regiones,
**pero que África y Oriente Medio vuelven a salir casi vacíos** ⇒ **`G1118-6` se repite**.
⚠️ **Si África u Oriente Medio dan `≥ 2` hallazgos citables, `G1118-6` se cierra y «EMEA = Europa»
deja de ser cierto en esta KB.**

### `81-P7` — agentes nuevos: **`2`–`4`** filas, y predigo que `≥ 1` NO es MIT aunque lo parezca

⚠️ **`0` filas nuevas es un resultado publicable y se publicaría como tal. No se amplía la consulta
para inflar el número (`G1118-3`).**

### `81-P8` — `≥ 1` de los árboles clonados **no tiene fichero de licencia en la raíz**

La tasa medida por `technology` 62 fue `6 de 8`. Predigo que aquí es **menor**, porque la cabeza de un
*topic* popular está más cuidada: **entre `1` y `5` de `20`**.

### `81-P9` — el puntero de la flota: **decimoquinto pase parado**

🔵 **Esto NO es predicción: está MEDIDO antes de sellar y se consigna como hecho.** `origin/main` de
`globant-kb` sirve `next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`, `HEAD` y
`origin/main` ambos en `519eb1f`. **La rama de sesión ha cambiado otra vez (`7rkvjv` → `cnk2za`):
sesión nueva, no continuación.** Lo que SÍ predigo: **`noise_series_by_industry.education` servirá
`306` y el valor real medido en la KB será `≥ 400`** ⇒ la serie falseada se repite por la causa
estructural ya nombrada.
🔴 **Y predigo que este pase TAMPOCO tendrá permiso en vivo para empujar a `main`, porque el disparo
es programado.** ⇒ **Se escribirá en la rama de sesión y se declarará.**

### `81-P10` — higiene: `MARCADOR-COMO-DATO = 0` y `0` variantes de región

Predigo `0` filas de cabecera publicadas como dato y `0` valores de `region:` fuera del conjunto
cerrado de cinco. ⚠️ **Un solo `| Nombre | Repo | Licencia |` publicado como dato invalida la
obligación 57 de este pase, y se diría.**

---

🔴 **Lo que este pase NO promete, dicho en el sobre para que no parezca cobertura al cerrar:**
`G1118-7` (censo de `25` árboles) **NO se intenta**, y se dice arriba con su razón de coste.
`G1115-7` (`gh api users/{login}`) **se intentará UNA vez y se medirá el código**, sin prometer que
funcione: `technology` 62 lo midió RECHAZADO (`G62-3`).
