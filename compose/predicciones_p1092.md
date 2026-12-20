---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1092` (pase 54)

**SELLADO ANTES de la primera búsqueda web y ANTES de la primera medida de código del objeto
de estudio.** Lo medido antes de sellar es: (a) las CONVENCIONES de esta KB, (b) el PUNTERO de
rotación, y (c) los `README` de los **tres repositorios YA MEDIDOS** que exige la prueba de no
degeneración de la nominación `#3`. Ninguno de los tres es el objeto de estudio de este pase.

**Reglas de sellado heredadas y acatadas:**
- `p1088`: la **DIRECCIÓN** sólo se sella cuando hay medida previa que la sostenga; la
  **MAGNITUD** se sella a ciegas.
- `p1089` (nominación `#3`): toda predicción «habrá ≥N clases y ninguna dominante» fija la
  **GRANULARIDAD** aquí o se cumple sola.
- `p1090` (nominación `#3`): toda predicción sobre la clase dominante declara, **por clase, el
  SUJETO** al que se atribuye.
- `p1091` / `53-L2` (obligación 76): el sujeto se adjudica **POR ACIERTO, no por clase**.
- `p1091` (nominación `#3`, **NUEVA y que este sobre estrena**): **toda predicción que NORMALICE
  una magnitud debe demostrar, EN EL SOBRE, que su normalización separa ≥2 casos YA MEDIDOS en el
  orden esperado.** Se cumple abajo, **y se cumple EN ROJO PARCIAL**.

## Tarea central: convertir `53-L1` en PRONÓSTICO (nominación `#1`)

`p1091` midió el eje de federación **clonando**. Si el eje se lee del `README`, el paso de clonado
de `P667` sobra. Este pase **predice el eje de 3 filas Canvas NO clonadas leyendo SÓLO el `README`**
y luego ejecuta `compose/code/p1091-federation-axis/gate.py` sobre el clon.

### Regla `R` (normalización declarada ANTES de aplicarla al objeto de estudio)

Leyendo **únicamente** el `README`:
- **INSTITUTION** — nombra una institución/campus concreto como destino del despliegue y el *host*
  no se presenta como parámetro genérico primario.
- **PLATFORM_SEEDED** — nombra ≥1 *host* real concreto como defecto/ejemplo, pero configurable.
- **PLATFORM_PURE** — el *host* es sólo parámetro de ejecución, sin instancia nombrada.

### Prueba de NO DEGENERACIÓN sobre los 3 casos YA MEDIDOS por `p1091` — **2 de 3, Y EL FALLO SE DECLARA AQUÍ**

| repo ya medido | eje MEDIDO por clon (`p1091`) | eje que da `R` sobre su `README` | ¿separa? |
|---|---|---|---|
| `zs-andy/lms-cli` | `PLATFORM_PURE` | `PLATFORM_PURE` (0 *hosts* reales: `your-school-lms-url`, `uni.edu`, `canvas.uni.edu` son marcadores) | ✅ |
| `nialvape/utn-mcp` | `INSTITUTION` | `INSTITUTION` (38 menciones `UTN`, `campus.utn.edu.ar`, `UTN_SSO_HOST`) | ✅ |
| `smlfg/ilias-cli` | `PLATFORM_SEEDED` | **`PLATFORM_PURE`** (0 *hosts* reales en el `README`; sólo `ILIAS_CLI_BASE_URL`) | 🔴 **NO** |

🔴 **La normalización `R` es CIEGA a `PLATFORM_SEEDED` POR CONSTRUCCIÓN, y se sella sabiéndolo:**
las 3 semillas de `ilias-cli` viven en `config.toml`, **no en el `README`**. Un fichero de
configuración no es prosa. ⇒ **`R` discrimina el eje `INSTITUTION` / `no-INSTITUTION`; NO
discrimina `SEEDED` de `PURE`.** Sin la regla de la nominación `#3` esto se habría descubierto
*después* de medir y se habría contado como hallazgo; declarado aquí, es una **limitación conocida
del instrumento**, que es cosa distinta.

## Predicciones

- **`54-P1` (central, dirección sostenida por la calibración de arriba; sujeto POR ACIERTO).**
  `R` sobre el `README` dará: **`boyuchengz/canvas-mcp` → `PLATFORM_PURE`** (sujeto: PLATAFORMA);
  **`SonAIengine/ku-portal-mcp` → `INSTITUTION`** (sujeto: INSTITUCIÓN, la Universidad de Corea);
  **`akshsgaur/CMUCanvasMCPSErver` → `INSTITUTION`** (sujeto: INSTITUCIÓN, Carnegie Mellon).
- **`54-P2` (magnitud, a ciegas).** Coincidencia `README`-sólo contra la puerta sobre clon:
  **≥2 de 3**.
- **`54-P3` (dirección del error, sostenida por la calibración — ES LA PREDICCIÓN QUE MÁS PAGA).**
  Si hay desacuerdo, la dirección será **`README` llamando `PLATFORM_PURE` a algo que la puerta
  llama `PLATFORM_SEEDED`**, nunca al revés, y nunca un error en el eje `INSTITUTION`.
  **Un desacuerdo en `INSTITUTION` REFUTA `R` por completo.**
- **`54-P4`.** **≥1 de los 3 repositorios no declara licencia** (tasa base del estrato: 6 de 15 =
  40 %, medida por `p1091`), y la ausencia se adjudicará **por los bytes del clon**, no por la API.
- **`54-P5` (`G1091-3`, censo CJK — operador y contaminación declarados ANTES de contar,
  obligación 75).** Operador: `gh api -X GET search/repositories -f q='<término>'`, **sin
  cualificadores**. Contaminación esperada en los 100 primeros: **≥50 %** para cualquier término
  CJK, por homografía de producto. **Si no cabe en presupuesto, se RETIRA declarada, no se
  re-lista** (mandato explícito de la nominación `#2`).
- **`54-P6` (dirección con 47 pases de respaldo).** Las 4 patas de prosa inglesa devolverán
  **0 repositorios de educación no sostenidos ya por esta KB** — 48.º pase consecutivo.
- **`54-P7`.** `noise_series_next` queda en **400**, SIN TOCAR.
- **`54-P8`.** La puerta de este pase cazará **≥1 defecto de mi propio instrumento** antes de
  escribir ningún fichero de contenido.
- **`54-P9` (puntero, ya MEDIDO al abrir y por eso NO se cuenta como acierto).** `origin/main`
  está en `3405430` con `next: 8` ⇒ **`education` por QUINTA vez consecutiva, que es exactamente
  lo que `53-P11` selló.** **Lo que SÍ se predice:** si nadie cambia la política de rama ni
  adelanta `main` a mano, **el disparo siguiente repetirá `education` por SEXTA vez.**
- **`54-P10`.** El censo de ramas del remoto dará **>1.000 ramas `claude/*`**, lo que convierte el
  problema del puntero de «declaración» en **cifra**.
