# `p1140` / pase 102 — La falacia del instrumento corregido

**Qué se midió.** La nominación `1` del `p1139` mandaba correr `clasificar.py` sobre las `559` filas de
los `.tsv` del `p1138` y afirmaba que, si `101-L1` es cierta, debían salir `≥1` desacuerdos en `GPL-3.0`
y `0` en `MIT`.

**Resultado:** `0` desacuerdos en las TRES familias (`549/549` con texto). **Eso no confirma ni refuta
`101-L1`:** `clasificar.py` es el instrumento YA CORREGIDO, y la corrección eliminó justo el defecto bajo
examen. El test que SÍ toca la hipótesis corre el instrumento SIN corregir (`ingenuo.py`, reconstrucción
del anti-patrón que esta casa documentó, no código de tercero): **`147/147` (`100 %`) de `GPL-3.0`
mal etiquetadas como `AGPL-3.0`, `0/350` en `MIT`, `0/52` en `BSD-3-Clause`.**

## Ficheros

- `ingenuo.py` — clasificador por SUBCADENA GLOBAL (el anti-patrón). No se ejecuta código de tercero.
- `driver.py` — corrido `1`: `clasificar.py` vs familia asignada por `license:` de GitHub.
- `driver2.py` — corrido `2`: `ingenuo.py` vs familia asignada, y `ingenuo` vs `corregido`.
- `extraer_ninguna.py` — separa filas de TABLA de PROSA en el censo `NINGUNA`.
- `driver3.py` / `driver4.py` — clasifican los textos recuperados del censo `NINGUNA`.
- `fixtures/fetchlog.tsv` — `559` filas: familia · *slug* · ruta · código HTTP (`549`×`200`, `10`×`404`).
- `fixtures/resultado_n1.tsv` · `fixtures/resultado_ingenuo.tsv` — veredictos fila a fila.
- `fixtures/ninguna.tsv` · `fixtures/ninguna_census.tsv` — las `30` fichas `NINGUNA` y su re-censo.

## Operador declarado

Recuperación por `raw.githubusercontent.com` con `curl` (**`200`**; `#541` sólo bloquea terceros, no
GitHub). Clasificación con `python3 -I` y las rutas pasadas como ARGUMENTO: los textos descargados son
datos no confiables y ningún intérprete se lanza desde su directorio.
