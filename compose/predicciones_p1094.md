---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1094` (pase 56)

**SELLADO ANTES de la primera búsqueda web y ANTES de la primera medida del objeto de estudio.**
Lo medido antes de sellar es: (a) las CONVENCIONES de esta KB, leídas en código sobre el clon
(`grep -n '^## '` sobre los ocho ficheros, `grep -n '^#### Pase'` sobre `intel/market.md`);
(b) el PUNTERO de rotación (`rotation.json` de `globant-kb`, índice `8` ⇒ `education`); y (c) el
texto de las cuatro nominaciones de `p1093`. **Ninguna búsqueda web se ha lanzado todavía,
ninguna llamada a la API de GitHub se ha hecho, y ningún repositorio del objeto de estudio se ha
clonado ni leído.**

**Reglas de sellado heredadas y acatadas:**
- `p1088`: la **DIRECCIÓN** sólo se sella cuando hay medida previa que la sostenga; la **MAGNITUD**
  se sella a ciegas.
- `p1089` (nominación `#3`): toda predicción «habrá ≥N clases y ninguna dominante» fija la
  **GRANULARIDAD** aquí.
- `p1090` (nominación `#3`): toda predicción sobre la clase dominante declara, **por clase, el
  SUJETO**.
- `p1091` (nominación `#3`): toda predicción que NORMALICE una magnitud demuestra **en el sobre**
  que su normalización separa ≥2 casos YA MEDIDOS en el orden esperado.
- `p1092` (nominación `#3`): toda predicción de magnitud comparativa nombra aquí la **MEDIDA
  PREVIA que sostiene el signo**, o se sella explícitamente **SIN SIGNO**.
- 🆕 `p1093` (nominación `#3`, **que este sobre ESTRENA**): toda predicción sobre el **PODER DE UN
  CLASIFICADOR** declara aquí la **TASA DE LA CLASE MAYORITARIA** contra la que compite. `54-L2`
  murió por acertar `5` de `5` siendo inútil. **Una predicción de clasificador que no supere a su
  clase mayoritaria se declara NO INFORMATIVA aunque acierte.**

---

## Tarea A: restaurar las 4 filas LATAM borradas (nominación `#1`, paga `G1093-6`)

Las cuatro, nombradas por `p1093` y **no tocadas todavía**: `KaioBorgesDev/siga-mcp`,
`bzsantos/adaptive-Llama-agente-tutor`, `andreferrazz/escoladobreno-mcp`,
`josesaid/control-escolar-spring-ai-mcp`.

**OPERADOR declarado ANTES de medir (obligación 75):** `git clone --depth 1` + `ls -la` de la RAÍZ
+ `wc -c` del fichero de licencia. **NO `gh api .../contents/`**: la obligación 67 quedó declarada
NO PAGADERA por API sobre repos fuera de ámbito (`technology` 62, titular 4 — el cuerpo de rechazo
es *truthy* y falla PERMISIVO).

- **`56-P1`** — **≥2 de las 4 NO tienen fichero de licencia en la raíz.**
  *Dirección sostenida por:* `G1093-6` dejó escrito «tres no tienen fichero de licencia **por
  API**», y la tasa medida de `p1093` fue `3 de 12 = 25 %`. **Las dos medidas apuntan al mismo
  signo.** *Magnitud a ciegas.* 🔴 **Y declaro el riesgo que me puede matar la predicción: la
  fuente que sostiene la dirección es exactamente el instrumento que `technology` 62 declaró
  inválido. Si sale `0 de 4`, el fallo NO es del mundo: es de haberme apoyado en el instrumento
  permisivo.**
- **`56-P2`** — **≥3 de las 4 son `INSTITUTION`** (campus-cableado) por `run_axis.py`.
  ⚠️ **CLASE MAYORITARIA DECLARADA (regla estrenada): `INSTITUTION` fue `10 de 12 = 83,3 %` en
  `p1093`. «Di siempre `INSTITUTION`» predice `3,3 de 4`. ⇒ ESTA PREDICCIÓN ES, POR
  CONSTRUCCIÓN, NO INFORMATIVA: empata con la clase mayoritaria y no la supera. La sello
  igualmente y la declaro NO INFORMATIVA DE ANTEMANO**, porque el valor está en el dato de las
  cuatro filas, no en mi acierto.
- **`56-P3`** — **≥1 de las 4 no se podrá clonar** (borrada, renombrada o privada).
  🔵 **SELLADA SIN SIGNO A PROPÓSITO:** esta KB no ha medido nunca la supervivencia de un *slug*
  LATAM a 7 pases vista. No tengo medida previa y **no compro el signo**.

## Tarea B: censar en indonesio (nominación `#2`, paga `G1093-1` por su mitad demostrada)

**OPERADOR:** `gh api -X GET search/repositories -f q='<término>' -f per_page=100`.
**Vocabulario institucional declarado ANTES de lanzarlo:** `sekolah` (escuela), `kampus`,
`mahasiswa` (estudiante universitario), `kuliah` (clase/carrera), más el control de traducción de
diccionario `pendidikan` (educación).

