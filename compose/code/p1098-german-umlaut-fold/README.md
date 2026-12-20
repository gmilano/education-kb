# `p1098` (pase 60) — Censo ALEMÁN por clase de *token* y por CANAL, más la re-derivación de las 17

## Qué mide

Dos cosas, con instrumentos separados:

1. **El censo alemán** (nominación `#2` de `p1097`), que debía ser el caso que distingue
   «gana la transliteración» (`T319`) de «gana la clase que la comunidad teclea» (`59-L1`).
2. **La re-derivación de las 17 filas** de `G1095-1` (nominaciones `#1`, lagunas `G1097-1` y
   `G1097-3`).

## 🔴 La premisa de la nominación `#2` era falsa, y se corrigió ANTES de medir

La nominación dice que en alemán «la Clase C no existe» porque el alemán ya está en alfabeto
latino. **Falso por una razón de CANAL, no de lengua: los *slugs* de GitHub admiten sólo
`[A-Za-z0-9._-]`, así que `schüler` no puede estar en un nombre de repositorio y `schueler` sí.**
El alemán sí tiene tercera clase — el **plegado de diéresis** — y es el análogo funcional exacto de
la transliteración hindi. Se declaró en `compose/predicciones_p1098.md` antes de la primera
búsqueda.

Cuatro clases, declaradas en el sobre con sus *tokens* y su orden de medición:

| clase | qué es | *tokens* |
|---|---|---|
| **B** | ortografía nativa CON diéresis | `schüler` `prüfung` `schülerverwaltung` |
| **A** | nombre de producto / acrónimo institucional | `logineo` `webuntis` `iserv` `mebis` `lernsax` |
| **C** | plegado ASCII de las MISMAS palabras de B | `schueler` `pruefung` `schuelerverwaltung` |
| **D** | **control**: palabra alemana SIN diéresis (B≡C por construcción) | `grundschule` `unterricht` `lehrer` |

## Resultado 1 — la asimetría de canal es TOTAL, y el control la aísla

| clase | SLUG | DESC | AMBOS |
|---|---|---|---|
| **B** (diéresis) | **0** | 56 | **0** |
| **C** (plegado) | 76 | 3 | 5 |
| **D** (control, sin diéresis) | 27 | 50 | 13 |

**`D` alcanza el canal *slug* 40 veces; `B` lo alcanza 0 veces.** Como `D` también es alemán nativo,
lo que excluye el canal **no es la lengua: es el diacrítico**.

## Resultado 2 — ninguna de las dos lecturas en competencia gana

| clase | filas | contaminación | reutilizables | **reut. + licenciadas** | reut. + permisivas |
|---|---|---|---|---|---|
| **B** | 64 | 35,9 % | 17 | **9** | 6 |
| **A** | 119 | 34,5 % | 65 | **45** | 27 |
| **C** | 82 | 22,0 % | 21 | **5** | 3 |
| **D** | 89 | 10,1 % | 31 | **15** | 7 |

**Gana `A`, que no es ninguna de las dos lecturas selladas** (`T319` predecía `C`; `59-L1`
predecía `B`). Y gana por un mecanismo que no es del *token*: **64 de las 119 filas de `A` son
`CLIENTE_NO_OFICIAL`** de una plataforma CERRADA (WebUntis, IServ, LernSax, mebis, LOGINEO).
Es el patrón que `p1095` midió en Francia con Pronote, repetido.

## Resultado 3 — el operador por defecto de la API NO es la unión de sus canales

`union(in:name,description) / default` va de **0,915** (`grundschule`) a **1,408** (`lehrer`):
discrepa en las DOS direcciones, así que el defecto no es un sub-recuento corregible. **Es exacto
(`1,000`) sólo para los tres *tokens* con diéresis**, porque su `in:name` es 0.

## Resultado 4 — `G1097-1` y `G1097-3`, pagadas, y la predicción central FALLADA

- **`60-P1a` FALLO DECLARADO**: predije `14/17` con una sola condición de fallo. **Medido: `7/17`.**
- **La causa vale más que la predicción.** Reparar mi extractor retiró **918 de 1040 literales
  (88,3 %)** y movió **CERO veredictos**: `classify_portability` es un **UMBRAL** sobre
  «¿hay algún `campus_prod`?», y satura en `CAMPUS_WIRED` **15/17** cuando el inventario crece.
  Es **`57-L1` reproducida sobre el instrumento que la enunció**, y la propia función
  `axis_is_threshold_not_count` de `p1095` lo confirma: `(1040, 122) -> True`.
- **`G1097-3` pagada y con efecto medido.** La precedencia real, leída en código y escrita aquí
  por primera vez: `institucion_unica > (autoridad_publica | operador_compartido) >
  autor_del_repo > NO_HOST`. 🔴 **Pero la fila `grafo-bncc-matematica` no era ambigua por
  precedencia: el *snapshot* heredado guardaba sólo `api.bncc.dev` y OMITÍA
  `downloadbncc.mec.gov.br`.** Con los dos, la precedencia escrita da `NATIONAL_ENDPOINT`, no
  `AUTHOR_API`.

## Defecto PROPIO de este pase, conservado

**`D-propio-1`** — mi primer `_BARE` aceptaba cualquier cosa con un punto y emitió `urllib.parse`,
`args.mode`, `self.root`, `vitest.mjs` y `hatchling.build` **como hosts**. 🥇 **No lo cacé yo: lo
cazó `p1096.clasificar(estricto=True)`, que LEVANTA ante un dominio no declarado en vez de
adivinar — 15 de 17 en rojo.** Es la virtud de diseño que `p1096` declaró, cobrada por primera vez
sobre un instrumento AJENO. **Hallazgo de 2.º orden:** mi primera reparación seguía fallando por
`.build`, que es un gTLD real; lo cazó el aserto `H4` en rojo. Ambos casos se conservan.

## Ficheros

| fichero | qué es |
|---|---|
| `gate.py` | códigos, `clasificar()`, `canal()`, `resumen_por_clase()`, `asimetria_de_canal()` |
| `adjudicacion.py` | adjudicación explícita por *slug*, auditable a mano (261 entradas) |
| `extractor_hosts.py` | inventario COMPLETO de *hosts* con bandera `in_production` + `tld_plausible()` |
| `rederivar17.py` | re-derivación de las 17 filas desde el inventario completo |
| `test_gate.py` | los asertos. **Se ejecuta:** `python3 -I test_gate.py rows.jsonl` |
| `snapshot.p1098.json` | **ENTRADA COMPLETA** de las 357 filas del censo alemán + veredicto + vía + canal |
| `snapshot17.p1098.json` | **ENTRADA COMPLETA** de las 17: todo *host*, su bandera y su fichero de origen |

## Cómo se corre

```sh
python3 -I rederivar17.py          # re-deriva las 17 (necesita los clones en /tmp/p1098c17)
python3 -I test_gate.py /tmp/p1098work/rows.jsonl   # 30 asertos; 0 rojos exigido
```

**Marcador al cerrar: 30 verdes, 0 ROJOS.**

## Clase de calibración (obligación 78)

El censo se calibró sobre **repositorios alcanzables por *token* alemán en `in:name,description`,
ordenados por estrellas, tope 30 por *token***. **Fuera de dominio:** cualquier lengua cuyo
canal *slug* admita su escritura nativa — ahí la Clase B no está excluida y el eje no mide
lo mismo. La re-derivación de las 17 se calibró sobre **conectores MCP de educación de LATAM y
Francia** y **declara su operador** (obligación 75): los veredictos son del par
(mundo, `extractor_hosts.py` de `p1098`), **no** de `p1095` ni de `p1096`.
