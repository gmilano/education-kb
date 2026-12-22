#!/usr/bin/env bash
# p1138 / arbitraje: separa lo que es del TEXTO de lo que es del NORMALIZADOR.
# N1 = normalizador de la CASA (literal de p1134-anclas/puerta.sh:13-14)
# N2 = normalizador de ESTE pase: cubre (c) (C) y © en la linea de copyright. NO toca apendices.
set -u
SP=/tmp/claude-0/-home-user-globant-kb/8fed6cff-7bad-5ed7-9247-7fd8ba29b835/scratchpad/p1138
CANON=$SP/canon
N1(){ sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
      -e '/APPENDIX: How to apply/,$d' "$1"; }
N2(){ sed -E -e '/[Cc]opyright[[:space:]]*(\([CcРс]\)|©|[0-9])/d' -e '/[Aa]ll rights reserved/d' \
      -e '/APPENDIX: How to apply/,$d' "$1"; }
sw(){ tr -s '[:space:]' '\n' | grep . ; }

echo "############ CONTROLES OBLIGATORIOS (P843) ############"
echo "--- control POSITIVO: cada emisor contra SI MISMO bajo N2 (debe dar 0 diferencias) ---"
for L in MIT Apache-2.0 BSD-3-Clause GPL-3.0-only; do
  N2 "$CANON/$L.txt" | sw > /tmp/a.w; N2 "$CANON/$L.txt" | sw > /tmp/b.w
  if diff -q /tmp/a.w /tmp/b.w >/dev/null; then echo "   OK  $L"; else echo "   ROJO $L"; fi
done
echo "--- control NEGATIVO: Apache-2.0 contra el canonico MIT bajo N2 (NO debe casar) ---"
N2 "$CANON/Apache-2.0.txt" | sw > /tmp/a.w; N2 "$CANON/MIT.txt" | sw > /tmp/b.w
diff -q /tmp/a.w /tmp/b.w >/dev/null && echo "   ROJO: casan, el instrumento NO discrimina" || echo "   OK  no casan"
echo "--- control de la linea de copyright: 6 formas ---"
printf 'Copyright (c) 2024 A\nCopyright (C) 2024 A\nCopyright © 2024 A\nCopyright 2024 A\ncopyright (c) 2024 A\nCOPYRIGHT (C) 2024 A\nBODY\n' > /tmp/probe.txt
echo "   N1 deja en pie: $(N1 /tmp/probe.txt | grep -ci copyright) de 6"
echo "   N2 deja en pie: $(N2 /tmp/probe.txt | grep -ci copyright) de 6"

echo
echo "############ CONSTANTES CANONICAS BAJO LOS DOS NORMALIZADORES ############"
printf '%-16s %10s %10s\n' FAMILIA NS_N1 NS_N2
for L in MIT Apache-2.0 BSD-3-Clause GPL-3.0-only; do
  printf '%-16s %10s %10s\n' "$L" "$(N1 "$CANON/$L.txt"|sw|wc -l)" "$(N2 "$CANON/$L.txt"|sw|wc -l)"
done

echo
echo "############ RE-ARBITRAJE DE LOS CENSOS ############"
for PAIR in "bsd3:BSD-3-Clause" "gpl3:GPL-3.0-only"; do
  FAM=${PAIR%%:*}; CF=${PAIR##*:}
  OUT=$SP/censo/$FAM
  [ -f "$OUT/resultado.tsv" ] || continue
  C1=$(N1 "$CANON/$CF.txt"|sw|wc -l); C2=$(N2 "$CANON/$CF.txt"|sw|wc -l)
  N1 "$CANON/$CF.txt" | sw > "$OUT/c1.w"; N2 "$CANON/$CF.txt" | sw > "$OUT/c2.w"
  T1=0;F1=0;T2=0;F2=0;TOT=0
  while IFS=$'\t' read -r SLUG STARS GOT NSC NSF SH; do
    [ "$GOT" = "NO-OBTENIDA" ] && continue
    F="$OUT/files/$(echo "$SLUG"|tr '/' '_').txt"; [ -f "$F" ] || continue
    TOT=$((TOT+1))
    n1=$(N1 "$F"|sw|wc -l); n2=$(N2 "$F"|sw|wc -l)
    if [ "$n1" = "$C1" ]; then T1=$((T1+1)); N1 "$F"|sw>"$OUT/.x"; diff -q "$OUT/.x" "$OUT/c1.w" >/dev/null || F1=$((F1+1)); fi
    if [ "$n2" = "$C2" ]; then T2=$((T2+1)); N2 "$F"|sw>"$OUT/.x"; diff -q "$OUT/.x" "$OUT/c2.w" >/dev/null || F2=$((F2+1)); fi
  done < "$OUT/resultado.tsv"
  echo "=== $CF  (concesiones=$TOT) ==="
  echo "   N1 casa : canonico=$C1  en-constante=$T1  FALLOS=$F1"
  echo "   N2 fix  : canonico=$C2  en-constante=$T2  FALLOS=$F2"
  echo "   --- distribucion NS bajo N2 ---"
  while IFS=$'\t' read -r SLUG STARS GOT NSC NSF SH; do
    [ "$GOT" = "NO-OBTENIDA" ] && continue
    F="$OUT/files/$(echo "$SLUG"|tr '/' '_').txt"; [ -f "$F" ] && N2 "$F"|sw|wc -l
  done < "$OUT/resultado.tsv" | sort -n | uniq -c | sort -rn | head -8
done
