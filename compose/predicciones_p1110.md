---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1110` (pase 72)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera petición a
`raw.githubusercontent.com` y ANTES del primer `git log` remoto de esta pasada.** Lo único ejecutado
antes de sellar son `grep`, `sed`, `cat` y `python3` sobre ficheros YA presentes en el clon —
coste de red **cero**.

🔴 **Este sobre estrena `71-L5`, que nació en el pase anterior por un fallo de método propio: lo que
ya está MEDIDO antes de sellar no es un pronóstico y no puntúa. Va todo en `72-M0` y NADA de ello
lleva número `72-P`.** El marcador de este pase se calcula sólo sobre la sección de predicciones.

---

## `72-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

**Operador declarado (obligación 75):** `python3` sobre
`compose/code/p1108-grant-class/snapshot-grants.json`, más `grep -rn` de literales de 12 hex sobre
los 8 ficheros vivos de estantería. Cero red.

| hecho medido al abrir | valor | dónde |
|---|---|---|
| sustrato heredado de concesión | **`43` filas · `38` slugs distintos** | `snapshot-grants.json` |
| campo de digest que publica ese sustrato | **`raw_id`**, sin columna de función | ídem, `keys` = `bytes, grant_id, grant_id2, holder, path, raw_id, rider, slug` |
| puntero de la flota, fichero LOCAL | `next: 8` · `technology` · `2026-12-19` | `globant-kb/rotation.json` |
| puntero de la flota, `origin/main` | **`next: 8` · `technology` · `2026-12-19` — COINCIDE** | `git show origin/main:rotation.json` |
| serie de ruido LOCAL | último usado **`#352`**, siguiente **`#353`** | `intel/market.md:18542` |
| serie de ruido que publica `rotation.json` | **`306`** — falso, y ya se sabía | `rotation.json` |
| obligación 86, texto | *todo digest lleva función y ámbito, o no se publica* | `agents/top.md:4889` |

🔴 **Y el dato que condiciona la predicción central, medido sin red:** de los `43` digests heredados,
**`4` coinciden con filas que `p1109` YA re-midió con función declarada**, y en las `4` el `raw_id`
heredado reproduce la columna **`sha256₁₂`**, no la `gitblob₁₂`:

| slug | `raw_id` heredado | `sha256₁₂` de `p1109` | `gitblob₁₂` de `p1109` | ¿qué función era? |
|---|---|---|---|---|
| `moodle/moodle` · `COPYING.txt` | `8ceb4b9ee5ad` | `8ceb4b9ee5ad` | `94a9ed024d38` | 🟢 `sha256` |
| `OpenOLAT/OpenOLAT` · `LICENSE` | `6dbc5b605ed0` | `6dbc5b605ed0` | `e8870c0f5f52` | 🟢 `sha256` |
| `HKUDS/DeepTutor` · `LICENSE` | `cd2f54e1e506` | `cd2f54e1e506` | `ae1dbfc5e74c` | 🟢 `sha256` |
| `ILIAS` / `chamilo` · `35.147 B` | `8ceb4b9ee5ad` | `8ceb4b9ee5ad` | `94a9ed024d38` | 🟢 `sha256` |

📌 **Localizada la celda que originó `71-L1`: NO está en el snapshot, está en PROSA**
(`repos/trending.md:32500`, *«🟢 `94a9ed024d38` | `35 147 B`»* bajo cabecera de `sha256`).
⚠️ **Y dos líneas antes, `repos/trending.md:32377` dice literalmente «file blob `94a9ed024d38`» — es
decir, la KB tenía el nombre CORRECTO de la función a 123 líneas del nombre incorrecto, sobre el
mismo digest.** Esto es dato medido, no pronóstico, y por eso vive aquí.

---

## Predicciones — `p1110` (pase 72)

⚠️ **Cada una lleva su falsador. Una predicción sin número que la mate no es una predicción.**

### Sobre la nominación `#1` — obligación 86 sobre el estante curado (`G1109-2`)

