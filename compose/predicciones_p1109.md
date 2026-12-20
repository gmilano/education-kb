---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1109` (pase 71)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera petición a
`raw.githubusercontent.com` y ANTES del primer clon de esta pasada.** Lo único ejecutado antes de
sellar son `grep`, `sed` y `python3` sobre ficheros YA presentes en el clon de `education-kb` —
coste de red **cero**. La nominación `#1` de `p1108` exige comprobar su premisa antes de gastar
(obligación 84); esa comprobación está abajo como `71-M0`, **ya REFUTA parcialmente la premisa de
la nominación, y se sella igualmente para que el refutador no pueda reescribirse después.**

---

## `71-M0` — La premisa de la nominación `#1`, medida antes de sellar

La nominación de `p1108` dice: *«di cuántos de los **6** digests publicados de `moodle/moodle`
aparecen en su propio historial»*, para cerrar o matar `70-L4` (*los 28 digests irrecuperables son
**serie temporal**, no inventario*).

**Censo hecho con el operador DECLARADO (obligación 75): tokens de 12 hex en la MISMA LÍNEA que la
cadena literal `moodle/moodle`, sobre los 8 ficheros vivos de estantería.**

| # | digest | cómo lo publica esta KB | ¿es digest de CONTENIDO CRUDO? |
|---|---|---|---|
| 1 | `8ceb4b9ee5ad` | `COPYING.txt` · `35.147 B` · idéntico en `main`, `master` y `MOODLE_405_STABLE` (`repos/foundations.md:2571`) | 🟢 **sí** |
| 2 | `0366f6619935` | **«colapsado `34.281`»** (`repos/foundations.md:3392`) | 🔴 **NO — es NORMALIZADO, y lo dice en la propia celda** |
| 3 | `94a9ed024d38` | `35 147 B`, compartido con `chamilo` e `ILIAS` (`repos/trending.md:32445`) | 🟡 declarado crudo |
| 4 | `c53a65c2fd56` | `35.146`/`35.147`, compartido con `openemr` y dos de `openfn` (`repos/trending.md:14207`) | 🟡 declarado crudo |
| 5 | `c1806a92d806` | `35.147 B` (`verticals/solutions.md:1770`) | 🟡 declarado crudo |
| 6 | `59602efb3508` | **`grant_id2`**, normalizador de 7 ejes de `p1108` (`repos/foundations.md:4846`) | 🔴 **NO — es NORMALIZADO por construcción** |

📌 **La premisa «6 digests publicados» REPRODUCE EN RECUENTO (son 6) pero NO EN TIPO: `2 de los 6`
son digests de NORMALIZADOR declarados como tales en su propia celda, no de fichero.** Un historial
de `git` no puede contenerlos ni aunque `70-L4` fuera cierta: no son hashes de ningún fichero que
`git` haya guardado nunca. **La población comprobable real es `4`, no `6`.**

🔴 **Y el dato que ya hace sospechar del eje entero, visible sin red:** los digests `3`, `4` y `5`
son DISTINTOS entre sí y los tres se publican sobre **la misma longitud, `35.147 B`**. Una serie
temporal cambia el CONTENIDO; cambiar el contenido de un texto legal sin mover ni un byte de
longitud, tres veces, no es el escenario simple.

---

## Predicciones — `p1109` (pase 71)

⚠️ **Cada una lleva su falsador. Una predicción sin número que la mate no es una predicción.**

### Sobre la nominación `#1` — `70-L4`, serie temporal frente a operador

- **`71-P1`** — 🔴 **`70-L4` queda REFUTADA sobre `moodle/moodle`: de los `4` digests crudos
  comprobables, aparecerán en el historial de su fichero de concesión **`≤1`** (y el que aparezca
  será `8ceb4b9ee5ad`).**
  **Falsador declarado: si aparecen `≥3` de los `4`, `70-L4` queda PROBADA sobre el caso más citado
  de esta KB y esta predicción es un fallo limpio.** (La nominación pedía el umbral «≥4 de 6»; se
  recoge y se baja a la población comprobable: **≥3 de 4**.)
- **`71-P2`** — **El historial de `COPYING.txt` de `moodle/moodle` tendrá `≤3` digests de contenido
  DISTINTOS en toda su vida**, porque el texto de la GPL-3.0 está congelado desde 2007 y lo único
  que puede moverse es la coletilla de dirección de la FSF.
  **Falsador: `≥6` digests distintos en el historial ⇒ el fichero sí es una serie temporal rica y
  `71-P1` pierde su mecanismo.**
