# `p1126-citation-resolve` — ¿resuelven las citas por número de línea que esta KB publica?

**Afirmación central, y es NEGATIVA:** una cita por número de línea escrita por el MISMO pase que
luego inserta texto por encima **queda rancia antes de llegar al `commit`**, y **ningún control de
esta KB lo mira**, porque todos comparan la KB con el MUNDO y aquí la discrepancia es KB-contra-KB.

## Resultado del barrido (`p1126`, 2026-12-21)

| medición | valor |
|---|---|
| citas de forma `` `G<id>` (`NNNN`) `` en los 8 ficheros vivos | **4** |
| resuelven (el id está en esa línea de `intel/market.md`) | 🔴 **0** |
| rotas **con** candidato en destino | **4** |
| rotas **sin** ningún candidato | 0 |
| desplazamiento medido A MITAD del `p1126` | 🔴 **`+142` en las 4, constante** |
| desplazamiento medido AL CERRAR el `p1126` | 🔴 **`+293` en las 4, constante** |

**Anclado al commit `69c78e2` de `education-kb`:** `G1117-6` `22262`→**`22555`** ·
`G1118-6` `22468`→**`22761`** · `G1120-3` `22863`→**`23156`** · `G1124-2` `23262`→**`23555`**.

**La constante es la prueba del mecanismo:** el `p1125` midió los números y **después insertó `142`
líneas por encima de ellos**.

## 🥇 El hallazgo de segundo orden: este pase cometió el mismo defecto mientras lo denunciaba

El `+142` se midió **antes** de escribir los `5` empalmes regionales del `p1126`. Al re-ejecutar la
puerta **después**, el desplazamiento era **`+293`**: **las `151` líneas que este pase insertó por
encima volvieron a mover las cuatro declaraciones**, dejando rancios los números «reales» recién
publicados — **en el mismo commit que los escribió.** 🔴 **Lo cazó la re-ejecución de la puerta, no
la prosa.**

⇒ 📌 **`88-L8`: «re-medir después de escribir» no basta como regla.** Cualquier escritura POSTERIOR
del mismo pase la invalida otra vez. **Mientras quede una escritura pendiente por encima, todo número
de línea es provisional.** Las dos únicas citas estables son **por OBJETO** (`P809` paso 1) o **por
línea ANCLADA A UN COMMIT INMUTABLE** — que es como se publican arriba.

🔵 **Corolario para la puerta: debe correrse DOS VECES, la segunda como último paso antes del
`commit`**, y es lo que convierte este control en algo que sirve en vez de en un número bonito.

## Controles

`11` asertos, todos verdes: positivo (una cita que sí resuelve), **negativo con desplazamiento de
`+142`**, id inexistente en destino, texto sin citas (no debe inventar ninguna) y **control de
dígitos**.

🔴 **El control de dígitos nació de un ROJO propio y por eso se CONSERVA:** el primer *fixture* usaba
un número de línea de **1 dígito** contra un regex de `\d{3,6}`, así que **el control positivo salió
en rojo y habría dejado pasar un instrumento que no ve ninguna cita real.** Se arreglaron los
*fixtures*, **no el regex**.

## Uso

    python3 test_control.py            # sólo controles (offline, sin red)
    python3 test_control.py --sweep    # + barrido del corpus real

**Pago:** `P809` (citar por OBJETO; si se cita por línea, insertar de abajo arriba y RE-MEDIR).
