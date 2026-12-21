---
industry: education
region: Global
updated: 2026-12-21
---

# Predicciones selladas — `p1118` (pase 80)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera petición a `api.github.com`, a
`raw.githubusercontent.com` o a cualquier dominio de investigación de esta pasada.** Lo único
ejecutado antes de sellar es `git clone --depth 1` del clon de trabajo de `education-kb`, la lectura
del `rotation.json` ya presente en el clon de `globant-kb`, y `grep`/`sed`/`python3` sobre ficheros
LOCALES para medir las convenciones en código. **Nada de lo que sigue se escribe después de ver un
resultado.**

🔵 **Umbrales declarados ANTES de medir, porque una predicción sin umbral no se puede fallar.**

## Lo que este pase ha decidido pagar, antes de saber el resultado

1. **`G1117-1`** — repetir el censo POR CONTENIDO con el VOCABULARIO DE SUN sobre los `10` árboles.
2. **Nominación 2** — ¿aguanta «APAC pone el CÓDIGO» SIN `DeepTutor`?
3. **`G1117-4`** — leer EN BYTES la concesión de `com.sun.istack:istack-commons-runtime:4.1.1`.
4. **Nominación 5** — `Companion-Space`: **se decide ABRIRLA**, no mencionarla por quinta vez.

---

### `80-P1` — LA CENTRAL: el censo con el vocabulario de Sun da **`3` de `10`**

El censo del `p1117` buscaba `non-commercial` y variantes y dio **`2` de `10`** (`sakai`, `chamilo`).
Con los términos que Sun SÍ usa (`internal use only`, `may not be redistributed`,
`confidential and copyrighted`, `proprietary`, `no right to`, `not for redistribution`) **predigo
`3` de `10`: los `2` conocidos más EXACTAMENTE UNO nuevo, y predigo que el nuevo es `ILIAS` o
`openedx/edx-platform`** (los dos árboles grandes con `UNKNOWN` sin clasificar en el `p1116`:
`5` y `8` respectivamente).

⚠️ **UMBRALES, declarados antes:**
- **`≥ 5` de `10` ⇒ `T442` NO se degrada, se RETIRA.** La tasa dejaría de ser una excepción y la
  frase «auditar la raíz basta para los núcleos de LMS» sería falsa como regla, no matizable.
- **Exactamente `2` (ningún árbol nuevo) ⇒ `G1117-1` cierra en NEGATIVO y el vocabulario NO es la
  variable.** 🔴 **Y digo ya lo que ese `0` vale: con tasa base `2/10`, un `0` sobre `10` árboles
  tiene una probabilidad de ocurrir por azar del orden del `10 %` ⇒ NO es evidencia de ausencia.
  Harían falta `≈ 30` árboles para que un `0` significara algo, y este pase no los va a barrer.**
- **`4` de `10` ⇒ PARCIAL**: la predicción falla por el número pero la dirección se confirma.

### `80-P2` — «APAC pone el CÓDIGO» AGUANTA, pero por los pelos: **`3` de `10`**

De los `10` agentes educativos más estrellados que devuelva `search/repositories`, **EXCLUIDO
`DeepTutor`**, predigo que **`3` tienen indicio APAC** (descripción o README en CJK, o dueño con
señal CJK).
⚠️ **UMBRAL: `≤ 1` de `10` ⇒ el eje «APAC pone el CÓDIGO» se RETIRA de `T426`** y la región pasa a
venderse sólo por su lado regulatorio. **`≥ 5` ⇒ el eje no sólo aguanta: se refuerza y `DeepTutor`
nunca fue necesario.**
🔴 **Declaro la mina antes de pisarla: «indicio CJK» es un proxy de LENGUA, no de REGIÓN — el `p1050`
ya lo midió y el `p1051` lo vio fallar al revés. El número se publicará ETIQUETADO como proxy.**

### `80-P3` — `com.sun.istack` NO es propietaria

`com.sun.istack:istack-commons-runtime:4.1.1` vive hoy bajo **EE4J / Eclipse**, así que predigo que
su concesión lee **`BSD-3-Clause` o `EPL-2.0`, NO propietaria** ⇒ **`G1117-4` cierra BENIGNA** y el
expediente de `Sakai` queda cerrado al `100 %` **sin que cambie el hallazgo del `p1117`** (los `4`
contratos de Sun siguen siendo residuo del árbol).
⚠️ **Si lee propietaria y ADEMÁS está en el *build*, el hallazgo del `p1117` se REVIERTE y hay que
decirlo en `agents/top.md`, no sólo aquí.**

