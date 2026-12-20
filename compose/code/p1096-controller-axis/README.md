# `p1096` — Eje de CONTROLADOR frente a eje de SUFIJO (pase 58)

## Qué mide

El **segundo instrumento** que la nominación `#1` de `p1095` mandó escribir sobre
`G1095-1`, para decidir si la corrección de `55-L5` al **41,7 %** se sostiene o si
`p1095` cometió el mismo error que le imputa a `p1093`.

**No comparte código con `p1095-portability-vs-hostcount/gate.py`**: no lo importa, no
copia sus listas de sufijos y no usa su regla de coincidencia con el *slug*.

| | `p1095` | `p1096` (este) |
|---|---|---|
| pregunta | ¿qué **ES** este literal? | ¿**quién controla** el nombre registrable y **cuántos clientes** lo comparten? |
| mecanismo | listas de sufijos + marcador académico + *slug* | eTLD+1 + tabla de controladores declarada dominio a dominio |
| fallo | silencioso hacia `NO_HOST` | **LEVANTA** ante un dominio no declarado |

## Resultado

**Coincidencia `14/17` = 82,4 %**, contra **41,2 %** de la clase mayoritaria (`CAMPUS_WIRED`
7/17) ⇒ **2,0×**. 38 asertos, **0 rojos**.

🟢 **`55-L5` CORREGIDA SE SOSTIENE: LATAM da `5/12` = 41,7 % con código distinto y eje
distinto.** La cifra que `p1095` publicó con un instrumento de un pase de edad no era un
artefacto de ese instrumento.

🔴 **Francia NO se sostiene: cae de `2/5` a `0/5`.** Las dos discrepancias son
`sairo-cyber/pronoteConnect` (`data.geopf.fr` es la Géoplateforme del IGN ⇒ el Estado:
**cierra `G1095-2` en la dirección que su autor declaró**) y `thomasgreissler/pronote-mcp`
(`psn.monlycee.net` es el ENT de **toda** Île-de-France, no un campus).

🔴 **La tercera discrepancia es del INSTRUMENTO, no del mundo:** `enem-extractor` sale
`NO_HOST` porque bajo este eje `VENDOR_TOOLING` **no existe como clase** — una cadena de
herramientas no es un *host* de cliente. **Y era inalcanzable por construcción**: ver abajo.

## 🔴 La obligación 79 NO está pagada del todo

`p1095` escribió que su snapshot permite re-clasificar las 17 filas sin volver a clonar.
**Es falso para una fila.** `classify_portability` consume la lista COMPLETA de literales
con su bandera `in_production`; el snapshot guarda sólo los **decisivos**. Hay exactamente
una clase de equivalencia degenerada:

| campos del snapshot | fila | veredicto de `p1095` |
|---|---|---|
| `decisivos = []`, `n_hosts = 1` | `FernandoAlmeidaPinto/enem-extractor` | `VENDOR_TOOLING` |
| `decisivos = []`, `n_hosts = 1` | `HAL-XP/mcp-pronotes` | `NO_HOST` |

⇒ **El techo de coincidencia de cualquier instrumento SNAPSHOT-ONLY es `16/17`.** Se declaró
**en el sobre, antes de medir** (obligación 81, prueba de alcanzabilidad), y se conserva como
asertos `D1`–`D3`.

## ⚠️ Lo que este resultado NO es

**No es una réplica ciega.** El sobre y este instrumento los escribió **el mismo autor en el
mismo pase**, así que `58-P1a`/`58-P1b` predicen la conducta de código propio. **Lo que el
marcador mide es la calibración del autor, no la independencia del instrumento.** Lo
sustantivo son las **tres discrepancias** y el hecho de que **41,7 % sobreviva a un cambio de
eje**; el `14/17` es secundario y se publica con esta advertencia.

## Defecto PROPIO de este pase, conservado

**`D-propio-1`** — el extractor del censo árabe usó `csv.reader` con comillas por defecto y
**perdió 108 de 412 filas (26,2 %)** porque las descripciones llevan `"`. Cazado al notar que
faltaban **3 de 11 tokens** en la tabla por token. Conservado en los asertos `F1`–`F2`.

## Cómo se corre

```sh
python3 -I test_gate.py      # 38 asertos; 0 rojos exigido
```

## Clase de calibración (obligación 78)

Calibrado sobre **las mismas 17 filas** que `p1095` (conectores MCP de educación, LATAM y
Francia). **Fuera de dominio:** cualquier población cuyos dominios registrables no estén en
`_CONTROLADOR` — y ahí **levanta en vez de adivinar**, que es la diferencia de diseño.
