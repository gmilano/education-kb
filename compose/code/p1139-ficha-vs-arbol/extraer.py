#!/usr/bin/env python3
"""p1139 / pase 101 - G1138-7.
Extrae pares (slug, licencia AFIRMADA) de las filas de tabla de agents/top.md y
repos/foundations.md. Operador declarado: una fila es una linea que empieza por '|'
y contiene github.com/<owner>/<repo>; la licencia afirmada es el PRIMER token SPDX
reconocido en la fila. Sin red."""
import re, sys, json

SPDX = [
    "AGPL-3.0","LGPL-3.0","GPL-3.0","GPL-2.0","Apache-2.0","BSD-3-Clause","BSD-2-Clause",
    "MPL-2.0","EPL-2.0","EUPL-1.2","EUPL","BUSL-1.1","CC0-1.0","CC0","CC-BY-SA-4.0",
    "CC-BY-4.0","Unlicense","ISC","MIT-0","MIT","NOASSERTION","Zlib","Artistic-2.0",
]
# marcadores de AUSENCIA declarada por la propia KB
ABSENT = re.compile(r"sin fichero|NINGUNA|sin licencia|no tiene licencia", re.I)

SLUG = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")

def norm(repo):
    return re.sub(r"[.,);:\]`*]+$", "", repo)

def claim_of(line):
    if ABSENT.search(line):
        return "NINGUNA"
    for tok in SPDX:
        if re.search(r"(?<![A-Za-z0-9.-])" + re.escape(tok) + r"(?![A-Za-z0-9-])", line):
            return tok
    return None

def main(paths):
    rows = {}
    for p in paths:
        for n, line in enumerate(open(p, encoding="utf-8"), 1):
            if not line.startswith("|"):
                continue
            m = SLUG.search(line)
            if not m:
                continue
            owner, repo = m.group(1), norm(m.group(2))
            if repo.lower() in ("", "."):
                continue
            slug = f"{owner}/{repo}"
            c = claim_of(line)
            if c is None:
                continue
            # primera afirmacion gana; se registra el origen
            rows.setdefault(slug, {"slug": slug, "claim": c, "src": f"{p}:{n}"})
    return rows

if __name__ == "__main__":
    rows = main(sys.argv[1:])
    print(json.dumps(rows, ensure_ascii=False, indent=1))
