# Fixtures de la puerta del `p1119`

Se versionan **a propósito**, y el motivo es `Pattern 55`: *un control negativo más pequeño que los
datos reales no puede cazar un defecto de ESCALA*. Un recorte de estos ficheros dejaría de probar lo
que prueban.

| Fichero | Origen | Licencia del origen | Qué control sostiene |
|---|---|---|---|
| `lexilingo_07_vocabulary_anki.json` | `github.com/InfinityZero3000/LexiLingo` | **MIT** (`LICENSE` de `1.069 B`, titular `Nguyen Thang`) | **`G1`** — control negativo de la mina `#402`: `1.155.118 B` en los que «European Union» (definición de *euro*) y «not used» (definición de *fresh*) están a `61.044` caracteres |
| `companion-space_THIRD_PARTY_NOTICES.md` | `github.com/Johnson-Durui/Companion-Space` | **Apache-2.0** | **`G2`/`G3`** — regresión: el arreglo de `#402` NO debe matar el verdadero positivo (MiniMax H3 Sección V.4) |

Ambas licencias permiten la redistribución conservando el aviso de copyright; los avisos viajan
dentro de los propios ficheros.
