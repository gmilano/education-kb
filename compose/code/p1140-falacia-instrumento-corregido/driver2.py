import sys, importlib.util, csv
from collections import Counter
def load(p, name):
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ing = load(sys.argv[1], "ing"); fix = load(sys.argv[2], "fix")
rows = list(csv.reader(open(sys.argv[3], encoding="utf-8"), delimiter="\t"))
dis_i = Counter(); tot = Counter(); mis = Counter(); both = Counter()
out = csv.writer(open(sys.argv[4], "w", newline="", encoding="utf-8"), delimiter="\t")
out.writerow(["familia_asignada","slug","ingenuo","corregido","ingenuo_falla"])
for fa, slug, path, code, ruta in rows:
    if code != "200": continue
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    a = ing.fam_ingenuo(txt); b = fix.fam(txt)
    tot[fa] += 1
    bad = (a != fa)
    if bad: dis_i[fa] += 1; mis[(fa, a)] += 1
    if a != b: both[fa] += 1
    out.writerow([fa, slug, a, b, "FALLA" if bad else "ok"])
print("=== CLASIFICADOR INGENUO (subcadena global) vs familia asignada ===")
for fa in ("MIT","GPL-3.0","BSD-3-Clause"):
    print(f"{fa:14s} n={tot[fa]:4d}  DESACUERDOS={dis_i[fa]:4d}  ({100*dis_i[fa]/tot[fa]:.1f} %)")
print("\n=== como los etiqueta mal el ingenuo ===")
for (fa,a),c in sorted(mis.items(), key=lambda x:-x[1]):
    print(f"  asignada {fa:14s} -> INGENUO dice {a:12s} x{c}")
print("\n=== filas donde ingenuo y corregido DIFIEREN entre si ===")
for fa in ("MIT","GPL-3.0","BSD-3-Clause"): print(f"  {fa:14s} {both[fa]}")
