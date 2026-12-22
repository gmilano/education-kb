#!/usr/bin/env bash
# p1141 / pase 103 - puerta de higiene. CORRE antes del commit, no se promete.
# Novedad de este pase: el RECUENTO DE SERIES entra en la puerta (la deriva del p1137 demostro
# que un guion suelto no basta: existia y nadie lo corria).
set -u
cd /home/user/education-kb
FALLOS=0
echo "=== 1. PUERTA DE TABLAS (todo el directorio) ==="
python3 -I - <<'PY'
import glob, re
tb=hd=sep=data=sinfila=0; marc=[]
for f in glob.glob("**/*.md", recursive=True):
    lines=open(f,encoding="utf-8",errors="replace").read().splitlines()
    i=0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i+1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i+1]):
            tb+=1; hd+=1; sep+=1; j=i+2; n=0
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                n+=1
                cells=[c.strip().strip('`*').lower() for c in lines[j].strip().strip('|').split('|')]
                if cells[:3]==["nombre","repo","licencia"] or cells[:2]==["nombre","repo"]: marc.append(f"{f}:{j+1}")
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
echo "=== 2. RECUENTO DE SERIES, con OPERADOR DECLARADO (obligacion 75) ==="
T=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
TMAX=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
P=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
PMAX=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
PATMAX=$(grep -ohE '^#+ *`?Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
echo "  T: cuenta=$T  max=$TMAX   (banner debe decir 632 / libre 633)"
echo "  P: cuenta=$P  max=$PMAX   (banner debe decir 408 / max 850 / libre 851)"
echo "  Pattern: max=$PATMAX  (operador con BACKTICK; libre 80)"
[ "$T" = "632" ] && [ "$TMAX" = "632" ] || { echo "  🔴 FALLA: serie T"; FALLOS=$((FALLOS+1)); }
[ "$P" = "408" ] && [ "$PMAX" = "850" ] || { echo "  🔴 FALLA: serie P"; FALLOS=$((FALLOS+1)); }
[ "$PATMAX" = "79" ] || { echo "  🔴 FALLA: serie Pattern"; FALLOS=$((FALLOS+1)); }
echo
echo "=== 3. FRONTMATTER de los 8 ficheros tocados ==="
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
         verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md; do
  head -1 "$f" | grep -q '^---$' || { echo "  🔴 $f sin apertura"; FALLOS=$((FALLOS+1)); }
  ind=$(sed -n '2,5p' "$f" | grep -c '^industry: education')
  reg=$(sed -n '2,5p' "$f" | grep -cE '^region: (North America|EMEA|APAC|LATAM|Global)$')
  upd=$(sed -n '2,5p' "$f" | grep -c '^updated: 2026-12-22$')
  if [ "$ind" = "1" ] && [ "$reg" = "1" ] && [ "$upd" = "1" ]; then echo "  🟢 $f"; else
    echo "  🔴 $f  industry=$ind region=$reg updated=$upd"; FALLOS=$((FALLOS+1)); fi
  [ -n "$(tail -c1 "$f")" ] && { echo "  🔴 $f sin newline final"; FALLOS=$((FALLOS+1)); } || true
done
echo
echo "=== 4. VOCABULARIO DE REGION (conjunto cerrado de 5) ==="
grep -rhE '^region: ' --include='*.md' . | sort | uniq -c | sort -rn
grep -rhE '^region: ' --include='*.md' . | grep -vE '^region: (North America|EMEA|APAC|LATAM|Global)$' | sort -u \
  | while read -r l; do echo "  🔴 FUERA DEL CONJUNTO: $l"; done
echo
echo "=== 5. PREPEND: las FECHAS DEBEN BAJAR en los dos ficheros append-only ==="
for f in agents/trending.md repos/trending.md; do
  d=$(grep -oE '^## `20[0-9]{2}-[0-9]{2}-[0-9]{2}`' "$f" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}' | head -5 | tr '\n' ' ')
  echo "  $f -> $d"
  s=$(grep -oE '^## `20[0-9]{2}-[0-9]{2}-[0-9]{2}`' "$f" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
  [ "$(echo "$s" | head -40)" = "$(echo "$s" | head -40 | sort -r)" ] || { echo "  🔴 FALLA: las fechas NO bajan"; FALLOS=$((FALLOS+1)); }
done
echo
echo "=== 6. COHERENCIA INTERNA (Pattern 79): (slug, familia) debe tener cardinalidad 1 ==="
python3 -I compose/code/p1141-recenso-afirmadas/extraer_afirmadas.py \
  agents/top.md repos/foundations.md verticals/solutions.md /tmp/p1141_coherencia.tsv 2>/dev/null \
  | grep -E 'se CONTRADICE|SLUGS DISTINTOS'
echo
echo "=== RESULTADO: $FALLOS fallo(s) ==="
exit $FALLOS
