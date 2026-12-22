import re, sys, csv
out = csv.writer(open(sys.argv[-1], "w", newline="", encoding="utf-8"), delimiter="\t")
rows=[]; prose=0; tablerows=0
for path in sys.argv[1:-1]:
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        if "NINGUNA" not in line: continue
        if not line.lstrip().startswith("|"):
            prose += 1; continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # the license cell is the one containing NINGUNA
        lic = next((c for c in cells if "NINGUNA" in c), "")
        m = re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)", line)
        tablerows += 1
        if m:
            rows.append((path.split("/")[-1], i, m.group(1), lic))
            out.writerow([path.split("/")[-1], i, m.group(1), lic])
print(f"lineas con 'NINGUNA' en PROSA (no fila de tabla): {prose}")
print(f"lineas con 'NINGUNA' que SI son fila de tabla:    {tablerows}")
print(f"de esas, con slug de github extraible:            {len(rows)}")
print(f"slugs DISTINTOS:                                  {len(set(r[2] for r in rows))}")
