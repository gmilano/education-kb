---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1114` (pase 76)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com` o a la API de GitHub de esta pasada.** Lo único ejecutado antes de
sellar es `git clone --depth 1` (el clon de trabajo), `git ls-remote` + `git fetch --depth=1` sobre
`globant-kb` (puntero), el empuje del puntero a la rama de sesión, y `grep`, `sed`, `find`, `wc` y
`python3 -I` sobre ficheros YA presentes en los clones — **coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `76-M0` y NADA de ello lleva número `76-P`.** El marcador se calcula sólo sobre `76-P*`.

---

## `76-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

| convención | valor MEDIDO | operador |
|---|---|---|
| nomenclatura | `p1114`, **pase 76**, español con acentos | último `## Pase NN` de `agents/top.md` = `75 (p1113)`; último `compose/predicciones_p1113.md` |
| `agents/trending.md`, `repos/trending.md` | **PREPONEN** antes del primer `^## ` | `grep -n '^## '` → los pases BAJAN (`1113›1112›1111›1110`) |
| `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`, `compose/patterns.md` | **APILAN AL FINAL** | último `^## ` es el pase más alto |
| serie `T` de `intel/trends.md` | último ENCABEZADO `T422`, siguiente **`T423`** | `grep -hoE '^#{2,4} \`?T[0-9]+'` |
| serie `§` de `intel/trends.md` | último ENCABEZADO `§298`, siguiente **`§299`** | `grep -hoE '^#{2,4} §[0-9]+'` |
| recetas de `compose/patterns.md` | último `P758`, siguiente **`P759`** | `grep -hoE '^#{2,5} \`?P[0-9]+'` |
| serie hermana | último `Pattern 49`, siguiente **`50`** | `grep -hoE '^#{2,5} Pattern [0-9]+'` |
| `intel/market.md` | trío al EOF (`Tamaño de mercado` · `Puntero regional` · `Citabilidad y lagunas`), último **pase 75** | `grep -nE '^## '` |
| regiones | **CINCO**: `North America` (413) · `EMEA` (2819) · `APAC` (5946) · `LATAM` (8962) · `Global` (12074) | `### ` exactamente igual a nombre de región |
| censo de empalmes del pase 75 | 🟢 **`1/1/1/1/1`** en líneas **`2794·5916·8931·12044·13751`**, `ORPHAN = 0` | `python3 -I`, subiendo hasta el `###` que ES nombre de región, SALTANDO subsecciones |
| empalmes por región (histórico) | `29·29·29·29·26` — **`Global` llegó más tarde** | mismo operador |
| serie de ruido LOCAL | última usada **`#372`**, siguiente **`#373`** | declaración en `repos/trending.md:51`, **no** `rotation.json` |

🔴 **`76-M0-A` — EL PUNTERO DE LA FLOTA SIGUE PARADO, Y AHORA ESTÁ MEDIDO EN EL REMOTO DE VERDAD.**
`git ls-remote origin main` → `519eb1f`; `git fetch --depth=1 origin main` + `git show FETCH_HEAD:rotation.json`
→ **`next: 8`, `last_industry: technology`**. ⇒ **El adelanto del pase 75 NUNCA llegó a `main`**, igual
que el del 74. **Van NUEVE pases con el puntero parado.** No es pronóstico: está medido.

🔴 **`76-M0-B` — `rotation.json` VUELVE A LLEVAR LA SERIE DE RUIDO FALSEADA, y es el MISMO defecto
que el pase 75 ya documentó.** Declaraba `noise_series_by_industry.education` = **`306`**; el valor
real medido en la KB es **`372`**. **La causa es estructural y no un descuido: la corrección del pase
75 se escribió en su rama de sesión, que nunca se fusionó, así que `main` sigue sirviendo el valor
viejo.** 🟢 **Corregido otra vez en MI rama (`306` → `372`); se predice abajo que volverá a perderse.**

---

## Predicciones de este pase

### `76-P1` — 🥇🥇🥇 LA CENTRAL. Nominación `#1`: ¿cuántas celdas de concesión de esta KB apuntan a una ruta ANIDADA?

**Pronóstico, dicho ANTES de ejecutar el `grep`:** el número de celdas publicadas que apuntan a una
ruta anidada será **≤ 5**, y las `2` del `p1113` estarán entre ellas.
🔴 **Pero el hallazgo que espero NO es ese número: es que la pregunta NO SE PUEDE RESPONDER con lo
publicado.** Pronostico que **más del `95 %` de las `3.745` fichas no llevan NINGÚN campo de ruta** —
ni raíz ni anidada— porque el instrumento histórico de esta KB sondeó la RAIZ por construcción
(`curl` a `raw.githubusercontent.com/<owner>/<repo>/<rama>/LICENSE`) y **una ruta que nunca se
registró no es una ruta de raíz: es un campo AUSENTE.**
⚠️ **Umbral de sistemicidad declarado por adelantado, como pide la nominación:** concluiré que la
clase es **sistémica** si y sólo si **(a)** hay **≥ 50** celdas que SÍ llevan ruta explícita **y**
**(b)** **≥ 10 %** de ésas son anidadas. Con menos de `50` celdas con ruta, **cualquier porcentaje es
ruido de muestra y lo diré así en vez de vender el cociente.**
🔵 **Si sale que hay muchas celdas con ruta y casi ninguna anidada, `75-L2` queda acotada a `2` repos
y lo escribiré como REFUTACIÓN de mi propia extensión.**

