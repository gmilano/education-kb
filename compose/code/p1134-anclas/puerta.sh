#!/usr/bin/env bash
# p1134 / puerta de anclas: cruza el canal CLON contra el canal RAW del p1133 y mide la
# amplificacion de la particion sobre el MISMO fichero, con y sin apendice.
set -u
SP=/tmp/claude-0/-home-user-globant-kb/c8d73e2e-e71e-51bc-bd84-9e24cba1daa8/scratchpad
KB=/home/user/education-kb
CLON=$SP/ext-ssp/SSP/LICENSE
RAW=$KB/compose/code/p1133-constante-normalizador/L_jasig_ssp.txt
ROJOS=0
ok(){ printf '  🟢 %s\n' "$1"; }
no(){ printf '  🔴 %s\n' "$1"; ROJOS=$((ROJOS+1)); }

norm(){ sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
        -e '/APPENDIX: How to apply/,$d' "$1"; }

echo "=== A1: canal CLON vs canal RAW del p1133, byte a byte ==="
if [ -f "$RAW" ]; then
  if cmp -s "$CLON" "$RAW"; then ok "A1 identicos ($(wc -c < "$CLON") B)"; else
    no "A1 DIFIEREN: clon=$(wc -c < "$CLON") B raw=$(wc -c < "$RAW") B"; fi
else no "A1 no hay fichero raw del p1133"; fi

echo "=== A2/A3: normalizador de la casa sobre el clon, DOS particiones ==="
NS=$(norm "$CLON" | tr -s '[:space:]' '\n' | grep -c .)
NP=$(norm "$CLON" | tr -cs '[:alnum:]' '\n' | grep -c .)
echo "  norm+espacio=$NS   norm+puntuacion=$NP"
[ "$NS" = "1413" ] && ok "A2 norm+espacio == 1413" || no "A2 norm+espacio = $NS, NO 1413"
[ "$NP" = "1416" ] && ok "A3 norm+puntuacion == 1416" || no "A3 norm+puntuacion = $NP, NO 1416"

echo "=== A4: amplificacion de la particion CON apendice vs SIN apendice ==="
CS=$(tr -s '[:space:]' '\n' < "$CLON" | grep -c .)
CP=$(tr -cs '[:alnum:]' '\n' < "$CLON" | grep -c .)
echo "  crudo+espacio=$CS crudo+puntuacion=$CP  delta_crudo=$((CP-CS))  delta_norm=$((NP-NS))"
[ $((CP-CS)) -gt $((NP-NS)) ] && ok "A4 el apendice AMPLIFICA la sensibilidad a la particion" \
  || no "A4 no amplifica"

echo "=== A5: titular de copyright de Submitty/Lichen ==="
L=$SP/ext-lichen/Lichen/LICENSE
TIT=$(grep -iE '^copyright' "$L" | head -1)
echo "  linea: [$TIT]"
if printf '%s' "$TIT" | grep -qE '^Copyright \(c\) [0-9]{4},[[:space:]]*$'; then
  ok "A5 titular VACIO confirmado (G1133-4 sigue abierto)"
else no "A5 el titular ya NO esta vacio"; fi

echo "ROJOS=$ROJOS"
