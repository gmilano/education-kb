# `p1108` — identidad de concesión, siete ejes de presentación cerrados

**Pase 70 de `education`, 2026-12-20.**

## Qué hay aquí

| fichero | qué es |
|---|---|
| `grant_id2.py` | la capa sobre `p1075-licence-identity`: cierra 7 ejes de división ESPURIA |
| `extract_pairs.py` | extrae `(slug, bytes, sha256₁₂)` de los 8 ficheros vivos, con OPERADOR declarado |
| `harvest.py` | cosecha concesiones por `raw.githubusercontent.com`, escalón completo de 13 nombres |
| `gate.py` | 11 asertos sobre el *snapshot*; `--red` los re-mide contra la red |
| `test_gate.py` | 14 pruebas del NORMALIZADOR (no del *snapshot*) |
| `snapshot-grants.json` | 43 ficheros de concesión de 38 *slugs*, con los tres canales |
| `snapshot-census60.json` | censo de licencia sobre muestra aleatoria de 60 |
| `slugs39.txt` / `sample60.txt` | las dos poblaciones, para reproducir |

## El resultado, en una línea

**Sobre los mismos 43 ficheros: el canal crudo distingue `39` concesiones, `p1075` distingue `21`,
`grant_id2` distingue `17`.** El crudo sobre-cuenta `2,29×`; `p1075`, `1,24×`.

## Cómo reproducirlo

```bash
cd <raiz del repo>                       # las rutas son relativas a la raiz
python3 -I compose/code/p1108-grant-class/gate.py          # sobre snapshot, sin red
python3 -I compose/code/p1108-grant-class/test_gate.py     # pruebas del normalizador
python3 -I compose/code/p1108-grant-class/gate.py --red    # re-mide contra la red (~75 s)
shuf --random-source=<(yes p1108) -n 60 poblacion.txt       # la muestra, semilla declarada
```

⚠️ **`python3 -I` no pone el directorio del *script* en `sys.path`**: los módulos lo insertan a mano.

## Los siete ejes, con el par real que descubrió cada uno

1. **título** — `The MIT License (MIT)` vs `MIT License` · `All-Hands-AI/OpenHands`
2. **ruta de URL** — `/philosophy/` vs `/licenses/why-not-lgpl.html` · `moodle` vs `django-ledger`
3. **markdown-ificación** — `## Preamble` + 88 entidades HTML · `moodle-local_accessibility`
4. **comillas tipográficas** — `“Software”` vs `"Software"` · `OpenHands`
5. **marcado en línea** — `* **a)**` vs `a)` · el mismo `LICENSE.md`
6. **comilla grave de GNU** — `` `Program' `` vs `'Program'`
7. **autoenlace, hasta PUNTO FIJO** — la GPL ya trae ángulos y el `.md` los envuelve otra vez

🔴 **El eje 3 se nombró primero «subrayado setext» desde un síntoma de 30 B y cerrarlo no fusionó
nada: el eje real eran cuatro sub-ejes y el dominante eran las entidades HTML.** El eje 7 era el
último defecto en pie y **pesaba cuatro caracteres**.

## Lo que NO fusiona, a propósito

El añadido de `openedx/edx-platform` (*«EdX Inc. wishes to state…»*), `MIT` vs `AGPL-3.0`,
`GPL-3.0` vs `AGPL-3.0` y la restricción de uso del NOMBRE de `mbulat/plutus`.
**La mitad de `test_gate.py` son asertos de NO-fusión: un normalizador sin ellos es un borrador de
resultados.**

## Contaminación declarada

El patrón `owner/repo` casa también el nombre *frankenstyle* de un ajuste de Moodle:
`logstore_standard/loglifetime` **no es un repositorio**. **1 de 39 = 2,6 %**, cazado por `gate.py`
EN ROJO antes del *commit*, y conservado como prueba.
