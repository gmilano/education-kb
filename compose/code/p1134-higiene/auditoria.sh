#!/usr/bin/env bash
# p1134 / puerta de higiene. Corre ANTES del commit.
set -u
cd "$(dirname "$0")/../../.." || exit 1
R=0; ok(){ printf '  🟢 %s\n' "$1"; }; no(){ printf '  🔴 %s\n' "$1"; R=$((R+1)); }
F8="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "=== H1: puerta de tablas sobre el DIRECTORIO ==="
T=0;C=0;S=0;R0=0
done
CAB=$(grep -rhE '^\|' --include='*.md' . | grep -cE '^\|')
SEP=$(grep -rhE '^\|[-: |]+\|$' --include='*.md' . | wc -l)
# una tabla = un separador; cabecera = la linea inmediatamente anterior al separador
echo "  lineas de tabla=$CAB  separadores(=tablas)=$SEP"
SINFILA=0
for f in $(find . -path ./.git -prune -o -name '*.md' -print); do
  n=$(awk '/^\|[-: |]+\|$/{getline nxt; if (nxt !~ /^\|/) c++} END{print c+0}' "$f")
  SINFILA=$((SINFILA+n))
done
[ "$SINFILA" = "0" ] && ok "H1 TABLAS-SIN-FILA = 0 (separadores=$SEP)" || no "H1 TABLAS-SIN-FILA = $SINFILA"

echo "=== H2: MARCADOR-COMO-DATO en las lineas que ESTE pase anadio ==="
M=$(git diff -U0 -- $F8 compose/predicciones_p1134.md | grep '^+' | grep -ciE '^\+\|[[:space:]]*(Nombre|Name|Repo|Licencia|License|Agente|Agent|TBD|XXX|ejemplo|example)[[:space:]]*\|[[:space:]]*(Repo|Licencia|License|URL|TBD|XXX)[[:space:]]*\|' || true)
[ "${M:-0}" = "0" ] && ok "H2 MARCADOR-COMO-DATO = 0" || no "H2 MARCADOR-COMO-DATO = $M"

echo "=== H3: frontmatter de los 9 ficheros tocados ==="
for f in $F8 compose/predicciones_p1134.md; do
  h=$(head -5 "$f")
  echo "$h" | head -1 | grep -q '^---$' \
   && echo "$h" | grep -q '^industry: education$' \
   && echo "$h" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' \
   && echo "$h" | grep -q '^updated: 2026-12-21$' \
   && echo "$h" | sed -n '5p' | grep -q '^---$' \
   || no "H3 frontmatter NO conforme: $f"
done
ok "H3 frontmatter revisado en 9 ficheros (fallos arriba si los hay)"

echo "=== H4: newline final en los 9 ==="
for f in $F8 compose/predicciones_p1134.md; do
  [ "$(tail -c1 "$f" | od -An -c | tr -d ' ')" = '\n' ] || no "H4 sin newline final: $f"
done
ok "H4 newline final revisado"

echo "=== H5: vocabulario de region en TODO el repo ==="
BAD=$(grep -rhE '^region: ' --include='*.md' . | sort -u | grep -vE '^region: (North America|EMEA|APAC|LATAM|Global)$' | wc -l)
[ "$BAD" = "0" ] && ok "H5 vocabulario cerrado respetado ($(grep -rhE '^region: Global' --include='*.md' . | wc -l) x Global)" || no "H5 $BAD valores fuera del vocabulario"

echo "ROJOS_HIGIENE=$R"
