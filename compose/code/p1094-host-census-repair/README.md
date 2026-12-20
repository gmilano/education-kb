# Puerta `p1094` — reparación del censo de literales de *host*

**Esta puerta no mide educación. Mide el INSTRUMENTO** con el que `p1089`–`p1093`
contaron literales de *host* y adjudicaron el eje de federación.

## Cómo correrla

```
python3 -I test_gate.py                       # 48/48 asertos
python3 -I run_axis_repaired.py <base> <manifiesto>
```

El manifiesto es `directorio|owner/repo` por línea, **explícito** (`D12` de `p1093`:
no derivar el *slug* del nombre del directorio).

## Las cinco reparaciones, y qué las encontró

| | reparación | la encontró | efecto medido |
|---|---|---|---|
| `R1` | TLD reservados RFC 2606 (`.example`, `.test`, `.invalid`) | `andreferrazz/escoladobreno-mcp` | `client.example` y `x.example` salían `REAL_INSTANCE`, y viven en `test/` |
| `R2` | ficheros de bloqueo de dependencias | `KaioBorgesDev/siga-mcp` | `4` de sus `5` literales «reales» eran campos `funding` de npm |
| `R3` | host de documentación **multilingüe** | `bzsantos/adaptive-Llama-agente-tutor` | `api.tutor.instituicao.edu` ⇒ `INSTITUTION`. **Volteó un veredicto** |
| `R4` | el resolutor DNS **no** es instrumento aquí | mi propio candidato | no resuelve ni `siga.cps.sp.gov.br`, que es un campus real |
| `R5` | terceros empaquetados + **dominio de validez** | el absurdo de la cifra | `164` literales «reales» que eran documentación de jQuery |

## El resultado que importa

- **Las 4 filas LATAM restauradas:** `10` literales «reales» → `3`. **Un veredicto
  volteado de `4`** (`INSTITUTION` → `PLATFORM_PURE`).
- **Las 14 indonesias:** `701` → `213`. **El `69,6 %` del censo de *hosts* era
  artefacto del instrumento.** El eje resulta **no aplicable en `5` de `14`**.

## La dirección del sesgo, que es lo que lo hace grave

`R3` es monolingüe: reconoce `school.edu` y no `instituicao.edu`, que es **la misma
palabra en portugués**. Un detector de marcadores de documentación escrito sólo en
inglés **sobre-informa `INSTITUTION` exactamente en los repositorios que no publican
en inglés** — LATAM y APAC. No es ruido simétrico: tiene signo, y el signo apunta
hacia la conclusión que `55-L5` publicó.

## Casos rojos CONSERVADOS

`A6` (`example.com` no lleva TLD reservado — lo caza `p1091`, no `R1`), `B5`
(`package.json` **sí** es del autor), `C7`–`C9` (campus reales que no deben caer como
documentación), `C11` (`escuela.gov.co` exige las DOS condiciones), `C12` (`preescuela`
no es `escuela` — el defecto `D6` de `p1093` evitado por construcción), `D6`–`D8`
(`p1091` conserva autoridad; la procedencia manda sobre el literal), `F5`–`F7`.

## Defectos PROPIOS cazados, escritos y conservados

- **`D-propio-1`** — declaré `ESPERADOS = 34` y la suite ejecutaba `37`. **El control
  de recuento `D11` que `p1093` instauró funcionó al primer intento.**
- **`D-propio-2`** — `D7` reaparecido en mi puerta: pasé `g91` como `prior` y perdí la
  comprobación `wellformed()` de `g92`; el literal `backend` (sin punto) salió
  `REAL_INSTANCE`. **Una reparación en la capa equivocada retira una capacidad que el
  instrumento viejo ya tenía.**
- **`D-propio-3`** — mi `grep` de familia marcaba **GPL-3.0 como AGPL**, porque el §13
  de la GPL-3.0 *menciona* la Affero. **Lo cazó la constante de bytes al discrepar del
  `grep`**, no un aserto.
- **`D-propio-4`** — el resolutor DNS como discriminador (ver `R4`).
- **`D-propio-5`** — el eje aplicado fuera de su clase de calibración.
