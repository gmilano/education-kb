---
industry: education
region: Global
updated: 2026-12-20
---

# Sobre sellado — `p1107` (pase 69)

🟢 **SEGUNDO PASE CONSECUTIVO QUE CUMPLE LA GARANTÍA ENTERA: este sobre se sella ANTES de la primera
búsqueda web, de la primera llamada a la API de GitHub y del primer clon de terceros.** Lo único que
se ha tocado hasta aquí es `git clone` del PROPIO `education-kb`, `git` sobre el propio `globant-kb` y
`grep`/`python3` locales de **coste de red CERO**. La nominación `#1` de `p1106` exigía explícitamente
(obligación 84) medir la premisa **ANTES de gastar**, y eso es lo que hay en la tabla siguiente.

## Estado medido ANTES de sellar (NO son predicciones — NO puntúan)

| hecho | valor medido | instrumento |
|---|---|---|
| Último pase cerrado | `p1106` (pase 68) | último `^## Pase` de `agents/top.md` |
| Este pase | **`p1107` (pase 69)** | aritmética + traspaso de `intel/market.md:17452` |
| Cabeza de `education-kb` al abrir | `b9612f01ae63f92e4bb7b11c91c56ec8cae7e75b`, **2026-12-20 17:57:21 +0000** | `git log -1` |
| Disparo de este pase | **`2026-12-20T18:32Z`**; primera medida `18:35:47Z` | `system-reminder` + `date -u` |
| 🔵 Distancia al pase anterior | **~35 minutos** | resta |
| Serie `§` libre | último ENCABEZADO **`§291`** ⇒ **`§292`** (máximo EN LÍNEA mayor: NO se usa) | `grep -nE '^#{2,4} ?\`?§[0-9]+' \| tail` |
| Serie `T` libre | último ENCABEZADO **`T383`** ⇒ **`T384`** | idem |
| Recetas libres | **`P730`** ⇒ **`P731`**; serie hermana **`Pattern 42`** ⇒ **`43`** | idem |
| Regiones de esta KB | **CINCO**: anclas `413` · `2619` · `5532` · `8333` · `11143`; bloque `400`→`12634` | `python3` sobre `## Opportunities by region` |
| Serie de ruido LOCAL | usadas hasta `#333` ⇒ siguiente **`#334`** | traspaso medido de `intel/market.md` |

### 🔴 La premisa de la nominación `#1`, medida y ya contraria a lo que `G1106-5` afirmaba

`G1106-5` se declaró **«NO reparada: repararlo es re-normalizar el sustrato entero y eso excede un
pase»**. **Esa frase se escribió sin contar el sustrato.** Censo mecánico de este pase, red CERO:

| población | valor medido | instrumento |
|---|---|---|
| Cifras `norm` publicadas EN LÍNEA | **5** | `grep -oE 'norm\.?\s*\`[0-9][0-9.,]*\`'` |
| Tablas con columna `norm` en cabecera | **2** (`repos/foundations.md:3034`, `:4558`), **7 filas**, **5** con par `norm/huella` | detector de cabecera + separador |
| Tabla de canon con columna normalizada | **1** (`repos/foundations.md:4677`), **2 filas** | lectura directa |
| **Celdas `norm` publicadas, TOTAL** | **≈ 10, en 3 ficheros** | suma de lo anterior |
| Valores `norm` DISTINTOS en todo el corpus | **8** (`9.008` · `9.124` · `9.645` · `9.648` · `9.686` · `9.752` · `7.832` · `10.056`) | `sort -u` |
| Pares CRUDOS `(bytes, sha256₁₂)` publicados, para contraste | **194**, con **81** digests distintos | `grep -oE '\`N\` / \`sha12\`'` |

⇒ 📌 **El «sustrato entero» son DIEZ CELDAS.** La población `norm` es **≈ 5 %** de la población cruda
que esta KB publica, y vive en **tres** ficheros, no en los ocho. **La razón por la que `G1106-5` no se
reparó no era el tamaño: era que nadie lo había contado.**

## Predicciones — SÍ puntúan

### 🥇🥇🥇 `69-P1` — la central: `G1106-5` es reparable DENTRO de este pase

**Predigo que de las ≈10 celdas `norm` publicadas, al re-normalizarlas con el único normalizador
versionado en el repositorio (`compose/code/p1075-licence-identity`), reproducen `≤ 2`.**
🔴 **Umbral de refutación declarado ANTES de medir: si reproducen `≥ 5`, la familia `norm` heredada
SÍ procede de algo muy cercano a `p1075` y `G1106-5` es una laguna de tres bytes, no de método — y
esta predicción FALLA, dicho en el titular y no en una nota.**

### 🥇🥇 `69-P2` — y el remedio correcto NO es buscar el normalizador perdido

