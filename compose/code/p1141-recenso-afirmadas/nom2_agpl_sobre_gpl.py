#!/usr/bin/env python3
"""p1141 - Nominacion 2: cuenta las RECETAS de compose/patterns.md que cablean una
restriccion de RED (AGPL) sobre un repositorio que el fichero servido dice GPL (no A).
Operador declarado: se trocea el fichero en bloques por encabezado ^#{2,5} `?P<n>` o
`Pattern <n>`; dentro de cada bloque se busca co-ocurrencia slug + token AGPL."""
import re, sys
from collections import defaultdict
# Adjudicados GPL-* por el fichero SERVIDO en este pase (no AGPL):
GPL_REAL = {
 "GibbonEdu/core":"GPL-3.0", "Lumieducation/H5P-Nodejs-library":"GPL-3.0",
 "moodle/moodle":"GPL-3.0", "pascalhubacher/ilias-mcp":"GPL-3.0",
 "plastic-labs/tutor-gpt":"GPL-3.0", "OS4ED/openSIS-Classic":"GPL-2.0",
}
txt = open(sys.argv[1], encoding="utf-8").read().splitlines()
HEAD = re.compile(r"^#{2,5} +`?(P\d+|Pattern \d+)`?")
blocks, cur, name = [], [], "(preambulo)"
for l in txt:
    mh = HEAD.match(l)
    if mh:
        blocks.append((name, cur)); name = mh.group(1); cur = []
    cur.append(l)
blocks.append((name, cur))
print(f"bloques de receta troceados: {len(blocks)-1}  (operador declarado en el docstring)")
hits = defaultdict(list)
for bname, body in blocks:
    b = "\n".join(body)
    for slug, real in GPL_REAL.items():
        if slug in b and re.search(r"\bAGPL\b", b):
            # ¿la mencion de AGPL esta en la MISMA linea o en una linea que nombre el slug?
            near = [l for l in body if slug in l and re.search(r"\bAGPL\b", l)]
            hits[bname].append((slug, real, "MISMA-LINEA" if near else "mismo-bloque"))
print(f"\n=== RECETAS con co-ocurrencia (slug GPL real + token AGPL) ===")
mismalinea = 0
for b, v in sorted(hits.items()):
    for slug, real, prox in v:
        flag = "🔴" if prox == "MISMA-LINEA" else "🟡"
        if prox == "MISMA-LINEA": mismalinea += 1
        print(f"  {flag} {b:14s} {slug:38s} fichero={real:9s} {prox}")
print(f"\nRECETAS distintas afectadas: {len(hits)}")
print(f"co-ocurrencias en MISMA LINEA (las que de verdad cablean mal): {mismalinea}")
