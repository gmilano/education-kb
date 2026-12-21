# `p1126-reopening-sweep` — `P806` sobre el histórico ENTERO de lagunas

Nominación 1 del `p1125`. El `p1125` encontró **una** reapertura buscando **un** objeto a mano;
la pregunta no medida era **cuántas más hay**. Se cuenta **por OBJETO**, nunca por identificador —
el identificador es justo lo que cambia al reabrir una laguna.

## El hallazgo principal NO es el número: es que `v1` pasó los *fixtures* y estaba rota

`v1` dio **`10` asertos en VERDE sobre *fixtures*** y **`0` reaperturas sobre el corpus real**, con
dos defectos que ningún *fixture* podía exhibir:

- **`D1`** «declaración = primera mención» eligió para `G1099-3` una referencia cruzada en la línea
  `5874`, **`13.603` líneas antes** de su declaración real (`19477`), con objeto de `2` palabras.
- **`D2`** «tiene cierre si ALGUNA línea de mención lleva palabra de cierre» marcó **CERRADAS las
  CUATRO reaperturas**, porque el `p1125` escribió *sobre* su cierre y las nombró ahí.
  **Un predicado de estado que cualquier escritura futura puede voltear no es un estado.**

⇒ 📌 **`88-L5`: hacen falta DOS controles positivos — uno sintético y otro SOBRE EL CORPUS — y el
segundo es el que decide.** Los rojos de `v1` se conservan marcados `ROJO-CONSERVADO`; borrarlos
sería borrar el hallazgo.

`v2` necesitó **dos dispositivos sintácticos más** para leer el mismo estado: **`D3`** posición de
sujeto y **`D4`** párrafo de entrada (`🟢 **CERRADAS en este pase:**`, con el id en la línea
siguiente). **Cuatro dispositivos distintos para un solo campo** ⇒ laguna **`G1126-4`**, y la razón
estructural de que una reapertura sobreviviera cuatro pases: **no hay control posible sobre un campo
que no existe.**

## Resultado (`v2`, control de corpus VERDE)

**Medido ANTES de escribir este pase:** `390` lagunas en `intel/market.md`, **`53` con cierre**,
`337` abiertas. **Re-ejecutado como ÚLTIMO paso antes del `commit`** (ver `88-L8`): `395` lagunas,
**`55` con cierre**, `340` abiertas — la diferencia son las `5` lagunas `G1126-1`…`G1126-5` que este
pase declara. 🟢 **El resultado que importa NO se movió: `9` objetos a umbral `≥3` en las dos
ejecuciones** (`19` pares antes, `18` después), lo que hace al hallazgo independiente de la propia
escritura del pase.

| umbral (palabras de objeto compartidas) | pares | **objetos distintos reabiertos** | estado |
|---|---|---|---|
| `≥2` | 53 | **24** | ⚠️ falsos positivos visibles |
| **`≥3`** | 19 | 🟢 **9** | **el único que sobrevive al control positivo** |
| `≥5` | 1 | 1 | 🔴 **rechazado: el propio control positivo FALLA** |

**`≥3` no se eligió: es el que queda.** El caso conocido-verdadero (`G1099-3`) comparte exactamente
`3` palabras — `oriente`, `medio`, `africa`.

**Adjudicación a mano de los `9`, publicada:** **`4` VERDADEROS** — `G1099-3` (Oriente Medio, ×5),
**`G1092-5`** («North America» = sólo EE. UU., ×2), `G1102-3` (conflicto de fechas del AI Act
educativo, ×3) y `G1103-5` («ningún recuento de estrellas obtenible», ×1, que la KB escribe con la
palabra *«hereda»*). **`5` ARTEFACTOS** por un defecto nuevo: 🔴 **`D5` — dos identificadores pueden
quedar asignados a la MISMA línea de declaración**, porque la regla «la línea con el objeto más
informativo» elige una que nombra a varias.

⚠️ **Límite declarado:** el umbral se calibró sobre su propio control positivo ⇒ **el número es una
COTA INFERIOR con instrumento afinado, no una medición limpia.** Y el prefijo del identificador es el
pase que la DECLARÓ, no el que la cerró (`G1099-3` se cerró en el `p1100`): ordenar por prefijo es
una aproximación **conservadora**.

## Uso

    python3 test_control.py            # controles de fixture
    python3 test_control.py --v2       # + control de CORPUS + barrido real a 3 umbrales

**Pago:** `P808` (campo `estado:` por laguna, que es lo que haría este barrido limpio).
