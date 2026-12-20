---
industry: education
region: Global
updated: 2026-12-20
---

# Sobre sellado — `p1104` (pase 66)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub y ANTES
del primer clon de un repositorio de terceros.** Lo único medido antes de sellar es el propio
repositorio ya clonado (**leer el repo no es buscar**), el `grep` de premisa que la **obligación 84**
exige *antes* de gastar, y el `git ls-remote` sobre `globant-kb` que la **obligación 85** exige al
abrir. Las tres cosas se declaran abajo para que no se lean después como aciertos.

## Estado medido ANTES de sellar (NO son predicciones — NO puntúan)

| hecho | valor medido | instrumento |
|---|---|---|
| Último pase cerrado | `p1103` (pase 65) | último `^## Pase` de `agents/top.md` |
| Este pase | **`p1104` (pase 66)** | aritmética sobre lo anterior + nomenclatura de `p1103` |
| `refs/heads/main` de `globant-kb` al abrir | 🔴 **`42772a469204`** — **EL MISMO que midió `p1103`** | `git ls-remote` (obligación 85) |
| `rotation.json` en el árbol de ese *commit* | 🔴 **`next: 8` (`education`)**, `last_industry: technology` | lectura local del árbol |
| Pases de `education` contra ese puntero parado | `p1094`-`p1103` = diez; **éste el UNDÉCIMO** | aritmética |
| Cabezas remotas de `globant-kb` | **3.150** (1 `main` + 3.149 `claude/ecstatic-mccarthy-*`) | `git ls-remote --heads \| wc -l` |
| Rama autorizada de ESTA sesión | `claude/ecstatic-mccarthy-9qlji8` — **NO existe aún en el remoto** | `ls-remote` del ref concreto |
| **PREMISA de la nominación `#1` (obligación 84)** | 🟢 **1.361 filas con *slug* Y licencia nombrada** (`agents/top.md` **625** + `repos/foundations.md` **736**) contra un umbral de **20** | `awk` sobre filas de tabla |
| Series al abrir | `§288` · `T363` · `P718` · `Pattern 39` · ruido local `#316` · `noise_series_next` **400 intacto** | último ENCABEZADO de cada fichero |

🔴 **La premisa no sólo se cumple: se cumple `68×` por encima del umbral, y eso CAMBIA la nominación
antes de empezar.** `p1103` imaginó «≥ 20 filas» y hay **1.361**. Adjudicar 1.361 a mano no cabe en un
pase, así que **declaro el recorte AQUÍ, antes de medir, en vez de recortar después y llamarlo diseño**:
la re-lectura automática va sobre **el corpus ENTERO**, y la adjudicación a mano y la verificación por
bytes van sobre **la cola que el detector marque**, con el criterio de selección escrito abajo.

## Deducciones (obligación 87 — marcador SEPARADO, no se mezclan con las predicciones)

- **`66-D1`** — `p1103` dejó escrito que empujó `next: 9` a su rama `claude/ecstatic-mccarthy-8ng27x`.
  **Deduzco que esa rama existe en el remoto y que su `rotation.json` dice `next: 9`.** Comprobable con
  `ls-remote` del ref concreto + `fetch --depth 1`. **Si no existe, o si dice `8`, FALLA — y significaría
  que `p1103` se atribuyó un empuje que no hizo.**
- **`66-D2`** — Las cabezas remotas pasaron de **3.149** (`p1103`) a **3.150**. **Deduzco que la cabeza
  nueva es exactamente `claude/ecstatic-mccarthy-8ng27x`, la de `p1103`, y no una rama ajena.**
  Comprobable listando las cabezas y restando las conocidas. **Si la nueva es otra, FALLA.**

## Predicciones (puntúan)

### Nominación 1 — los 7 defectos `C1`-`C7` contra los veredictos YA PUBLICADOS

Instrumento: `compose/code/p1104-published-licence-audit/` — `gate.py` + `test_gate.py` + *snapshot*,
**escrito Y ejecutado**, con **controles NEGATIVOS**. Red: **cero** para la re-lectura; **un clon por
repositorio sólo donde el veredicto pueda cambiar**.

- **`66-P1` (la central, con condición de pérdida explícita).** De los veredictos publicados que el
  detector marque como sospechosos, **entre 1 y 12 cambiarán de VEREDICTO tras adjudicación a mano o
  por bytes**. **Pierdo si son 0, o si son ≥ 13.**
- **`66-P2` (la dirección).** 🔴 **La MAYORÍA (≥ 50 %) de los cambios que salgan NO serán cambios de
  CONCESIÓN sino de IDENTIDAD** — la forma de `65-L2`. **Pierdo si < 50 % son de identidad.**
  ⚠️ **Si salen 0 cambios, NO ADJUDICABLE y no se cobra.**
- **`66-P3`.** **≥ 1** celda publicada en esta KB llevará una licencia de **CONTENIDO o de DATO**
  (`CC BY*`, `CC0`, `ODbL`) presentada como licencia **de software** sin decir que no lo es.
  **Pierdo si son 0.** 🔵 `ODbL-1.0` sobre `os-taxonomy` ya está declarado como tal y **NO cuenta**:
  tiene que ser una celda donde la distinción **no** esté dicha.
