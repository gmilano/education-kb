---
industry: education
region: Global
updated: 2026-12-08
---

# `p1075-licence-identity` — el oráculo de IDENTIDAD DE CONCESIÓN, con su prueba

**Escrito en el pase 37 (`p1075`, 2026-12-08)**, en el plano de la **COPIA EN FORMATO ACCESIBLE**
(Tratado de Marrakech). Implementa los patrones **P600** y **P603** de `compose/patterns.md`.

```
python3 -I licence_identity.py              # 17/17 invariantes, exit 0
python3 -I licence_identity.py FICHERO...   # informe por fichero
```

Sólo biblioteca estándar. No toca la red. Los `fixtures/` son **ficheros de licencia REALES**
descargados y medidos en este pase.

## Por qué existe, y qué corrige de esta KB

🟢 **Primero recuperé el canal heredado por REPRODUCCIÓN, no por fe.** Esta KB anota cada
concesión como `N B / hash12` y **nunca escribió la receta**. La reconstruí y la validé contra una
constante que anotó `p1074`: `veraPDF/veraPDF-library` `LICENSE.MPL` → **15.921 B /
`af175b9d96ee`**, exacto. ⇒ **La receta es: bytes CRUDOS + `sha256[0:12]` del fichero crudo, SIN
normalización.** Queda escrita aquí para que el pase 38 no la vuelva a adivinar.

🔴 **Y entonces medí que ese par NO es la identidad de la concesión.** Los dos contraejemplos son
reales y están en `fixtures/`:

| | Especímenes | Tamaño | Hash crudo | ¿Misma concesión? |
|---|---|---|---|---|
| **(a)** | **10** ficheros MIT, 10 dueños | **9 tamaños** (1.064–1.090 B) | **9 distintos** | **SÍ** — `7c9b48b52dec` |
| **(b)** | AGPL-3.0 re-flujado (`openlibrary` / `ravibellamkonda`) | **IDÉNTICO** (34.523 B) | **distinto** | **SÍ** |

- **(a)** Toda la dispersión de tamaño es **la longitud de la línea de copyright**: `ASU CIC`
  (1.064 B) frente a `Smithsonian OCIO Data Science Lab` (1.090 B). 26 B de nombre, 26 B de
  dispersión. ⇒ **El canal heredado habría contado NUEVE concesiones donde hay UNA.**
- **(b)** La única diferencia es dónde cae un salto de línea: `as published by / the Free Software
  Foundation` frente a `as published / by the Free Software Foundation`. Palabras idénticas, tamaño
  idéntico, digest distinto. ⇒ **Confirma la regla heredada de esta KB («el recuento de bytes es
  MÁS robusto que el digest») Y la supera: aquí el recuento tampoco distingue.**

## Las CUATRO causas benignas y la ÚNICA que decide

Medidas todas sobre ficheros reales de este plano. El oráculo colapsa las tres que puede probar
inocuas y **SEPARA todo lo demás para que alguien lo mire**.

| Causa de divergencia | Especímenes | Δ | ¿Concede distinto? | Oráculo |
|---|---|---|---|---|
| Línea de titularidad | 10 MIT | hasta 26 B | no | colapsa |
| Re-flujo de líneas | 2 AGPL-3.0 | **0 B** | no | colapsa |
| `http` → `https` | `canvas-lms` vs `openlibrary` | 3 B | no | colapsa |
| Apéndice presente/ausente | `tesseract` (11.358 B) vs `pdf.js` (10.174 B) | 1.184 B | no | colapsa |
| **AÑADIDO del titular** | **`openedx/edx-platform`** | **+614 B** | **SÍ** | **separa y lo imprime** |

## 🔴 El oráculo falló DOS VECES contra los ficheros reales, y las dos están arregladas

No se publican como anécdota: una de las dos habría costado una decisión de arquitectura.

