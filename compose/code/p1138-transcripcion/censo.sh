#!/usr/bin/env bash
# p1138 / censo de identidad de licencia por FAMILIA y por LONGITUD.
# Operador declarado: gh api search/repositories con los discriminantes del p1137,
# descarga por raw.githubusercontent.com con curl -f, normalizador de la casa
# COPIADO LITERAL de compose/code/p1134-anclas/puerta.sh:13-14, mas un normalizador
# CORREGIDO (insensible a la caja de "(C)") para medir el acoplamiento instrumento/familia.
set -u
SP=/tmp/claude-0/-home-user-globant-kb/8fed6cff-7bad-5ed7-9247-7fd8ba29b835/scratchpad/p1138
CANON=$SP/canon
FAM="$1"; LIC="$2"; CANONF="$3"
OUT=$SP/censo/$FAM
mkdir -p "$OUT/files"

# --- normalizador de la CASA, literal ---
norm_casa(){ sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
        -e '/APPENDIX: How to apply/,$d' "$1"; }
# --- normalizador CORREGIDO de este pase: caja de (C) y apendice GPL ---
norm_fix(){ sed -E -e '/[Cc]opyright *\([Cc]\)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
        -e '/APPENDIX: How to apply/,$d' -e '/How to Apply These Terms/,$d' "$1"; }
ns(){ tr -s '[:space:]' '\n' | grep -c . ; }
seqw(){ tr -s '[:space:]' '\n' | grep . ; }

# --- 1. censo de repositorios ---
: > "$OUT/slugs.txt"
while read -r Q; do
  [ -z "$Q" ] && continue
  gh api -X GET search/repositories -f q="$Q license:$LIC" -f per_page=100 \
    --jq '.items[] | [.full_name, (.stargazers_count|tostring)] | @tsv' 2>/dev/null >> "$OUT/slugs.txt"
done <<'QUERIES'
topic:education stars:>100
topic:elearning stars:>50
topic:lms stars:>50
topic:learning stars:>500
tutor stars:>100
quiz stars:>100
QUERIES
sort -u "$OUT/slugs.txt" -o "$OUT/slugs.txt"
echo "FAMILIA=$FAM  repositorios distintos en el censo: $(wc -l < "$OUT/slugs.txt")"

# --- 2. descarga de la concesion ---
: > "$OUT/resultado.tsv"
OK=0; MISS=0
while IFS=$'\t' read -r SLUG STARS; do
  [ -z "${SLUG:-}" ] && continue
  F="$OUT/files/$(echo "$SLUG" | tr '/' '_').txt"
  GOT=""
  for BR in main master; do
    for NAME in LICENSE LICENSE.txt LICENSE.md COPYING COPYING.txt LICENCE LICENSE.TXT; do
      if curl -sf -o "$F" "https://raw.githubusercontent.com/$SLUG/$BR/$NAME" 2>/dev/null; then
        [ -s "$F" ] && { GOT="$BR/$NAME"; break 2; }
      fi
    done
  done
  if [ -z "$GOT" ]; then MISS=$((MISS+1)); printf '%s\t%s\tNO-OBTENIDA\t-\t-\t-\n' "$SLUG" "$STARS" >> "$OUT/resultado.tsv"; continue
  fi
  OK=$((OK+1))
  NSC=$(norm_casa "$F" | ns); NSF=$(norm_fix "$F" | ns)
  SH=$(sha256sum "$F" | cut -c1-12)
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$SLUG" "$STARS" "$GOT" "$NSC" "$NSF" "$SH" >> "$OUT/resultado.tsv"
done < "$OUT/slugs.txt"
echo "  concesiones obtenidas: $OK   no obtenidas: $MISS"

# --- 3. constantes canonicas ---
NSC_CANON=$(norm_casa "$CANON/$CANONF" | ns)
NSF_CANON=$(norm_fix  "$CANON/$CANONF" | ns)
echo "  canonico: NS_casa=$NSC_CANON  NS_fix=$NSF_CANON"
norm_casa "$CANON/$CANONF" | seqw > "$OUT/canon_casa.words"
norm_fix  "$CANON/$CANONF" | seqw > "$OUT/canon_fix.words"

# --- 4. ESCALON 4: los que dan el NS canonico, difieren en SECUENCIA DE PALABRAS? ---
echo "  --- escalon 4 bajo el normalizador de la CASA (NS==$NSC_CANON) ---"
FC=0; TC=0
while IFS=$'\t' read -r SLUG STARS GOT NSC NSF SH; do
  [ "$NSC" = "$NSC_CANON" ] || continue
  TC=$((TC+1))
  F="$OUT/files/$(echo "$SLUG" | tr '/' '_').txt"
  norm_casa "$F" | seqw > "$OUT/.w"
  if ! diff -q "$OUT/.w" "$OUT/canon_casa.words" >/dev/null; then
    FC=$((FC+1)); echo "    FALLO $SLUG ($STARS*) -> $(diff "$OUT/.w" "$OUT/canon_casa.words" | head -4 | tr '\n' ' ')"
  fi
done < "$OUT/resultado.tsv"
echo "  CASA: en NS canonico=$TC, FALLOS=$FC"

echo "  --- escalon 4 bajo el normalizador CORREGIDO (NS==$NSF_CANON) ---"
FF=0; TF=0
while IFS=$'\t' read -r SLUG STARS GOT NSC NSF SH; do
  [ "$NSF" = "$NSF_CANON" ] || continue
  TF=$((TF+1))
  F="$OUT/files/$(echo "$SLUG" | tr '/' '_').txt"
  norm_fix "$F" | seqw > "$OUT/.w"
  if ! diff -q "$OUT/.w" "$OUT/canon_fix.words" >/dev/null; then
    FF=$((FF+1)); echo "    FALLO $SLUG ($STARS*)"
  fi
done < "$OUT/resultado.tsv"
echo "  FIX: en NS canonico=$TF, FALLOS=$FF"

echo "  --- distribucion de NS (casa) ---"
awk -F'\t' '$4!="-"{print $4}' "$OUT/resultado.tsv" | sort -n | uniq -c | sort -rn | head -12
echo "  --- distribucion de NS (fix) ---"
awk -F'\t' '$5!="-"{print $5}' "$OUT/resultado.tsv" | sort -n | uniq -c | sort -rn | head -12
