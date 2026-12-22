
## `P849` — Puerta de concesión con fecha de caducidad: re-leer la licencia el día que se firma

**El problema que resuelve, medido y no supuesto.** `SJRiz/pytogether` entró en este estante como `MIT` y
`onemnemo/mnemo` como `Apache-2.0`, verificados por dos canales el 2026-11-18. **El 2026-12-22 los dos
sirven `AGPL-3.0`.** Una propuesta que citara la ficha de noviembre habría prometido a un cliente una
permisiva sobre un componente que hoy obliga a publicar el fuente del servicio que lo expone.

**Cableado concreto.**

1. **Congela la lista de *slugs* de la propuesta** en un `.tsv` de dos columnas (`slug`, `familia_citada`)
   — exactamente el formato de `compose/code/p1141-recenso-afirmadas/fixtures/plan.tsv`.
2. **Re-lee la concesión** con `compose/code/p1141-recenso-afirmadas/recuperar.sh`, que sondea
   `raw.githubusercontent.com/{slug}/HEAD/{nombre}` sobre una escalera de `15` nombres. **`HEAD` y no
   `master`/`main`**: el supuesto de rama arruinó seis fichas en el `p1140`.
3. **Clasifica con `clasificar_v2.py`**, no con la v1: la v1 devuelve `Apache-2.0` sobre ficheros
   `BUSL-1.1` (`103-F3`) y **falla permisivo**.
4. **Compara con `comparar.py`**, que separa `EXACTA` / `GRANULARIDAD` / `DESACUERDO` /
   `INSTRUMENTO-CIEGO` / `SIN-FICHERO`. 🔴 **Trata `SIN-FICHERO` como «no sé», nunca como «no tiene»:
   `0` de `22` resultaron ser ausencias reales.**
5. **Puerta:** cualquier fila que pase de permisiva (`MIT`, `Apache-2.0`, `BSD-*`, `ISC`) a copyleft
   (`*GPL*`) **bloquea la propuesta** hasta decisión de arquitectura. El camino inverso sólo informa.

**Postura de licencia del resultado.** El guion no redistribuye nada: descarga textos de concesión y los
lee. `python3 -I` con las rutas pasadas como ARGUMENTO, porque los textos descargados son datos no
confiables y ningún intérprete se lanza desde su directorio.

**Coste realista.** `278` *slugs* en ~`12` min con `xargs -P 10`. Para una propuesta de `20`-`40`
componentes, menos de un minuto. **No hay excusa de coste para no correrla el día de la firma.**

## `P850` — Detector de licencia DOBLE: por qué una escalera de primer acierto no sirve para decidir

**Lo que falla.** `KodyDennon/DriveWipe` sirve `LICENSE-MIT` **200**, `LICENSE-APACHE` **200** y `LICENSE`
**404**. Es `MIT OR Apache-2.0` — el patrón corriente del ecosistema Rust y cada vez más del de Go. **Una
escalera que para en el primer `200` devuelve el peldaño que va antes, no la licencia del proyecto.**

**Cableado.** Cambia el `return` del primer acierto por **recolección completa**: recorre los `15`
peldaños, quédate con TODOS los `200`, clasifica cada uno y emite un conjunto.

- conjunto de tamaño `1` ⇒ concesión única, como hasta ahora;
- tamaño `≥ 2` con familias distintas ⇒ **licencia DOBLE: el licenciatario ELIGE**, y para una propuesta se
  cita la más permisiva de las dos **diciendo que hay dos**;
- tamaño `≥ 2` con la misma familia ⇒ duplicado de empaquetado, sin consecuencia;
- `0` ⇒ **`SIN-ALCANCE`, nunca `SIN-LICENCIA`** (`103-F4`).

🔴 **Caso límite que NO se resuelve así y se declara:** `polm/unidic-lite` publica **dos concesiones que no
son alternativas sino acumulativas** — MIT para el código de empaquetado y BSD © The UniDic Consortium
para los datos que realmente se instalan. **`OR` y `AND` son indistinguibles por el censo de ficheros**, y
la diferencia la decide el `README`, no el nombre del fichero. **Ahí se lee a mano o no se afirma.**

**Coste.** `15` sondas por *slug* en vez de `1`-`3`: unas `5×` más peticiones. **Se corre sobre la lista de
la propuesta, no sobre el estante entero.**

## `Pattern 79` — El control que una KB de apéndice necesita y casi nunca tiene: coherencia consigo misma

**Qué mide.** No el mundo: **a la propia base**. Agrupa `(slug, familia_afirmada)` sobre todos los
estantes y exige cardinalidad `1` por *slug*.

```
python3 -I compose/code/p1141-recenso-afirmadas/extraer_afirmadas.py \
    agents/top.md repos/foundations.md verticals/solutions.md  salida.tsv
```

**Qué encontró la primera vez que corrió, en el pase `103` de esta KB:** `28` *slugs* con dos o tres
familias afirmadas, `21` de ellas de familia realmente distinta, `6` en la separación máxima `MIT` contra
`AGPL`. **Ninguna necesitó red para aparecer y ninguna se había visto en `102` pases.**

**Por qué pertenece a la plantilla de cualquier estudio.** Una base que apende para preservar la historia
**produce contradicción como subproducto estructural**: cada pase añade su fila sin leer la anterior. El
control es de coste cero, corre sin red y **se puede poner en el `pre-commit`**. 🔴 **Y dos detalles de
operador que el pase midió a su costa:** separa filas de TABLA de líneas de PROSA (`1.198` líneas de prosa
llevan un token de licencia y contarlas fabrica población, lección `#548`), y **excluye las CABECERAS**,
porque una fila `| Nombre | Repo | Licencia |` tomada por dato ha entrado ya en varias KB de esta flota
como entidad llamada «nombre».
