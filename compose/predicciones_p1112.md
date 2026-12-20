---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1112` (pase 74)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com` o a la API de GitHub de esta pasada.** Lo único ejecutado antes de sellar
es `git clone --depth 1` (el clon de trabajo), `git rev-parse`/`git ls-remote`/`git show` sobre
`globant-kb`, y `grep`, `sed`, `awk`, `ls`, `wc` y `head` sobre ficheros YA presentes en los clones —
**coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `74-M0` y NADA de ello lleva número `74-P`.** El marcador se calcula sólo sobre `74-P*`.

---

## `74-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

- **Convenciones de esta KB, medidas EN CÓDIGO y no heredadas de la prosa del pase anterior:**
  último `## Pase 73 (`p1111`)` en `agents/top.md`; último sobre `compose/predicciones_p1111.md`
  ⇒ **siguiente `p1112`, pase 74**. Series: encabezado `§296` ⇒ `§297`; `T414` ⇒ `T415`;
  recetas `P750` ⇒ `P751`; serie hermana `Pattern 47` ⇒ `48`. **Verificado que `agents/trending.md`
  y `repos/trending.md` PREPONEN (los pases BAJAN: `1111 › 1110 › 1109 › 1108`) y que los otros seis
  APILAN AL FINAL.** `intel/market.md` tiene **CINCO** bloques `### <Región>` (líneas `413`, `2765`,
  `5832`, `8787`, `11827`) dentro del único `## Opportunities by region`.
- 🔴 **EL PUNTERO DE LA FLOTA ESTÁ PEOR DE LO QUE `p1111` DEJÓ ESCRITO, Y ESTO ES MEDIDA.**
  `git show origin/main:rotation.json` de `globant-kb` dice **`next: 11`, `last_industry: energy`,
  `last_updated: 2026-12-18`** — **NO** `next: 8`/`technology`/`2026-12-19`, que es lo que dice el
  árbol de trabajo de esta sesión. ⇒ **`origin/main` lleva parado desde `energy` (18-dic), un día
  ENTERO más atrás de lo que el pase 73 creyó medir.** El `next: 8` que esta pasada obedece vive
  **sólo en la rama de sesión**, no en `main`.
- 🔴 **`git ls-remote origin 'refs/heads/claude/*'` = `3.156` ramas, y `3.156` son
  `claude/ecstatic-mccarthy-*` — el 100 %.** Confirma `73-L5` (el nombre de rama es POR SESIÓN) con
  el mismo número que midió el pase 73.
- ⚠️ **Y un matiz que el pase 73 no podía ver: la rama de ESTA sesión,
  `claude/ecstatic-mccarthy-y0syrz`, YA EXISTE en el remoto y su punta (`519eb1f`) ES mi `HEAD`,
  por delante de `origin/main` (`73ad38b`).** No es rama virgen. **Medido, no pronosticado.**
- **Familia de digests heredada** (de `P748`, sin re-medir): GPL-3.0 `35.147` · `35.148` · `35.149`;
  AGPL-3.0 `33.893` · `34.520` · `34.523` · `35.136`.
- **Serie de ruido LOCAL: el pase 73 declaró usadas `#360`-`#365` ⇒ siguiente `#366`.**
  `noise_series_next` compartida en `400`, **que no se toca**.

---

## Predicciones que SÍ puntúan

### Sobre la nominación `#1` — la FAMILIA de digests por versión de licencia (`G1111-6`, `73-L2`)

La nominación exige decir **cuántas ediciones espero por versión ANTES de contar** y **qué número me
haría concluir que hay un tercer eje que no es ni la URL ni el titular.** Se dice:

- **`74-P1`** 🔴 **La premisa de la nominación («EXACTAMENTE DOS ediciones canónicas por versión,
  `http` y `https`, más las del titular») es FALSA, y predigo que la refuto con el material que esta
  KB YA tiene publicado.** Espero **≥ 3** tamaños distintos por versión en inglés **excluyendo** el
  texto añadido por titular.
- **`74-P2`** **El razonamiento, dicho por delante para que se pueda juzgar el método y no sólo el
  número:** el trío heredado de GPL-3.0 (`35.147` · `35.148` · `35.149`) separa a sus miembros
  **consecutivos por UN SOLO BYTE**. El texto de GPL-3.0 contiene **varias** URL de `gnu.org`/`fsf.org`,
  así que una migración `http`→`https` completa tiene que desplazar el tamaño en **más de un byte**.
  ⇒ **Un salto de 1 byte NO lo explica la URL.**
