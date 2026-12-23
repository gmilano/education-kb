#!/usr/bin/env bash
# Puerta de higiene del pase 110 (p1148) — education-kb
# BASE es PARAMETRO (travel 82-L8). Idempotente: dos corridas, mismo veredicto.
# Uso: ./audit.sh [BASE]   (por defecto, el directorio del repo que la contiene)
set -uo pipefail
BASE="${1:-$(cd "$(dirname "${BASE_SOURCE:-$0}")/../../.." && pwd)}"
cd "$BASE" || { echo "BASE no utilizable: $BASE"; exit 2; }
GREEN=0; RED=0
ok(){ GREEN=$((GREEN+1)); printf '  \033[32mVERDE\033[0m %s\n' "$1"; }
bad(){ RED=$((RED+1));   printf '  \033[31mROJO \033[0m %s\n' "$1"; }
CANON="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== G1: frontmatter presente, cerrado, y region en VOCABULARIO CERRADO =="
for f in $CANON; do
  [ -f "$f" ] || { bad "G1 $f no existe"; continue; }
  if [ "$(head -1 "$f")" != "---" ]; then bad "G1 $f no abre con ---"; continue; fi
  if [ "$(sed -n '4p' "$f" | cut -d: -f1)" != "updated" ]; then bad "G1 $f linea 4 no es 'updated'"; continue; fi
  if [ "$(sed -n '5p' "$f")" != "---" ]; then bad "G1 $f no cierra el frontmatter en la linea 5"; continue; fi
  r=$(sed -n '3p' "$f" | sed 's/^region: *//')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) ok "G1 $f region='$r'";; *) bad "G1 $f region FUERA DE VOCABULARIO: '$r'";; esac
done

echo "== G2: ninguna fila-CABECERA viviendo como DATO (recorre la ESTRUCTURA, no una ventana fija) =="
# Implementacion UNICA en hdr.awk, ejercida tambien por los controles de G6.
AWKF="$(dirname "$0")/hdr.awk"
for f in $CANON; do
  out=$(awk -f "$AWKF" "$f"); n=$(echo "$out" | tail -1)
  if [ "${n:-0}" -eq 0 ]; then ok "G2 $f sin cabecera huerfana"; else bad "G2 $f $n cabecera(s) huerfana(s)"; echo "$out" | head -5; fi
done

echo "== G3: los dos trending PREPENDEN (primera seccion fechada en la linea 7) =="
for f in agents/trending.md repos/trending.md; do
  if sed -n '7p' "$f" | grep -qE '^## `[0-9]{4}-[0-9]{2}-[0-9]{2}`'; then ok "G3 $f seccion fechada en la linea 7"; else bad "G3 $f linea 7 no es seccion fechada"; fi
done
echo "== G3-bis: las fechas de los trending BAJAN (orden descendente real) =="
for f in agents/trending.md repos/trending.md; do
  d=$(grep -oE '^## `[0-9]{4}-[0-9]{2}-[0-9]{2}`' "$f" | grep -oE '[0-9-]{10}' | head -40)
  if [ "$(echo "$d" | sort -r)" = "$d" ]; then ok "G3-bis $f fechas descendentes (40 primeras)"; else bad "G3-bis $f fechas NO descendentes"; fi
done

echo "== G4: market.md conserva UNA sola 'Opportunities by region' y sus CINCO regiones =="
c=$(grep -c '^## Opportunities by region' intel/market.md)
[ "$c" -eq 1 ] && ok "G4 'Opportunities by region' aparece 1 vez" || bad "G4 aparece $c veces"
for r in "North America" "EMEA" "APAC" "LATAM" "Global"; do
  k=$(grep -c "^### $r\$" intel/market.md)
  [ "$k" -eq 1 ] && ok "G4 '### $r' exactamente 1" || bad "G4 '### $r' aparece $k veces"
done

echo "== G5: las series no retroceden (monotonia medida, no heredada) =="
t=$(grep -oE '^## `T[0-9]+`' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)
p=$(grep -oE '^## `P[0-9]+`' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
[ "${t:-0}" -ge 681 ] && ok "G5 trends.md max T$t >= T681" || bad "G5 trends.md max T${t:-?} < T681"
[ "${p:-0}" -ge 862 ] && ok "G5 patterns.md max P$p >= P862" || bad "G5 patterns.md max P${p:-?} < P862"

echo "== G6: CONTROLES sobre la MISMA implementacion. Un control que ejerce otro codigo no controla nada. =="
TMP=$(mktemp -d)
printf -- '| Nombre | Repo | Licencia |\ntexto suelto\n' > "$TMP/a.md"
printf -- '| Nombre | Repo | Licencia |\n|---|---|---|\n| x | y | z |\n' > "$TMP/b.md"
printf -- '| `sakaiproject/sakai` | `LICENSE` |\n' > "$TMP/c.md"
printf -- '| Campo | Valor |\n|---|---|\n| Nombre | aloc-endpoints |\n| Licencia | ninguna |\n' > "$TMP/d.md"
[ "$(awk -f "$AWKF" "$TMP/a.md" | tail -1)" = "1" ] && ok "G6a POSITIVO: cabecera huerfana plantada SI se marca" || bad "G6a POSITIVO no disparo (puerta ciega)"
[ "$(awk -f "$AWKF" "$TMP/b.md" | tail -1)" = "0" ] && ok "G6b NEGATIVO: cabecera legitima con separador NO se marca" || bad "G6b NEGATIVO marco una cabecera legitima"
[ "$(awk -f "$AWKF" "$TMP/c.md" | tail -1)" = "0" ] && ok "G6c NEGATIVO: fila de DATO cuyo VALOR es 'LICENSE' NO se marca" || bad "G6c NEGATIVO marco un nombre de fichero de licencia"
[ "$(awk -f "$AWKF" "$TMP/d.md" | tail -1)" = "0" ] && ok "G6d NEGATIVO: fila transpuesta en el cuerpo NO se marca" || bad "G6d NEGATIVO marco una fila transpuesta"
printf 'linea1\nlinea2' > "$TMP/nonl.md"
[ -n "$(tail -c1 "$TMP/nonl.md")" ] && ok "G6e control: fichero SIN salto de linea final reconocido (falso rojo de append-only)" || bad "G6e control: no se detecta la ausencia de salto final"
rm -rf "$TMP"

echo
echo "RESUMEN: VERDE $GREEN · ROJO $RED"
[ "$RED" -eq 0 ] || exit 1
