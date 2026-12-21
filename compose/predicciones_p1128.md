---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1128` (pase 90)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**

Lo medido ANTES de sellar, declarado aquí para que **NO** se cobre como hallazgo de este pase:
(a) el puntero de la flota por **git** (`git ls-remote`, no API): `rotation.json` en `origin/main` de
`globant-kb` dice `next: 8`, `last_industry: technology`, `last_updated: 2026-12-19`,
`noise_series_next: 400`, y la punta de `origin/main` es **`519eb1f`** — el mismo commit que midieron
los pases `81`–`89`, luego esta es la **DÉCIMA** medición del mismo commit;
(b) **mi rama de sesión es `claude/ecstatic-mccarthy-93kzp8` y está a `0`/`0` de `origin/main`**
(`git rev-list --left-right --count`), es decir nace al día;
(c) `education-kb` tiene **exactamente `2` ramas en `origin`**, `main` (`8003e54`) y `master`
(`117e3e2`) — **el ingest del `p1127` SÍ llegó a `main` de esta KB**, luego el fallo de integración
es exclusivo de `globant-kb`;
(d) **la rama propia del `p1127`, `claude/ecstatic-mccarthy-h8lptu`, SÍ EXISTE en `origin` de
`globant-kb`** (`git ls-remote --heads`, censo `1`), y las ramas `claude/*` de `globant-kb` son
**`3.172`** (el `p1127` midió `3.171`);
(e) la numeración, medida en los ficheros y no heredada: `Pase 89`→**`90`**, `p1127`→**`p1128`**,
`T516`→**`T517`**, `§311`→**`§312`**, `Pattern 64`→**`65`**, recetas `P807`–`P810`→**`P811`+**,
serie de ruido LOCAL siguiente **`#456`**;
(f) que `compose/code/p1127-branch-grant/default_branch.sh` **existe** junto a `slugs.txt` y
`anchors.txt`; **no he leído su contenido ni la lista de *slugs* declarados muertos o rancios por los
pases `83`–`87`**;
(g) el texto de las nominaciones del `p1127`.
**Ninguna de esas siete cosas se cobra como acierto.**

## `90-P1` — 🥇🥇🥇 LA CENTRAL: la nominación 1, el CENSO DE LA PIERNA, con la predicción obligatoria dicha antes de la PRIMERA corrida (no de la tercera)

El `p1127` demostró que la prueba del cero agéntico medía **recall** y pidió correr **la misma
consulta `3` veces en el mismo pase** publicando **INTERSECCIÓN** y **UNIÓN**. La nominación exigía
decir los números antes de la tercera corrida; **este sobre los dice antes de la primera**, que es
más caro y más honesto.

Operador fijado aquí, antes de correr: consulta literal
**`top open source AI agents education 2026 github MIT`**, `WebSearch`, `mode: standard`, tres
corridas en el mismo pase; la unidad contada es el ***slug* `owner/repo` de `github.com`** nombrado en
los resultados, normalizado a minúsculas.

🔵 **Prior declarado:** no sé si este buscador es determinista para una consulta repetida. Esa es
exactamente la incógnita, y por eso la predicción es falsable en los dos sentidos.

**Predicho, ANTES de la primera corrida:**
- **UNIÓN de *slugs* distintos en las tres corridas: entre `6` y `20`.**
- **INTERSECCIÓN (presentes en las `3`): entre `1` y `6`.**
- **`UNIÓN > INTERSECCIÓN` estrictamente**, es decir **las tres corridas NO coinciden**.
- **Al menos `1` *slug* aparecerá en exactamente `1` de las `3` corridas** (el testigo de recall).
- **`≥ 80 %` de los *slugs* de la unión ya estarán en esta KB** por `grep -rl` sobre `*.md`.

🔴 **Qué me hace PERDER, dicho antes:** `UNIÓN == INTERSECCIÓN` (buscador determinista ⇒ `89-L1`
queda SIN confirmar por este instrumento y hay que decirlo así, no reinterpretarlo); o una unión
fuera de `[6, 20]`; o una intersección fuera de `[1, 6]`; o publicar los conjuntos sin publicar
también el recuento por corrida. **No se admite reinterpretar los intervalos después de ver los números.**

## `90-P2` — la nominación 2: `--symref` sobre los *slugs* declarados MUERTOS o RANCIOS por los pases `83`–`87`

**Predicho, sin haber mirado la lista:**
- **Entre `0` y `4`** de esos *slugs* resultarán **VIVOS** por `git ls-remote --symref` (resurrección:
  el `422` que los mató es falso, que es justo lo que midió el `89`).
- **`≥ 1`** de los vivos servirá una rama por defecto **distinta de `main`**.
- **`0`** resurrecciones sería un resultado publicable y se publicaría como tal.

🔴 **Pierdo si:** `≥ 5` resurrecciones (sería una tasa y no una rareza, y el `422` estaría peor
caracterizado de lo que esta KB cree), o si no corro el instrumento.

## `90-P3` — el cero agéntico, vigésimo TERCER pase

**Predicho: `0` agentes de IA específicos de educación a escala de ancla (`≥ 1.000 ★`) que esta KB no
tenga ya**, y **`≥ 5/6`** de los nombres de ancla que devuelvan las búsquedas ya presentes por
`grep -rl` sobre `*.md`.
🔴 **Pierdo si:** aparece `≥ 1` agente de ancla ausente de esta KB. **Ese fallo valdría más que el acierto.**

## `90-P4` — el puntero de la flota: predigo que SIGUE PARADO y que la deriva CRECE

**Predicho:** al cerrar este pase, `origin/main` de `globant-kb` seguirá en **`519eb1f`**
(**undécima** medición del mismo commit), las ramas `claude/*` serán **`≥ 3.172`**, y
**`0`** de las ramas de sesión publicadas por esta KB será igual a `main`.
🔴 **Y declaro la decisión antes de tomarla, para que no se lea como racionalización a posteriori:
este pase NO empujará `rotation.json` a `main`.** Las instrucciones de entorno de ESTA sesión fijan
`claude/ecstatic-mccarthy-93kzp8` y prohíben empujar a otra rama sin permiso explícito; el disparo es
programado y **no ha habido entrada humana en vivo**; una nota que un pase anterior se escribió a sí
mismo no es un permiso. Seré la rama **`35`**, y lo diré como lo que es: **`G1126-5` sigue ABIERTA a
propósito.**

## `90-P5` — las cinco regiones

**Predicho:** **`5/5`** empalmes regionales escritos. **EMEA** devolverá instrumento **con fecha y
número de norma** (reproducción, no novedad); **NA** seguirá siendo **SUBNACIONAL** sin estatuto
federal en vigor en ningún país; **APAC** devolverá `≥ 1` instrumento estatal con fecha;
**LATAM** NO dará cero (**decimotercer** pase consecutivo), y si lo diera **se publicaría el cero sin
atenuarlo y sin venderlo, declarando que es un cero de INSTRUMENTO**.
🔴 **Pierdo si:** cualquier región se queda sin empalme, o si vendo un cero como cobertura.

## `90-P6` — lo que este pase NO hará, dicho antes (nominación 3 y lista ⛔ del `p1127`)

**No volveré a medir la dispersión de la cifra de mercado sin agrupar por FRONTERA** (`89-L6`);
**no** re-correré `curl -sI` (séptimo pase, cero bits); **no** re-abriré `topic:ai-tutor` ni los
*topics* del `p1126` ni la pierna de plataforma LMS permisiva. **Si al cerrar aparece cualquiera de
esas mediciones cobrada como hallazgo, este punto cuenta como FALLO.**

## `90-P7` — higiene

**Predicho:** `0` filas de cabecera o de ejemplo vivas como dato en los ficheros que toque;
frontmatter conforme en los `9` ficheros tocados (los `8` de contenido + este sobre); `region` dentro
del vocabulario cerrado de `5` valores; **los `11`+ sobres PREEXISTENTES no conformes NO se reparan**,
porque alterar un sobre sellado invalidaría su hash, y se declaran.
