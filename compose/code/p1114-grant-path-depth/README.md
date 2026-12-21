# `p1114` (pase 76) — Censo de PROFUNDIDAD de las celdas de concesión publicadas

**Nominación `#1` del `p1113`:** extender `75-L2` («la profundidad de la ruta es parte del dato») del
par de repositorios donde se descubrió al resto de la KB.

## Resultado

| instrumento | anidadas | base | % |
|---|---|---|---|
| `grep` ingenuo (`'/' in ruta`) | `1.798` | `6.091` | **`29,5 %`** |
| clasificador de este pase | **`256`** | `4.780` decidibles | **`5,4 %`** |

**Factor de inflación del instrumento ingenuo: `5,5×`.**

El umbral de sistemicidad se declaró **ANTES de medir**, en `compose/predicciones_p1114.md`:
*«sistémica si y sólo si `≥50` celdas con ruta explícita **y** `≥10 %` anidadas»*.
Medido: **`4.780` celdas** (condición cumplida) y **`5,4 %`** (condición **NO** cumplida)
⇒ 🔴 **la clase NO es sistémica y `75-L2` queda ACOTADA a sus `2` repositorios.**

## Por qué el `grep` ingenuo falla

La notación publicada mete **tres cosas distintas** en la misma cadena:

- la **rama / tag** — `main/LICENSE` es la RAÍZ, no una ruta anidada;
- el **host** — `apache.org/licenses/LICENSE-2.0.txt` no es una ruta de repositorio;
- la **ruta real** — `third_party/eigen/COPYING.GPL`, que es lo que `75-L2` quería contar.

## Orden de decisión (importa, y lo fijaron tres asertos en rojo)

`plantilla` → `http` → **`ref` ANTES que `host`** → artefacto propio de la KB → extensión de código →
nombre completo de concesión → `REPO_ROOT` / `REPO_NESTED` / `UNDECIDABLE`.

🔴 **`ref` va antes que `host` por la mina `#375`:** un tag `19.0` o `4.x` tiene **exactamente la misma
forma** que un dominio `algo.algo`.

## `UNDECIDABLE` es una salida de primera clase

`66` celdas no se pueden clasificar: `ExamIntellect/LICENSE` puede ser un nombre de repositorio
truncado **o** un subdirectorio, y la cadena publicada no lo dice. **Publicar el `UNDECIDABLE` es el
resultado; forzarlo a raíz o a anidada sería inventar dato.**

## Minas de instrumento cazadas por la propia puerta (`#373`–`#376`)

| # | defecto | cómo se cazó |
|---|---|---|
| `#373` | `HOSTISH` clasificaba `COPYING.txt` como dominio (`host.tld`) | aserto `G2` en rojo |
| `#374` | `GRANTFILE` casaba por PREFIJO ⇒ `licensee` pasaba como concesión | asertos `E2`/`E3` en rojo |
| `#375` | un tag `19.0` tiene forma de dominio ⇒ `host` se lo tragaba | asertos `A4`/`A5`/`A8` en rojo |
| `#376` | detector de «columna de ruta» informó `786` encabezados: eran filas de DATOS, y en una KB de EDUCACIÓN `path` es homógrafo de *learning path* (`21` filas) | censo honesto exigiendo fila separadora: `8.943` encabezados reales, `73` con columna de concesión |

🔴 **`E3` se resolvió CORRIGIENDO LA EXPECTATIVA, no el código:** `license-list-data` tiene la misma
forma que `LICENSE-MIT`, así que `UNDECIDABLE` es la respuesta correcta y el test estaba mal.

## Ejecutar

```bash
python3 -I test_gate.py   # 32/32 asertos en verde
python3 -I census.py      # censo completo + snapshot.json
```