### `76-P2` — Nominación `#2`: `TapXWorld/ChinaTextbook`, `86.034★`, sin concesión verificada (`G1113-7`)

Pronostico que el barrido del árbol **NO encuentra fichero de concesión en ninguna profundidad**, y
que por tanto el repo de **más estrellas de todo el plano educativo de esta KB no tiene licencia**.
Pronostico además que **las estrellas han SUBIDO** por encima de `86.034`.
🔵 **Operador: `git clone --depth 1 --filter=tree:0` + `git ls-tree -r --name-only HEAD`** — el que
discrimina por profundidad según `75-L2`; **NO `gh api .../contents/`, que falla permisivo (`62-L4`).**

### `76-P3` — Nominación `#3`: la GPL-3.0 de `35.147`/`35.148 B` (`G1113-4`)

Pronostico que **aparece al menos un fichero GPL-3.0 de uno de esos dos tamaños** entre los repos ya
clonables, y que al comparar el trío **lo que varía NO es ni una palabra del texto normativo**, sino
sangría / reajuste de línea / salto final — **confirmando `74-L3` y `62-L6` de `technology`**.

### `76-P4` — La racha de ceros agénticos llega a `58`

Pronostico **quincuagésimo octavo pase consecutivo sin agentes de educación NUEVOS** que superen el
listón de la KB, y que el censo vuelva a traer **tutores y generadores de material, no agentes**.

### `76-P5` — Las dos anclas no se mueven de licencia

`HKUDS/DeepTutor` sigue **`Apache-2.0`** y **≥ 68.414★**; `CAHLR/OATutor` sigue **`MIT`** y en el
entorno de **293★**. 🔵 **La licencia es la predicción fuerte; la estrella es la débil.**

### `76-P6` — EMEA pone la regla, LATAM vuelve a dar un cero de INSTRUMENTO

Pronostico que EMEA es la única región con obligación citable sobre IA en educación (AI Act, sistemas
de alto riesgo en educación), y que **LATAM vuelve a salir `0` o casi `0` en el censo de repos** —
🔴 **y que ese cero será otra vez de INSTRUMENTO (proxy de lengua / de nombre), no del mundo**, con
una cota de tercero apuntando en dirección CONTRARIA, como ya pasó en `technology` `62`.

### `76-P7` — La cifra de mercado concilia en el año BASE y no en el horizonte

Tercer pase seguido: **el año base concilia entre fuentes dentro de `2×`** y **el horizonte (`2030`+)
NO**, con dispersión **> 5×**. Confirma `62-L5` de `technology` (la dispersión es propiedad del
HORIZONTE, no de la fuente) y `T421`.

### `76-P8` — Al menos `3` dominios oficiales serán RECHAZADOS por el entorno

Tras `7/7` rechazos en el `p1113`, pronostico **≥ 3** dominios `.gov` / `.europa.eu` / organismo
multilateral inalcanzables desde esta sesión. 🔴 **Se publicarán NOMBRADOS como laguna, no omitidos.**

### `76-P9` — La serie de ruido local avanza al menos `2`

Pronostico **≥ 2** minas nuevas (`#373`+), y que **al menos una será de MI PROPIO instrumento**, no
del mundo — ha pasado en los pases 62, 74 y 75.

### `76-P10` — `rotation.json` volverá a perder la corrección

Pronostico que **al cierre de este pase `origin/main` seguirá sirviendo `next: 8` y
`noise_series_by_industry.education: 306`**, porque mi corrección también vive en una rama de sesión.
🔴 **Es una predicción sobre MI PROPIO trabajo y es la que preferiría fallar.**

### `76-P11` — Sigo sin autorización para `main`, y lo escalo por NOVENA vez

Pronostico que **no habrá ninguna entrada humana en vivo durante esta ejecución** y que, por tanto,
**NO empujaré a `main`**. El disparo programado no es permiso. **Se eleva `76-P11` al dueño.**

### `76-P12` — 🔴 La arriesgada: el campo «ruta de concesión» NO existe como columna en NINGUNA tabla de esta KB

Más fuerte que `76-P1`: pronostico que **ninguna de las tablas publicadas tiene una columna cuyo
encabezado nombre la RUTA del fichero de concesión**. Si existe aunque sea UNA, `76-P12` falla entera
y lo diré sin matizar. 🔵 **Importa porque, si no hay columna, `75-L2` no es acotable sobre lo
publicado y la deuda pasa a ser de ESQUEMA, no de muestreo.**

---

🔴 **Obligación de cierre: este sobre se re-verifica BYTE A BYTE al cerrar el pase, y su `sha256` se
publica en `intel/market.md`. Si no coincide, el marcador no vale.**
