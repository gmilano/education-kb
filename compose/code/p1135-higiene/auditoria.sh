#!/usr/bin/env bash
# p1135 — auditoria de higiene. Corre ANTES del commit. Mide, no hereda.
set -uo pipefail
KB="${1:-/home/user/education-kb}"; cd "$KB"
ROJOS=0
ok(){ printf '  🟢 %s\n' "$1"; }
no(){ printf '  🔴 %s\n' "$1"; ROJOS=$((ROJOS+1)); }
av(){ printf '  ⚠️  %s\n' "$1"; }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predicciones_p1135.md"

echo "=== H1: frontmatter conforme en los 9 ficheros tocados ==="
BAD=0
for f in $FILES; do
  [ "$(head -1 "$f")" = "---" ] || { no "H1 $f no empieza por ---"; BAD=1; continue; }
  grep -q '^industry: education$' <(head -6 "$f") || { no "H1 $f sin industry"; BAD=1; }
  grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' <(head -6 "$f") || { no "H1 $f region fuera del vocabulario"; BAD=1; }
  grep -qE '^updated: [0-9]{4}-[0-9]{2}-[0-9]{2}$' <(head -6 "$f") || { no "H1 $f sin updated"; BAD=1; }
done
[ $BAD -eq 0 ] && ok "H1 los 9 conformes, region dentro del conjunto cerrado"

echo "=== H2: newline final en los 9 ==="
BAD=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && { no "H2 $f SIN newline final"; BAD=1; }; done
[ $BAD -eq 0 ] && ok "H2 newline final en los 9"

echo "=== H3: puerta de tablas sobre los 9 (cabecera / separador / filas / tablas sin fila) ==="
SEP=$(cat $FILES | grep -cE '^\|[-: |]*-{3,}[-: |]*\|')
SEPFALSO=$(( $(cat $FILES | grep -cE '^\|[ :?-]+\|') - SEP ))
HDR=0; ROW=0; VAC=0
for f in $FILES; do
  awk '/^\|[-: |]*-{3,}[-: |]*\|/{sep=1; if(prev ~ /^\|/) hdr++; next}
       /^\|/{ if(sep){rows++} }
       !/^\|/{ if(sep && rows==0) vac++; sep=0; rows=0 }
       {prev=$0}
       END{ if(sep && rows==0) vac++; printf "%d %d %d\n", hdr, rows, vac }' "$f" > /tmp/p1135-tab.$$
  read -r h r v < /tmp/p1135-tab.$$; HDR=$((HDR+h)); VAC=$((VAC+v)); rm -f /tmp/p1135-tab.$$
done
ROW=$(cat $FILES | grep -cE '^\|' )
echo "  separadores REALES=$SEP  falsos-por-el-regex-viejo=$SEPFALSO  cabeceras=$HDR  lineas-de-tabla=$ROW  tablas-sin-fila=$VAC"
[ "$VAC" -eq 0 ] && ok "H3 TABLAS-SIN-FILA = 0" || no "H3 hay $VAC tablas sin fila"

echo "=== H4: MARCADOR-COMO-DATO en las lineas ANADIDAS por este pase (obligacion 57) ==="
git diff --unified=0 -- $FILES | grep '^+' | grep -v '^+++' | sed 's/^+//' > /tmp/p1135-add.txt
ADD=$(wc -l < /tmp/p1135-add.txt)
MARC=$(grep -cEi '^\|[[:space:]]*(nombre|name|repo|repositorio|licencia|license|descripcion|description)[[:space:]]*\|[[:space:]]*(repo|repositorio|licencia|license|descripcion|description|url)[[:space:]]*\|' /tmp/p1135-add.txt || true)
echo "  lineas anadidas=$ADD  marcador-como-dato=$MARC"
[ "$MARC" -eq 0 ] && ok "H4 MARCADOR-COMO-DATO = 0 en lineas anadidas" || no "H4 $MARC marcadores como dato"

echo "=== H5: 97-PD — tablas CON FILA DE DATOS anadidas por este pase ==="
TBL=$(awk '/^\|[-: |]*-{3,}[-: |]*\|/{n++} END{print n+0}' /tmp/p1135-add.txt)
DAT=$(grep -cE '^\|' /tmp/p1135-add.txt || true)
echo "  tablas nuevas (separadores anadidos)=$TBL   lineas de tabla anadidas=$DAT"
echo "  97-PD: predicho AL MENOS 30 -> medido $TBL"
[ "$TBL" -ge 30 ] && ok "97-PD ACIERTO ($TBL >= 30)" || av "97-PD FALLA POR EXCESO: $TBL < 30 (error +$((30-TBL)))"

echo "=== H6: slugs de LINEAS ANADIDAS, vivos por git ls-remote ==="
grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' /tmp/p1135-add.txt | sed 's|.*github\.com/||' | sed 's|[.)].*$||' | sort -u > /tmp/p1135-slugs.txt
TOT=0; VIV=0; MUE=""
while read -r s; do
  [ -z "$s" ] && continue; TOT=$((TOT+1))
  if git ls-remote --heads "https://github.com/$s" >/dev/null 2>&1; then VIV=$((VIV+1)); else MUE="$MUE $s"; fi
done < /tmp/p1135-slugs.txt
echo "  slugs=$TOT vivos=$VIV muertos:$MUE"
[ "$TOT" = "$VIV" ] && ok "H6 $VIV/$TOT slugs vivos" || no "H6 muertos:$MUE"
if git ls-remote --heads https://github.com/gmilano/repo-inventado-control-97 >/dev/null 2>&1; then
  no "H6b el control inventado sale VIVO => el instrumento NO discrimina"; else ok "H6b control inventado MUERTO => discrimina"; fi

echo "=== H7: los 5 empalmes regionales, caminando hacia arriba hasta su ### ==="
awk '/^### (North America|EMEA|APAC|LATAM|Global)$/{reg=$0; sub(/^### /,"",reg)}
     /^#### Actualización del pase 97/{printf "  %s -> linea %d\n", reg, NR; n++}
     END{ if(n==5) print "  CENSO=5"; else printf "  CENSO=%d (se esperaban 5)\n", n }' intel/market.md
awk '/^#### Actualización del pase 97/{n++} END{exit !(n==5)}' intel/market.md && ok "H7 censo 1/1/1/1/1" || no "H7 el censo NO es 5"

echo "=== H8: el sobre, byte a byte contra la copia de fuera del repo ==="
EXT=/tmp/claude-0/-home-user-globant-kb/e15c688e-e99e-5ebe-bc9e-298db1be3a06/scratchpad/p1135/predicciones_p1135.SEALED.md
if cmp -s compose/predicciones_p1135.md "$EXT"; then ok "H8 sobre IDENTICO ($(wc -c <"$EXT") B)"; else no "H8 EL SOBRE HA CAMBIADO"; fi

echo "=== H9: vocabulario de region en TODO el repo ==="
echo "  $(grep -rhE '^region: ' --include='*.md' . | sort | uniq -c | tr '\n' '|')"
FUERA=$(grep -rhE '^region: ' --include='*.md' . | grep -vcE '^region: (North America|EMEA|APAC|LATAM|Global)$' || true)
[ "$FUERA" -eq 0 ] && ok "H9 0 valores fuera del conjunto cerrado" || no "H9 $FUERA fuera del conjunto"

echo "ROJOS=$ROJOS"
exit 0
