# `p1076-grant-oracle-v2` — el oráculo de concesión, corregido por su propio uso

**Pase 38 (`p1076`, 2026-12-08).** Plano noveno: **la ATESTACIÓN DE LA CREDENCIAL
ACADÉMICA** (eIDAS 2 / Reg. (UE) 2024/1183 art. 5a y 5f; diploma digital brasileño;
NAD-ABC indio).

```
python3 -I grant_oracle_v2.py     # -> 25/25 invariantes, exit 0
```

## Qué es

Una EXTENSIÓN de `compose/code/p1075-licence-identity/licence_identity.py`, no un
reemplazo: lo IMPORTA y reutiliza `strip_holders`, `strip_appendix`, `_strip_bom` y
`rider`. Añade tres normalizaciones y la familia **EUPL-1.2**.

## Por qué existe: corrí el oráculo de `p1075` y me dio tres falsos positivos

Los tres RECHAZABAN una concesión canónica. No los busqué: aparecieron al aplicar el
instrumento heredado a un plano nuevo.

| id | causa | diferencia normalizada | víctima |
|---|---|---|---|
| `1076-R1` | el **TÍTULO** de la licencia | **10 caracteres**: `The ` + ` (MIT)` | `blockchain-certificates/cert-issuer`, `429★`, la pieza insignia del plano |
| `1076-R2` | los **rótulos de lista** `(a)`..`(d)` de la **§4 REDISTRIBUCIÓN** | **13 caracteres** | la Apache-2.0 de la **propia Comisión Europea** (`9.425 B`, 2 repos) |
| `1076-R3` | un salto de línea **tras un delimitador de apertura** | **3 caracteres** | la misma, y sólo apareció al corregir `R2` |

`1076-R3` es el más instructivo. `p1075` documentó que «el re-flujo no concede nada»
—es **cierto**— y su implementación aun así dejaba residuo: el fichero de la UE parte la
línea justo detrás de una comilla o un paréntesis de apertura,

```
canónico:  definition, "control" means
UE:        definition, "
              control" means
```

y colapsar `\s+` en un espacio deja `" control"` donde el canónico dice `"control"`.
Tres casos exactos: `"control"`, `"submitted"`, `(including`.

📌 **Colapsar el espacio es correcto en general e incorrecto justo detrás de un
delimitador de apertura.** Una corrección sólo se puede dar por buena cuando se ha
corrido; `R3` únicamente era visible DESPUÉS de arreglar `R2`.

## Lo que NO cambia, y es la mitad que decide

La variante que `p1074` encontró en `vanctran/ra11y` **sigue separada, y debe**. Este
pase le encontró un **segundo dueño sin relación con el primero**:

| repo | bytes | `raw_sha256` | `grant_v2` |
|---|---|---|---|
| `vanctran/ra11y` | `11.290` | `82a31eddb100` | `43e8305412cf` |
| `L3-iGrant/eudi-wallet-compliance` | `11.289` | `ad44693fcd3e` | `43e8305412cf` |
| canónica (`walt-id/waltid-identity`) | `11.357` | `c71d239df917` | `878d9e0d6fda` |

**Un byte de diferencia. Dos hashes. Una concesión** (9.066 caracteres, byte-idéntica).
Las dos ediciones son operativas: se borra ` reasonable and customary use in` de la
cláusula de **MARCAS** y la **§9** se retitula `Additional Liability` → `Support`.
**GitHub publica las dos como `Apache-2.0` a secas.**

⇒ `p1074` la anotó como «el primer defecto de licencia editada en silencio». **No es el
defecto de un autor: es una VARIANTE QUE CIRCULA.** Dos dueños sin relación, en dos
planos y dos países distintos, no editan por separado las mismas dos cláusulas: la
heredan de una **fuente común**. Esto cierra por el otro lado la hipótesis de
«REGENERACIÓN» de `p1070`, que concluyó que una ficha de bytes-y-hash sólo caza COPIAS:
aquí el oráculo de concesión caza lo que la ficha no puede.