- **`1075-R1` — FALSO NEGATIVO, el grave.** La primera versión cortaba todo lo que seguía a
  `END OF TERMS AND CONDITIONS`. Al correrla contra los cuatro AGPL-3.0 del plano dio **el mismo
  `grant_id` para los cuatro**, incluido `openedx/edx-platform`. Pero edx trae **+614 B
  APPENDIDOS** que dicen, literalmente, que *«any public, independently available web service
  offered over the network and communicating with edX's copyrighted works by any form of
  inter-service communication, including but not limited to Remote Procedure Call (RPC)
  interfaces, is not a work based on our copyrighted work»*, y que el *Corresponding Source* **no**
  incluye el código de los servicios que sólo la sirven. ⇒ **El normalizador borraba exactamente la
  cláusula que hace a Open edX MÁS PERMISIVO que su etiqueta `AGPL-3.0`.** Arreglado con
  `rider()`, que lo devuelve y lo imprime en el informe.
- **`1075-R2` — FALSO POSITIVO.** `^\s*(copyright|\(c\)|©)` marcaba como aviso de titularidad una
  línea de **continuación de la §4 de Apache-2.0** (`copyright notice that is included in or
  attached to the work`). Consecuencia doble: borraba texto **de la concesión** e **inventaba un
  titular** (`tesseract` «pertenecía» a *notice that is included in…*). Arreglado exigiendo que un
  aviso real lleve año o `(c)`/`©`.

⚠️ **Y una SEPARACIÓN que es correcta y benigna, resuelta por inspección, no por normalización.**
`kovidgoyal/calibre` (35.149 B) se separa de `liblouis`/`moodle` (35.147 B): la FSF **movió una
página** (`/philosophy/why-not-lgpl.html` → `/licenses/why-not-lgpl.html`), en el párrafo de
consejo final, fuera de los términos. **No se normalizan rutas de URL a propósito**: una ruta
puede apuntar a otra *versión* de licencia. ⇒ **De 2 ficheros marcados, 1 era un añadido real y 1
una mudanza de la FSF. El oráculo no decide: acota a quién hay que mirar.**

## 🥇 El tercer uso, que no es de licencias: DETECTOR DE COPIA CUANDO `fork=false`

`CUNY-AI-Lab/pdf-accessibility` sirve un `LICENSE` **byte-idéntico** al de
`ASUCICREPO/PDF_Accessibility`, con la titularidad **`Copyright (c) 2025 ASU CIC`**.

- `fork=false` en **los dos**. Creados **2024-09-13** (ASU) y **2026-03-05** (CUNY), 18 meses
  después. Pesan **112.150 KB** y **110.590 KB**.
- ⇒ **El grafo de forks de GitHub NO muestra la dependencia.** Lo único que la delata es la
  identidad byte a byte del fichero de licencia.
- ⇒ 🟢 **CONSECUENCIA COMERCIAL: quien adopta «la herramienta de CUNY» adopta la concesión de
  ASU, y los arreglos de aguas arriba NO van a llegar solos porque no hay arista de fork.**
  Decir el `owner/name` del LICENCIANTE, que no es el del repositorio.

## La otra decisión del plano: `needs_market_check()`

El **art. 4(4) del Tratado de Marrakech** hace **OPCIONAL** la comprobación de disponibilidad
comercial y obliga a **notificarla al Director General de la OMPI**. ⇒ **La portabilidad de la
tubería es un BOOLEANO PÚBLICO.** `pipeline_is_portable(["EU","JP"])` → `False`: la UE no exige la
comprobación (evaluación de la Comisión **SWD(2025) 406**, 2025-12-11) y Japón sí.

🔴 **`desconocido` NO es `no exige`.** Una jurisdicción no medida devuelve `None`, nunca `False`.
🔴 **HUECO DECLARADO: ninguna fila se leyó del registro de notificaciones del art. 4(4) de la
OMPI** — no se pudo abrir en este entorno. Por eso `source` nunca dice `primaria`.

## Qué debería hacer el pase 38 con esto

1. **Correrlo** (`python3 -I licence_identity.py`) antes de creerme.
2. **Pasarle los ficheros de licencia de los `MISS`** y de todo lo que GitHub etiquete
   `NOASSERTION`: el oráculo imprime el **AÑADIDO**, que es donde vive la concesión extra.
3. **Usar `same_file()` como detector de copia** sobre pares de repos sospechosamente gemelos.
4. **Rellenar `MARKET_CHECK`** desde el registro del art. 4(4) de la OMPI si el entorno lo permite.
5. **NO re-normalizar rutas de URL** sin medir primero si apuntan a otra versión de licencia.
