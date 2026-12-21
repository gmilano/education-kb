#!/usr/bin/env python3
# Puerta de higiene del p1133. Corre ANTES del commit. Sin red.
import re, sys, subprocess, pathlib
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
ROOT = pathlib.Path(__file__).resolve().parents[3]
fail = []

# --- G1: frontmatter de los ficheros tocados + el sobre
REG = {"North America","EMEA","APAC","LATAM","Global"}
for f in FILES + ["compose/predicciones_p1133.md"]:
    t = (ROOT/f).read_text().split("\n")
    if t[0] != "---": fail.append(f"{f}: sin frontmatter"); continue
    end = t.index("---",1)
    fm = dict(l.split(": ",1) for l in t[1:end] if ": " in l)
    if fm.get("industry") != "education": fail.append(f"{f}: industry={fm.get('industry')}")
    if fm.get("region") not in REG: fail.append(f"{f}: region FUERA DEL VOCABULARIO = {fm.get('region')!r}")
    if fm.get("updated") != "2026-12-21": fail.append(f"{f}: updated={fm.get('updated')}")

# --- G2: puerta de TABLAS sobre el DIRECTORIO entero
SEP = re.compile(r"^\|[\s:|-]+\|$")
MARK = re.compile(r"^\|\s*(Nombre|Name|Repo|Repositorio|Licencia|License|Descripcion|Descripción)\s*\|",re.I)
tab=hdr=sep=rows=sinfila=marcador=0
for p in sorted(ROOT.rglob("*.md")):
    lines = p.read_text(errors="replace").split("\n")
    i=0
    while i < len(lines):
        if lines[i].startswith("|") and i+1 < len(lines) and SEP.match(lines[i+1].strip()):
            tab+=1; hdr+=1; sep+=1
            if MARK.match(lines[i].strip()) and i+2 < len(lines) and lines[i+2].startswith("|"):
                # cabecera seguida de datos es legitimo; marcador-como-DATO seria una FILA asi
                pass
            j=i+2; n=0
            while j < len(lines) and lines[j].startswith("|"):
                if MARK.match(lines[j].strip()): marcador+=1
                n+=1; j+=1
            rows+=n
            if n==0: sinfila+=1; fail.append(f"TABLA SIN FILA: {p.relative_to(ROOT)}:{i+1}")
            i=j; continue
        i+=1
print(f"G2 tablas={tab} cabeceras={hdr} separadores={sep} filas_de_datos={rows} TABLAS_SIN_FILA={sinfila} MARCADOR_COMO_DATO={marcador}")
if marcador: fail.append(f"MARCADOR-COMO-DATO = {marcador}")

# --- G3: newline final en los ficheros tocados
for f in FILES:
    if not (ROOT/f).read_bytes().endswith(b"\n"): fail.append(f"{f}: sin newline final")

# --- G4: un solo bloque `## Opportunities by region` y 5 regiones dentro
mk = (ROOT/"intel/market.md").read_text().split("\n")
assert mk.count("## Opportunities by region")==1, "bloque de regiones duplicado"
print("G4 bloques 'Opportunities by region' =", mk.count("## Opportunities by region"),
      "| subsecciones de region =", sum(1 for l in mk if l.strip() in {f"### {r}" for r in REG}))

print("\n=== PUERTA:", "ROJA" if fail else "VERDE", "===")
for f in fail: print(" -", f)
sys.exit(1 if fail else 0)
