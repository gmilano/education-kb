---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1111` (pase 73)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a
`raw.githubusercontent.com` de esta pasada.** Lo único ejecutado antes de sellar son `git clone`
(el clon de trabajo), `git fetch`/`git log` sobre `globant-kb`, y `grep`, `sed`, `awk`, `ls`, `wc`
y `head` sobre ficheros YA presentes en los clones — **coste de red de investigación cero**.

🔴 **Se respeta `71-L5`: lo que ya está MEDIDO antes de sellar no es pronóstico y no puntúa. Va todo
en `73-M0` y NADA de ello lleva número `73-P`.** El marcador se calcula sólo sobre `73-P*`.

---

## `73-M0` — Lo ya medido antes de sellar (NO puntúa, obligación de `71-L5`)

- **El puntero de la flota.** `origin/main` de `globant-kb` dice `next: 8`,
  `last_industry: technology`, `last_updated: 2026-12-19`. **Medido, no pronosticado.**
- 🔴 **Y la causa, medida por fin EN EL REF y no inferida de la prosa: `origin/claude/ecstatic-mccarthy-ddyq1g`
  NO EXISTE EN EL REMOTO.** `git fetch origin claude/ecstatic-mccarthy-ddyq1g` responde
  `fatal: couldn't find remote ref`. El ref de seguimiento local apunta al mismo *commit* que `main`.
  ⇒ **Los pases 63-72 no sólo escribieron el puntero «sólo en su rama»: esa rama nunca llegó al
  remoto.** La escritura no se perdía al leer `main`; **no se publicaba en ningún sitio.**
  **Esto NO puntúa, pero corrige el diagnóstico que `p1110` dejó escrito.**
- **Las convenciones de `education`, medidas en código y no heredadas:** `pNNNN` + `## Pase NN`,
  español con acentos; `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
  `intel/trends.md` y `compose/patterns.md` **APILAN AL FINAL**; `agents/trending.md` y
  `repos/trending.md` **PREPONEN** antes del primer `^## `; cinco tramos regionales
  (`North America`, `EMEA`, `APAC`, `LATAM`, `Global`) dentro del bloque único
  `## Opportunities by region`, empalme `#### Pase NN (pNNNN)` al final de cada tramo.
  Series: `§296`, `T411`, `P747`, `Pattern 47`, lagunas `G1111-N`, ruido local `#360`.
- **El conjunto diana de la nominación `#1`:** `25` slugs distintos extraídos del tramo `LATAM`
  de `intel/market.md` (líneas `8686`-`11679`), más `portabilis/i-educar` y `portabilis/i-diario`
  nombrados en el pase 72. **El censo de partida es `25`; no se pronostica, se cuenta.**

---

## Predicciones que SÍ puntúan

### Sobre la nominación `#1` — `P746` a escala sobre el sustrato iberófono (`G1110-6`)

- **`73-P1`** — **De los slugs iberófonos a los que se consiga leer los primeros `200 B` de su
  fichero de concesión, los que sirvan la licencia TRADUCIDA (no en inglés) serán `≤ 2`,
  `i-diario` excluido.** 🔴 **Umbral declarado por adelantado, como pidió la nominación: `0`
  traducidos ⇒ `72-L5` BAJA A ANÉCDOTA de `i-diario` y hay que escribirlo así; `≥ 3` ⇒ esta KB
  ha medido LATAM con una regla rota y `72-L5` se confirma como SESGO DEL INSTRUMENTO.**
  **`1`-`2` ⇒ queda indeterminado y se dice indeterminado, no se redondea a favor.**
- **`73-P2`** — **La razón dominante por la que un slug iberófono no entregue concesión NO será la
  traducción, será la AUSENCIA de fichero o la invisibilidad del canal.** Es decir: los `404` + los
  slugs muertos superarán en número a los ficheros traducidos.
- **`73-P3`** — **Al menos `3` de los `25` slugs del tramo `LATAM` estarán MUERTOS o sin fichero de
  concesión en ningún nombre probado.** Muchos son corpus académicos y `mcp` de una persona.

### Sobre el censo agéntico

- **`73-P4`** — 🔴 **Cero agentes de educación NUEVOS y no retenidos ya por esta KB: el
  quincuagésimo quinto pase consecutivo.** Las cuatro patas en prosa inglesa devolverán listículos
  generalistas y re-nombrarán `HKUDS/DeepTutor` y/o `amosblomqvist/learnharness`.
- **`73-P5`** — **`HKUDS/DeepTutor` seguirá siendo el ancla por estrellas y estará POR ENCIMA de
  `62.000★`**; `THU-MAIC/OpenMAIC` seguirá `MIT` y por encima de `44.000★`.
- **`73-P6`** — **El LMS permisivo de ancla seguirá sin existir: DÉCIMO pase consecutivo.** Ningún
  LMS de nivel `moodle`/`openedx` aparecerá bajo MIT/Apache/BSD.

### Sobre regiones y fuentes

- **`73-P7`** — **La pata regional de LATAM devolverá CERO repositorios de educación no retenidos
  ya**, y el hallazgo regional de LATAM, si lo hay, será de NORMA o de ADOPCIÓN, no de código.
- **`73-P8`** — **`eur-lex.europa.eu` seguirá rechazando (`403`/`000`) y `www.gov.br` seguirá
  rechazando**, de modo que `G1110-2` y `G1110-3` NO se pagarán por fuente primaria en este pase.
- **`73-P9`** — **`raw.githubusercontent.com` SÍ responderá `200`/`404` y `git ls-remote` SÍ
  funcionará**, así que toda afirmación de licencia de este pase será de primera mano y toda cifra
  legal o de mercado será de segundo grado. **La asimetría se declarará, no se disimulará.**

### Sobre el mercado y el puntero

- **`73-P10`** — **La cifra de mercado de IA educativa seguirá SIN CONCILIAR**, con dispersión del
  año base solapado **mayor que `2x`** entre las fuentes que se alcancen.
- **`73-P11`** — 🔴 **Al cierre de este pase, `origin/main` de `globant-kb` seguirá diciendo
  `next: 8`**, porque la política de rama de esta sesión prohíbe empujar a `main` sin permiso
  explícito y **nadie autoriza en vivo**. ⇒ **`education` quedará procesada DIECIOCHO veces
  seguidas y once industrias seguirán sin llegar a su turno.** **Se eleva por SEXTA vez.**
- **`73-P12`** — **Este pase NO ejecutará código de terceros** (ni `npm install`, ni `pip install`
  de paquete externo). Leer, clonar y `grep` no es ejecutar, y la diferencia se dirá.

---

## Lo que haría FALLAR a este sobre, dicho por adelantado

🟢 **`73-P1` falla si salen `≥ 3` traducidos** — y ese fallo es el resultado VALIOSO, porque
significa que el instrumento de esta KB está roto sobre su propia región prioritaria.
🟢 **`73-P4` falla si aparece UN solo agente de educación nuevo bajo MIT/Apache/BSD** — y sería la
mejor noticia que esta KB podría dar tras 54 pases de cero.
🟢 **`73-P11` falla si el puntero avanza en `main`** — lo que sólo puede ocurrir si alguien con
autoridad lo autoriza, y entonces el fallo es la solución.
