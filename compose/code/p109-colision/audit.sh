#!/usr/bin/env bash
# Puerta de higiene del pase 109 (p1147). Se corre ANTES del commit.
# Cada control imprime PASS/FAIL. Incluye controles NEGATIVOS que DEBEN disparar.
cd "$(dirname "$0")/../../.." || exit 2
PASS=0; FAIL=0
ok(){ PASS=$((PASS+1)); printf '  ✅ %s\n' "$1"; }
no(){ FAIL=$((FAIL+1)); printf '  🔴 FAIL: %s\n' "$1"; }
chk(){ [ "$2" = "$3" ] && ok "$1 ($2)" || no "$1 (got=$2 want=$3)"; }

FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== C1-C8 frontmatter presente y region en VOCABULARIO CERRADO =="
for f in $FILES; do
  h=$(sed -n '1p' "$f"); i=$(sed -n '2p' "$f"); r=$(sed -n '3p' "$f"); u=$(sed -n '4p' "$f"); c=$(sed -n '5p' "$f")
  if [ "$h" = "---" ] && [ "$c" = "---" ] && [ "$i" = "industry: education" ] \
     && echo "$r" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' \
     && [ "$u" = "updated: 2026-12-23" ]; then ok "frontmatter $f"; else no "frontmatter $f ($r / $u)"; fi
done

echo "== C9 ningun fichero ENCOGIO respecto a HEAD =="
for f in $FILES; do
  old=$(git show HEAD:"$f" 2>/dev/null | wc -c); new=$(wc -c < "$f")
  [ "$new" -ge "$old" ] && ok "$f $old->$new B" || no "$f ENCOGIO $old->$new B"
done

echo "== C10 NINGUNA fila-plantilla dejada como DATO =="
# ESTRECHADO tras un FALSO POSITIVO inspeccionado (pase 109): la version ancha marcaba
# filas CLAVE/VALOR legitimas como "| Licencia | MIT, (c) 2026 ... |", donde la primera
# celda es una ETIQUETA DE CAMPO y la segunda un VALOR real. Una plantilla de verdad tiene
# TODAS las celdas con nombre de columna generico Y ningun separador |---| debajo.
GEN='Nombre|Name|Repo|Repositorio|Licencia|License|Descripcion|Descripción|URL|Link'
bad=$(grep -rnE "^\\|( *($GEN) *\\|){2,} *$" $FILES 2>/dev/null \
      | while IFS=: read -r fn ln rest; do
          nxt=$(sed -n "$((ln+1))p" "$fn"); echo "$nxt" | grep -qE '^\|[ :-]+\|' || echo "$fn:$ln";
        done)
[ -z "$bad" ] && ok "sin filas-plantilla huerfanas" || no "filas-plantilla: $bad"

echo "== C10c CONTROL POSITIVO: plantilla PLANTADA debe DISPARAR =="
mkdir -p /tmp/c10 && printf '| Nombre | Repo | Licencia |\nsin separador\n' > /tmp/c10/plant.md
hit=$(grep -nE "^\\|( *($GEN) *\\|){2,} *$" /tmp/c10/plant.md \
      | while IFS=: read -r ln rest; do
          nxt=$(sed -n "$((ln+1))p" /tmp/c10/plant.md); echo "$nxt" | grep -qE '^\|[ :-]+\|' || echo hit;
        done)
[ -n "$hit" ] && ok "plantilla plantada DISPARO" || no "plantilla plantada NO disparo"

echo "== C10d CONTROL NEGATIVO: fila CLAVE/VALOR legitima NO debe disparar =="
printf '| Licencia | **MIT**, *(c) 2026 Seth Vincent* | `LICENSE` del artefacto |\nno-sep\n' > /tmp/c10/legit.md
hit2=$(grep -nE "^\\|( *($GEN) *\\|){2,} *$" /tmp/c10/legit.md || true)
[ -z "$hit2" ] && ok "fila clave/valor NO disparo" || no "falso positivo sobre clave/valor"
rm -rf /tmp/c10

echo "== C11 market.md: cabeceras canonicas UNICAS =="
chk "'## Opportunities by region' unico" "$(grep -c '^## Opportunities by region$' intel/market.md)" 1
for r in "### North America" "### EMEA" "### APAC" "### LATAM" "### Global"; do
  chk "'$r' unico" "$(grep -cx "$r" intel/market.md)" 1
done

echo "== C12 market.md: los 5 bloques del pase 109, cada uno DENTRO de su span (camino ARRIBA) =="
python3 - <<'PY'
import sys
L=open("intel/market.md",encoding="utf-8").read().split("\n")
CANON=["### North America","### EMEA","### APAC","### LATAM","### Global"]
blocks=[i for i,l in enumerate(L) if l.rstrip()=="### Actualización del pase 109 (`p1147`)"]
print(f"  bloques={len(blocks)} (want 5)")
seen=[]
for b in blocks:
    reg=None
    for j in range(b-1,-1,-1):
        s=L[j].rstrip()
        if s in CANON: reg=s; break
        if s=="## Declared gaps": reg="OUT"; break
    seen.append(reg); print(f"   linea {b+1}: {reg}")
