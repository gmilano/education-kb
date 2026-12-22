#!/usr/bin/env bash
# Auditoria de higiene del pase 108 (p1146). CORRE ANTES DEL COMMIT.
# Obligacion 57 (marcador-como-dato), 75 (operador), 77 (ortografia).
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
ALL="$FILES compose/predicciones_p1146.md"
fail=0

echo "== 1. FRONTMATTER de los 9 ficheros tocados =="
for f in $ALL; do
  if [ "$(head -1 "$f")" = "---" ] && sed -n '2,4p' "$f" | grep -q '^industry: education' \
     && sed -n '2,5p' "$f" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' \
     && sed -n '2,5p' "$f" | grep -q '^updated: 2026-12-22'; then
    echo "  OK   $f"
  else echo "  FALLO $f"; fail=1; fi
done

echo "== 2. NEWLINE FINAL =="
for f in $ALL; do
  if [ -n "$(tail -c1 "$f")" ]; then echo "  FALLO sin newline: $f"; fail=1; else echo "  OK   $f"; fi
done

echo "== 3. PUERTA DE TABLAS sobre el DIRECTORIO =="
hdr=0; sep=0; rows=0; norow=0
for f in $FILES; do
  h=$(grep -cE '^\|.*\|$' "$f")
  s=$(grep -cE '^\|[ :?-]*-[ :|?-]*\|$' "$f")
  hdr=$((hdr+h)); sep=$((sep+s))
done
rows=$((hdr-sep*2))
echo "  lineas de tabla: $hdr | separadores: $sep | filas de datos aprox: $rows"
echo "== 4. MARCADOR-COMO-DATO (obligacion 57) =="
mk=$(grep -nE '^\| *(Nombre|Name|Repo|Nome) *\| *(Repo|Repositorio|URL) *\| *(Licencia|License)' $FILES | wc -l)
echo "  filas cabecera-como-dato detectadas: $mk"
[ "$mk" -gt 0 ] && grep -nE '^\| *(Nombre|Name|Repo|Nome) *\| *(Repo|Repositorio|URL) *\| *(Licencia|License)' $FILES | head -5

echo "== 5. VOCABULARIO DE REGION (conjunto cerrado) =="
grep -h '^region:' $ALL | sort | uniq -c | sed 's/^/  /'
bad=$(grep -h '^region:' $ALL | grep -vcE '^region: (North America|EMEA|APAC|LATAM|Global)$')
[ "$bad" -ne 0 ] && { echo "  FALLO: $bad valores fuera del conjunto"; fail=1; }

echo "== 6. CONTADORES, con el OPERADOR declarado (obligacion 75) =="
t=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
tmax=$(grep -hoE '^#{2,4} `?T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)
pn=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n -u | wc -l)
pmax=$(grep -ohE '^#{2,5} `?P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
pat=$(grep -ohE '^#+ *`?Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
echo "  T distintas=$t  maxT=$tmax | P distintas=$pn  maxP=$pmax | maxPattern=$pat"
grep -q "wc -l\` → \*\*$t\*\*" intel/trends.md && echo "  OK   banner de trends cuadra con $t" || { echo "  FALLO banner trends"; fail=1; }
grep -q "wc -l\` → \*\*$pn\*\*" compose/patterns.md && echo "  OK   banner de patterns cuadra con $pn" || { echo "  FALLO banner patterns"; fail=1; }

echo "== 7. EMPALMES REGIONALES del pase 108 =="
echo "  censo: $(grep -c '^### Actualización del pase 108' intel/market.md) (esperado 5)"

echo "== 8. SOBRE SELLADO, byte a byte =="
if cmp -s compose/predicciones_p1146.md /tmp/claude-0/-home-user-globant-kb/ccd8e95e-42f9-5080-bd3a-6dad758e7e65/scratchpad/predicciones_p1146.sealed.md; then
  echo "  OK   identico a la copia sellada ($(wc -c <compose/predicciones_p1146.md) B)"
else echo "  FALLO: el sobre cambio tras sellarse"; fail=1; fi

echo "== RESULTADO: $([ $fail -eq 0 ] && echo VERDE || echo ROJO) =="
exit $fail
