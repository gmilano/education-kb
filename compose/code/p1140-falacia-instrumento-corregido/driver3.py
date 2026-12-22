import sys, importlib.util, csv
s = importlib.util.spec_from_file_location("c", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
for slug, nombre, ruta in csv.reader(open(sys.argv[2], encoding="utf-8"), delimiter="\t"):
    if nombre == "SIN-FICHERO": continue
    t = open(ruta, encoding="utf-8", errors="replace").read()
    nb = len(t.encode("utf-8"))
    print(f"{slug:46s} {nombre:12s} {m.fam(t):14s} {nb:7d} B")