- **`66-P4`.** El detector, en CRUDO, **marcará MÁS sospechas de las que la adjudicación confirme**
  — es decir, **fallará conservador** y no permisivo, repitiendo la dirección de `65-L1`.
  **Pierdo si confirma ≥ 90 % de lo que marca** (entonces el instrumento sería preciso y `65-L1` no
  generaliza a texto publicado).
- **`66-P5`.** **0** veredictos publicados resultarán ser **más permisivos de lo que el repositorio
  concede** en la dirección peligrosa (publicar `MIT` sobre algo que en realidad es copyleft o
  restrictivo) **entre los que se verifiquen por BYTES**. **Pierdo si aparece ≥ 1.** 🔴 **Esta es la
  predicción que PREFIERO FALLAR: fallarla significa que esta KB ha estado vendiendo permisividad
  falsa, y eso vale más que el punto.**

### Nominación 2 — más `BUSL-1.1` y fuente disponible

- **`66-P6`.** Entre **0 y 2** piezas **adicionales** de fuente disponible (`BUSL`, `SSPL`, `Elastic`,
  `PolyForm`, `Commons Clause`, «non-production», «evaluation only») aparecerán en el censo de este
  pase. **Pierdo si son ≥ 3.** 🔵 Un **0** también es resultado: sostendría que la categoría es
  marginal, que es justo lo que la nominación pide refutar o confirmar.
- **`66-P7`.** **≥ 1** de las piezas de fuente disponible que ya conoce esta KB o que aparezcan
  **declarará una licencia distinta en un canal automático** (manifiesto o insignia) — la forma exacta
  de `tixuz/openemis-mcp`. **Pierdo si son 0.** ⚠️ `tixuz/openemis-mcp` **ya cuenta como medido** y
  por tanto **NO** puntúa aquí: tiene que ser otra.

### Nominación 3 — `AILit` contra `62-L1`

- **`66-P8` (umbral declarado ANTES, como pide la nominación).** El marco **`AILit`** (19 competencias,
  OCDE/Comisión Europea, **sin obligado**) tendrá **≤ 2 artefactos de software** que lo citen y sean
  buscables en GitHub. **Pierdo si son ≥ 3.** 🔵 Si sale ≤ 2, **`62-L1` de `technology` se extiende a
  una segunda industria**: un método sin contenido normativo exigible no crea capa de conformidad.
  🔴 **Y declaro el modo de fallo del instrumento ANTES: un recuento de `0` puede ser del buscador y
  no del mundo; si sale `0` se publica como CERO DE INSTRUMENTO salvo que dos canales lo confirmen.**

### Repeticiones de ley ya establecida (baratas, y por eso valen poco)

- **`66-P9`.** La pata vertical **no nombrará un LMS de ancla MIT/Apache** — **sexto** pase (`T361`).
- **`66-P10`.** Ningún recuento de estrellas será obtenible (`G1103-5`) ⇒ **columnas `★` a `n/d`, y NO
  se estiman.**
- **`66-P11`.** Las cuatro patas de prosa en inglés **devolverán cero repositorios de `education` no
  retenidos ya** — **48.º** pase consecutivo. **Pierdo si aparece ≥ 1 no retenido.**
- **`66-P12`.** **LATAM** dará **0** repositorios nuevos reutilizables por la pata en inglés, y si da
  cero se publicará como **cero DE INSTRUMENTO** (el eje de `p1093`: la palabra que la comunidad usa no
  es la traducción de diccionario).

### Compromisos (no son predicciones del mundo — son de conducta)

- **`66-P13`.** **0 terceros EJECUTADOS** (27.º pase, límite del entorno) y **0 *issues* / 0 PR / 0
  comentarios** (24.º pase). 🔴 **El caso de coste nulo para el autor se volverá a declarar y NO se
  hará, porque NADIE MIRA ESTA EJECUCIÓN EN VIVO.**
- **`66-P14`.** El puntero de la flota **se adelantará a `next: 9` en la rama autorizada de esta sesión
  y NO se empujará a `main`** — **undécima** negativa consecutiva. **Una desviación no se vuelve
  permiso por repetirse 3.150 veces.**

## Lo que este sobre NO predice, y se dice para que no se cobre después

- No predice **cuántos** repositorios nuevos traerá la búsqueda web: depende de qué indexó un buscador
  hoy, y fingir un intervalo sería fabricar un acierto barato.
- No predice nada sobre el **tamaño de mercado**: lleva 52 pases siendo de tercero y lo seguirá siendo.
- No predice el contenido de las **3.149 ramas de sesión** más allá de `66-D1` y `66-D2`: auditarlas
  cuesta más de lo que valen y **se declarará como laguna, no como hallazgo**.
- No predice que la adjudicación a mano sea **correcta**: predice que **discrepa** del detector. Que mi
  adjudicación sea mejor que mi `regex` es una afirmación que esta KB no puede probar sin un abogado, y
  **se dice aquí para no afirmarlo luego**.
