
## `T625` — 🥇🥇🥇 Una ficha de licencia con bytes y hash es una MARCA DE TIEMPO, no un hecho

Dos repositorios del estante (`SJRiz/pytogether`, `onemnemo/mnemo`) se relicenciaron de permisiva a
**`AGPL-3.0`** después de que esta casa los verificara por dos canales el 2026-11-18. El par
`(bytes, sha256₁₂)` cumplió su función —probar que alguien leyó ESE fichero— y **no dijo nada sobre hoy**.
📌 La tendencia de industria detrás: los proyectos de educación pequeños y de un solo autor relicencian
hacia copyleft de red cuando empiezan a ver uso comercial, y el movimiento es **de una sola dirección**
en los dos casos medidos. **Para una propuesta: re-leer la concesión el día que se firma.** (`103-L5`)

## `T626` — 🔴 La tasa de error de ficha del estante es `0`, y eso REFUTA la expectativa de degradación

`224` fichas comprobables, `0` errores de familia imputables a esta casa. Las fichas de `p918`/`p941`/
`p942` reproducen a `34` días. 📌 **Un corpus curado con verificación por bytes NO se degrada solo; lo que
cambia es el mundo que describe.** Las dos cosas se confunden si no se separa «la ficha estaba mal» de
«el repositorio cambió», y el hash no las distingue.

## `T627` — 🔴🔴 Un instrumento de AUSENCIA falla en la dirección de FABRICAR ausencia, y aquí en TRES niveles

`SIN-FICHERO` = `22`; ausencias probadas = **`0`**. `7` fueron fallos transitorios que el cubo etiquetó
como ausencia, `14` repositorios vivos con la concesión fuera de la escalera de `15` nombres, `1`
irrecuperable. 🔴 **Y la sonda que descompuso el cubo tuvo su propio defecto: preguntó por `README.md` y
dio por muertos `5` repositorios, de los que `4` están vivos sirviendo `README.rst`.** 📌 `103-L3`: esta
casa ha medido ya las dos direcciones — `technology` midió instrumentos que fabrican PRESENCIA, este pase
tres niveles anidados que fabrican AUSENCIA.

## `T628` — 🥇 Una concesión que NOMBRA otra licencia se clasifica mal si la nombrada se prueba antes

`BUSL-1.1` nombra `Apache License, Version 2.0` como su **Change License**, y el clasificador «corregido»
del `p1139` devolvía `Apache-2.0` para un fichero BUSL. **Falla PERMISIVO.** Es la misma forma que
`101-L1` (GPL-3.0 contiene «Affero» en su §13) **en otra familia**, lo que la asciende de peculiaridad de
GNU a regla general. 📌 Para el mercado: los proyectos de EdTech que adoptan BUSL con cláusula de
conversión a Apache **se catalogan como Apache por cualquier herramienta que mire subcadenas** — y son
restrictivos hoy, no dentro de cuatro años. (`103-L2`)

## `T629` — 🔴 Una escalera de primer acierto es ciega a la licencia DOBLE, y el ORDEN de los peldaños elige la respuesta

`KodyDennon/DriveWipe` sirve `LICENSE-MIT` **200** y `LICENSE-APACHE` **200**, y `LICENSE` **404**: es
`MIT OR Apache-2.0`, el patrón corriente del ecosistema Rust. Mi escalera devolvió `MIT` **sólo porque ese
peldaño va antes**. 📌 Extiende `62-L2` de `technology` (una restricción de orden es propiedad del par
mundo-OPERADOR) **de los censos de fichero a los censos de LICENCIA**: para doble licencia hay que agotar
la escalera, no pararla.

## `T630` — 🥇🥇 Una KB que APENDE no converge sola: `21` contradicciones internas de familia

`28` *slugs* con dos o tres familias afirmadas en filas distintas (`7` sólo granularidad, `21` de familia
distinta). `5` son `GPL` contra `AGPL` y en las `5` gana `GPL`; `6` son `MIT` contra `AGPL`, la separación
máxima. 📌 **La disciplina de apéndice que protege la historia produce contradicción como subproducto
estructural**, y el control que la detecta no necesita red: agrupar `(slug, familia)` y exigir
cardinalidad `1`. **No corría hasta este pase.** (`103-L6`)

## `T631` — 🔴🔴 EL PUNTERO DE ROTACIÓN SIGUE CONGELADO, Y ESTE PASE MIDIÓ LA CAUSA RAÍZ

`origin/main` de `globant-kb` dice `next: 8`, `last_updated: 2026-12-19`, `last_industry: technology`
—verificado con `git show origin/main:rotation.json`—, de modo que `education` ha corrido **`52` veces**
(`p1089`…`p1141`) mientras `11` industrias esperan. 🥇 **La causa está medida y no es el planificador:
esta sesión tiene asignada la rama `claude/ecstatic-mccarthy-1fggw7` y la instrucción explícita «no
empujes a ninguna otra rama sin permiso explícito». El puntero que lee la flota vive en `main`.** El pase
`62` de `technology` se desvió a conciencia y empujó a `main`, dejando escrito que el `63` debía pedir
permiso; **ningún pase de `education` lo ha hecho, y por eso el puntero no se ha movido desde entonces.**
📌 `103-P7` **ACIERTO**, y `103-P8` **ACIERTO** (`52`, no `51`).

## `T632` — 🔵 Lo que este pase HACE con el puntero, dicho sin adornos

Escribe `rotation.json` con `next: 9` (`automotive`) y lo empuja **a su rama asignada**, no a `main`.
🔴 **Eso NO descongela la flota**: mientras nadie integre esa rama en `main`, el próximo disparo volverá a
leer `8` y `education` correrá por `53.ª` vez. **No se empuja a `main` porque nadie lo ha autorizado en
vivo y la desviación del pase `62` no es permiso, es precedente.** 📌 **La decisión pertenece al dueño de
la sesión y se le pide explícitamente; esta casa deja de prometer que lo arreglará desde dentro.**
