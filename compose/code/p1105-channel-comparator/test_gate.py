"""Puerta de asertos de `p1105`. Se ESCRIBE y se EJECUTA.

`python3 -I` no pone el directorio del script en `sys.path` (lo aprendio
`p1104` a costa de una iteracion), asi que se inserta a mano.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gate import (  # noqa: E402
    classify_channel,
    verdicts_in,
    by_channel,
    dissolves,
    permissive_over_restrictive,
)

GREEN = []
RED = []
NEG = 0


def check(name, got, want, negative=False):
    global NEG
    if negative:
        NEG += 1
    if got == want:
        GREEN.append(name)
    else:
        RED.append(f"{name}: got {got!r} want {want!r}")


def row(cell):
    return {"cell": cell}


# ---------------------------------------------------- clasificador de canal
check("A1 api-explicito", classify_channel("API says NOASSERTION"), "API")
check("A2 bytes-por-fichero", classify_channel("**Apache-2.0 (por fichero)**"), "BYTES")
check("A3 bytes-sha", classify_channel("19 B · `sha256:1fce`"), "BYTES")
check("A4 manifiesto", classify_channel("`package.json` dice MIT"), "MANIFEST")
check("A5 readme", classify_channel("el README afirma MIT"), "README")
check("A6 sin-canal", classify_channel("Apache-2.0"), "UNSPECIFIED")
# CONTROLES NEGATIVOS del clasificador
check("A7 NEG prosa-vacia", classify_channel(""), "UNSPECIFIED", negative=True)
check("A8 NEG palabra-suelta", classify_channel("una plataforma educativa"), "UNSPECIFIED", negative=True)
check("A9 NEG api-en-otra-palabra", classify_channel("rapido"), "UNSPECIFIED", negative=True)
check("A10 NEG no-inventa-bytes", classify_channel("MIT"), "UNSPECIFIED", negative=True)

# ---------------------------------------------------- extractor de veredicto
check("B1 un-veredicto", verdicts_in("Apache-2.0"), ["Apache-2.0"])
check("B2 dos-veredictos", verdicts_in("`NOASSERTION`→**Apache-2.0 real**"),
      ["NOASSERTION", "Apache-2.0"])
check("B3 dedup", verdicts_in("MIT y MIT"), ["MIT"])
check("B4 agpl-no-se-come-gpl", verdicts_in("AGPL-3.0"), ["AGPL-3.0"])
# CONTROLES NEGATIVOS del extractor
check("B5 NEG sin-veredicto", verdicts_in("una plataforma viva"), [], negative=True)
check("B6 NEG mit-dentro-de-palabra", verdicts_in("transmitir"), [], negative=True)
check("B7 NEG licencia-generica", verdicts_in("tiene licencia"), [], negative=True)
check("B8 NEG vacio", verdicts_in(""), [], negative=True)

# ---------------------------------------------------- disolucion
frappe = [
    row("🔴 **«GPL-3.0» EN 19 BYTES** `master/license.txt` · **19 B** · `sha256:1fce`"),
    row("API says `NOASSERTION` **because** of it"),
    row("GPL-3.0 (`license.txt`: \"License: GNU GPL V3\")"),
]
ok, why = dissolves(frappe)
check("C1 frappe-se-disuelve", ok, True)

olat = [
    row("Apache-2.0"),
    row("`NOASSERTION`"),
    row("**Apache-2.0 (por fichero)**"),
]
ok, why = dissolves(olat)
check("C2 olat-se-disuelve", ok, True)

# CONTROL NEGATIVO central: un conflicto REAL dentro del MISMO canal
# NO debe disolverse. Si este aserto pasa a verde por error, el comparador
# estaria disolviendo todo y la medida no valdria nada.
real = [
    row("`LICENSE` dice MIT"),
    row("`LICENSE` dice GPL-3.0"),
]
ok, why = dissolves(real)
check("C3 NEG conflicto-real-sobrevive", ok, False, negative=True)

real2 = [
    row("`package.json` declara MIT"),
    row("`package.json` declara Apache-2.0"),
]
ok, why = dissolves(real2)
check("C4 NEG conflicto-manifiesto-sobrevive", ok, False, negative=True)

# CONTROL NEGATIVO: celda sin canal que afirma algo que ningun canal sostiene
orphan = [
    row("`LICENSE` dice GPL-3.0"),
    row("MIT"),
]
ok, why = dissolves(orphan)
check("C5 NEG huerfano-sobrevive", ok, False, negative=True)

# ---------------------------------------------------- direccion peligrosa
danger = [
    row("`LICENSE` de 1.200 B dice GPL-3.0"),
    row("MIT"),
]
hit, why = permissive_over_restrictive(danger)
check("D1 detecta-permisivo-sobre-restrictivo", hit, True)

safe = [
    row("`LICENSE` de 1.100 B dice Apache-2.0"),
    row("Apache-2.0"),
]
hit, why = permissive_over_restrictive(safe)
check("D2 NEG permisivo-coherente-no-salta", hit, False, negative=True)

safe2 = [
    row("`LICENSE` dice GPL-3.0"),
    row("GPL-3.0"),
]
hit, why = permissive_over_restrictive(safe2)
check("D3 NEG restrictivo-coherente-no-salta", hit, False, negative=True)

safe3 = [row("Apache-2.0")]
hit, why = permissive_over_restrictive(safe3)
check("D4 NEG sin-canal-autoritativo", hit, False, negative=True)

# ---------------------------------------------------- by_channel
bc = by_channel(frappe)
check("E1 frappe-tiene-bytes-y-api", sorted(bc.keys()), ["API", "BYTES"])

if __name__ == "__main__":
    print(f"VERDES: {len(GREEN)}")
    print(f"ROJOS:  {len(RED)}")
    print(f"CONTROLES NEGATIVOS: {NEG}")
    for r in RED:
        print("  🔴", r)
    print("TOTAL:", len(GREEN) + len(RED))
    sys.exit(1 if RED else 0)
