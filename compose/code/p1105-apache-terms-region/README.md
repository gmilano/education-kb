# `p1105` — región de términos de Apache-2.0

Paga la nominación `#2` de `p1104` y cierra `G1104-5`.

| fichero | qué es |
|---|---|
| `gate.py` | recorte de la región `§1`-`§9`, normalizador de `p1103` reproducido, huella canónica |
| `test_gate.py` | **34 asertos, 34 verdes, 0 rojos, 9 CONTROLES NEGATIVOS** |
| `fixtures/` | los tres `LICENSE` leídos por bytes en este pase, para que el test sea reproducible sin red |
| `snapshot.json` | el censo del pase |

## Cómo se ejecuta

```
python3 -I test_gate.py            # usa fixtures/ — CERO red
python3 -I test_gate.py /otra/ruta # contra otra colección
```

## El resultado

`67-P4` **refutada**: el fichero entero da **tres** clases normalizadas. La región `§1`-`§9` da **una**:
**`8.906 B` / `6fd904caa8a1`**. 🔴 `OpenOLAT/OpenOLAT` **no tiene** la línea
`END OF TERMS AND CONDITIONS`, así que ningún analizador que recorte «de A a B» halla dónde acaba
Apache y dónde empiezan sus dos cláusulas propias.
