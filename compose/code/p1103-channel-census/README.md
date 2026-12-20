---
industry: education
region: Global
updated: 2026-12-20
---

# `p1103` — censo de licencias POR CANAL sobre el censo agéntico entero

Paga la **nominación `#1` de `p1102`**: `64-L1` demostró con `n=1` que un repositorio puede
declarar dos licencias incompatibles en dos canales y que el canal automático miente en la
dirección permisiva. Esto lo generaliza a los **20 repositorios agénticos heredados** (pases
61-64) y, en una segunda pata, a **5 candidatos nuevos**.

## Ficheros

| fichero | qué es |
|---|---|
| `gate.py` | primitivas medidas: lectura del canal FICHERO, identificación por texto servido, **normalizador** de `64-L2`, rango de concesión. Incluye `BUSL-1.1`, añadido en este mismo pase. |
| `gate2.py` | el censo corregido: las **seis** causas de falso positivo/negativo (`C1`-`C6`) halladas al adjudicar a mano. |
| `test_gate.py` | **39 asertos, 39 verdes, 0 rojos**, de los cuales **9 son controles NEGATIVOS**. |
| `snapshot-uncorrected.json` | el censo del instrumento SIN corregir: **7 contradicciones**. Se conserva como prueba del defecto. |
| `snapshot-corrected.json` | el censo corregido: **3 contradicciones** reales. |
| `snapshot-new-candidates.json` | los 5 candidatos nuevos, mismo instrumento. |

## Cómo se ejecuta

```
git clone --depth 1 https://github.com/<owner>/<repo> /ruta/clones/<owner>__<repo>   # por repo
python3 -I gate2.py /ruta/clones > snapshot-corrected.json
python3 -I test_gate.py /ruta/clones
```

## Las seis correcciones, porque son el hallazgo y no una nota al pie

| id | defecto | a quién castigaba |
|---|---|---|
| `C1` | `--` de shields.io es un `-` literal: `License-CC%20BY--SA%204.0` se leía `CC BY 4.0` | a quien escapa bien su insignia |
| `C2` | `AGPL-3.0-or-later` / `-only` son ids SPDX exactos, no *tokens* desconocidos | a quien usa la forma PRECISA |
| `C3` | «Code: MIT. Data: CC BY-SA 4.0» son DOS licencias sobre DOS activos | a quien distingue código de dato |
| `C3b` | una ruta lleva `_`, así que `\blegacy\b` nunca casa `legacy_reference/` | a quien declara su subárbol heredado |
| `C3c` | 🔴 `"/"` como marca de ruta casaba el destino de un enlace Markdown ⇒ **falso NEGATIVO** | a cualquiera, y en la dirección peligrosa |
| `C6` | 🔴 `max()` sobre FICHERO y README dejaba que un README equivocado **tapara** un fichero restrictivo | a cualquiera, y en la dirección peligrosa |

🔴 **`C3c` y `C6` fallaban PERMISIVO, que es el modo de fallo que este instrumento existe para
cazar.** Ambos se cazaron con un control negativo en rojo, no leyendo el código.

## Vocabulario: `UNKNOWN` no es «sin licencia»

`identify_text` devuelve `UNKNOWN` cuando el texto servido no casa ningún marcador conocido.
**En este pase ese `UNKNOWN` era la licencia más consecuente del corpus** (`BUSL-1.1`, 647 B, en
`tixuz/openemis-mcp`). ⇒ **`UNKNOWN` significa «ábrelo a mano», nunca «no hay nada».**
`not_open_source` se publica APARTE del rango, porque «rango 0» también significa «no lo pude
determinar» y las dos cosas no deben informarse igual.
