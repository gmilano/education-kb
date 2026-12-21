#!/bin/bash
# Auditoria de higiene del pase 98 (p1136). Corre ANTES del commit.
cd "$(git rev-parse --show-toplevel)" || exit 1
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predicciones_p1136.md"
echo "===== H1 frontmatter ====="
ok=0; n=0
for f in $F; do n=$((n+1))
  if [ "$(head -1 "$f")" = "---" ] && sed -n '2,5p' "$f" | grep -q '^industry: education' \
     && sed -n '2,6p' "$f" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' \
     && sed -n '2,6p' "$f" | grep -qE '^updated: [0-9]{4}-[0-9]{2}-[0-9]{2}$'; then ok=$((ok+1)); else echo "  NO CONFORME: $f"; fi
done; echo "  H1: $ok/$n conformes"
echo "===== H2 newline final ====="
nl=0; for f in $F; do [ -n "$(tail -c1 "$f")" ] || nl=$((nl+1)); done; echo "  H2: $nl/$n con newline final"
echo "===== H3 puerta de tablas (regex corregido del p1135) ====="
cab=0; sep=0; sinfila=0
for f in $F; do
  s=$(grep -cE '^\|[-: |]*-[-: |]*\|[[:space:]]*$' "$f"); sep=$((sep+s))
  c=$(awk '/^\|[-: |]*-[-: |]*\|[[:space:]]*$/{if(prev ~ /^\|/) h++} {prev=$0} END{print h+0}' "$f"); cab=$((cab+c))
  z=$(awk '/^\|[-: |]*-[-: |]*\|[[:space:]]*$/{getline nx; if(nx !~ /^\|/) z++} END{print z+0}' "$f"); sinfila=$((sinfila+z))
done
echo "  separadores=$sep  cabeceras=$cab  TABLAS-SIN-FILA=$sinfila"
echo "===== H4 marcador-como-dato en lineas ANADIDAS (obligacion 57) ====="
git diff -- $F | grep '^+' | grep -icE '^\+\|[[:space:]]*(nombre|name|repo|licencia|license|descripcion|description)[[:space:]]*\|' | sed 's/^/  marcador-como-dato=/'
echo "  lineas anadidas=$(git diff -- $F | grep -c '^+')"
echo "===== H5 slugs de lineas ANADIDAS, vivos por git ls-remote ====="
git diff -- $F | grep '^+' | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's|.*github.com/||' | sort -u > /tmp/slugs98.txt
viv=0; mue=0
while read -r s; do if git ls-remote "https://github.com/$s" >/dev/null 2>&1; then viv=$((viv+1)); else mue=$((mue+1)); echo "  MUERTO: $s"; fi; done < /tmp/slugs98.txt
echo "  H5: $viv vivos / $mue muertos de $(wc -l < /tmp/slugs98.txt)"
echo "===== H5b control negativo inventado ====="
if git ls-remote https://github.com/gmilano/repo-inventado-control-98 >/dev/null 2>&1; then echo "  FALLO: el control inventado VIVE"; else echo "  OK: control inventado MUERTO => el instrumento discrimina"; fi
echo "===== H6 vocabulario de region en TODO el repositorio ====="
grep -rhoE '^region: .*' --include=*.md . | sort | uniq -c
echo "  fuera del conjunto cerrado: $(grep -rhoE '^region: .*' --include=*.md . | grep -vcE '^region: (North America|EMEA|APAC|LATAM|Global)$')"
echo "===== H7 empalmes regionales del pase 98 ====="
awk '/^### (North America|EMEA|APAC|LATAM|Global)$/{r=$0} /^### Actualización del pase 98/{print "  "r" <- 1"}' intel/market.md
echo "===== H8 sobre contra la copia de fuera del repositorio ====="
if cmp -s compose/predicciones_p1136.md /tmp/claude-0/-home-user-globant-kb/02a9061b-3781-591a-be50-d1071f3a01ce/scratchpad/sobre_p1136_sellado.md; then
  echo "  OK: IDENTICO ($(wc -c < compose/predicciones_p1136.md) B, sha256_12 $(sha256sum compose/predicciones_p1136.md | cut -c1-12))"
else echo "  FALLO: el sobre CAMBIO"; fi
echo "===== H9 recuento UNICO de las DOS series con banner (respuesta a 88-L7) ====="
t=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
tm=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
pc=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
pm=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
pat=$(grep -ohE '^#{2,5} `?Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
echo "  T: recuento=$t max=$tm (banner dice 591/siguiente 592)"
echo "  P: recuento=$pc max=$pm (banner dice 400/P842/siguiente P843)"
echo "  Pattern: max=$pat (banner dice 74/siguiente 75)"