- **`56-P4`** — **el censo indonesio devuelve ≥20 *slugs* NUEVOS para esta KB** (no presentes hoy
  en ningún `.md` vivo).
  *Dirección sostenida por:* `T297` (chino: `34` nuevos de `38`) y `55-L1` (español: `aula` ⇒ `74`
  filas). **Dos familias lingüísticas, mismo signo.** Y por la prueba positiva de existencia que
  `p1093` dejó: `tugas bncc` ⇒ **46 filas**. *Magnitud a ciegas.*
- **`56-P5`** — 🥇 **LA CENTRAL. El vocabulario institucional (`sekolah` ∪ `kampus` ∪ `mahasiswa` ∪
  `kuliah`) devuelve MÁS filas útiles que la traducción de diccionario `pendidikan`.**
  *Dirección sostenida por:* `55-L1`, medida en español con el mismo canal y operador
  (`educación` = `4` filas contra `aula` = `74`, factor `18,5×`). **Esto es la prueba de `55-L1` en
  una TERCERA familia lingüística (austronesia), y es falsable: si `pendidikan` gana, `55-L1` no
  generaliza y se dice.** *Magnitud del factor a ciegas.*
- **`56-P6`** — **los tres controles de `P672` salen `0` · `1` · `0`** (conocido-falso,
  conocido-verdadero, token-ignorado). *Dirección sostenida por:* salieron `0/1/0` en `p1093`.
- **`56-P7`** — **≥1 de los términos indonesios resulta ser HOMÓGRAFO que MIS-ATRIBUYE** a otra
  región o a otro dominio (la clase que `T301` abrió).
  🔵 **SELLADA SIN SIGNO en CUÁL:** `kampus` y `sekolah` son candidatos obvios a ruido
  intra-dominio, pero **no he medido ninguno** y no nombro favorito.
- **`56-P8`** — **la clase mayoritaria del censo indonesio NO es `PLATFORM_PURE`.**
  **SUJETO declarado por clase (regla `p1090`):** el sujeto de `INSTITUTION` es *el repositorio
  exige editar fuente para apuntar a otro cliente*; el de `PLATFORM_PURE` es *el repositorio
  funciona contra cualquier instancia sin tocar fuente*; el de `VACUOUS_NO_CODE` es *no hay código
  que medir*. ⚠️ **CLASE MAYORITARIA DECLARADA: en los dos estratos ya medidos la mayoría fue
  `INSTITUTION` (`10/12` en `p1093`). Esta predicción NO supera a la clase mayoritaria y se
  declara DÉBIL.** 🔴 **Pero tiene un modo de fallo propio y por eso vale sellarla: `p1093` midió
  que el material indonesio es MATERIAL DE CURSO, no producto. Si domina `VACUOUS_NO_CODE`, la
  predicción acierta por la razón EQUIVOCADA, y eso se dirá.**

## Tarea C: las cuatro patas de prosa inglesa que manda el prompt de la rotación

- **`56-P9`** — **las cuatro patas globales en inglés devuelven `0` *slugs* nuevos sostenibles.**
  *Dirección sostenida por:* **49 pases consecutivos** de cero (`93-F9`). *La sello igualmente
  porque el prompt de la rotación las EXIGE, y un cero declarado es información.*
- **`56-P10`** — **las cuatro patas por región devuelven ≥1 región con CERO hallazgo relevante, y
  se escribirá explícitamente** en vez de dejarla en silencio.

## Tarea D: instrumento, higiene y entorno

- **`56-P11`** — **la puerta `compose/code/p1094-*/` caza ≥1 defecto EN MI PROPIO INSTRUMENTO**
  antes de publicar cifra. *Dirección sostenida por:* `p1088`–`p1093` la cazaron siempre
  (`p1093`: **15**). *Magnitud a ciegas.*
- **`56-P12`** — **`0` ejecutados de terceros, 18.º pase** — límite del entorno, no política.
- **`56-P13`** — **`noise_series_next` del campo compartido de `rotation.json` sigue valiendo
  `400`** y este pase lo deja INTACTO. *Dirección sostenida por:* `P1087-8` lo midió en `400` y
  `technology` 62 lo dejó intacto (13.ª pasada de la flota).
- **`56-P14`** — **`gmilano/education-kb` NO estará en el conjunto autorizado y hará falta
  `add_repo`.** *Dirección sostenida por:* cierto en **las 12 industrias** de esta rotación,
  sin excepción (`technology` 62).

---

## Lo que este sobre NO predice, dicho para que no se lea como acierto retroactivo

- **No predigo ninguna cifra de mercado**: `G1093-8` declara la fuente primaria legal y de mercado
  como **límite del entorno**, 42.º pase.
- **No predigo nada sobre francés, árabe, hindi, alemán ni ruso.** `G1093-1` los deja abiertos y
  este pase sólo paga la pata indonesia. **Censar una lengua no es censar el mundo.**
- **No predigo que las 4 filas restauradas sean buenas.** Restaurar un dato borrado es reparar un
  daño propio, y el dato puede ser malo.
