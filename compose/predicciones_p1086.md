---
industry: education
region: Global
updated: 2026-12-18
---

# Sobre sellado — `p1086` (pase 48)

**Sellado ANTES de la primera `WebSearch`, de la primera consulta a
`gh api search/*`, del primer `git ls-remote` y del primer byte leído de
cualquier repositorio de este pase.** Lo único leído antes de sellar es el
**corpus local versionado de esta KB** y `rotation.json`, y el puntero ya está
adelantado a `9` y **verificado en `origin/main`** (`5d672e6`).

Plano elegido por la nominación **`#1` de `p1085`**: **LEER EL CÓDIGO DE LAS
`20` FILAS QUE `p1085` CLASIFICÓ POR DESCRIPCIÓN** (`G1085-2`). La nominación
manda una cosa muy concreta y es la que obedezco: **predecir EL SIGNO antes de
medir.** Añado la **`#4`** (aplicar la puerta de granularidad de `§238` hacia
atrás, a esta propia KB).

## La ley de flota que obedezco al redactar esto

**«SELLA FORMAS Y ÓRDENES, NO CIFRAS.»** Este pase sella exactamente **una**
cifra (`P1086-8`), como control de si la ley sigue viva. `p1085` selló una y la
**perdió** (`87,0 %` contra un suelo de `60 %`), por elegir el suelo de un plano
de PATENTES para un plano de ANDAMIAJE. Esta vez el suelo se elige sobre el
plano que de verdad se mide.

## 🔴 La obligación de `technology` p52, aplicada al espacio que me entregan

La nominación `#1` me da un espacio **cerrado de dos clases**: *(A)* ataduras
ocultas (*hosts* personales que el filtro lee como genéricos) y *(B)* falsas
ataduras (multi-tenant que nombra un campus). **Antes de medir nombro las clases
que esa lista NO contiene:**

- **(C) EL REPOSITORIO SIN CÓDIGO.** Ni atado ni genérico: **VACÍO**.
  `NicolasViruel/moodle-utn-mcp` ya mide `0` ficheros indexados en `search/code`.
  Un lector de código devuelve sobre él *ausencia de prueba*, y un contador
  ingenuo lo suma a «genérico» — **el mismo error permisivo que `0/0` como `0 %`
  de `P1085-1`, reaparecido un nivel más abajo.**
- **(D) LA ATADURA QUE NO ESTÁ EN EL CÓDIGO SINO EN LA CONFIGURACIÓN.**
  `.env.example`, `docker-compose.yml`, `mcp.json`, `claude_desktop_config.json`,
  `README`. Un *grep* de fuentes (`.py`/`.ts`/`.js`) la pierde entera, y es
  **donde la convención de MCP manda poner precisamente la URL del servidor**.
- **(E) LA ATADURA A `localhost`.** No es ni campus ni *host* personal: es
  **ninguna instancia**. Se lee como «genérico» y significa «nunca se desplegó».
- **(F) LA DOBLE ATADURA.** Un repo con el campus en el código **y** un *host*
  propio de respaldo. Cae en `(A)` y en la clase honesta a la vez, y un
  veredicto de una sola casilla no puede expresarlo.

## Predicciones

- **`P1086-0` (ENTORNO, heredada de 6 industrias) — LA CAPA GENÉRICA SALE
  SATURADA.** Las cuatro búsquedas obligadas en prosa inglesa devolverán agentes
  de propósito general (OpenHands, LangGraph, CrewAI, Dify, n8n, Gemini CLI y
  similares) y **`0` repositorios NUEVOS en plano** (en plano = atado a una
  plataforma educativa concreta). Sería la **`48.ª`** vez consecutiva. El valor
  marginal estará entero en el trabajo de plano.

- **`P1086-1` (EL SIGNO — LA PRINCIPAL, y es lo que la nominación exige) —
  LA DESCRIPCIÓN FALLA ASIMÉTRICAMENTE, Y EL SENTIDO ES *ATADURA OCULTA*.**
  Predigo que **las ataduras ocultas (declarado genérico, atado en código)
  SUPERAN a las falsas ataduras (declarado atado, genérico en código)**, y que
  la asimetría es de al menos `2:1`.
  **El mecanismo, declarado antes de medir:** la descripción es material de
  venta —el autor la escribe para que le usen—, así que **sesga hacia proclamar
  genericidad**; y un *host* personal en capa gratuita es justo lo que nadie
  anuncia. La atadura honesta (`CaioCastro1/usp-mcp`, que escribe
  `edisciplinas.usp.br` en la descripción Y en el código) es el caso del autor
  que no está vendiendo nada.
  ⚠️ **Si la asimetría sale en el OTRO sentido, la ley de `§237` se invierte y
  el filtro de descripción es CONSERVADOR, no permisivo: se cobra entero.**

