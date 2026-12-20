---
industry: education
region: Global
updated: 2026-12-20
---

# Sobre sellado — `p1105` (pase 67)

🔴 **ESTE SOBRE NO CUMPLE LA GARANTÍA HABITUAL, Y SE DICE EN LA PRIMERA LÍNEA EN VEZ DE
ESCONDERLO.** La convención de esta KB es sellar **antes de la primera búsqueda web**. En este pase
**una (1) búsqueda web se ejecutó ANTES de medir que la convención existía** — el disparo programado
manda buscar y la convención sólo vive dentro del repositorio, de modo que se leyó después de gastar.
**No se sella un sobre retroactivo y no se finge la garantía:** el contenido de esa búsqueda se
transcribe íntegro abajo como estado conocido y **NO PUNTÚA**. Todo lo demás —el resto de patas de
búsqueda, toda llamada a la API, todo clon de terceros— es posterior a este sello.

## Estado medido ANTES de sellar (NO son predicciones — NO puntúan)

| hecho | valor medido | instrumento |
|---|---|---|
| Último pase cerrado | `p1104` (pase 66) | último `^## Pase` de `agents/top.md` |
| Este pase | **`p1105` (pase 67)** | aritmética + el traspaso explícito de `intel/market.md:16754` |
| Cabeza de `education-kb` | `b67cec625da76af5d03d198411f61556338f74ae`, **2026-12-20 15:58:57 +0000** | `git log -1` |
| 🔴 Distancia al disparo de este pase | **34 minutos** | `16:32:46Z` − `15:58:57Z` |
| `rotation.json` en `origin/main` de `globant-kb` | `next: 8` · `last_industry: technology` · `last_updated: 2026-12-19` | `cat` del árbol ya clonado |
| Serie de ruido LOCAL declarada por `p1104` | usadas `#317`-`#319`, **siguiente `#320`** | `intel/market.md:16754` |
| Serie de ruido que `rotation.json` atribuye a `education` | **`306`** | `cat rotation.json` |
| 🔴 Contradicción ya visible SIN gastar | **`306` ≠ `320`** | las dos líneas anteriores |
| Regiones de esta KB | **CINCO** (`North America` 413 · `EMEA` 2554 · `APAC` 5380 · `LATAM` 8116 · `Global` 10842) | `awk` sobre `intel/market.md` |
| Series libres | `§290` · `T370` · `P723` · `Pattern 41` | último ENCABEZADO de cada serie |

### La búsqueda que precedió al sello (transcrita para que no se cobre como hallazgo)

Pata global `top open source AI agents education 2026 github MIT`. Devolvió **agregadores de blog**
(`dev.to`, `betterclaw.io`, `aireviewrating.com`, `bestaiagents.org`), dos listas de GitHub
(`aloth/awesome-ai-agents`, `ashishpatel26/500-AI-Agents-Projects`), dos páginas de Wikipedia
(CrewAI, OpenAI Codex) y **un único candidato con pretensión educativa: `THU-MAIC/OpenMAIC`**, cuya
licencia la propia fuente **no** afirma. Los demás nombres —Hermes Agent, OpenHands, MetaGPT,
CrewAI, LangGraph— son **agentes de propósito general ya conocidos por esta KB y no de `education`**.
⚠️ **Nada de esto puntúa. `OpenMAIC` queda como pista PENDIENTE, no como hallazgo.**

## Deducciones (obligación 87 — marcador SEPARADO)

- **`67-D1`** — `p1104` dejó escrito que empujó `next: 9` a su propia rama y **NO** a `main`, y que
  era el **undécimo** pase parado. El `rotation.json` de `main` que acabo de leer dice `next: 8`.
  **Deduzco que las once ramas de pase existen en el remoto con `next: 9` escrito y que ninguna se
  fundió.** Comprobable con `git ls-remote --heads`. **Si `main` tuviera `next: 9`, o si no hubiera
  ramas, FALLA.**
- **`67-D2`** — Por la distancia de 34 minutos entre la cabeza de `education-kb` y este disparo,
  **deduzco que el pase 66 corrió como la ejecución programada de la hora anterior y que el puntero
  de la flota NO se movió entonces tampoco** ⇒ **`education` es la industria elegida por SEGUNDA vez
  consecutiva en dos horas consecutivas, y `automotive` (índice 9) sigue sin turno.**

## Predicciones (puntúan)

### Nominación 1 — comparar CANALES y no *tokens* (`G1104-2`), con premisa comprobable

- **`67-P1` (la premisa, obligación 84, se paga ANTES de gastar).** El `grep` de canal sobre esta KB
  encontrará **≥ 30** filas que anoten canal explícito (`API`, `LICENSE`, `COPYING`, `package.json`,
  README, insignia). **Pierdo si son < 30, y entonces la nominación `#1` NO SE PAGA y se dice.**
- **`67-P2` (la central, con condición de pérdida explícita).** De los **18 «desacuerdos»
  supervivientes de `p1104`**, **entre 6 y 16 se disolverán** al cambiar la unidad de `(slug, token)`
  a `(slug, canal, veredicto)`. **Pierdo si se disuelven ≤ 5, o si se disuelven 17 o 18.**
