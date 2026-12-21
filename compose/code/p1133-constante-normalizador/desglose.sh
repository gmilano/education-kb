#!/bin/sh
# De donde salen EXACTAMENTE los 3 tokens de diferencia entre las dos particiones,
# sobre el MISMO recorte. Se descompone en: (+) tokens que la puntuacion PARTE en varios,
# (-) tokens que la puntuacion DESCARTA por quedarse sin letra.
R=recorte.txt
tr -s '[:space:]' '\n' < "$R" | grep . > ws.txt
MAS=0; MENOS=0
: > parten.txt ; : > caen.txt
while IFS= read -r t; do
  n=$(printf '%s' "$t" | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  if [ "$n" -gt 1 ]; then MAS=$((MAS + n - 1)); printf '%s -> %s piezas\n' "$t" "$n" >> parten.txt; fi
  if [ "$n" -eq 0 ]; then MENOS=$((MENOS + 1)); printf '%s\n' "$t" >> caen.txt; fi
done < ws.txt
echo "tokens por ESPACIO            = $(wc -l < ws.txt)"
echo "(+) piezas extra por particion = $MAS"
echo "(-) tokens sin letra descartados = $MENOS"
echo "prediccion aritmetica = $(( $(wc -l < ws.txt) + MAS - MENOS ))"
echo "--- los que PARTEN ---"; sort parten.txt | uniq -c | sort -rn
echo "--- los que CAEN (sin letra) ---"; sort caen.txt | uniq -c | sort -rn