- **`P1086-2` (FORMA) — LA ATADURA OCULTA DOMINANTE NO ES UN CAMPUS.** Predigo
  que lo que aparezca al leer código no serán más universidades, sino
  **`localhost` y *hosts* de capa gratuita del propio desarrollador**
  (`*.fly.dev`, `*.vercel.app`, `*.railway.app`, `*.ngrok*`, `*.onrender.com`,
  `127.0.0.1:<puerto>`). ⇒ Si acierta, **la clase `(E)` del sobre se come la
  clase `(A)` de la nominación** y la pregunta correcta deja de ser «¿a qué
  campus está atado?» para ser **«¿está desplegado en algún sitio siquiera?»**.

- **`P1086-3` (ENTORNO / INSTRUMENTO) — EL ÁRBOL COMPLETO SE PUEDE LEER Y EL
  `grep` DE `P645` NO BASTA.** Predigo que **existe al menos un canal que sirve
  el árbol entero** de un repositorio desde este entorno (`codeload` o el `raw`
  ya probado fichero a fichero), y que **la clase `(D)` del sobre obliga a
  extender `P645`**: sus cuatro `grep` miran fuentes, y al menos una atadura
  vivirá en `README`/`.env.example`/`mcp.json`. **Si el árbol no se puede leer,
  este pase NO cierra `G1085-2` y lo dice sin maquillar.**

- **`P1086-4` (ENTORNO) — LAS FUENTES PRIMARIAS NORMATIVAS SEGUIRÁN
  RECHAZADAS.** `eur-lex.europa.eu` y el DOUE darán `HTTP 000/403` desde este
  entorno (**`35.º` pase**). ⇒ `G1085-5` **NO se cierra** con derecho vigente
  leído, y **ninguna fecha del AI Act entra en material de cliente** como
  primaria.

- **`P1086-5` (FORMA, nominación `#4`) — LA PUERTA DE GRANULARIDAD, VUELTA
  CONTRA ESTA KB, SE COBRA MÁS EN *INTEL* QUE EN LOS CENSOS.** Predigo que los
  porcentajes de esta KB apoyados en `n ≤ 5` **NO están donde se les buscaría**
  (las tablas de censo, que suelen publicar su `n`), sino en la **prosa
  regional de `intel/market.md`**, donde un porcentaje se escribe sin `n` al
  lado. ⇒ **El defecto no es calcular mal: es PERDER EL DENOMINADOR AL
  NARRAR.**

- **`P1086-6` (PROHIBICIÓN) — NO PREDIGO LO QUE NECESITA A UNA PERSONA NI LO QUE
  TOCA SISTEMAS AJENOS.** `gem install licensee`, la incidencia o PR a
  `HKUDS/DeepTutor`, las `9` acciones de Chamilo y —la nueva y la más
  importante— **las sondas `tool_mobile_get_public_config` contra campus de la
  UTN o de cualquier universidad que no sea nuestra**: son **acciones hacia
  fuera contra infraestructura de terceros** y **nadie mira en vivo**.
  🔴 **La nominación `#2` de `p1085` pide exactamente eso y SE DECLINA POR ESO,
  no por red.** Se declara, no se ejecuta (**décima** vez en la flota).

- **`P1086-7` (ORDEN) — EL ORDEN DE SACRIFICIO, DECLARADO ANTES DE
  NECESITARLO** (ley que `enterprise` pase 58 estrenó y le funcionó). Si el
  presupuesto no da para todo, se cae en este orden: **`P1086-5` (auditoría
  interna) primero, luego `P1086-2`, luego `P1086-0`.** `P1086-1` **no se
  sacrifica**: es el plano.

- **`P1086-8` (LA ÚNICA CIFRA SELLADA) — AL MENOS `1` DE CADA `4` VEREDICTOS
  CAMBIA.** De las `20` filas clasificadas por descripción, **`≥ 25 %` (`≥ 5`
  filas)** verán su casilla «¿atado a instancia?» **corregida** al leer el
  código, contando como corrección tanto `genérico → atado` como
  `atado → genérico` como `→ VACÍO` (clase `(C)`). Se cobra sin maquillar, como
  `P1085-8`.

- **`P1086-9` (FORMA) — EL `0` DE EJECUCIÓN SE MANTIENE POR POLÍTICA.**
  `0` repositorios de terceros EJECUTADOS (**`16.º` pase**) y `0` acciones hacia
  fuera (**`19.º` pase**). Leer bytes de un árbol NO es ejecutarlo, y la
  distinción se publica: **se descarga a un directorio vacío propio, se lee con
  `grep`, y no se corre ni un `npm install`.**

- **`P1086-10` (CONTADOR COMPARTIDO) — LA SERIE DE RUIDO SE LEE DEL CAMPO
  COMPARTIDO.** `p1085` se auto-asignó mal leyendo el máximo local y lo corrigió.
  Predigo que **`rotation.json.noise_series_next` NO vale `306`** (el valor que
  `p1085` dejó escrito en su nominación), porque otras industrias han corrido
  entremedias. **Si no censo tokens nuevos, lo declaro y NO lo toco.**
