# `p1097` (pase 59) — Puerta del censo hindi por CLASE DE TOKEN

## Qué mide

La nominación `#1` de `p1096` mandó censar en hindi **empezando por la escritura nativa**, que es
lo contrario de lo que la receta `P685` aconseja, y **declarar antes** cuántos *tokens* por clase
y en qué orden. Esta puerta es el instrumento con el que se adjudicó.

Tres clases de *token*, declaradas en `compose/predicciones_p1097.md` **antes** de la primera
búsqueda web y de la primera llamada a la API de GitHub:

| clase | qué es | *tokens* | orden de medición |
|---|---|---|---|
| **B** | escritura nativa (devanagari) | `शिक्षा` `विद्यालय` `छात्र` `पाठशाला` | **1.º** |
| **A** | nombre de producto / acrónimo | `diksha` `swayam` `epathshala` `udise` | **2.º** |
| **C** | transliteración latina | `vidyalaya` `shiksha` `pathshala` | **3.º** |

## Dos ejes, deliberadamente separados

`p1095` publicó «3,5 % de contaminación» cuando esa cifra era su **cota superior**, porque mezcló
dos preguntas. Aquí van separadas y nunca se suman:

1. **CONTAMINACIÓN** — ¿la fila pertenece al dominio educativo, sí o no?
2. **REUTILIZABILIDAD** — de las educativas, ¿puede un tercero construir encima?

Un sitio web de UNA escuela es **educativo** y **no reutilizable**. Son seis códigos educativos
(`PLATAFORMA`, `AGENTE`, `DATOS`, `ESCUELA_UNICA`, `CURSO_MATERIAL`, `ONG_FOLLETO`) y cinco de
contaminación (`NOMBRE_PROPIO`, `PERFIL`, `HOMOGRAFO`, `SPAM_PLANTILLA`, `POLITICO`).

## Por qué el defecto es RESTRICTIVO

`clasificar()` falla hacia abajo a propósito:

- *token* que es **nombre de pila indio** (`diksha`, `swayam`) sin adjudicar ⇒ `NOMBRE_PROPIO`
  (contaminación);
- cualquier otro *token* sin adjudicar ⇒ `ESCUELA_UNICA` (educativo pero **no** reutilizable).

⇒ **Omitir una fila nunca infla el rendimiento de su clase.** Una fila sólo cuenta como
reutilizable si está nombrada a mano en `adjudicacion.py` con evidencia en su descripción.

## Ficheros

| fichero | qué es |
|---|---|
| `gate.py` | códigos, reglas deterministas, `clasificar()`, `resumen_por_clase()` y `concede_por_bytes()` |
| `adjudicacion.py` | adjudicación explícita por `slug`, auditable a mano |
| `test_gate.py` | los asertos. **Se ejecuta:** `python3 -I test_gate.py <rows.jsonl>` |
| `snapshot.p1097.json` | **ENTRADA COMPLETA** de las 372 filas + veredicto + vía |

## Resultado (0 rojos al cerrar)

| clase | filas | contaminación | reutilizables | **reut. + licenciadas** |
|---|---|---|---|---|
| **B** | 99 | 14,1 % | 9 | **2** |
| **A** | 153 | 41,2 % | 36 | **7** |
| **C** | 120 | **3,3 %** | 58 | **13** |

## Los dos rojos que esta puerta cazó, y que se CONSERVAN

- **`B1` — 8 *slugs* fantasma.** La adjudicación se escribió leyendo una tabla **truncada en
  pantalla**, y ocho nombres salieron cortados. Un *slug* mal copiado se comporta como «no
  adjudicado» y por tanto **falla silencioso y restrictivo**: la fila desaparece del recuento sin
  avisar. Uno de los ocho estaba mal porque **el repositorio de origen escribe «Pyhton»**.
- **`Db2` — un `LICENSE` de CERO BYTES.** Mi primer bucle de verificación comprobaba la
  **presencia** del fichero y declaró «CON licencia» para `me-anurag/Deep-Learning-NPTEL`.
  **Falla PERMISIVO**, que es el sentido peor. De ahí `concede_por_bytes()`, que exige bytes y
  texto y nunca el nombre.

## Obligación 79: pagada para ESTE *snapshot*

`G1096-2` señaló que `snapshot.p1096.json` guarda **la conclusión y no la prueba** (sus filas sólo
tienen `slug`, `p1095`, `p1096`, `coincide`). Aquí cada fila guarda **todos** los campos que el
clasificador consume (`slug`, `token`, `clase`, `stars`, `lic`, `desc`, `lang`, `pushed`) más el
veredicto y la vía. Comprobado: **372/372 veredictos re-derivados desde el fichero, sin red.**
