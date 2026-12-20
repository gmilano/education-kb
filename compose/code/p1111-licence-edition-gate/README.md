# Puerta del pase 73 (`p1111`) — education KB

**Convención propia de `education`: la puerta se ESCRIBE y se EJECUTA en el mismo pase.**

| fichero | qué hace |
|---|---|
| `gate.py` | asertos `A`-`G` sobre el árbol de la KB; escribe `snapshot_p1111.json` |
| `test_gate.py` | tests de la puerta, con **casos ROJOS CONSERVADOS** (`T2a`, `T5`, `T7`) |
| `snapshot_p1111.json` | censo de tablas, empalmes regionales y resultado de cada aserto |

```bash
python3 -I compose/code/p1111-licence-edition-gate/test_gate.py   # primero los tests
python3 -I compose/code/p1111-licence-edition-gate/gate.py        # luego la puerta
```

⚠️ **`python3 -I` NO pone el directorio del script en `sys.path`: `test_gate.py` lo inserta a mano.**
⚠️ **Mina `#346` respetada: `gate.py` CACHEA las líneas — `agents/trending.md` pasa de `97.000`.**

**Asertos `F` y `G`** fijan en código la aritmética de los dos hallazgos del pase, para que nadie
edite las cifras sin que la puerta se ponga roja: la excepción de Open edX (`35.136 − 34.523 = 613 B`)
y la reconciliación de las dos ediciones de GPL-3.0 (`+1+1+1−1 = +2 = 35.149 − 35.147`).