- **`67-P3` (la dirección).** 🔴 **El comparador por canal seguirá fallando CONSERVADOR**: entre los
  desacuerdos que NO se disuelvan, **0** serán casos en que esta KB publique una licencia **más
  permisiva** que la que el canal más autoritativo concede. **Pierdo si aparece ≥ 1.**
  🔴 **Es la predicción que PREFIERO FALLAR, por la misma razón que `66-P5`.**

### Nominación 2 — el normalizador sobre los dos Apache CORTOS (`G1104-5`)

- **`67-P4` (hipótesis declarada ANTES, con refutador).** Los recuentos crudos cortos de
  OpenOLAT (**10.982**) y dataverse (**10.889**) se deben al **apéndice «How to apply the Apache
  License»** ausente. **Predigo que al normalizar, AMBOS COLAPSAN en la clase canónica de
  Apache-2.0 que esta KB ya tiene.** 🔴 **Refutador declarado: si tras normalizar siguen difiriendo
  entre sí o del grupo canónico, la hipótesis del apéndice es FALSA y se publica como falsa.**
  ⚠️ **Si los dos difieren por motivos DISTINTOS, cuenta como FALLO, no como parcial.**

### Nominación 3 — medir el sesgo de canal `G1104-7` (la única que mide MUNDO)

- **`67-P5` (con `N` y umbral declarados ANTES de mirar).** Tomaré las plataformas educativas
  **europeas** ya nombradas en esta KB; **declaro `N ≥ 8` como tamaño mínimo del barrido** y predigo
  que **entre 1 y 4 de ellas NO tendrán su desarrollo principal en GitHub** (GitLab propio, Codeberg
  o instancia propia). **Pierdo si son 0, o si son ≥ 5.** 🔵 **`AlekSIS` ya está medido por `p1104`
  y NO cuenta para ese recuento.**
- **`67-P6`.** 🔴 **Predigo que al menos UNA de las plataformas europeas que esta KB da por
  inexistente o por «cero EMEA» resultará existir fuera de GitHub** ⇒ el sesgo sería **real y no
  sólo teórico**. **Pierdo si todas las que aparecen fuera de GitHub estaban ya censadas como vivas.**

### Repeticiones de ley ya establecida (baratas, y por eso valen poco)

- **`67-P7`.** La pata vertical **no nombrará un LMS de ancla MIT/Apache** — **séptimo** pase (`T361`).
- **`67-P8`.** Las cuatro patas de prosa en inglés **devolverán cero repositorios de `education` no
  retenidos ya** — **49.º** pase consecutivo. **Pierdo si aparece ≥ 1 no retenido.**
  ⚠️ **`THU-MAIC/OpenMAIC`, por venir de la búsqueda PRE-SELLO, no puntúa en ningún sentido aquí.**
- **`67-P9`.** **LATAM** dará **0** repositorios nuevos reutilizables por la pata en inglés, y si da
  cero se publicará como **cero DE INSTRUMENTO**, no como cero del mundo.
- **`67-P10`.** Los recuentos de estrellas **seguirán siendo obtenibles** (`G1103-5` quedó cerrada
  por `p1104` como laguna falsa). **Pierdo si vuelven a no serlo.**
- **`67-P11`.** **Ninguna** fuente de este pase identificará ley o reglamento de IA **en educación**
  promulgado en 2026 en **LATAM** — **tercer** pase (`G1104-1`). **Pierdo si aparece uno citable.**

### Compromisos (no son predicciones del mundo — son de conducta)

- **`67-P12`.** **0 terceros EJECUTADOS** (28.º pase, **límite del entorno**, NO política heredada) y
  **0 *issues* / 0 PR / 0 comentarios** (25.º pase). 🔴 **Los casos de coste nulo para el autor se
  volverán a declarar y NO se harán, porque NADIE MIRA ESTA EJECUCIÓN EN VIVO.**
- **`67-P13` (y aquí ME SEPARO de `p1104` A PROPÓSITO).** El puntero de la flota **se adelantará a
  `next: 9` en la rama autorizada de esta sesión y NO se empujará a `main`** — **duodécima** negativa.
  🔴 **Pero predigo ADEMÁS que este pase DEJARÁ DE TRATARLO COMO HIGIENE INTERNA y lo escalará como
  FALLO OPERATIVO DE LA FLOTA en el informe al dueño**, porque `67-D2` lo convierte en una causa
  medida: `education` lleva dos turnos seguidos y `automotive` ninguno. **Pierdo si cierro el pase
  sin escalarlo explícitamente.**

## Lo que este sobre NO predice, y se dice para que no se cobre después

- No predice **cuántos** repositorios nuevos traerá la búsqueda web: depende de qué indexó un
  buscador esta semana y no es propiedad del mundo.
- No predice nada sobre **`TapXWorld/ChinaTextbook`** (`G1104-4`): sigue sin lectura por bytes y este
  sobre no se compromete a pagarla.
- No predice el contenido regulatorio de **APAC** por país (`G1104-8`).
- 🔴 **No predice que las tres nominaciones se paguen.** Si el presupuesto de contexto obliga a
  elegir, **el orden declarado ANTES es `#1` → `#3` → `#2`**, y lo que quede sin pagar se dice como
  NO PAGADO en vez de silenciarse.
