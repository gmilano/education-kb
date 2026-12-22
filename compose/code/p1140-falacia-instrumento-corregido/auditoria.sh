#!/usr/bin/env bash
# p1140 / pase 102 - puerta de higiene. Corre ANTES del commit.
set -u
cd /home/user/education-kb
echo "=== 1. PUERTA DE TABLAS (todo el directorio) ==="
python3 - <<'PY'
import glob, re
tb=hd=sep=data=sinfila=0
marc=[]
for f in glob.glob("**/*.md", recursive=True):
    lines=open(f,encoding="utf-8",errors="replace").read().splitlines()
    i=0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i+1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i+1]):
            tb+=1; hd+=1; sep+=1
            j=i+2; n=0
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                n+=1
                cells=[c.strip().strip('`*').lower() for c in lines[j].strip().strip('|').split('|')]
                if cells[:3]==["nombre","repo","licencia"] or cells[:2]==["nombre","repo"]:
                    marc.append(f"{f}:{j+1}")
                j+=1
            data+=n
            if n==0: sinfila+=1
            i=j
        else: i+=1
print(f"  tablas={tb}  cabeceras={hd}  separadores={sep}  filas de datos={data}  TABLAS-SIN-FILA={sinfila}")
print(f"  MARCADOR-COMO-DATO={len(marc)}")
for m in marc: print("    ->",m)
PY
echo
echo "=== 2. FRONTMATTER de los 8 ficheros tocados + sobre ==="
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
         verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md \
         compose/predicciones_p1140.md; do
  ok=$(head -1 "$f" | grep -c '^---$')
  ind=$(sed -n '2p' "$f" | grep -c '^industry: education$')
  reg=$(sed -n '3p' "$f" | grep -cE '^region: (North America|EMEA|APAC|LATAM|Global)$')
  upd=$(sed -n '4p' "$f" | grep -c '^updated: 2026-12-22$')
  cls=$(sed -n '5p' "$f" | grep -c '^---$')
  tot=$((ok+ind+reg+upd+cls))
  [ "$tot" = 5 ] && echo "  CONFORME  $f" || echo "  🔴 NO CONFORME ($tot/5)  $f"
done
echo
echo "=== 3. VOCABULARIO DE REGION cerrado (todo el repo) ==="
grep -rhoE '^region: .*' --include=*.md . | sort | uniq -c | sort -rn
echo
echo "=== 4. NEWLINE FINAL en los 8 ==="
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
         verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md; do
  [ -n "$(tail -c1 "$f")" ] && echo "  🔴 SIN newline: $f" || echo "  ok $f"
done
