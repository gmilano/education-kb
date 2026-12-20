# `p1095` — Portabilidad frente a recuento de *hosts* (pase 57)

## Qué mide

**No mide el sustrato: mide LA PREGUNTA.** El eje de federación de `p1091`–`p1094`
cuenta literales de *host* y emite `INSTITUTION` en cuanto hay uno. Un encargo
pregunta otra cosa: **¿tengo que CAMBIAR ese literal para apuntar a un cliente
nuevo?** Para **7 de 12** filas LATAM no es la misma pregunta.

## Por qué hizo falta

La nominación `#1` de `p1094` mandó re-medir `55-L5` («el 83 % del sustrato LATAM
es campus-cableado») con el eje reparado. Se hizo: 12 de 12 clonados, y las
reparaciones retiraron **14 de 37 literales (37,8 %)**.

🔴 **Voltearon CERO veredictos, y la cifra se reprodujo exacta: `10/12 = 83,3 %`.**

Causa: `clone_axis(n, itc)` emite `PLATFORM_PURE` **sólo** en `n == 0`. Es un
**UMBRAL**, no un recuento, y las reparaciones son **monótonas decrecientes**.
⇒ Bajar de `13 → 5` es estructuralmente invisible para el veredicto.
📌 **Un instrumento cuyo sesgo no puede alcanzar el veredicto reproduce la cifra
vieja exactamente, y la reproduce SIN VALIDARLA.** (`57-L1` / `T306`.)

## Resultado

| población | `CAMPUS_WIRED` | otras clases | cifra |
|---|---|---|---|
| LATAM (12, de `p1093`) | **5** | `NATIONAL_ENDPOINT` 2 · `AUTHOR_API` 2 · `NO_HOST` 2 · `VENDOR_TOOLING` 1 | **41,7 %** frente al 83,3 % publicado |
| Francia (5, de este pase) | 2 (**1** descontado el residual `G1095-2`) | `NATIONAL_ENDPOINT` 1 · `AUTHOR_API` 1 · `NO_HOST` 1 | 40 % / **20 %** |

## Defectos PROPIOS conservados

- **`D-propio-1`** — un aserto que no podía fallar (`_raises(...) if False else True`),
  verde en el primer arranque. **Falla permisivo.**
- **`D-propio-2`** — el clasificador, calibrado sobre LATAM, emitió `CAMPUS_WIRED`
  para **4 de 5** filas francesas sobre `nodejs.org`, `127.0.0.1`, `api.github.com`,
  `demo.example` y `XXXX.index-education.net`. **`56-L2` sobre mi propio instrumento.**
  Reparado en `D5`, conservado en `H1`–`H19`.
- **`D-propio-3`** — cazado por el aserto `H15` **en rojo**: la regla «el *host* del
  autor se llama como el repo» es ruinosa para `fcefyn.aulavirtual.unc.edu.ar`,
  porque **un conector se llama como la institución a la que conecta**. La regla
  cede ante un marcador académico.

## Defecto AJENO conservado

- **`D1`/`D2` (asertos)** — `R3` de `p1094` **descarta `fcefyn.aulavirtual.unc.edu.ar`**,
  el aula virtual real de la UNC cableada en `src/fcefyn_mcp/client.py:36`, porque
  `aulavirtual` entró en la lista de raíces de documentación en español.
  🔴 **`p1094` escribió que sus tres reparaciones «fallan PERMISIVO»; `R3` falla
  RESTRICTIVO.** (`57-L3` / `T308`.)

## Cómo se corre

```sh
python3 -I test_gate.py        # 55 asertos; 0 rojos exigido
```

`snapshot.p1095.json` guarda **los literales crudos** que alimentaron cada
veredicto — obligación 79, abierta por `G1094-2` y pagada aquí: un segundo
instrumento puede re-clasificar las 17 filas **sin volver a clonar**.

## Clase de calibración (obligación 78)

Calibrado sobre **conectores MCP de educación, LATAM y Francia**, de 1 a 96
ficheros. **Fuera de dominio**: aplicaciones web empaquetadas — sigue vigente
`axis_applicable()` de `p1094` (`>25` literales o `>400` ficheros).
