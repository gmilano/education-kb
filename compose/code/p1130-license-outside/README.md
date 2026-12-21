# `p1130` — censo de licencia declarada FUERA del fichero de licencia

Paga la nominación `1` del `p1129` (laguna `G1129-2`). Población de `24` *slugs* fijada en
`compose/predicciones_p1130.md` ANTES de correr.

Etapas, **todas conservadas, las fallidas incluidas, porque la secuencia es el hallazgo** (`T534`, `P821`):

| Guion | Qué hace | Cómo falla |
|---|---|---|
| `symref.sh` | rama por defecto REAL por `git ls-remote --symref` | 🔴 primera versión tomaba el `sha` con `/HEAD$/` y devolvía el literal `ref:` (ruido `#467`) |
| `read_outside.sh` | lee `README.md`, `package.json`, `pyproject.toml`, `setup.py` por `raw.githubusercontent.com` | 🔴 **PERMISIVO**: cuenta licencias de DEPENDENCIAS (ruido `#469`) |
| `section_scope.sh` | exige que el nombre esté bajo encabezado de licencia | 🔴 **RESTRICTIVO**: se le escapan `#### LICENSE` y `## 📄 Licencia` (ruido `#470`) |
| `license_gate_v4.sh` | «corrección» con `BEGIN{IGNORECASE=1}` | 🔴 **NO-OP SILENCIOSO**: `mawk` lo ignora, `exit 0`, recuento `9`→`4` (ruido `#471`) |
| `license_gate_v5.sh` | portable con `tolower()`, excluye filas de tabla | 🟢 la que sostiene el número publicado |
| `tally.sh` | recuento mecánico final | — |

**Resultado:** grupo A `1`/`5`, grupo B `14`/`19`, total **`15`/`24`**.
**`inline_grant_eduagentx.txt`** es la prueba de `92-L1`: la concesión MIT que vive dentro del `README` de
`EduAgentX-Remake/EduAgentX-BackEnd`, **`164` palabras normalizadas**.

🔵 **Los `payload/` descargados NO se versionan** (precedente del `p1129`): son ficheros de terceros y se
vuelven a bajar corriendo los guiones.
