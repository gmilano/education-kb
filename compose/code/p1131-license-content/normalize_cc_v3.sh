#!/bin/bash
# p1131 normalizador CC v3. v1 FALLÓ (ancla a mitad de frase), v2 FALLÓ (el titulo va partido
# en DOS lineas, asi que ningun ^...$ casa). v3 ancla en los separadores '====', que delimitan
# las tres partes del fichero servido por Creative Commons:
#   [1..s1]      cabecera del nombre de la licencia
#   [s1+1..s2]   PREAMBULO CONSULTIVO ("is not a law firm") -> NO operativo
#   [s2+1..s3]   LICENCIA PUBLICA OPERATIVA                 -> lo que se cuenta
#   [s3+1..EOF]  "Creative Commons Notice" -> el propio texto dice que
#                "does not form part of the public licenses" -> NO operativo
f="$1"
mapfile -t S < <(grep -n '^====' "$f" | cut -d: -f1)
[ "${#S[@]}" -ne 3 ] && { echo "ESTRUCTURA_INESPERADA separadores=${#S[@]}"; exit 2; }
sed -n "$(( S[1] + 1 )),$(( S[2] - 1 ))p" "$f" > cc_operativo.txt
echo "operativo: lineas=$(grep -c '' cc_operativo.txt) palabras=$(wc -w < cc_operativo.txt) sha256_12=$(sha256sum cc_operativo.txt | cut -c1-12)"
