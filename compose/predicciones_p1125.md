---
industry: education
region: Global
updated: 2026-12-21
---

# Sobre de predicciones — `p1125` (pase 87)

🔴 **SELLADO ANTES DE LA PRIMERA BÚSQUEDA WEB Y ANTES DE LA PRIMERA LLAMADA A LA API DE GITHUB.**
Copia fuera del repo en el *scratchpad* de sesión; se re-verifica BYTE A BYTE al cerrar.

## 0. Lo medido ANTES de sellar (no es predicción, es línea base)

- Puntero de la flota medido contra `origin/main` de `globant-kb`, **no** contra el clon:
  `next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`,
  `git ls-remote origin main` == `origin/main` == `HEAD` local == **`519eb1f`**. ⇒ **vigésimo
  primer pase consecutivo parado, y SÉPTIMA medición del MISMO `519eb1f`** (lo midieron igual los
  pases `81`–`86`). **La causa está medida y no es un misterio: los seis pases anteriores de esta
  KB no empujaron `rotation.json` a NINGÚN sitio** — `git log` de `globant-kb` no tiene un solo
  commit de rotación posterior al de `technology`.
- Rama de sesión: `claude/ecstatic-mccarthy-ya455c`, y **`git ls-remote origin` la devuelve VACÍA**
  ⇒ no existe en `origin`: sesión NUEVA. El `p1124` corrió en `bp36vf`, el `p1123` en `dooe83`.
  **Ninguna autorización viaja hasta aquí y la desviación de rama del pase de `technology` NO se
  hereda como permiso.**
- `gmilano/education-kb` **NO** estaba en el conjunto autorizado: hizo falta `add_repo`
  (`access: push`). **Decimocuarta industria consecutiva de la flota que lo necesita.**
- Series medidas EN CÓDIGO, no heredadas: `agents/top.md` último `## Pase 86` (línea `6053`);
  `repos/foundations.md` `Pase 86` (`5952`); `verticals/solutions.md` `Pase 86` (`4064`);
  `intel/trends.md` último `T492` y `§309`; `compose/patterns.md` `Recetas P799`–`P802` y
  `Pattern 60`; `intel/market.md` **cinco** `### <Región>` en líneas
  `413 · 3148 · 6619 · 10000 · 13482`, cerrando `Global` el encabezado de nivel SUPERIOR
  `## Declared gaps` (`15512`).
- Dirección de escritura medida (test válido: las FECHAS BAJAN): `agents/trending.md` y
  `repos/trending.md` **PREPENDEN** antes del primer `^## `; los otros seis **APENDEN al EOF**.
- Serie de ruido LOCAL leída EN CÓDIGO: el `p1124` usó `#432`–`#437`, **siguiente `#438`**. La
  compartida `noise_series_next` sigue en **`400` y NO se toca** (15.ª pasada de la flota).
- Idioma medido, no asumido: los pases recientes escriben en **castellano**; numeración por
  **PASE**, identificador interno `pNNNN`. Los encabezados de los ficheros vivos conservan prosa
  inglesa de los pases `p9xx`: **la KB es bilingüe por estratos y no se uniformiza.**
- 🔴 **DEFECTO HEREDADO YA MEDIDO, ANTES DE BUSCAR:** los `4` empalmes regionales desplazados
  (`2` en APAC, `2` en LATAM; pases `60`/`p1098` y `84`/`p1122`) **siguen en su sitio**. Valor
  ESPERADO de esta KB, no defecto nuevo de este pase.

## 1. Predicciones (falsables, con criterio de fallo explícito)

- **`87-P1`** — **La obligación que el `§309` propuso (re-derivar toda ausencia publicada `≥3`
  pases diffeando su PREDICADO, no su objeto) encontrará AL MENOS UNA segunda ausencia falsa o
  mal predicada en esta KB**, distinta de la de `kolibri`. FALLA si el barrido de ausencias
  recurrentes sale limpio, en cuyo caso `86-L1` queda como caso único y no como clase.
- **`87-P2`** — La cifra de mercado de IA educativa **seguirá NO CITABLE en primaria**
  (duodécimo pase): las fuentes serán agregadores de pago. FALLA si aparece fuente primaria con
  metodología publicada y año base explícito.
