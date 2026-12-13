#!/usr/bin/env python3
"""p1083 — leer la licencia POR BYTES via raw.githubusercontent.com, que SI
resuelve, mientras `gh api repos/{owner}/{repo}/contents` sigue REFUSADO.

Prueba P1083-10: toda Apache-2.0 debe reducirse a la concesion 9.986 B /
b3d6253ef414 publicada por p1082; toda MIT debe colapsar a un hash unico
entre duenos independientes una vez quitada la linea Copyright (c) ...
"""
import hashlib, re, subprocess, json

CANDIDATOS = [
    ("vishalsachdev/canvas-mcp", "main"),
    ("Faixiang/Moodle-MCP", "main"),
    ("boyuchengz/canvas-mcp", "main"),
    ("Selleo/mentingo", "main"),
    ("RohanMuppa/brightspace-mcp-server", "main"),
    ("peancor/moodle-mcp-server", "main"),
    ("G36maid/moodle-mcp", "main"),
    ("CaioCastro1/usp-mcp", "main"),
    ("SaadRahman01/claude-moodle-dev", "main"),
    ("kaorii-ako/Shiori-v1", "main"),
]
NOMBRES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "LICENCE"]


def baja(repo, rama, fich):
    url = f"https://raw.githubusercontent.com/{repo}/{rama}/{fich}"
    r = subprocess.run(["curl", "-sS", "-f", "-L", "--max-time", "25", url],
                       capture_output=True, timeout=40)
    return r.stdout if r.returncode == 0 else None


def colapsa(b):
    """Colapsa todo run de blancos a un espacio: mata el re-sangrado y el
    ajuste de linea, que es la causa del punto ciego de p1082."""
    return re.sub(rb"\s+", b" ", b).strip()


def sin_copyright(b):
    """Quita la linea de copyright: la clausula LOAD-BEARING segun la flota."""
    out = [l for l in b.split(b"\n")
           if not re.match(rb"\s*Copyright\s*(\(c\)|\xc2\xa9)?\s*\d", l, re.I)]
    return colapsa(b"\n".join(out))


def h(b):
    return hashlib.sha256(b).hexdigest()[:12]


res = {}
print(f"{'repo':<40}{'fich':<13}{'bytes':>8} {'sha12 crudo':<14}"
      f"{'sha12 sin-copyright':<22}familia")
for repo, rama in CANDIDATOS:
    got = None
    for n in NOMBRES:
        b = baja(repo, rama, n)
        if b:
            got = (n, b)
            break
    if not got:
        print(f"{repo:<40}{'(ninguno)':<13}{'-':>8}")
        res[repo] = {"fichero": None}
        continue
    n, b = got
    t = colapsa(b).lower()
    fam = ("Apache-2.0" if b"apache license" in t else
           "MIT" if b"permission is hereby granted, free of charge" in t else
           "GPL-3.0" if b"gnu general public license" in t and b"version 3" in t
           else "OTRA")
    sc = sin_copyright(b)
    print(f"{repo:<40}{n:<13}{len(b):>8} {h(b):<14}{h(sc):<22}{fam}")
    res[repo] = {"fichero": n, "bytes": len(b), "sha12_crudo": h(b),
                 "sha12_colapsado": h(colapsa(b)),
                 "sha12_sin_copyright": h(sc), "familia": fam}

# agrupar: ¿colapsan las MIT a UN hash entre duenos independientes?
from collections import Counter
mit = {k: v for k, v in res.items() if v.get("familia") == "MIT"}
print(f"\n=== P1083-10, lado MIT: {len(mit)} ficheros de "
      f"{len({k.split('/')[0] for k in mit})} duenos independientes ===")
print("  tamanos crudos distintos :", len({v['bytes'] for v in mit.values()}))
print("  hashes crudos distintos  :", len({v['sha12_crudo'] for v in mit.values()}))
c = Counter(v["sha12_sin_copyright"] for v in mit.values())
print("  hashes SIN copyright     :", dict(c))
print("  -> COLAPSA A UNO:", "SI" if len(c) == 1 else f"NO ({len(c)} grupos)")
json.dump(res, open("bytes_p1083.json", "w"), indent=1)
