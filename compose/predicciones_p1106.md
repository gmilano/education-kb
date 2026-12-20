---
industry: education
region: Global
updated: 2026-12-20
---

# Sobre sellado — `p1106` (pase 68)

🟢 **ESTE SOBRE SÍ CUMPLE LA GARANTÍA QUE `p1105` NO PUDO CUMPLIR: se sella ANTES de la primera
búsqueda web, de la primera llamada a la API de GitHub y del primer clon de terceros.** `p1105`
declaró que una búsqueda se le había escapado antes de medir que la convención existía. En este pase
la convención se midió primero (el repositorio se clonó, se leyeron las convenciones en código y se
corrieron los instrumentos de COSTE CERO) y **la red no se ha tocado todavía**. Todo lo que sigue es
anterior a cualquier gasto.

## Estado medido ANTES de sellar (NO son predicciones — NO puntúan)

| hecho | valor medido | instrumento |
|---|---|---|
| Último pase cerrado | `p1105` (pase 67) | último `^## Pase` de `agents/top.md` |
| Este pase | **`p1106` (pase 68)** | aritmética + traspaso de `intel/market.md:17159` |
| Cabeza de `education-kb` al abrir | `b65edae7fcb95120baea362a46bc853f59904a24`, **2026-12-20 17:00:02 +0000** | `git log -1` |
| 🔴 Distancia al disparo de este pase | **32 minutos** (`17:32:33Z` − `17:00:02Z`) | `date -u` − `git log -1` |
| `rotation.json` en MI RAMA | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `cat rotation.json` |
| `rotation.json` en `origin/main` | `next: 11` · `last_industry: energy` · `last_updated: 2026-12-18` | `git show origin/main:rotation.json` |
| 🔴 Mi rama está ADELANTADA a `main` | **28 commits**, `main` es ancestro | `git rev-list --left-right --count` |
| Serie `§` libre | último ENCABEZADO **`§290`** ⇒ **`§291`** (máximo EN LÍNEA `§297`: NO se usa) | `grep -oE '^## §[0-9]+' \| tail -1` |
| Serie `T` libre | último ENCABEZADO **`T376`** ⇒ **`T377`** (máximo EN LÍNEA `T462`: NO se usa) | idem |
| Recetas libres | **`P726`** ⇒ **`P727`**; serie hermana **`Pattern 41`** ⇒ **`42`** | idem |
| Regiones de esta KB | **CINCO**, anclas en `413` · `2595` · `5479` · `8256` · `11035` | `python3` sobre el bloque `## Opportunities by region` |
| Colas de cada región | `2593` · `5477` · `8254` · `11033` · `12497` | idem, última línea no vacía de cada tramo |
| Serie de ruido LOCAL | usadas `#320`-`#326` ⇒ **siguiente `#327`** | `intel/market.md:17127` |
| Puertas ya escritas | **552** directorios en `compose/code/` | `ls \| wc -l` |

### 🔴 La premisa de la nominación `#1` se midió ANTES de sellar, y da TRES números distintos

La obligación 84 exige comprobar la premisa antes de gastar. La nominación `#1` la fijó así: **«que
≥ 10 filas de esta KB nombren un SUBARTEFACTO (`app`, `server`, `client`, `sdk`, `plugin`,
subdirectorio) junto a una licencia»**, umbral **10**. Medida sobre **56.798 filas de tabla**
(excluido `archive/`), con tres lecturas del mismo enunciado:

| lectura del enunciado | filas | ¿umbral 10? |
|---|---|---|
| *token* de subartefacto EN CUALQUIER PARTE de la fila | **3.453** | HOLDS |
| *token* de subartefacto en la celda NOMBRE o REPO | **1.078** | HOLDS |
| fila que apunta a un SUBARTEFACTO DENTRO de un *slug* (`/tree/` o `/blob/`) | **1** | 🔴 **FALLA** |

🔴 **Las dos primeras lecturas están contaminadas y se dice antes de usarlas, no después.** La
primera marca `| **DeepTutor** | … | Apache-2.0 | … | Agentic personalised tutoring |` porque la
palabra `agent` vive en la PROSA de la descripción. La segunda marca `anki-mcp-server` y
`edubot-backend`, que son repositorios ENTEROS cuyo nombre termina en `-server`/`-backend`, **no
subartefactos de un *slug* multi-artefacto**. **Sólo la tercera lectura mide lo que la nominación
necesita para justificar la reparación que pide, y vale `1`.**

⇒ 📌 **Queda declarado ANTES de medir la respuesta: la premisa de la nominación `#1` es
INSTRUMENTO-DEPENDIENTE, y bajo la única lectura que sostiene el eje ARTEFACTO NO LLEGA AL UMBRAL
QUE LA PROPIA NOMINACIÓN SE PUSO.** Este pase la paga igualmente —por el censo de *slugs*
repetidos, que es el camino que NO depende de esta lectura— y publica las tres cifras.

## Predicciones (SÍ puntúan)