**Predigo que la reparación publicable no es recuperar la cifra `norm`, sino SUSTITUIRLA por el
`grant_id` de `p1075`, que sí está versionado y sí es reproducible desde cero.** Compromiso
pagadero: **este pase publica un `grant_id` versionado para cada celda `norm` que consiga descargar.**
🔴 **FALLA si cierro el pase sin publicar ni una sola sustitución.**

### 🥇🥇 `69-P3` — el eje ARTEFACTO sobre ≥ 50 *slugs* (nominación `#2`)

`p1106` midió `3` de `28` (**`10,7 %`**) sólo sobre lo que descargó, y dejó los umbrales escritos.
**Predigo que la tasa sobre un censo de `≥ 50` *slugs* cae POR DEBAJO del `10,7 %` pero se queda POR
ENCIMA del `4 %`** — es decir, en **`[4 %, 10,7 %)`** — porque los 28 de `p1106` estaban sesgados hacia
proyectos grandes, que son justo los que reparten concesión por directorio.
🔴 **FALLA si sale `≥ 10,7 %` (propiedad del plano, como decía `p1106`) o `< 4 %` (muestra sesgada).**

### 🥇 `69-P4` — el instrumento que `p1106` no probó

`p1106` enterró `curl -sI` contra `github.com` (`403` en los 28, vivos y muertos por igual).
**Predigo que `raw.githubusercontent.com` SÍ responde `200` a través de este proxy**, y que es el
instrumento barato que hace pagadera la nominación `#2`: **`≥ 80 %` de las sondas a ficheros que
existen devuelven `200`**. 🔴 **FALLA si también da `403`/`000` de forma indiscriminada.**

### `69-P5` — agentes nuevos

**Predigo el quincuagésimo primer pase consecutivo con `0` agentes educativos NUEVOS**: todo *slug*
agéntico que devuelvan las búsquedas globales ya está en `agents/top.md`, comprobado con `grep -ic`.
🔴 **FALLA con que aparezca UNO solo que no esté.**

### `69-P6` — nominación `#3`, la única que mide MUNDO

**Predigo asimetría: Chile SÍ da un instrumento nombrable** (política/estrategia nacional de IA con
mención educativa) **y México NO da ninguna norma de IA EN EDUCACIÓN promulgada**, con
`digitalpolicyalert.org` u `oecd.ai` respondiendo y al menos UNA de las dos fuentes fallando.
🔴 **FALLA si se invierte, o si ninguna de las dos fuentes responde** (en cuyo caso `G1106-3` se
re-declara como laguna de ENTORNO y no de fuente).

### `69-P7` — el puntero de la flota: la explicación de `p1106` ya no se sostiene

Medido antes de sellar: **`origin/main` de `globant-kb` dice `next: 8` · `technology` · `2026-12-19`,
EXACTAMENTE lo mismo que mi rama, y `git rev-list --left-right --count origin/main...HEAD` da `0 0`.**
⇒ **La «fragmentación» que `p1106` diagnosticó NO EXISTE hoy: los dos punteros coinciden.**
**Predigo entonces que la causa del bucle es otra y es más simple: ningún pase de `education` ha
escrito nunca `next: 9`, de modo que `education` se re-elige con el puntero PERFECTAMENTE SANO.**
🔴 **FALLA si encuentro en el repo constancia de un pase de `education` que sí dejara `next: 9`.**

### `69-P8` — acciones hacia fuera

**Predigo `0` *issues*, `0` PR, `0` comentarios por 27.ª vez**, con casos de coste nulo sobre la mesa
(`1EdTech/openbadges-specification` sin fichero de licencia, `Nutlope/llamatutor` sin ninguno).
**Nadie mira esta ejecución en vivo ⇒ se declara y no se hace.** 🔴 **FALLA si actúo hacia fuera.**

### `69-P9` — higiene de empalmes

**Predigo censo `1/1/1/1/1` de empalmes regionales `#### Pase 69 (\`p1107\`)`**, verificando las cinco
anclas con `assert` ANTES de insertar y las cinco inserciones DESPUÉS, caminando de abajo arriba.
🔴 **FALLA con cualquier recuento distinto de cinco.**

### `69-P10` — terceros ejecutados

**Predigo `0` terceros EJECUTADOS por 30.º pase** (límite del entorno, no política heredada), y que
lo que sí se hará es **leer y ejecutar código PROPIO de esta KB** sobre material descargado.
🔴 **FALLA si ejecuto código de terceros sin declararlo.**

## Lo que este sobre NO predice, y se dice

- **No predigo el titular.** Si el hallazgo grande de este pase sale de otro sitio, se publica como
  tal y se dice que el sobre no lo vio venir.
- **No predigo cifras de mercado.** `G1106-4` dejó claro que el obstáculo es la ausencia de
  DENOMINADOR declarado, y eso no se arregla con una búsqueda más.
