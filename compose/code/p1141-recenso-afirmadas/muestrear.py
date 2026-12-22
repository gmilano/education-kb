#!/usr/bin/env python3
"""p1141 - Construye el plan de recuperacion: los 28 slugs CONTRADICHOS al completo
(poblacion interesante, censo TOTAL) + muestra aleatoria reproducible del resto."""
import csv, random, sys
from collections import defaultdict
rows = list(csv.reader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"))
slugs = defaultdict(set)
for _, _, s, f, _ in rows:
    if not f.startswith("AMBIGUA"): slugs[s].add(f)
contra = sorted(s for s, v in slugs.items() if len(v) > 1)
resto  = sorted(s for s, v in slugs.items() if len(v) == 1)
random.seed(1141)                      # SEMILLA DECLARADA: el muestreo es reproducible
muestra = sorted(random.sample(resto, 250))
w = csv.writer(open(sys.argv[2], "w", newline="", encoding="utf-8"), delimiter="\t")
for s in contra:  w.writerow([s, "CONTRADICHO", "+".join(sorted(slugs[s]))])
for s in muestra: w.writerow([s, "MUESTRA",     sorted(slugs[s])[0]])
print(f"poblacion total de slugs que afirman licencia: {len(slugs)}")
print(f"  CONTRADICHOS (censo TOTAL):                  {len(contra)}")
print(f"  resto:                                       {len(resto)}")
print(f"  MUESTRA aleatoria del resto (seed 1141):     {len(muestra)}  = {100*250/len(resto):.1f} %")
print(f"a recuperar en total:                          {len(contra)+len(muestra)}")
