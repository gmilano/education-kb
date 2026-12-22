import sys, importlib.util, csv
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ing=load(sys.argv[1],"i"); fix=load(sys.argv[2],"f")
print(f"{'slug':46s} {'INGENUO':14s} {'CORREGIDO':14s} coincide")
for slug,nombre,ruta in csv.reader(open(sys.argv[3],encoding="utf-8"),delimiter="\t"):
    if nombre=="SIN-FICHERO": continue
    t=open(ruta,encoding="utf-8",errors="replace").read()
    a=ing.fam_ingenuo(t); b=fix.fam(t)
    print(f"{slug:46s} {a:14s} {b:14s} {'si' if a==b else 'NO <<<'}")
