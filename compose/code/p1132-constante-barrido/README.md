# `p1132-constante-barrido` — la puerta del pase 94, y por qué sus asertos están CLAVADOS al corpus PRE-ESCRITURA

> Nuevo en el **pase 94 del 2026-12-21** (`p1132`). Paga las nominaciones `1` y `6` del `p1131`.

## 🔴 LÉASE ESTO ANTES DE CORRER `p1132_test.py` Y VERLO EN ROJO

Los `17` asertos miden **el corpus tal y como estaba AL ABRIR el pase 94**, antes de que este mismo pase
escribiera sus secciones. **Correrlo después de la escritura da rojo, y eso NO es un defecto: es que el
propio pase añadió apariciones de los números que estaba contando.**

**Reconciliación ejecutada al cerrar el pase — `PRE + AÑADIDAS = POST`, exacta en las tres cadenas:**

| cadena | PRE (asertos) | añadidas por el `p1132` | POST | ¿cuadra? |
|---|---|---|---|---|
| `1.394` | `40` | `8` | `48` | 🟢 sí |
| `1.400` | `16` | `12` | `28` | 🟢 sí |
| `1.416` | `24` | `51` | `75` | 🟢 sí |

🟢 **Que cuadre exactamente es la prueba de que el pase no tocó ninguna aparición preexistente** — que es
justo la decisión que `94-L1b` tomó: **`40` de `40` apariciones de `1.394` son registro FECHADO y NO se
reescribió ni una.**

🔵 **Para reproducir los asertos en verde:** `git stash` (o correrlos sobre el commit padre
`b90d8e3`, que es el cierre del `p1131`).

## Qué mide cada bloque

| bloque | qué prueba | casos `F` (cazaron un fallo REAL y por eso se conservan) |
|---|---|---|
| `A` | censo anclado frente al ingenuo de `1.400` | `A3`: **`12` de `28` son la cola de `11.400 M USD`**; `A4`: `16 + 12 = 28`, defecto explicado ENTERO |
| `B` | si `1.400` fue alguna vez la constante | `B1`: **la única vecindad semántica es el TEXTO DE LA NOMINACIÓN que mandó contarla** |
| `C` | clasificación de las `40` de `1.394` | `C3`: **`0` VIGENTES ⇒ obedecer al pie de la letra habría borrado la prueba de `93-L1`** |
| `D` | los dos clasificadores de sección **fallidos** | `D1`: `v1` (`^## `) falla PERMISIVO con `1`; `D2`: `v2` (cabecera más cercana) falla al revés con `26` |
| `E` | nominación `6`, y la conflación de mi propia definición sellada | `E3`/`E4`: la definición decía `N ≤ M` y el regex no lo imponía ⇒ las `14` violaciones son el DETECTOR |
| `F` | contaminación por clase | `F1`: `12` TUPLAS (`96/173/81`); `F2`: `3` SLUGS (`Tyru5/1EdTech-LTI-1-3` ⇒ `5/1` falso) |

## Ficheros, incluidos los FALLIDOS que se conservan a propósito

- `censo_v1_NAIVE_FALLIDO.sh` — 🔴 el `grep -c` que **la nominación nombró literalmente**. Se conserva
  porque su modo de fallo (sin ancla de frontera) **es el hallazgo `94-L1`**.
- `censo_v2_ANCLADO.sh` — 🟢 corregido.
- `clasifica_1394.sh` — reparto TABLA / PROSA (`21` / `19`).
- `seccion_v1_FALLIDO_solo_h2.sh` — 🔴 ancla sólo en `^## `; los empalmes `#### Actualización del pase NN`
  cuelgan de `## Opportunities by region` ⇒ **`1` falsa vigente**.
- `seccion_v2_CORREGIDO.sh` — 🔴 **también fallido, en la dirección CONTRARIA** (`26` falsas). El nombre
  conserva el «CORREGIDO» con el que nació **a propósito**: creerse una v2 por ser v2 es parte del error.
- `seccion_v3_CADENA.sh` — 🟢 el bueno: «fechada» es propiedad de la CADENA DE ANCESTROS.
- `p1132_test.py` — `17` asertos; escribe `p1132_snapshot.json`.

## La lección que se lleva quien reutilice esto

📌 **`v1` y `v2` fallan en direcciones OPUESTAS (`1` frente a `26`).** Promediarlas, o «elegir la que
parezca razonable», habría dado un número plausible y falso. **Sólo reformular la PREGUNTA —de «¿qué
cabecera tiene encima?» a «¿hay algún ancestro fechado?»— lo resolvió.** Ver `Pattern 70` y `P827`.
