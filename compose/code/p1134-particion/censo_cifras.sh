#!/usr/bin/env bash
# p1134 / G1133-1: ¿cuántas apariciones tienen las seis cifras de palabras, y cuántas declaran su PARTICIÓN?
# OPERADOR DECLARADO (obligación 75): grep -oF exacto para las cifras con separador de millar;
# grep -owF para 164/165 (palabra completa, para no casar 1164, 2165, fechas...).
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
TOTAL=0
echo "=== CENSO POR CIFRA (operador declarado) ==="
for c in 1.416 1.413 5.644 2.218; do
  n=$(grep -ohF "$c" $FICHEROS 2>/dev/null | wc -l)
  printf '%-8s -F  %5d\n' "$c" "$n"; TOTAL=$((TOTAL+n))
done
for c in 164 165; do
  n=$(grep -ohowF "$c" $FICHEROS 2>/dev/null | wc -l)
  printf '%-8s -owF %5d\n' "$c" "$n"; TOTAL=$((TOTAL+n))
done
echo "TOTAL=$TOTAL"
echo
echo "=== ¿ALGUNA aparición declara su PARTICIÓN? (misma línea con 'partici'/'separador'/'puntuacion'/'espacio') ==="
CON_PART=0
for c in 1.416 1.413 5.644 2.218 164 165; do
  n=$(grep -ihE "(^|[^0-9.])${c}([^0-9]|$)" $FICHEROS 2>/dev/null | grep -icE 'partici|separador|por espacio|por puntuaci' )
  printf '%-8s lineas-con-particion %4d\n' "$c" "$n"; CON_PART=$((CON_PART+n))
done
echo "LINEAS_CON_PARTICION=$CON_PART"
