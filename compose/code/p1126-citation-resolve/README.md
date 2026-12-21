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
| desplazamiento (actual − citada) | 🔴 **`+142` en las 4, constante** |

`G1117-6` `22262`→`22404` · `G1118-6` `22468`→`22610` · `G1120-3` `22863`→`23005` ·
`G1124-2` `23262`→`23404`.

**La constante es la prueba del mecanismo:** el `p1125` midió los números y **después insertó `142`
líneas por encima de ellos**.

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
