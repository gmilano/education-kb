# `p1127` (pase 89) — puerta de CONCESION POR (REPO, RAMA)

Paga la nominacion 2 del `p1126` (`G1126-3`: ninguna de las `935`+ tablas de esta KB dice de que
RAMA leyo los bytes de la licencia).

## Operadores, declarados antes de medir (`62-L2`)

| # | Operador | Para que | Discrimina? |
|---|---|---|---|
| 1 | `git ls-remote --heads <url>` | censo de ramas por slug | SI — control inventado `gmilano/repo-inventado-control-p1127` da `exit 128`, `0` refs |
| 2 | `git ls-remote --symref <url> HEAD` | **rama POR DEFECTO sin API** | SI — el inventado da `exit 128`, `NULL` |
| 3 | `curl -s` a `raw.githubusercontent.com/<slug>/<rama>/<fichero>` | concesion POR BYTES de UNA rama | SI — `404` por rama cruzada |
| 4 | `gh api -X GET search/repositories -f q="repo:<slug>"` | estrellas / licencia declarada | **NO del todo: da `422` sobre repos VIVOS Y PUBLICOS** |

⛔ `curl -sI` **no se corrio**: sexto pase a `403` incluido el control inventado ⇒ cero bits.

## Ficheros

- `census.sh` + `slugs.txt` -> `branch_census.tsv`: los `322` slugs de `verticals/solutions.md`
  (+`3` controles). Campos: `slug`, `exit`, `n_ramas`, `tiene_main`, `tiene_master`.
- `default_branch.sh` -> `anchors_db.tsv`, y las colas `q_both.txt` / `q_neither.txt`.
- `grant_by_branch.sh` -> `grant_both.tsv`: concesion en `main` Y en `master` de los `8` que
  tienen las dos.
- `grant_default.sh` -> `anchors_grant.tsv`: concesion leida de la rama POR DEFECTO de `16` anclas.

## 🔴 Defecto de MI PROPIO instrumento, cazado por un control conocido-verdadero

`grant_by_branch.sh` midio `etsis main/LICENSE.md` = **`1.113 B`**, `sha256₁₂ 8d66d7d7f8cc`.
El `p1126` publico **`1.114 B`**, `sha256₁₂ 8f8a3e4bfffc`. **El `p1126` tiene razon y yo no.**
Causa: `$(...)` **elimina los saltos de linea finales**, asi que mi contador perdia exactamente el
`\n` de cierre. `grant_default.sh` escribe a fichero (`curl -o`) y reproduce `1.114 B /
8f8a3e4bfffc`. 🟢 **El GPL de `master` salio identico en las dos versiones (`35.146 B`,
`c53a65c2fd56`) porque ese fichero NO termina en salto de linea** — es decir el desajuste no era una
constante, era dependiente del fichero, y por eso una sola comprobacion no lo habria distinguido
de un error de red.

⇒ 📌 **Toda cifra de bytes de esta KB medida por sustitucion de comandos esta sesgada a la baja en
`0` o `1 B` segun el fichero.** Las de `anchors_grant.tsv` NO lo estan.
