---
industry: education
region: Global
updated: 2026-12-09
---

# `p1077` — Oráculo del disparador de copyleft

Contesta la pregunta que decide la **arquitectura** de un encargo sobre la plataforma
que el cliente ya corre:

> ¿la obligación de esta licencia se dispara al **DISTRIBUIR** o al **SERVIR**?

Porque de eso depende si el entregable puede ser un *fork* interno o tiene que ser
**un servicio al lado** (receta `P612`).

## Por qué existe

En `p1077` monté el detector obvio para separar AGPL-3.0 de GPL-3.0 —buscar la palabra
`Affero` en el fichero— y **acertó `5` de `5` ficheros, incluidos los tres que son
GPL-3.0**. La causa, leída del propio texto: la **GPL-3.0 titula su §13
`Use with the GNU Affero General Public License`**, porque ahí es donde autoriza enlazar
con código AGPL. Un detector que acierta siempre no informa de nada: su información es
**cero**, exactamente como el `curl -sI` que esta flota declara muerto desde hace ocho
pases.

**El discriminador válido es la CLÁUSULA que una familia tiene y la otra no:**
`Remote Network Interaction` (AGPL-3.0 §13). Medido `2/2` en AGPL y `0/3` en GPL.

📌 **§171 — para separar dos licencias de la MISMA familia, busca la cláusula
diferencial, nunca el NOMBRE de la licencia: el nombre aparece en las dos por razones de
compatibilidad.**

## Uso

```
python3 -I copyleft_trigger.py                  # 22 invariantes, exit 0
python3 -I copyleft_trigger.py LICENSE ...      # clasifica ficheros reales
```

Sin dependencias; sólo biblioteca estándar. Se ejecuta con `-I` porque los ficheros de
licencia son datos descargados.

## Resultado medido en `p1077`

- **22/22 invariantes, `exit 0`.**
- **`10/10` de acuerdo con el `spdx_id` de la API** sobre los diez ficheros de licencia
  reales leídos en el pase (Moodle, Chamilo, ILIAS, Canvas, Frappe LMS, `av-lib-android-zkp-age-icao`,
  ulearn, academico, scorm-again, richie), **`0` desacuerdos**.
- **El detector roto habría dado `3` de `3` falsos positivos** sobre los GPL-3.0.

## Constantes ancladas (`constants.tsv`)

Normalización heredada: borrar líneas `^\s*[Cc]opyright`, colapsar espacio, `md5`,
prefijo de 12.

| Familia | Normalizado | Huella | Disparador | Titulares |
|---|---|---|---|---|
| GPL-3.0 | `34.041` | `c1806a92d806` | **DISTRIBUIR** | `3` |
| AGPL-3.0 | `33.447` | `4ad9e6f3b0d3` | **SERVIR** | `2` |
| MIT | `1.032` | `745e05f91f85` | ninguno | `11` (dos industrias) |
| Apache-2.0 | `10.056` | `b529026153b1` | ninguno | `1` (repr. de `technology-pase32`) |

⚠️ **`constants.tsv` conserva los tamaños CRUDOS medidos además del normalizado**, porque
la demostración central del pase es que **cuatro crudos MIT distintos (`1.066`–`1.094`)
dan UNA sola huella**: la diferencia es íntegramente la línea de copyright.

## Lo que este oráculo NO hace

- **No lee licencias múltiples dentro de un fichero.** `technology-pase32` documentó el
  modo (Apache-2.0 + BSD-3 completa en un fichero) y este oráculo devolvería **sólo la
  primera** que reconozca. Es el límite conocido.
- **No valida el `spdx_id` ausente.** `NOASSERTION` y `NINGUNA` quedan `anclada=False`,
  `familia=None`: una **pregunta**, no un veredicto.
- **No sustituye asesoría legal.** Clasifica el disparador para decidir *fork* vs
  *sidecar*; no opina sobre atribución ni sobre compatibilidad entre familias.
