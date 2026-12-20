---
industry: education
region: Global
updated: 2026-12-20
---

# Predicciones selladas — `p1090` (pase 52)

**SELLADO ANTES de la primera búsqueda web y ANTES de la primera medida de código.**
Regla de sellado heredada de `p1088` y confirmada por `p1089`: **la DIRECCIÓN sólo se sella
cuando hay medida previa que la sostenga; la MAGNITUD se sella a ciegas.** Corolario añadido
por la nominación `#3` de `p1089` y que este sobre acata: **toda predicción de la forma
«habrá ≥N clases y ninguna dominante» fija la GRANULARIDAD aquí, antes de medir, o se cumple
sola.**

## Tarea central: pagar `G1089-1`

La población es la de `evidence/ls-remote.2026-12-18-p1086.tsv`: **23 capas externas vivas**.
`p1089` midió la PRIMERA pregunta de portabilidad («¿puedo poner mi *host*?») en las 23, y la
SEGUNDA («¿funcionará contra MI instancia?») en **1 de 23** (`patrickemoore/olat-mcp`, que
resultó NO portable pese a ser `∀`). Este pase mide la segunda en las **22 restantes** por
clonación y lectura de código.

### Granularidad fijada ANTES de medir

Una **particularidad de instancia** es, exactamente, una de estas **cinco** clases, y sólo
cuenta si vive en **código ejecutable** (no en README, no en comentario, no en fixture de test):

- **(a) SELECTOR** — selector HTML/CSS/DOM o *scraping* atado a un tema o versión concreta.
- **(b) RUTA** — forma de la RUTA URL más allá del *host* (segmentos propios de una instalación).
- **(c) IDP** — flujo de autenticación/SSO atado a un proveedor de identidad concreto.
- **(d) LOCALE** — idioma, formato de fecha o cadena traducida usada como valor de control.
- **(e) IDENTIFICADOR** — formato de matrícula, código de curso o *id* propio de la institución.

Una fila puede caer en varias. **Dominancia** = número de filas con ≥1 acierto en esa clase.

## Predicciones

| id | predicción | dirección sellada por | falsador |
|---|---|---|---|
| `P1090-1` | 🎯 **La central.** De las **10** filas clasificadas «defecto sobreescribible / `∀` con respaldo», **al menos un tercio (≥4)** codea ≥1 particularidad de su instancia de referencia. | medida previa: `patrickemoore` 1/1 | <4 filas |
| `P1090-2` | La clase DOMINANTE **no** será la (b) RUTA sino la **(a) SELECTOR**. | a ciegas en magnitud; dirección por el único caso leído (`ajax.py:69` es parseo) | otra clase domina |
| `P1090-3` | **≥1 fila con grado `∀` por la pregunta UNO resulta NO portable por la pregunta DOS** — las dos preguntas discrepan y no son la misma medida. | `patrickemoore` | 0 discrepancias |
| `P1090-4` | Las filas **multiinstancia/fabricante** (`blend-ed`×2, `pascalhubacher`, `smlfg/ilias-cli`, `nialvape`) puntúan MEJOR en la pregunta dos que las de institución única. | `p1086` | empatan o peor |
| `P1090-5` | **≥1 repositorio de agente de `education` NO presente** en los **6.207** *slugs* ya citados por esta KB aparece en las búsquedas de este pase. | ninguna — a ciegas | 0 nuevos |
| `P1090-6` | EMEA vuelve a tener la capa REGULATORIA más densa del plano y LATAM la más pobre en fuente primaria. | 51 pases | se invierte |
| `P1090-7` | `eur-lex.europa.eu`, `education.ec.europa.eu` y `rm.coe.int` **siguen sin resolver** (39.º pase consecutivo), con control positivo verde en el mismo instante. | 38 pases | resuelven |
| `P1090-8` | De las 23, **≥5 no tienen fichero de licencia en la raíz** del clon. | a ciegas | ≤4 |
| `P1090-9` | **23 de 23 siguen VIVAS** por `git ls-remote`, y el control conocido-falso MUERTO. | `p1089` 23/23 | ≥1 muerta |
| `P1090-10` | La puerta `compose/code/p1090-*/` **caza ≥1 defecto de mi propio instrumento** antes de que el fichero se escriba. | `p1089`, `technology` 62 | 0 defectos |
| `P1090-11` | 🔴 **Predicción sobre el ENTORNO, no sobre el mundo:** si este pase empuja sólo a su rama de sesión, `origin/main` se queda en `next: 8` y **el disparo siguiente repetirá `education` por TERCERA vez**. | observado DOS veces (`p1089`, este pase) | el disparo siguiente procesa `automotive` |
| `P1090-12` | `noise_series_next` **no se toca**: queda en `400`. Este pase no censa tokens de ruido nuevos. | decisión, no predicción | se toca |

🔴 **Lo que este sobre NO predice, dicho aquí para que no se lea como acierto luego:** nada
sobre texto legal en fuente primaria (límite del entorno, `G1089-4`), nada sobre recuentos de
estrellas (`G1089-3`, sin canal byte-verificable) y nada sobre el censo CJK (`G1089-5`, que
este pase NO abre).
