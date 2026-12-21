#!/bin/bash
# Nominacion 3 del p1129: correr el normalizador de P817 sobre concesiones Apache-2.0.
# Normalizador P817: excluir lineas que empiezan por copyright y las que contienen
# "all rights reserved"; CONTAR PALABRAS.
printf 'slug\trama\truta\tbytes\tsha256_12\tpalabras_P817\tpalabras_sin_apendice\n'
for slug in HKUDS/DeepTutor cxbxmxcx/Nexus 1EdTech/openbadges-validator-core opencast/opencast oppia/oppia OpenOLAT/OpenOLAT Rwanda-AI-Network/SomaAI IBMa/equal-access; do
  out=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null)
  br=$(printf '%s\n' "$out" | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  [ -z "$br" ] && { printf '%s\tNO-RESUELVE\t-\t-\t-\t-\t-\n' "$slug"; continue; }
  got=0
  for path in LICENSE LICENSE.md LICENSE.txt COPYING LICENCE; do
    f="grant_$(printf '%s' "$slug" | tr '/.' '__')"
    code=$(curl -s -o "$f" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$path")
    [ "$code" != "200" ] && continue
    bytes=$(wc -c < "$f"); sha=$(sha256sum "$f" | cut -c1-12)
    w=$(grep -viE '^[[:space:]]*copyright|all rights reserved' "$f" | wc -w)
    # variante: ademas excluye el apendice "How to apply the Apache License" hasta el final
    w2=$(sed '/APPENDIX: How to apply the Apache License/,$d' "$f" | grep -viE '^[[:space:]]*copyright|all rights reserved' | wc -w)
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$path" "$bytes" "$sha" "$w" "$w2"
    got=1; break
  done
  [ "$got" -eq 0 ] && printf '%s\t%s\tSIN-FICHERO(5 rutas)\t-\t-\t-\t-\n' "$slug" "$br"
done
