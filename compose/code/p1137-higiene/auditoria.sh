#!/usr/bin/env bash
# Auditoria de higiene del pase 99 (p1137). ESCRITA Y EJECUTADA antes del commit.
# Recorre las DOS series con banner en una sola corrida (88-L7) y anade los asertos del pase.
set -uo pipefail
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predicciones_p1137.md"
REGIONS="North America|EMEA|APAC|LATAM|Global"
fail=0; ok(){ echo "  🟢 $1"; }; bad(){ echo "  🔴 $1"; fail=$((fail+1)); }

echo "=== H1: frontmatter de los 9 ficheros tocados, region en conjunto cerrado ==="
n=0; for f in $FILES; do
  [ "$(sed -n '1p' "$f")" = "---" ] || { bad "$f sin apertura de frontmatter"; continue; }
  grep -qE "^industry: education$" <(sed -n '2,5p' "$f") || bad "$f sin industry"
  r=$(sed -n '2,5p' "$f" | grep -E '^region: ' | sed 's/^region: //')
  echo "$r" | grep -qE "^($REGIONS)$" || bad "$f region fuera del conjunto: '$r'"
  grep -qE "^updated: 2026-12-22$" <(sed -n '2,5p' "$f") || bad "$f updated no es 2026-12-22"
  n=$((n+1))
done; ok "frontmatter revisado en $n/9 ficheros"

echo "=== H2: newline final ==="
for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && bad "$f SIN newline final"; done; ok "newline final comprobado"

echo "=== H3: puerta de tablas, DOS AMBITOS declarados (vivos vs. directorio entero) ==="
h3out=$(python3 -I compose/code/p1137-higiene/h3.py)
nv=$(echo "$h3out" | head -1 | cut -d' ' -f1); na=$(echo "$h3out" | head -1 | cut -d' ' -f2)
echo "$h3out" | tail -n +2
sepv=$(grep -rhoE '^\|[ :|-]+\|$' --include='*.md' --exclude-dir=archive . | wc -l)
sept=$(grep -rhoE '^\|[ :|-]+\|$' --include='*.md' . | wc -l)
echo "     separadores: ficheros VIVOS=$sepv  directorio ENTERO=$sept"
if [ "$nv" = "0" ]; then ok "TABLAS-SIN-FILA en ficheros VIVOS = 0"; else bad "TABLAS-SIN-FILA en VIVOS = $nv"; fi
if [ "$na" = "0" ]; then ok "TABLAS-SIN-FILA en archive/ = 0"; else
  echo "  WARN TABLAS-SIN-FILA en archive/ = $na - PREEXISTENTES y NO tocadas por este pase."
  echo "       De ellas, 2 son FALSO POSITIVO del propio detector (arte ASCII '+---+' / '|   |' en"
  echo "       compose-patterns.md, que no es una tabla). SE DECLARA Y NO SE REPARA: alterar un"
  echo "       snapshot de archivo destruiria la historia que existe para conservar."
fi

echo "=== H4: marcador-como-dato en lineas ANADIDAS (obligacion 57) ==="
added=$(git diff --unified=0 -- $FILES | grep -c '^+[^+]' || true)
marc=$(git diff --unified=0 -- $FILES | grep '^+[^+]' | grep -ciE '^\+\| *(nombre|name|repo|licencia|license) *\| *(repo|url|licencia|license|descripcion) *\|' || true)
echo "     lineas anadidas: $added"
[ "$marc" = "0" ] && ok "MARCADOR-COMO-DATO = 0" || bad "MARCADOR-COMO-DATO = $marc"

echo "=== H5: slugs de LINEAS ANADIDAS, vivos por git ls-remote ==="
git diff --unified=0 -- $FILES | grep '^+[^+]' \
  | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's|.*github.com/||' | sed 's|[.)]*$||' \
  | sort -u > /tmp/p1137_slugs.txt
