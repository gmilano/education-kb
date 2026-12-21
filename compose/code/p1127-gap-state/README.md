# `p1127` (pase 89) — puerta de ESTADO DE LAGUNA

Paga la nominacion 1 del `p1126` (`G1126-4`: el estado de una laguna en esta KB **no es legible por
maquina**, porque se expresa con cuatro dispositivos sintacticos distintos). Se paga **con el
CAMPO sobre la cola corta** (pases `84`-`88`), **no con otro barrido sobre las `390`** — la
nominacion 3 lo prohibia expresamente.

## Ficheros

- `tail_ids.txt` — los `19` identificadores distintos de `G1122-*`..`G1126-*`.
- `classify.py` — clasificador por marcador, vocabulario CERRADO y precedencia declarada.
- `gap_state.json` — salida sobre el corpus real.
- `classify_test.py` — **18 asertos**, todos VERDES.

## 🔴 LOS DOS ROJOS QUE SE CONSERVAN (y que son el hallazgo)

El mismo identificador, `G1124-2`, salio `cerrada` DOS VECES por DOS MECANISMOS DISTINTOS, y el
segundo solo aparecio **despues** de corregir el primero:

1. **`B1` — atribucion cruzada.** La frase *«`G1099-3` como cerrada y `G1117-6`/`G1118-6`/
   `G1120-3`/`G1124-2` como abiertas»* pone la palabra `cerrada` de OTRO identificador a `40`
   caracteres del mio. Es la clase `D5` que el `p1126` nombro, ahora **sobre un clasificador que
   la sufre, no sobre un barrido**.
2. **`B2` — la palabra de estado bajo NEGACION.** `intel/market.md` dice
   *«**`G1124-2`** — RECLASIFICADA, **no cerrada**»*. Un clasificador por marcador lee `cerrada` y
   concluye lo contrario de lo escrito.

🟢 **Y `B2` destapa algo que el `p1126` no vio: el campo no admite DOS valores, admite al menos
CUATRO** — `cerrada`, `abierta`, `sucedida` (otro id hereda el objeto: *«Sucede a `G1123-2`»*,
*«`G1123-4` pasa a `G1126-2`»*) y `reclasificada`. **Un campo booleano habria falsificado `3` de
`19` por diseño.**

## Recuento MAQUINA (v3) y recuento ADJUDICADO A MANO

| Estado | Maquina | Adjudicado |
|---|---|---|
| `cerrada` | `2` | `2` |
| `abierta` | `6` | `14` |
| `sucedida` | `2` | `2` |
| `reclasificada` | `1` | `1` |
| `indeterminado` | `8` | `0` |

Los `8` `indeterminado` son identificadores **declarados una sola vez y nunca revisitados**: la
prosa no contiene NINGUN marcador para ellos, ni de cierre ni de apertura. **La maquina no los
adivina: los deja marcados, y es el pase quien escribe el campo.** Esa es la diferencia entre
inferir un estado y TENERLO.
