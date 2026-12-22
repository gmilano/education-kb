#!/usr/bin/env python3
"""p1141 - Compara la familia AFIRMADA por la ficha contra la familia del fichero SERVIDO HOY.
Separa COINCIDENCIA EXACTA / GRANULARIDAD (LGPL vs LGPL-3.0) / DESACUERDO REAL."""
import sys, csv, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location("clasificar", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def base(f):  # familia sin version
    for p in ("AGPL", "LGPL", "GPL", "Apache", "BSD", "MPL", "EPL", "EUPL", "ECL",
              "CC0", "CC-BY-SA", "CC-BY", "BUSL", "MIT", "ISC", "Unlicense"):
        if f.upper().startswith(p.upper()): return p.upper()
    return f.upper()

rows = list(csv.reader(open(sys.argv[2], encoding="utf-8"), delimiter="\t"))
out = csv.writer(open(sys.argv[3], "w", newline="", encoding="utf-8"), delimiter="\t")
out.writerow(["slug","clase","afirmada","servida","nombre_fichero","veredicto"])
cnt = Counter(); mis = Counter(); contra_adj = []
for slug, clase, afirma, code, nombre, ruta in rows:
    if code != "200":
        cnt[(clase, "SIN-FICHERO")] += 1
        out.writerow([slug, clase, afirma, "SIN-FICHERO", nombre, "NO-COMPROBABLE"]); continue
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    serv = m.fam(txt)
    if clase == "CONTRADICHO":
        claims = afirma.split("+")
        hit = [c for c in claims if c == serv] or [c for c in claims if base(c) == base(serv)]
        contra_adj.append((slug, claims, serv, hit[0] if hit else "NINGUNA DE LAS DOS"))
        out.writerow([slug, clase, afirma, serv, nombre, "ADJUDICADO"]); continue
    if serv == afirma:            v = "EXACTA"
    elif serv == "DESCONOCIDA":   v = "INSTRUMENTO-CIEGO"
    elif base(serv) == base(afirma): v = "GRANULARIDAD"
    else:                         v = "DESACUERDO"; mis[(afirma, serv)] += 1
    cnt[(clase, v)] += 1
    out.writerow([slug, clase, afirma, serv, nombre, v])

n = sum(v for (c, _), v in cnt.items() if c == "MUESTRA")
print("=== MUESTRA ALEATORIA (seed 1141, 250 slugs del resto) ===")
for k in ("EXACTA","GRANULARIDAD","DESACUERDO","INSTRUMENTO-CIEGO","SIN-FICHERO"):
    v = cnt[("MUESTRA", k)]
    print(f"  {k:20s} {v:4d}   {100*v/n:5.1f} %")
comp = n - cnt[("MUESTRA","SIN-FICHERO")] - cnt[("MUESTRA","INSTRUMENTO-CIEGO")]
d = cnt[("MUESTRA","DESACUERDO")]
print(f"\n  comprobables (texto + instrumento con veredicto): {comp}")
print(f"  TASA DE DESACUERDO REAL sobre comprobables:      {100*d/comp:.1f} %  ({d}/{comp})")
print("\n=== como DESACUERDAN (afirmada -> servida) ===")
for (a, s), c in mis.most_common(): print(f"  ficha dice {a:14s} -> el fichero es {s:16s} x{c}")
print("\n=== LOS 28 CONTRADICHOS, ADJUDICADOS POR EL FICHERO SERVIDO ===")
for slug, claims, serv, hit in sorted(contra_adj):
    mark = "🔴" if hit == "NINGUNA DE LAS DOS" else "🟢"
    print(f"  {mark} {slug:50s} KB:{'/'.join(claims):28s} FICHERO:{serv:14s} gana:{hit}")