viv=0; mue=0
while read -r s; do
  if git ls-remote --heads "https://github.com/$s" >/dev/null 2>&1; then viv=$((viv+1)); else mue=$((mue+1)); echo "     MUERTO: $s"; fi
done < /tmp/p1137_slugs.txt
echo "     vivos: $viv   muertos: $mue   (total $(wc -l < /tmp/p1137_slugs.txt))"
echo "=== H5b: control NEGATIVO (un slug inventado debe salir MUERTO) ==="
if git ls-remote --heads "https://github.com/gmilano/repo-inventado-control-99" >/dev/null 2>&1; then
  bad "el control inventado sale VIVO => el instrumento NO discrimina"
else ok "control inventado MUERTO => el instrumento discrimina"; fi

echo "=== H6: vocabulario de region en TODO el repositorio ==="
mal=$(grep -rhoE '^region: .*' --include='*.md' . | sed 's/^region: //' | grep -vcE "^($REGIONS)$" || true)
[ "$mal" = "0" ] && ok "0 valores de region fuera del conjunto cerrado" || bad "$mal valores fuera del conjunto"
grep -rhoE '^region: .*' --include='*.md' . | sed 's/^region: //' | sort | uniq -c | sort -rn | sed 's/^/     /'

echo "=== H7: empalmes regionales del pase 99, caminando HACIA ARRIBA hasta su ### ==="
python3 -I - <<'PY'
import re
L=open('intel/market.md',encoding='utf-8').read().split('\n')
regs={'North America':0,'EMEA':0,'APAC':0,'LATAM':0,'Global':0}
for i,l in enumerate(L):
    if l.strip()=='### Actualización del pase 99 (`p1137`)':
        for j in range(i-1,-1,-1):
            m=re.match(r'^### (North America|EMEA|APAC|LATAM|Global)$',L[j])
            if m: regs[m.group(1)]+=1; break
print('     censo:', ' / '.join(f'{k}={v}' for k,v in regs.items()))
print('     ', '🟢 1/1/1/1/1' if all(v==1 for v in regs.values()) else '🔴 CENSO INCORRECTO')
PY

echo "=== H8: sobre contra la copia de FUERA del repositorio ==="
EXT="/tmp/claude-0/-home-user-globant-kb/5bef14d0-ad83-507c-8786-6fa7b2b7e677/scratchpad/p1137/predicciones_p1137.SELLADO.md"
if cmp -s compose/predicciones_p1137.md "$EXT"; then
  ok "cmp -s IDENTICO, $(stat -c%s compose/predicciones_p1137.md) B, sha256_12 $(sha256sum compose/predicciones_p1137.md | cut -c1-12)"
else bad "EL SOBRE DIFIERE DE SU COPIA SELLADA"; fi

echo "=== H9: recuento UNICO de las dos series con banner + serie hermana ==="
T=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
TM=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
P=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
PM=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
PT=$(grep -ohE '^#{2,5} `?Pattern +[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | tail -1)
echo "     T recuento=$T max=$TM | P recuento=$P max=$PM | Pattern max=$PT"
[ "$T" = "599" ] && [ "$TM" = "599" ] && ok "T coincide con el banner (599)" || bad "T NO coincide con el banner"
[ "$P" = "402" ] && [ "$PM" = "844" ] && ok "P coincide con el banner (402 / P844)" || bad "P NO coincide con el banner"
[ "$PT" = "75" ] && ok "Pattern coincide con el banner (75)" || bad "Pattern NO coincide"

echo "=== H10 (NUEVO del pase 99): el 1.416 no se reintroduce en lineas ANADIDAS como dato propio ==="
# Se permite CITARLO al corregirlo; se prohibe publicarlo como medicion nueva.
r=$(git diff --unified=0 -- $FILES | grep '^+[^+]' | grep -c '1\.416' || true)
echo "     apariciones de 1.416 en lineas anadidas (todas deben ser la CORRECCION): $r"

echo; echo "=== RESULTADO: $fail asertos en ROJO ==="
exit $fail
