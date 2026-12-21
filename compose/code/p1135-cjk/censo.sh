#!/usr/bin/env bash
# p1135 — G1134-3: censo CJK de repositorios educativos con control pareado en ingles (P837).
# Operador declarado: gh api -X GET search/repositories, umbral stars>=100 medido EN LA RESPUESTA.
# No usa /repos/{owner}/{repo} (403 acotado por 96-L4).
set -uo pipefail
OUT="${1:-/tmp/p1135-cjk}"; mkdir -p "$OUT"

q() { # $1 = etiqueta, $2 = consulta
  local tag="$1" query="$2"
  gh api -X GET search/repositories -f q="$query" -f per_page=100 -f sort=stars \
     > "$OUT/$tag.json" 2> "$OUT/$tag.err"
  local rc=$?
  local total ge100
  if [ $rc -eq 0 ]; then
    total=$(jq -r '.total_count // "ERR"' "$OUT/$tag.json")
    ge100=$(jq -r '[.items[]? | select(.stargazers_count >= 100)] | length' "$OUT/$tag.json")
  else
    total="RC$rc"; ge100="RC$rc"
  fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$tag" "$query" "$rc" "$total" "$ge100"
}

printf 'etiqueta\tconsulta\trc\ttotal_count\tge100_en_pagina\n' > "$OUT/censo.tsv"
# --- Las TRES piernas CJK de 911-G3 ---
q ja  '教育 AI'                              >> "$OUT/censo.tsv"
q ko  '교육 인공지능'                          >> "$OUT/censo.tsv"
q zh  '教育 人工智能'                          >> "$OUT/censo.tsv"
# --- Control pareado en INGLES, MISMA FORMA (dos tokens genericos) — P837 paso 2 ---
q en_form 'education artificial-intelligence' >> "$OUT/censo.tsv"
# --- Control ingles CORTO E IDIOMATICO — P837 paso 3 ---
q en_idio 'AI tutor education'                >> "$OUT/censo.tsv"
# --- Proxy de lengua LATAM (97-P12) + su control pareado ---
q es 'educacion inteligencia artificial'      >> "$OUT/censo.tsv"
q pt 'educacao inteligencia artificial'       >> "$OUT/censo.tsv"
cat "$OUT/censo.tsv"