good = len(blocks)==5 and sorted(seen)==sorted(CANON)
print("  ✅ 5/5 en su propio span, uno por region" if good else "  🔴 FAIL colocacion regional")
sys.exit(0 if good else 1)
PY
[ $? -eq 0 ] && ok "colocacion regional 5/5" || no "colocacion regional"

echo "== C13 CONTROL NEGATIVO: una linea tras 'Declared gaps' NO debe resolver a region =="
python3 - <<'PY'
import sys
L=open("intel/market.md",encoding="utf-8").read().split("\n")
CANON=["### North America","### EMEA","### APAC","### LATAM","### Global"]
dg=[i for i,l in enumerate(L) if l.rstrip()=="## Declared gaps"][0]
reg=None
for j in range(dg+5,-1,-1):
    s=L[j].rstrip()
    if s=="## Declared gaps": reg="OUT"; break
    if s in CANON: reg=s; break
print("  sonda tras Declared gaps ->",reg)
sys.exit(0 if reg=="OUT" else 1)
PY
[ $? -eq 0 ] && ok "control negativo de span DISPARO" || no "control negativo NO disparo"

echo "== C14 trending APPEND-ONLY: fecha nueva ARRIBA y cola conservada =="
for f in agents/trending.md repos/trending.md; do
  first=$(grep -oE '^## `20[0-9]{2}-[0-9]{2}-[0-9]{2}`' "$f" | head -1 | tr -d '#` ')
  second=$(grep -oE '^## `20[0-9]{2}-[0-9]{2}-[0-9]{2}`' "$f" | sed -n 2p | tr -d '#` ')
  [ "$first" = "2026-12-23" ] && [ "$first" \> "$second" -o "$first" = "$second" ] && ok "$f orden $first >= $second" || no "$f orden $first / $second"
  # la cola previa debe seguir existiendo byte a byte
  old=$(git show HEAD:"$f" | tail -n +7 | sha256sum | cut -c1-12)
  new=$(tail -n +7 "$f" | grep -n '^## `2026-12-22`' | head -1 | cut -d: -f1)
  tailsha=$(tail -n +7 "$f" | tail -n +"$new" | sha256sum | cut -c1-12)
  [ "$old" = "$tailsha" ] && ok "$f cola intacta ($old)" || no "$f cola alterada old=$old new=$tailsha"
done

echo "== C15 series monotonas y sin huecos duplicados =="
chk "agents/top.md ultimo Pase 109" "$(grep -cE '^## Pase 109 \(`p1147`' agents/top.md)" 1
chk "repos/foundations.md Pase 109" "$(grep -cE '^## Pase 109 \(`p1147`' repos/foundations.md)" 1
chk "verticals/solutions.md Pase 109" "$(grep -cE '^## Pase 109 \(`p1147`' verticals/solutions.md)" 1
chk "trends.md ultimo T681" "$(grep -oE '^## `T[0-9]+`' intel/trends.md | tail -1)" '## `T681`'
chk "patterns.md ultimo Pattern 85" "$(grep -oE '^## `Pattern [0-9]+`' compose/patterns.md | tail -1)" '## `Pattern 85`'
chk "patterns.md P862 presente" "$(grep -c '^## `P862`' compose/patterns.md)" 1
chk "T673..T681 sin duplicados" "$(grep -oE '^## `T6(7[3-9]|8[01])`' intel/trends.md | sort | uniq -d | wc -l)" 0

echo "== C16 el sobre de predicciones NO fue tocado tras sellarse =="
s=/tmp/claude-0/-home-user-globant-kb/c6053b77-89e7-5808-bdae-794f91cddbb4/scratchpad/envelope-p1147.sealed
if cmp -s compose/predicciones_p1147.md "$s"; then ok "sobre identico a la copia externa"; else no "SOBRE ALTERADO"; fi

echo "== C17 CONTROL NEGATIVO de C16: 1 byte mutado DEBE romper la comparacion =="
cp "$s" /tmp/mut.$$ && printf 'X' >> /tmp/mut.$$
if cmp -s compose/predicciones_p1147.md /tmp/mut.$$; then no "mutacion NO detectada"; else ok "mutacion de 1 byte DETECTADA"; fi
rm -f /tmp/mut.$$

echo "== C18 la puerta de licencias usa -w (la leccion de 109-L1) =="
chk "P861 exige grep -cw" "$(grep -c 'grep -cw' compose/patterns.md)" 1

echo
echo "=== TOTAL: PASS=$PASS FAIL=$FAIL ==="
[ "$FAIL" -eq 0 ] && echo "🟢 VERDE" || echo "🔴 ROJO"
exit "$FAIL"