### `80-P4` — `Companion-Space`: al menos una familia distinta de la declarada

Se abre por **clon**, no por `gh api` (que sigue en `403`/cuerpo de rechazo). De los `52` manifiestos
predigo **`≥ 1` familia de licencia distinta de la declarada en la raíz**.
⚠️ **Si el clon falla o el repo ya no existe, NO se reintenta por otra vía: se declara MUERTO y
`G1116-6` se RETIRA, que es la otra mitad de la nominación 5.**

### `80-P5` — el canal primario institucional sigue CERRADO

**`≥ 3` de `4`** dominios institucionales que se intenten (`oecd.org`, `unesco.org`,
`europa.eu`, `iadb.org` o equivalentes) serán rechazados por la política de red ⇒ **ninguna cifra
regional de este pase estará verificada en primaria, y se etiquetará `G1118-*` antes de usarla.**

### `80-P6` — LATAM no da cero por QUINTO pase

La consulta regional de LATAM devolverá **al menos un instrumento con nombre y fecha**. ⚠️ **Si da
cero, se publica como CERO DE INSTRUMENTO y NO como ausencia del mundo** (`Pattern 53`).

### `80-P7` — África y Oriente Medio vuelven a salir casi vacíos

`G1117-6` se repetirá: la consulta EMEA devolverá **Europa** y **`≤ 2` instrumentos** de África u
Oriente Medio. **Se dirá, no se disimulará.**

### `80-P8` — la cifra de mercado sigue NO CITABLE (quinto pase)

Ninguna fuente primaria nueva; dispersión del año base solapado **`≤ 1,5×`**; **NO se recalcula la
conciliación** y se declara HEREDADA (`77-L8`).
🔵 **NO PUNTÚA como hallazgo: es una abstención declarada, y puntuarla sería cobrar por no trabajar.**

### `80-P9` — `≥ 3` filas de agente NUEVAS y REALES

La KB ya tiene **`695`** *slugs* distintos en `agents/top.md` (medido en código antes de sellar).
Predigo **`≥ 3` filas nuevas** cuyo *slug* NO esté entre esos `695`, con URL verificada y licencia
**leída en bytes, no copiada del campo de la API**.
⚠️ **`0` filas nuevas es un resultado aceptable y se publicará como tal antes que rellenar.**

### `80-P10` — y más de la mitad de las nuevas tendrán marcador CJK

De las filas nuevas, **`> 50 %`** tendrán descripción o dueño con marcador CJK, continuando lo medido
en los pases 77–79. ⚠️ **Mismo descargo que `80-P2`: lengua ≠ región.**

### `80-P11` — el coste del clon: **`> 1` GB** combinados

Los `10` árboles en `--depth 1` superarán **`1` GB** en disco. **Por eso se clona Y SE BORRA de uno en
uno**, y se declara el pico de disco. 🔴 **NO se usará `--filter=blob:none`: el `p1116` midió que
cuesta un `4,2 %` MÁS, no un `80 %` menos, y repetirlo sería ignorar una medición propia.**

### `80-P12` — la puerta

`compose/code/p1118-*/gate.py` + `test_gate.py` + *snapshot* se escriben **Y SE EJECUTAN**, con
**`≥ 12`** asertos y **`≥ 4`** controles NEGATIVOS que reproducen EN ROJO un fallo conocido
(`#387` anclar de más, `#388` `Notice.js`, `#390` cuerpo de rechazo como ausencia, `#393` control que
no discrimina).

### `80-P13` — el puntero de la flota, decimocuarto pase parado

`rotation.json` servirá **`next: 8`** al abrir y los tres *refs* estarán en el mismo *commit*, y
**`noise_series_by_industry.education` seguirá falseado** (dirá `306`; el valor real medido en la KB
es **`396`**, diferencia de **`90`**).
🔴 **Predicción incómoda que el `p1117` ya hizo y que hago otra vez: este pase escribirá esta misma
línea por decimocuarta vez porque la decisión sigue sin tomarse.**

### `80-P14` — y NO se empujará a `main`

La política de rama de esta sesión (`claude/ecstatic-mccarthy-7rkvjv`) prohíbe empujar a otra rama
sin permiso explícito, **nadie mira esta ejecución en vivo y un disparador programado NO es permiso**.
⇒ **`rotation.json` se escribe en la rama de sesión y la pregunta sube al informe de cierre.**

### `80-P15` — cero acciones hacia fuera (NO PUNTÚA)

`0` *issues*, `0` PR, `0` comentarios: **42.ª pasada consecutiva**. Y volverá a haber un caso real que
merecería un *issue*.
