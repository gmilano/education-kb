#!/usr/bin/env bash
# p1134: el proxy de LENGUA para LATAM, por el canal `gh api search/repositories`
# (NUEVO: el G1131-3 declaraba 403 para gh api, pero eso era el endpoint /repos/{owner}/{repo};
#  el endpoint /search/repositories SI responde desde esta sesion. Se declara el operador.)
set -u
echo "consulta | total | con >=100 estrellas | permisivas(>=100*)"
for q in 'educacion inteligencia artificial' 'educacion IA docentes' 'tutor inteligencia artificial español' 'ensino inteligencia artificial'; do
  tot=$(gh api -X GET search/repositories -f q="$q" -f per_page=1 --jq '.total_count' 2>/dev/null)
  cien=$(gh api -X GET search/repositories -f q="$q stars:>=100" -f per_page=1 --jq '.total_count' 2>/dev/null)
  perm=$(gh api -X GET search/repositories -f q="$q stars:>=100" -f per_page=100 \
        --jq '[.items[]|select((.license.spdx_id//"NONE")|test("MIT|Apache-2.0|BSD"))]|length' 2>/dev/null)
  printf '%-40s | %-6s | %-6s | %s\n' "$q" "${tot:-ERR}" "${cien:-ERR}" "${perm:-ERR}"
done
echo
echo "=== CONTROL: la misma consulta en INGLES, para que el cero tenga con que compararse ==="
for q in 'education artificial intelligence teachers' 'AI tutor education'; do
  tot=$(gh api -X GET search/repositories -f q="$q" -f per_page=1 --jq '.total_count' 2>/dev/null)
  cien=$(gh api -X GET search/repositories -f q="$q stars:>=100" -f per_page=1 --jq '.total_count' 2>/dev/null)
  printf '%-40s | %-6s | %-6s |\n' "$q" "${tot:-ERR}" "${cien:-ERR}"
done