- **`87-P3`** — La pierna de agentes **no encontrará ni un (1) agente educativo nuevo, vivo y
  permisivo** que esta KB no tenga ya: vigésimo primer pase de cero. FALLA con uno solo que pase
  licencia + vida + ámbito.
- **`87-P4`** — **APAC volverá a poner el código** bajo el mismo criterio explícito del `86-P4`
  (marcador CJK frente a hispano/lusófono en los `100` primeros). FALLA si NA, EMEA o LATAM
  iguala o supera a APAC. ⚠️ **Y se declara de antemano que el instrumento es un PROXY DE LENGUA,
  no de región: el `86-L5` ya midió que su único acierto hispano fue el NOMBRE de un repo.**
- **`87-P5`** — **`G1124-1` no se cerrará: NA pondrá la REGLA y no pondrá CÓDIGO por tercer pase
  consecutivo.** FALLA si la pierna NA devuelve un repositorio educativo verificable de origen
  norteamericano.
- **`87-P6`** — **EMEA conservará la única obligación supranacional** (AI Act) y ninguna otra
  región habrá promulgado norma nacional vinculante de IA EDUCATIVA. FALLA con una norma nueva
  citada a documento primario.
- **`87-P7`** — `curl -sI` sobre `github.com` **volverá a tener cero bits de discriminación**:
  mismo código para repo vivo y para repo inventado. FALLA si discrimina en control doble.
  🔵 **Calibración declarada: el `p1121` midió este operador cambiando de signo en 26 minutos; un
  acierto aquí es una FOTO, no una propiedad.**
- **`87-P8`** — **`G1124-2` (Oriente Medio y África) seguirá siendo laguna de PIERNA**: la
  consulta regional EMEA del disparador no las nombra, y por eso no las devuelve. FALLA si la
  pierna EMEA devuelve material `2026` de cualquiera de las dos sin consulta extra.
- **`87-P9`** — Al menos **un** repo educativo publicado como vivo habrá cambiado de concesión o
  estará muerto. 🔴 **Falló en el `p1123` (`10/10`) y en el `p1124` (`12/12`). Se repite por
  TERCERA vez a propósito: si vuelve a fallar, `T490` deja de ser «tasa base» y pasa a ser
  PREDICCIÓN MUERTA, y este sobre se compromete a RETIRARLA en el pase 88 en vez de seguir
  cobrándola.**
- **`87-P10`** — **El recuento de `intel/trends.md` NO habrá derivado**, porque el `p1123` y el
  `p1124` corrieron el comando. FALLA si el máximo `T` y el recuento `sort -n -u` discrepan, o si
  el banner está rancio ⇒ en cuyo caso la lección es que un control que depende de que cada pase
  se acuerde NO es un control.
- **`87-P11`** — **No se ejecutará código de terceros** (17.º pase), y la razón será el control
  del entorno, no una política heredada. Leer un árbol clonado NO es ejecutar.
- **`87-P12`** — **Cero acciones hacia fuera** (41.ª pasada): `0` issues, `0` PR, `0` comentarios,
  aunque el caso de mejora upstream sea real. NADIE MIRA ESTA EJECUCIÓN EN VIVO.
- **`87-P13`** — 🔴 **Sobre la decisión de `rotation.json`, que el `p1124` dejó pendiente por
  sexto pase: este pase NO empujará a `main`.** El entorno de esta sesión fija rama de desarrollo
  `claude/ecstatic-mccarthy-ya455c` y prohíbe empujar a otra sin permiso explícito, y un
  disparador programado no es permiso. **Se empujará el puntero a la RAMA DE SESIÓN y se
  declarará que `main` sigue sin adelantar.** FALLA si este pase empuja a `main`.

## 2. Lo que este sobre NO predice, y se dice para que no se cobre después

- No predice el titular. Si el pase vale, valdrá por algo que no está escrito aquí.
- No predice que las ocho piernas obligatorias produzcan hallazgo externo: el `§308` y el `§309`
  ya midieron saturación con estas consultas. **Si vuelven a saturar, eso NO es mérito del pase.**
- No predice el signo del barrido de `87-P1`: si la segunda ausencia falsa aparece, el pase gana
  por haberla encontrado; si no aparece, `86-L1` se reduce a caso único **y eso también se
  publica**, porque una clase de un solo elemento no es una clase.
