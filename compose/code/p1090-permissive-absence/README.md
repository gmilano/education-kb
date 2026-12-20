# `p1090` — la puerta de LA AUSENCIA PERMISIVA

**Escrita y EJECUTADA en el pase 52.** `gate.py` sale `0` en verde, `1` en rojo;
`test_gate.py` controla la puerta en LOS DOS SENTIDOS.

## Por qué existe

Los **seis** defectos de instrumento de este pase fallaron en la MISMA dirección:
informaron MENOS particularidad y MÁS portabilidad de la que el mundo tenía.

| # | defecto | cómo se cazó | aserto |
|---|---|---|---|
| 1 | `os.walk` sobre una raíz inexistente devuelve `[]` con **`exit 0`** | prueba de humo contra el control conocido-positivo `patrickemoore`, que salió `0 hits` | `F1` |
| 2 | `tr '/' '__'` sustituye CARÁCTER por carácter: el directorio nunca existió | el mismo `0 hits` | `F1` |
| 3 | una línea de **docstring** se contaba como código ejecutable | `p1089` citó `ajax.py:69` como evidencia de código y es prosa de *docstring* | `F3` |
| 4 | `os.path.basename` de una ruta con barra final es **cadena vacía** | la columna `repo` del primer censo salió en blanco | `F4` |
| 5 | la **lista blanca de TLD** del detector de *host* omite `ufora.ugent.be` y `tudelft.nl` | dos filas que cablean su campus salieron con `0` anclajes | `F5` |
| 6 | el propio detector de «cabecera como dato» marcó **los 8 ficheros**, y los 11 aciertos eran SUYOS | primera y segunda ejecución de esta puerta | `G1a`–`G1e` |

El 6.º es el único que vivía EN la puerta, y se conserva con sus dos falsos
positivos convertidos en asertos (`G1e` la fila separadora, `G1c`/`G1d` las tablas
clave/valor y el valor de celda `agente`).

## Qué NO prueba

No prueba que una fila sea portable. Prueba que **una ausencia medida por este
instrumento es afirmable**: que la raíz existía, que se leyeron ficheros y que un
comentario no se contó como código. La segunda pregunta de portabilidad se
adjudica LEYENDO, y así está publicada en
`evidence/portabilidad-pregunta-dos.2026-12-20-p1090.tsv`.