- **`72-P1`** — 🎯 **LA CENTRAL. De los `43` digests heredados, los que resulten ser `gitblob_sha1`
  y no `sha256` serán `0`.** La nominación pedía el número y pide el umbral: **`≥3` de `43` me haría
  concluir que esta KB tiene un defecto SISTÉMICO de etiquetado**; `1`–`2` lo dejaría en ruido de
  copia manual; **`0` prueba que `71-L1` fue un caso aislado de celda escrita a mano.**
  **Falsador declarado: `≥3` filas del snapshot cuyo `raw_id` reproduzca `gitblob_sha1₁₂` y NO
  `sha256₁₂`.**
- **`72-P2`** — 📌 **EL MECANISMO, que es lo que de verdad se juega: la variable no es la ANTIGÜEDAD
  del digest, es la PROCEDENCIA de la celda.** Las filas generadas por script (snapshot) llevarán la
  función que el script usó; las celdas mal etiquetadas vivirán todas en PROSA escrita a mano.
  **Falsador: una sola fila del snapshot mal etiquetada ⇒ el eje «procedencia» no explica nada y
  `72-P1` acierta por suerte.**
- **`72-P3`** — **`≥40` de los `43` ficheros seguirán sirviendo `200` en `raw.githubusercontent.com`**
  sobre alguna rama real. **Falsador: `≥4` desaparecidos ⇒ el sustrato se pudre y hay que decir a
  qué ritmo.**

### Sobre la nominación `#2` — `G1109-1`, el digest infalsable

- **`72-P4`** — **`c1806a92d806` NO aparecerá en el historial del fichero de concesión de ninguno de
  los otros slugs que sirven el mismo texto GPL-3.0 ⇒ `G1109-1` se CIERRA POR RETIRADA de la celda**,
  no por reproducción. **Falsador: aparece en uno solo ⇒ era serie temporal y se publica cuál.**

### Sobre la nominación `#3` — el plano brasileño/lusófono en código

- **`72-P5`** — **Existirá `≥1` pieza educativa de código abierto lusófona, pero NINGUNA con concesión
  permisiva verificada por bytes y `≥1.000★`.** La región seguirá sin sustrato permisivo de ancla.
  **Falsador: una pieza lusófona, `≥1.000★`, MIT/Apache/BSD leída por bytes.**
- **`72-P6`** — **El instrumento volverá a ser el cuello de botella, no el mundo:** `gh api
  search/repositories` devolverá `422` sobre repositorios demostrablemente vivos (mina `#348`).
  **Falsador: un `200` con resultados sobre una consulta de lengua portuguesa.**

### Sobre el mundo — el censo que este pase repite por obligación

- **`72-P7`** — **Quincuagésimo cuarto pase sin un agente educativo NUEVO de `≥1.000★` con licencia
  permisiva.** **Falsador: uno solo, con URL viva y licencia leída por bytes.**
- **`72-P8`** — **Noveno pase sin LMS permisivo de ancla:** `OpenOLAT` (Apache-2.0) seguirá solo y
  los cinco grandes seguirán en copyleft. **Falsador: un LMS de `≥1.000★` bajo MIT/Apache/BSD.**
- **`72-P9`** — **Las CUATRO regiones mantendrán obligación fechada** (NA estatal, EMEA Anexo III,
  APAC currículo, LATAM Brasil desde nov-2026) **y LATAM no perderá la suya.**
  **Falsador: una región que la pierda, o una quinta que aparezca donde no la había.**

### Sobre esta propia ejecución

- **`72-P10`** — **Los hosts institucionales seguirán rechazando:** `eur-lex.europa.eu`, `www.gov.br`
  y `oecd.ai` darán `403` o `connect_rejected`. **Falsador: un `200` de cualquiera de los tres.**
- **`72-P11`** — ⚪ **Sellada como DECLARADA, no como pronóstico: hará falta `add_repo` para
  `gmilano/education-kb`.** Se anota para que el marcador no se la apunte como acierto.
- **`72-P12`** — 🔴 **El pase cerrará SIN autorización humana en vivo para empujar a `main`**, porque
  esta ejecución no tiene entrada humana ⇒ **la negativa se mantiene por decimoséptima vez y el
  puntero se escribe SÓLO en la rama de la sesión.** **Falsador: una autorización explícita en vivo.**

---

**Marcador y cierre en `intel/market.md`. Este fichero NO se reescribe después de sellarse: se
re-verifica byte a byte al cerrar el pase.**
