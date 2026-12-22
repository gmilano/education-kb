#!/usr/bin/env python3
"""p1141 / pase 103 - Nominacion 1. Extrae la poblacion «AFIRMA UNA LICENCIA»:
toda fila de TABLA de los tres estantes que lleve slug de github Y un token de familia
en una CELDA. Declara el operador y separa prosa de tabla (leccion #548)."""
import re, sys, csv
from collections import Counter

# Tokens de familia tal y como esta KB los escribe en las celdas.
TOK = [
    ("AGPL-3.0", r"\bAGPL[- ]?3\.0\b"), ("AGPL", r"\bAGPL\b"),
    ("LGPL-3.0", r"\bLGPL[- ]?3\.0\b"), ("LGPL-2.1", r"\bLGPL[- ]?2\.1\b"), ("LGPL", r"\bLGPL\b"),
    ("GPL-3.0", r"\bGPL[- ]?3\.0\b"), ("GPL-2.0", r"\bGPL[- ]?2\.0\b"),
    ("ECL-2.0", r"\bECL[- ]?2\.0\b"),
    ("Apache-2.0", r"\bApache[- ]?2(\.0)?\b"),
    ("MPL-2.0", r"\bMPL[- ]?2\.0\b"), ("EPL-2.0", r"\bEPL[- ]?2\.0\b"),
    ("EUPL-1.2", r"\bEUPL[- ]?1\.2\b"), ("BUSL-1.1", r"\bBUSL[- ]?1\.1\b"),
    ("CC0-1.0", r"\bCC0\b"), ("CC-BY-SA-4.0", r"\bCC[- ]BY[- ]SA[- ]?4\.0\b"),
    ("CC-BY-4.0", r"\bCC[- ]BY[- ]?4\.0\b"),
    ("Unlicense", r"\bUnlicense\b"), ("ISC", r"\bISC\b"),
    ("BSD-3-Clause", r"\bBSD[- ]?3[- ]?Clause\b"), ("BSD-2-Clause", r"\bBSD[- ]?2[- ]?Clause\b"),
    ("MIT", r"\bMIT\b"),
]
NEG = re.compile(r"NINGUNA|DESCONOCIDA|NOASSERTION|SIN-FICHERO|SIN CONCESI", re.I)
SEP = re.compile(r"^\s*\|[\s:|-]+\|\s*$")

def cell_fams(cell):
    # MIT como INSTITUCION, no licencia (939-L: «MIT provenance is not an MIT grant»)
    c = re.sub(r"\b(MIT|Massachusetts Institute of Technology)\s+(University|Media Lab|Press|Sloan|CSAIL)\b", " ", cell)
    c = re.sub(r"\b(founded by|developed at|stewarded by|Harvard and)\s+MIT\b", " ", c, flags=re.I)
    out = []
    for name, rx in TOK:
        if re.search(rx, c, re.I):
            if any(name != o and name in o for o in out):
                continue
            out.append(name)
    return out

rows, prose, tablerows, noslug, neg, ambig = [], 0, 0, 0, 0, 0
for path in sys.argv[1:-1]:
    short = path.split("/")[-2] + "/" + path.split("/")[-1]
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.lstrip().startswith("|"):
            if any(re.search(rx, line, re.I) for _, rx in TOK): prose += 1
            continue
        if SEP.match(line): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        low = [c.lower().strip("`* ") for c in cells]
        if low[:1] in (["agent"], ["repo"], ["name"], ["nombre"], ["project"], ["plataforma"], ["platform"]):
            continue  # CABECERA: nunca es dato (obligacion 57)
        tablerows += 1
        m = re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)", line)
        if not m:
            m = re.search(r"`([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)`", line)
        if not m:
            noslug += 1; continue
        slug = m.group(1).rstrip(".")
        hit = None
        for c in cells:
            f = cell_fams(c)
            if f:
                hit = (c, f); break
        if hit is None:
            continue
        cell, fams = hit
        if NEG.search(cell):
            neg += 1; continue
        if len(fams) > 1:
            ambig += 1
            rows.append((short, i, slug, "AMBIGUA:" + "+".join(fams), cell[:90])); continue
        rows.append((short, i, slug, fams[0], cell[:90]))

w = csv.writer(open(sys.argv[-1], "w", newline="", encoding="utf-8"), delimiter="\t")
for r in rows: w.writerow(r)
firm = [r for r in rows if not r[3].startswith("AMBIGUA")]
slugs = {}
for _, _, s, f, _ in firm: slugs.setdefault(s, set()).add(f)
print(f"filas de TABLA examinadas:                {tablerows}")
print(f"lineas de PROSA con token de licencia:    {prose}   (NO entran: leccion #548)")
print(f"filas de tabla SIN slug extraible:        {noslug}")
print(f"filas con celda NEGATIVA (NINGUNA/etc):   {neg}   (poblacion del p1140, excluida)")
print(f"filas AMBIGUAS (>1 familia en la celda):  {ambig}")
print(f"filas que AFIRMAN exactamente una familia:{len(firm)}")
print(f"SLUGS DISTINTOS que afirman licencia:     {len(slugs)}")
intra = {s: v for s, v in slugs.items() if len(v) > 1}
print(f"slugs donde esta KB se CONTRADICE a si misma: {len(intra)}")
for s, v in sorted(intra.items()): print(f"    {s:52s} {sorted(v)}")
print("\n=== reparto por familia afirmada (slugs distintos) ===")
c = Counter(sorted(v)[0] for v in slugs.values())
for k, n in c.most_common(): print(f"  {k:16s} {n}")