## Resultado sobre los 24 ficheros reales del plano

`v1` daba **9** clases de concesión; `v2` da **7**. Se funden exactamente las dos de los
falsos positivos, y ninguna otra.

| `grant_v2` | qué es | n |
|---|---|---|
| `878d9e0d6fda` | Apache-2.0 canónica (**7 tamaños distintos**, `11.340`→`11.606`, + los `9.425` de la UE) | 9 |
| `fe2a9817987f` | MIT canónica (`1.061`→`1.182`) | 5 |
| `b265314fe092` | **EUPL-1.2 — primera licencia recíproca europea de esta KB** (3 tamaños: `13.793` / `13.957` / `13.961`) | 5 |
| `43e8305412cf` | Apache-2.0 **variante que circula** | 2 |
| `f77cdb5a13d1` | **REUSE/dep5** (`MinBZK/nl-wallet`): EUPL + CC0 + carve-out `non-free` | 1 |
| `ed89ec6f2f21` | **CC-BY-4.0 por PUNTERO** (el ARF, `783★`, el #1 del plano) | 1 |
| `9f6883f3ff15` | W3C Software and Document License por puntero | 1 |

## Hechos de licencia que el oráculo destapó

- 🥇 **El BOM son 3 de los 4 bytes** que separan las dos formas de EUPL-1.2 que sirve la
  Comisión Europea (`13.961` con BOM, `13.957` sin). **Un BOM es invisible en todo diff
  y en todo visor.** `has_bom()` lo expone.
- 🔴 **`emrex-eu/elmo-schemas` es DOBLE y GitHub sólo dice MIT:** sirve `LICENSE` MIT
  (`1.061 B`) **y** `LICENSE.txt` EUPL-1.2 (`13.793 B`), que concede idéntico a la EUPL
  de la Comisión. Es el esquema del intercambio europeo de expedientes: **la mitad
  copyleft no se ve por la API.**
- 🟢 **Dos constantes HEREDADAS reproducidas desde dueños nuevos:** la Apache canónica
  `11.357 B`/`c71d239df917` (`p1073` la ancló en `ethyca/fides`; aquí la sirve
  `walt-id/waltid-identity`) y el puntero `167 B`/`232da9c6c2b9` de `w3c/epub-specs`
  (`p1075`), **byte-idéntico** en `w3c/vc-data-model` — otro plano, mismo fichero,
  `376★` que **no conceden nada**.
- 🔴 **AUSENCIA PROBADA** con 19 sondas y control `README=200` en el mismo repo:
  `1EdTech/openbadges-specification` (`206★`, el estándar fundacional de las insignias
  educativas) **no tiene fichero de licencia**; y
  `european-commission-empl/european-digital-credentials` tampoco, **aunque GitHub
  reporta `EUPL-1.2`** — una etiqueta sin artefacto. Discrepancia REGISTRADA, no promediada.

## Reglas para el siguiente pase

1. **Corre el oráculo antes de creer su veredicto, y corrígelo cuando falle.** Tres de
   sus rechazos en este plano eran suyos, no del licenciante.
2. **Un `grant_id` distinto es una PREGUNTA, no un veredicto.** Mide la diferencia
   normalizada: 10 caracteres de título no son una licencia modificada; 32 caracteres en
   la cláusula de marcas sí.
3. **No reasignes `grant_v1` a `grant_v2`.** `constants.tsv` trae las dos columnas
   porque la KB tiene cientos de filas escritas con las de `p1075`.
4. **Extiende este fichero.** Falta: medir la EUPL-1.2 en sus **23 versiones
   lingüísticas**, todas igualmente auténticas en derecho — es el próximo golpe al
   instrumento de huella, y no lo pude ejecutar porque los dominios de la UE siguen
   bloqueados en este entorno.
