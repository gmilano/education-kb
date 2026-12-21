import subprocess, sys, json, re, os
NAMES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
         "license","license.txt","license.md","licence","licence.txt",
         "COPYING","COPYING.txt","COPYING.md","copying","UNLICENSE","LICENSE-MIT","LICENSE-APACHE"]
FAM = [("AGPL-3.0", r"GNU AFFERO GENERAL PUBLIC LICENSE"),
       ("GPL-3.0",  r"GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 3"),
       ("GPL-2.0",  r"GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 2"),
       ("LGPL",     r"GNU LESSER GENERAL PUBLIC LICENSE"),
       ("Apache-2.0", r"Apache License\s*\n?\s*Version 2\.0"),
       ("BSD-3", r"Redistributions of source code must retain|BSD 3-Clause"),
       ("BUSL-1.1", r"Business Source License 1\.1"),
       ("CC", r"Creative Commons|CC BY"),
       ("MIT", r"Permission is hereby granted, free of charge"),
       # declaraciones de UNA LINEA: no son el cuerpo canonico, pero SI son una concesion declarada
       ("AGPL-3.0(1L)", r"^\s*Licen[cs]e:\s*(GNU\s+)?AGPL\s*v?\.?\s*3"),
       ("GPL-3.0(1L)", r"^\s*Licen[cs]e:\s*(GNU\s+)?GPL\s*V?\.?\s*3"),
       ("MIT(1L)", r"^\s*Licen[cs]e:\s*MIT"),
       ("Apache(1L)", r"^\s*Licen[cs]e:\s*Apache")]
def fam(txt):
    # MINA #409: el cuerpo canonico de GPL-3.0 CITA a la AGPL por su nombre en su seccion 13
    # ("Use with the GNU Affero General Public License"). Casar el NOMBRE en cualquier posicion
    # clasifica GPL-3.0 como AGPL-3.0. El discriminante es el TITULO, no la mencion.
    head = "\n".join(txt.splitlines()[:6])
    for name, pat in FAM:
        if name.endswith("(1L)"):
            continue
        if re.search(pat, head, re.I):
            return name
    for name, pat in FAM:                      # declaraciones de una linea
        if name.endswith("(1L)") and re.search(pat, txt, re.I):
            return name
    for name, pat in FAM:                      # ultimo recurso: cuerpo completo, MARCADO
        if not name.endswith("(1L)") and re.search(pat, txt, re.I):
            return name + "?cuerpo"
    return "DESCONOCIDA"

def run(d, args):
    return subprocess.run(["git","-C",d]+args, capture_output=True, text=True, errors="replace")
out=[]
for slug in sys.argv[2:]:
    d = os.path.join(sys.argv[1], slug.replace("/","_"))
    if not os.path.isdir(d):
        if subprocess.run(["git","clone","--filter=blob:none","--no-checkout","--quiet",
                           f"https://github.com/{slug}", d], capture_output=True).returncode != 0:
            out.append({"slug":slug,"error":"CLONE_FAILED"}); print(f"{slug}: CLONE_FAILED"); continue
    r = run(d, ["log","--format=%H|%ad|%s","--date=short","--"]+NAMES)
    commits = [l for l in r.stdout.splitlines() if l.strip()]
    series=[]
    for line in commits:
        sha, date, subj = line.split("|",2)
        # que fichero de licencia existe en ESE commit, y que concesion lleva
        t = run(d, ["ls-tree","--name-only",sha])
        present = [n for n in t.stdout.splitlines() if n in NAMES]
        for p in present:
            blob = run(d, ["show", f"{sha}:{p}"])
            if blob.returncode == 0 and blob.stdout.strip():
                series.append({"sha":sha[:8],"date":date,"file":p,
                               "family":fam(blob.stdout),"bytes":len(blob.stdout.encode()),
                               "subject":subj[:60]})
    fams = []
    for s in reversed(series):
        if not fams or fams[-1] != s["family"]: fams.append(s["family"])
    changed = len(fams) > 1
    rec = {"slug":slug,"n_commits_touching":len(commits),"grant_sequence":fams,
           "CHANGED_GRANT":changed,"series":series}
    out.append(rec)
    print(f"{slug:<42} commits={len(commits):<3} secuencia={'→'.join(fams) or '(ninguna)':<30} CAMBIO={changed}")
json.dump(out, open(sys.argv[1]+"/grant_series.json","w"), indent=1, ensure_ascii=False)