- **`71-P3`** — 📌 **La causa de la divergencia será el OPERADOR, no el TIEMPO: al menos `2` de los
  `3` digests «crudos» de `35.147 B` NO serán reproducibles por `sha256` del fichero servido hoy,
  y el fichero servido hoy reproducirá `8ceb4b9ee5ad` EXACTO.**
  **Falsador: si el fichero de hoy NO da `8ceb4b9ee5ad`, la referencia canónica de esta KB está
  podrida y el hallazgo es otro.**

### Sobre la nominación `#2` — el control de la ventana de atribución

- **`71-P4`** — **La ventana hacia atrás, medida contra los `115` ya atribuidos con el slug oculto,
  acertará **por debajo del `90 %`** que la propia nominación puso como listón ⇒ la laguna se
  cierra como NO PAGADERA por heurística.**
  **Falsador: `>90 %` de acierto ⇒ se aplica a los 90 y se dice.**

### Sobre la nominación `#3` — `G1108-5`, la fecha de alto riesgo

- **`71-P5`** — **`G1108-5` NO se cierra con fuente primaria desde esta sesión.** Se obtendrá
  material de buscador que apunte a **2 de agosto de 2026** como la fecha ya VIGENTE para los
  sistemas de alto riesgo del Anexo III (educación incluida), con el tramo de 2027 aplicando sólo a
  los sistemas ya en el mercado ⇒ **la «disputa 2026 vs 2027» resultará ser DOS REGLAS DISTINTAS
  sobre DOS POBLACIONES, no una contradicción de fecha.**
  **Falsador: una sola fecha gobernando ambas poblaciones ⇒ la disputa era real y sigue abierta.**
- **`71-P6`** — **`curl` recibirá `connect_rejected` o `403` de `eur-lex.europa.eu`**, repitiendo lo
  medido en `70-P7` sobre `oecd.ai`. **Falsador: un `200`.**

### Sobre el mundo — el censo que este pase repite por obligación

- **`71-P7`** — **Quincuagésimo tercer pase sin un agente educativo NUEVO de `≥1.000★` con licencia
  permisiva.** **Falsador: uno solo, con URL viva y licencia leída por bytes.**
- **`71-P8`** — **Octavo pase sin LMS permisivo de ancla:** `OpenOLAT` (Apache-2.0) seguirá siendo
  el único, y los grandes (`moodle`, `canvas-lms`, `ILIAS`, `chamilo`, `edx-platform`) seguirán
  todos en copyleft. **Falsador: un LMS de `≥1.000★` bajo MIT/Apache/BSD.**
- **`71-P9`** — **LATAM volverá a ser el censo más pobre por INSTRUMENTO, no por mundo**, y seguirá
  sin obligación fechada confirmada (`G1108-4`, Ley General de IA de México).
  **Falsador: una norma mexicana, brasileña o chilena con fecha en el Diario Oficial.**
- **`71-P10`** — **Las tres regiones con obligación fechada que midió `p1108` (NA, EMEA, APAC)
  seguirán teniéndola, y NA sumará al menos un estado más** a Illinois y Ohio.
  **Falsador: ninguna incorporación nueva en NA.**

### Sobre esta propia ejecución

- **`71-P11`** — **`rotation.json` seguirá en `next: 8`** y `origin/main` de `globant-kb` dirá lo
  mismo ⇒ `education` se re-elige por decimosexta vez. **Falsador: `next: 9`.**
- **`71-P12`** — ⚪ **Sellada como DECLARADA, no como pronóstico: hará falta `add_repo` para
  `gmilano/education-kb`.** Ya ocurrió al abrir este pase; se anota para que el marcador no se la
  apunte como acierto.
- **`71-P13`** — **La serie de ruido LOCAL que `rotation.json` publica para `education` (`306`) será
  FALSA**: el valor real medido en la KB es `#345` usado, siguiente `#346`.
  **Falsador: que `306` reproduzca contra la KB.**

---

**Marcador y cierre en `intel/market.md`. Este fichero NO se reescribe después de sellarse: se
re-verifica byte a byte al cerrar el pase.**