- **`74-P3`** 📌 **Nombro el tercer eje POR ADELANTADO: el BYTE FINAL — salto de línea terminal
  presente o ausente — y/o el fin de línea `CRLF`.** Predigo que al menos un par de la familia
  difiere **sólo** en eso. **Prior declarado y no escondido: el propio `p942` de esta KB ya cazó
  `218` digests calculados «un salto de línea corto»; no es una corazonada, es reincidencia del
  instrumento.**
- **`74-P4`** **Criterio de refutación, fijado antes de mirar:** si cada versión da **EXACTAMENTE
  DOS** tamaños y el `diff` entre ellos contiene **sólo** renglones con esquema de URL, entonces
  `73-L2` queda en pie y **`74-P1`-`74-P3` están REFUTADAS y así se escribirá.**
- **`74-P5`** **Umbral numérico que me haría afirmar el tercer eje:** **≥ 3 tamaños dentro de una
  misma versión cuyo `diff` por pares NO contenga NINGÚN renglón de esquema de URL.** Menos que eso
  no basta y no se venderá como hallazgo.

### Sobre la nominación `#2` — barrido de excepciones de red sobre el *tier* AGPL (`73-L4`)

- **`74-P6`** 🔴 **Predigo CERO excepciones de red nuevas.** Open edX la tiene porque detrás hay una
  fundación financiada con abogados; `frappe/lms` e `i-diario` son producto de empresa y de municipio,
  y espero **AGPL-3.0 de fábrica, sin fichero de excepción aparte**.
- **`74-P7`** **`COPYING.LESSER` dará `404` en TODOS los *slugs* AGPL**, porque es un fichero de LGPL
  y no de AGPL. **Si aparece en alguno, es hallazgo y no ruido.**
- **`74-P8`** ⚠️ **Y la predicción incómoda, que es la que de verdad puntúa: si `74-P6` acierta,
  entonces `73-L4` «abre» mucho menos de lo que el pase 73 insinuó — la excepción de Open edX sería
  un caso AISLADO y no el primero de una lista de comprobación.** Lo digo ahora para no poder
  reinterpretarlo después.

### Sobre la nominación `#3` — OpenEduCat (`G1111-3`)

- **`74-P9`** **El repositorio SÍ sirve fichero de concesión en su rama real** (resuelta con
  `git ls-remote --symref`, no iterando `main`+`master`).
- **`74-P10`** **Y su contenido es de la familia LGPL** (`LGPL-3.0`, acaso `AGPL-3.0` por el giro de
  Odoo hacia AGPL en sus módulos de empresa). **Confianza declarada: media-baja. Si sale `MIT`,
  `Apache-2.0` o un texto a medida, es un HALLAZGO y `74-P10` queda FALLADA sin matices.**

### Sobre el censo agéntico, las regiones y el mercado

- **`74-P11`** **Quincuagésimo sexto pase consecutivo SIN agentes de educación nuevos** que pasen el
  listón de esta KB (concesión leída en el fichero servido). El pase 73 fue el 55.º.
- **`74-P12`** **EMEA devolverá el tramo regulatorio más rico (AI Act) y LATAM el más pobre**, y
  **al menos una región no devolverá NINGUNA fuente primaria y se publicará como laguna**, no como
  cobertura.
- **`74-P13`** **`G1111-5` se repite: ninguna fuente ministerial primaria de APAC será alcanzable**
  desde esta sesión.
- **`74-P14`** **`eur-lex.europa.eu` y `www.gov.br` seguirán RECHAZADOS** por el proxy de este
  entorno, y se volverá a medir en vez de heredarlo.
- **`74-P15`** **La cifra de mercado de IA en educación seguirá discrepando ≥ `2x` entre fuentes para
  el año PRONOSTICADO**, mientras que para el año BASE la dispersión será menor — consistente con
  `62-L5` de `technology` (la dispersión es propiedad del HORIZONTE), que esta KB puede comprobar
  sin salir de su propio plano.

---

## Lo que haría FALLAR a este sobre, dicho por adelantado

1. Que la familia de digests dé **dos** tamaños por versión y el `diff` sea **sólo** de URL
   ⇒ `74-P1`-`74-P5` caen enteras y `73-L2` queda confirmada, no corregida.
2. Que aparezca **una segunda excepción de red** ⇒ `74-P6` y `74-P8` caen, y el *tier* AGPL pasa de
   bloqueo a lista de comprobación, que es justo lo que `74-P8` dice que NO va a pasar.
3. Que OpenEduCat sirva una concesión permisiva ⇒ `74-P10` cae y el *tier* de verticales gana una
   pieza que esta KB llevaba citando mal por herencia.
4. Que aparezca un agente de educación nuevo con concesión leída ⇒ `74-P11` cae, y sería la mejor
   noticia del pase.
5. 🔴 **Que la dispersión del año BASE resulte MAYOR que la del año pronosticado ⇒ `74-P15` cae y
   `62-L5` no viaja a este plano.**
