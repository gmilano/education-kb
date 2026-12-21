# `gpl3-bom-delta` — puerta de `G1121-1` (pase 84, `p1122`)

## Qué laguna paga

El `p1121` midió **`4` bytes de diferencia entre dos cuerpos `GPL-3.0`**
(`35.153` vs `35.149 B`) y **se negó a afirmar la causa sin medirla**, dejándola
abierta como `G1121-1`. Esta puerta la cierra.

## Qué se midió, con qué

Dos árboles **clonados en somero y leídos por bytes** (clonar y leer **no** es
ejecutar; `0` paquetes de terceros instalados):

| Fichero | Repositorio | Bytes | `sha256₁₂` |
|---|---|---|---|
| `A/LICENSE` | `Berserk-hub150/moodle-ai-skill-navigator` | `35.153` | `ebdc0e5b7005` |
| `B/LICENSE` | `plastic-labs/tutor-gpt` | `35.149` | `3972dc9744f6` |

**Resultado:** los `4` bytes son **un BOM UTF-8 (`ef bb bf`, 3 B) al principio de
`A` más un salto de línea final sobrante (1 B)**. Quitados los dos, `A` y `B`
son **byte a byte idénticos**, `sha256₁₂ 3972dc9744f6`. **`0` diferencias de
contenido normativo:** `5.644` palabras en ambos, `0` CRLF en ambos, `0` líneas
con espacio final en ambos.

## La trampa que esta puerta codifica

Esta KB **ya tenía escrito**, en `agents/top.md`, para **otro** par de cuerpos:
«**`4 B` de `https` + deriva de URL**». **La magnitud encaja y el mecanismo no.**
Medido aquí: **`https://` aparece `4` veces en AMBOS ficheros y `http://` `0`
veces en ambos** ⇒ la cuenta de `https` **no puede explicar ningún delta**,
porque es idéntica en los dos lados. `magnitude_coincidence()` existe para que
la coincidencia sea **detectable**, nunca para que se tome por causa.

⇒ 📌 **Regla que la puerta impone: un delta de bytes está EXPLICADO sólo cuando
una normalización NOMBRADA y REVERSIBLE deja los dos cuerpos byte a byte
iguales.** Una magnitud que simplemente *coincide* con un conteo hallado en el
texto no es una explicación. `test_B2`/`test_B3` fijan que la igualdad de
palabras es **necesaria pero no suficiente**.

## El fallo propio que la puerta conserva

🔴 **La primera versión de `word_count()` contaba sobre bytes CRUDOS y reportó
que los dos cuerpos diferían en palabras, contradiciendo a `wc -w`, que los da
iguales.** Lo cazó `test_A3` en rojo. **Causa: `wc -w` en locale UTF-8 trata
`U+FEFF` como espacio en blanco; `bytes.split()` no tiene esa noción y pega el
BOM a la primera palabra.** `5.644` contra `5.645`, mismos ficheros.
🟢 **El caso se CONSERVA en `test_C1` en vez de borrarse**, porque el conteo de
palabras resulta ser propiedad del par (fichero, operador), no del fichero.

## Cómo correrla

```
cd compose/code/gpl3-bom-delta && python3 -m pytest test_gate.py -q
```

**Estado en el `p1122`: `9` de `9` en verde**, y ejecutada además contra los dos
ficheros reales (`explained: true`, `raw_delta: 4`, `bom: [true, false]`,
`words: [5644, 5644]`, `raw_words: [5645, 5644]`).

## Lo que esta puerta NO afirma

🔴 **No afirma que un BOM rompa la detección de licencia.** Se comprobó y es
**falso**: `Berserk-hub150/moodle-ai-skill-navigator` sale **`GPL-3.0` limpio**
en `search/repositories` **pese al BOM**. El `NOASSERTION` de este plano viene de
licencias **no-software** (`education-agent-skills`, `CC BY-SA 4.0`), no de bytes
invisibles. **Es un resultado negativo y se publica como tal.**
