# `p1110` (pase 72) — Procedencia de un digest: FUNCIÓN frente a ÁMBITO

**Qué se vino a pagar:** la nominación `#1` de `p1109` (`G1109-2`, obligación 86 sobre el estante
curado) y la `#2` (`G1109-1`, el digest «infalsable»).

## Resultado en una línea

**Los `43` digests heredados reproducen `43/43` bajo `sha256(raw)` — `0` son `gitblob`.** Y el digest
que `p1109` declaró irreproducible bajo `110` combinaciones **sí reproduce**: es `md5₁₂` sobre el
texto **NORMALIZADO** por el normalizador de `p1077`, cuya longitud es `34.041 B`.

## Por qué `p1109` no lo encontró

`verticals/solutions.md:1770` publica la celda como **`GPL-3.0 35.147 B`/`c1806a92d806`**: el digest
pegado al tamaño **CRUDO**. Quien lo lea buscará un digest de FICHERO. **Es un digest de
NORMALIZADOR.** Las `110` combinaciones de `p1109` barrieron la función sobre el ámbito equivocado.
📌 **Obligación 86 pide «función Y ámbito». Esta celda no llevaba ninguna de las dos, y la mitad
letal fue el ÁMBITO.**

🔴 **Y la respuesta estaba DENTRO de esta KB todo el tiempo:**
`compose/code/p1077-copyleft-trigger/constants.tsv` y su `README.md` publican
`GPL-3.0 | 34.041 | c1806a92d806` con el normalizador descrito. **No era una laguna de medida: era
una laguna de REFERENCIA CRUZADA.**

## Ficheros

| fichero | qué es |
|---|---|
| `harvest.sh` | `P739` aplicado al sustrato heredado: rama por defecto real + 3 identidades por fichero |
| `harvest.tsv` | las `43` filas medidas (`slug`, `path`, bytes publicados, `raw_id`, rama, bytes hoy, `sha256₁₂`, `gitblob₁₂`, `sha256₁₂` sin salto final) |
| `probe.sh` | `P739` completo con escalón de 13 nombres de concesión, para piezas nuevas |
| `gate.py` | la puerta: asertos `A`–`G` |
| `test_gate.py` | pruebas de la LÓGICA de la puerta, con el caso rojo CONSERVADO |
| `snapshot.json` | lo medido, sellado |
| `fixtures/` | los 3 ficheros GPL-3.0 crudos (`35.147 B` cada uno) que `B`/`C` reproducen |

## Ejecución

```
python3 -I gate.py        # 🟢 PUERTA VERDE
python3 -I test_gate.py   # 🟢 PRUEBAS VERDES — la puerta sabe fallar
```

⚠️ **`python3 -I` no pone el directorio del script en `sys.path`: ambos lo insertan a mano.**
⚠️ **Mina `#346` respetada: `gate.lineas()` cachea. `agents/trending.md` pasa de `97.000` líneas y
releerlo por iteración hace que la puerta no termine — y una puerta que no termina no es verde.**

## El aserto que importa más que los verdes

`T2a` y `D1`: **una fila cuyo `raw_id` sea el `gitblob` debe salir clasificada `gitblob`, nunca
`sha256`.** Si el clasificador devolviera `sha256` por defecto, el censo informaría conformidad
perfecta sobre un sustrato roto. **Es el modo de fallo PERMISIVO que `technology` 62 y `p1109`
pagaron en carne propia, y por eso el caso se conserva en verde en vez de borrarse.**

`T5d` cierra el otro eje: **`md5` sobre el CRUDO no da el digest.** Misma función, distinto ámbito,
distinta respuesta ⇒ publicar la función sin el ámbito no basta.
