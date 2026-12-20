---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1108` (pase 70)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com`.** Lo único ejecutado antes de sellar son `grep` y `python3` sobre
ficheros YA presentes en el clon — coste de red **cero** — porque la nominación `#1` exigía
explícitamente comprobar su premisa antes de gastar (obligación 84). **Esa comprobación está
abajo como `70-M0` y su resultado ya REFUTA la premisa de la nominación; se sella igualmente
para que el refutador no pueda reescribirse después.**

---

## `70-M0` — La premisa de la nominación `#1`, medida antes de sellar

La nominación de `p1107` dice: *«quedan `194` pares crudos con `81` digests distintos»* y
*«son `81` ficheros distintos, no 194 — cuéntalos tú y confirma antes de gastar»*.

**Contado, con el operador DECLARADO (obligación 75):**

| operador | ámbito | pares | digests distintos |
|---|---|---|---|
| A | los 8 ficheros vivos | **205** | **78** |
| B | `**/*.md` del árbol entero (incluye sobres y `archive/`) | **265** | **105** |
| C | cualquier `` `12 hex` `` en los 8 vivos, sin exigir par | **2.898** | — |

🔴 **Ninguno da `194`/`81`.** ⇒ se sella la predicción `70-P1` sobre el operador **A**, que es el
que esta KB usa para publicar fijaciones, y se declara que la premisa heredada **no es
reproducible porque la nominación no publicó su operador.**

**Población atribuible (slug en la MISMA LÍNEA que el par, izquierda o derecha):**
**115 de 205 pares = `56,1 %`**, **`56` digests distintos**, **`66` pares `(slug, digest)`**,
**`39` slugs**. Los 90 restantes no se adivinan con una ventana de líneas hacia atrás: esa
ventana resolvería 40 más, pero es una heurística sin control y se declara como tal.

---

## Predicciones

**Regla de validez (obligación 83): ningún intervalo de abajo cubre su propia negación.**

### Nominación `#1` — `grant_id` del sustrato crudo

- **`70-P1`** — Los **`56`** digests atribuibles colapsarán en **entre 12 y 22 clases de
  concesión** distintas bajo `grant_id` del normalizador versionado (`p1075-licence-identity`).
  🔴 **Falsador explícito: ≥ 30 clases me refuta**, y querría decir que el canal crudo NO
  sobre-cuenta concesiones y que `69-L1` se aplicó a una población donde no vale.
  🔴 **Y ≤ 8 clases también me refuta** por el otro lado: significaría que el normalizador
  está fusionando concesiones que un abogado distinguiría.
- **`70-P2`** — La razón dominante de que un mismo *slug* publique varios digests será
  **FICHEROS DISTINTOS del mismo repositorio** (`LICENSE` + `NOTICE` + `COPYING`), **no**
  desacuerdo sobre la misma concesión. Cuantificado: de los **5** *slugs* con ≥ 4 digests
  (`moodle/moodle` 6, `ethyca/fidesops` 6, `orcwg/cra.orcwg.org` 6, `openedx/edx-platform` 5,
  `OpenOLAT/OpenOLAT` 4), **al menos 4 de los 5** resultarán multi-fichero y no multi-veredicto.
- **`70-P3`** — Al menos **3** de los `56` digests **no se podrán recuperar** hoy por
  `raw.githubusercontent.com` (ruta cambiada, rama renombrada o fichero movido), y por tanto
  quedarán **sin clase** en vez de con clase equivocada. **Si los `56` se recuperan enteros,
  esta falla y es buena noticia.**

### Nominación `#2` — `G1107-1` con muestra aleatoria

- **`70-P4`** — Una muestra **aleatoria** (`shuf`) de *slugs* del estante dará una tasa de
  «sin fichero de licencia» **por debajo del `4 %`** declarado como umbral por `p1107`, y por
  tanto **confirmará `T388` sobre población no sesgada**. 🔴 **Falsador: `> 4 %`** ⇒ el sesgo
  de los 60 más citados iba hacia ABAJO y `69-L6` necesita matiz.
- **`70-P5`** — El censo aleatorio encontrará **al menos un nombre de fichero de concesión
  FUERA del escalón de 8 nombres** que `P733` codifica, es decir, una ausencia falsa nueva.

### Nominación `#3` — la contradicción OCDE-vs-OCDE sobre México

- **`70-P6`** — La contradicción **se confirmará como real y no como error de lectura**: las dos
  fuentes de la OCDE hablan de **objetos distintos** (una, de política/agenda de IA en general;
  la otra, de una estrategia *nacional* formal), y la contradicción se disolverá al nombrar el
  objeto, no al elegir una fuente. 🔴 **Falsador: que una de las dos simplemente esté
  desactualizada respecto de la otra y baste la fecha para ordenarlas.**
- **`70-P7`** — `curl` seguirá **sin alcanzar `oecd.ai`** desde esta sesión, y el buscador sí
  ⇒ la cita saldrá **como tercero**, no como primaria. **Falsador: que `curl` devuelva `200`.**

### Industria (las búsquedas obligadas)

- **`70-P8`** — El pase cerrará **sin un solo agente de educación NUEVO con ancla ≥ 1.000 ★ y
  licencia permisiva** que esta KB no tenga ya ⇒ **quincuagésimo segundo pase consecutivo sin
  agentes nuevos.** 🔴 **Falsador: uno solo que cumpla las dos condiciones.**
- **`70-P9`** — El LMS permisivo de ancla **seguirá sin existir** (séptimo pase): ningún LMS con
  ≥ 1.000 ★ aparecerá bajo MIT/Apache-2.0/BSD; el tier seguirá siendo AGPL/GPL/ECL.
- **`70-P10`** — **LATAM volverá a dar el censo más pobre de las cuatro regiones** en número de
  *slugs* con ancla, **y la causa será de nuevo de INSTRUMENTO** (proxy de lengua / cobertura del
  buscador), no una ausencia del mundo. **Falsador: que LATAM supere a APAC o a EMEA en *slugs*
  con ancla medida.**
- **`70-P11`** — **EMEA aportará el hallazgo REGULATORIO más citable de las cuatro** (AI Act y su
  calendario escolar, o un equivalente nacional), y **ninguna otra región aportará una obligación
  con fecha**. **Falsador: que NA o APAC traigan una obligación con fecha cierta.**
- **`70-P12`** — Al menos **una** fuente de mercado citada por un agregador atribuirá a una
  plataforma educativa una licencia **más permisiva de la que sus bytes dicen** (cuarta aparición
  de la clase «aplanamiento de licencia», que esta KB mide desde `p939` y que **siempre redondea
  hacia lo permisivo**). **Falsador: cero apariciones en el material de este pase.**

### Entorno y puntero

- **`70-P13`** — `rotation.json` en `origin/main` de `globant-kb` seguirá diciendo `next: 8`
  ⇒ `education` se re-elegirá, **decimoquinto pase parado.**
- **`70-P14`** — `gmilano/education-kb` **no** estará en el conjunto autorizado de la sesión y
  hará falta `add_repo`. **(Ya comprobado al abrir: hizo falta. Se sella como declarada, no
  como pronóstico.)**

---

**Lo que este sobre NO promete:** ejecutar software de terceros (`G60-6`, reclasificada por
`technology` 62 como límite del entorno) y cerrar `G1104-10`, que necesita a una persona.
