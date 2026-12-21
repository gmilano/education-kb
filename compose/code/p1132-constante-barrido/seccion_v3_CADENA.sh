#!/bin/sh
# v3 — LA PREGUNTA BIEN HECHA. «Fechada» no es propiedad de la cabecera MAS
# CERCANA: es propiedad de la CADENA DE ANCESTROS.
#   v1 (`^## ` solo)      -> fallo PERMISIVO: 1 falsa aparicion vigente
#                            (atribuye los empalmes `####` al `## Opportunities`).
#   v2 (`^#{2,4} ` solo)  -> fallo CONTRARIO: 26 falsas, porque la cabecera mas
#                            cercana suele ser un `###` sin fecha dentro de un
#                            `## Pase NN` que SI la lleva.
# v3 marca VIGENTE solo si NINGUN ancestro (h2 mas cercano, ni h3/h4 intermedios)
# lleva `Pase NN` / `pNNNN` / una fecha ISO.
cd "$(dirname "$0")/../../.." || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
FECHADO='Pase [0-9]+|pase [0-9]+|p1[0-9]{3}|20[0-9]{2}-[0-9]{2}-[0-9]{2}'
for f in $FILES; do
  grep -nE '(^|[^0-9.])1\.394([^0-9]|$)' "$f" | cut -d: -f1 | while read -r ln; do
    h2=$(head -n "$ln" "$f" | grep -nE '^## ' | tail -1)
    h2n=${h2%%:*}
    [ -z "$h2n" ] && h2n=1
    # cadena = el h2 mas cercano + toda cabecera h3/h4 entre ese h2 y la linea
    chain=$( { echo "$h2" | cut -d: -f2-
               sed -n "${h2n},${ln}p" "$f" | grep -E '^#{3,4} '; } )
    if echo "$chain" | grep -qE "$FECHADO"; then k=FECHADA; else k=VIGENTE; fi
    printf '%s\t%s:%s\n' "$k" "$f" "$ln"
  done
done
