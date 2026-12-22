import sys, importlib.util, csv
spec = importlib.util.spec_from_file_location("clasificar", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rows = list(csv.reader(open(sys.argv[2], encoding="utf-8"), delimiter="\t"))
out = csv.writer(open(sys.argv[3], "w", newline="", encoding="utf-8"), delimiter="\t")
from collections import Counter
agree = Counter(); dis = Counter(); got = Counter(); n404 = Counter()
for fam_asig, slug, path, code, ruta in rows:
    if code != "200":
        n404[fam_asig] += 1
        out.writerow([fam_asig, slug, code, "SIN-TEXTO", "n/a"]); continue
    try:
        txt = open(ruta, encoding="utf-8", errors="replace").read()
    except OSError:
        out.writerow([fam_asig, slug, code, "ILEGIBLE", "n/a"]); continue
    f = m.fam(txt)
    got[(fam_asig, f)] += 1
    ok = (f == fam_asig)
    (agree if ok else dis)[fam_asig] += 1
    out.writerow([fam_asig, slug, code, f, "OK" if ok else "DESACUERDO"])
print("=== AGREEMENT BY ASSIGNED FAMILY ===")
for fa in ("MIT", "GPL-3.0", "BSD-3-Clause"):
    tot = agree[fa] + dis[fa]
    print(f"{fa:14s} texto={tot:4d}  concuerdan={agree[fa]:4d}  DESACUERDOS={dis[fa]:3d}  sin-texto(404)={n404[fa]:2d}")
print("\n=== WHAT THE DISAGREEMENTS CLASSIFIED AS ===")
for (fa, f), c in sorted(got.items(), key=lambda x: -x[1]):
    if fa != f:
        print(f"  asignada {fa:14s} -> clasificada {f:18s} x{c}")