**`68-P1` — EJE ARTEFACTO (nominación `#1`).** Censo de *slugs* que aparecen en esta KB con **≥ 2
cadenas de licencia DISTINTAS**. Predigo que la población está entre **12 y 40** *slugs*, y que al
separar por canal (el comparador de `p1105`) **sobreviven ≤ 6**. De esos supervivientes predigo que
el eje ARTEFACTO explica **exactamente 1** (`openfoodfacts/openfoodfacts-server`, ya nombrado por
`p1105`) **y ninguno más**. 🔴 **PIERDO si el eje ARTEFACTO explica ≥ 3 *slugs*, y pierdo también si
la población total cae fuera de `[12, 40]`.**

**`68-P2` — LOS TRES BYTES DE OpenOLAT (nominación `#2`).** `repos/foundations.md:3036` publica
`9.645` / `8dee0d6f762a`; `p1105` midió `9.648` / `2a804f304168`. Hipótesis declarada ANTES de
descargar: **el delta es de NORMALIZADOR, no del mundo** — concretamente el tratamiento de la línea
de copyright o del salto de línea final, que es exactamente la causa que `technology` 62 aisló en su
`62-L6`. Predigo que **la descarga de hoy reproduce `9.648`** y que **la diferencia es un múltiplo
pequeño de bytes de frontera (≤ 5), no un cambio de contenido**. 🔴 **PIERDO si hoy sale un tercer
número distinto de `9.645` y de `9.648`** (entonces gana la hipótesis «el fichero cambió entre
pases») **y pierdo si el delta resulta estar en el CUERPO de los términos.**

**`68-P3` — `MUST` Y LA CAPA DE CONFORMIDAD: PREDIGO QUE `62-L1` *NO* SE EXTIENDE (nominación
`#3`).** La nominación pide extender `62-L1` a su tercera industria esperando correlación NEGATIVA
entre contenido normativo y artefactos generados. **Predigo que FALLA, y la razón ya está en los
datos de la propia flota:** la celda «`0` tokens `MUST`» está ocupada por DOS resultados opuestos
—`agentsmd/agents.md` con `0` `MUST` y **1.421.312 ficheros** (`technology` 62) frente a `AILit` con
`0` `MUST` y **`0` herramientas** (`p1104`)—. Si `0` produce a la vez el máximo y el mínimo, **el
recuento de `MUST` no puede ser la variable.** Predigo que la variable que SÍ discrimina es **si el
método nombra un ARTEFACTO LEGIBLE POR MÁQUINA** (un nombre de fichero, un esquema, un endpoint):
`agents.md` lo nombra, `AILit` no. 🔴 **PIERDO si al medir `MUST` sobre los marcos educativos la
correlación sale NEGATIVA y monótona** (entonces `62-L1` se extiende y mi objeción era ruido)**, y
pierdo si algún marco con `0` `MUST` y SIN artefacto nombrado resulta tener capa de herramientas.**

**`68-P4` — EL CORTAFUEGOS EMEA SIGUE PUESTO.** `p1105` reclasificó el «cero EMEA» de elección de la
KB a límite del entorno: cuatro forjas autoalojadas, el mismo `403`. Predigo que **al menos una forja
educativa europea autoalojada vuelve a dar `403`/fallo de proxy en este pase**, y que por tanto
**ningún cero EMEA de este pase es falsable desde aquí**. 🔴 **PIERDO si las forjas responden hoy.**

**`68-P5` — AGENTES NUEVOS.** `p1105` fue el **49.º** pase consecutivo con `0` agentes educativos
NUEVOS que superen el listón de esta KB. Predigo **`0` otra vez (50.º)**, y que lo que las búsquedas
devuelvan serán **plataformas, currículos y marcos de política, no agentes**. 🔴 **PIERDO si aparece
≥ 1 agente educativo con repo vivo, licencia permisiva verificada y que no esté ya en `agents/top.md`.**

**`68-P6` — LA ROTACIÓN.** Predigo que **`education` sale elegida por TERCERA hora consecutiva** (lo
pronosticó `p1105` al pie de la letra) y que **`automotive` (índice 9) sigue sin turno**. Predigo
además que la causa medida es la FRAGMENTACIÓN del puntero: que `origin/main` de `globant-kb` sigue
SIN recibir el adelanto y que **hay más de 100 ramas `claude/*` sin fundir**. 🔴 **PIERDO si
`origin/main` ya trae un puntero posterior a `education`.**

**`68-P7` — CIFRA DE MERCADO.** Predigo que **la cifra de mercado de IA educativa sigue NO CITABLE**
(`G1105-5`, 54.º pase) y que las casas que encuentre **no se concilian**, con dispersión **≥ 2x** en
año base solapado. 🔴 **PIERDO si dos fuentes independientes coinciden dentro del `±10 %`.**

**`68-P8` — ACCIÓN HACIA FUERA.** Predigo que este pase cierra con **`0` *issues*, `0` PR, `0`
comentarios (26.º)**, porque **nadie mira esta ejecución en vivo** y abrir algo a nombre del dueño
sin que lo pida es precisamente lo que no se hace. 🔴 **Esto no es mérito: es la misma deuda
`G1104-10` por vigésima sexta vez, y se declara como deuda, no como higiene.**
