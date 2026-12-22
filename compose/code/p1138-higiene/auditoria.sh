#!/usr/bin/env bash
# p1138 / auditoria de higiene. CORRE ANTES DEL COMMIT.
set -u
KB=/home/user/education-kb
SOBRE_FUERA=/tmp/claude-0/-home-user-globant-kb/8fed6cff-7bad-5ed7-9247-7fd8ba29b835/scratchpad/p1138/sobre-sellado.md
cd "$KB"
ROJOS=0
ok(){ printf '  🟢 %s\n' "$1"; }
no(){ printf '  🔴 %s\n' "$1"; ROJOS=$((ROJOS+1)); }
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predicciones_p1138.md"

echo "=== H1: frontmatter de los 9 ficheros tocados (el sobre incluido) ==="
N=0; BAD=0
for f in $FICHEROS; do
  N=$((N+1))
  I=$(sed -n '2p' "$f"); R=$(sed -n '3p' "$f"); U=$(sed -n '4p' "$f"); C=$(sed -n '5p' "$f")
  [ "$(head -1 "$f")" = "---" ] && [ "$C" = "---" ] && [ "$I" = "industry: education" ] \
    && echo "$R" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' \
    && [ "$U" = "updated: 2026-12-22" ] || { BAD=$((BAD+1)); echo "     NO CONFORME: $f ($I | $R | $U)"; }
done
[ "$BAD" = 0 ] && ok "H1 $N/$N conformes, region en conjunto cerrado, updated: 2026-12-22" || no "H1 $BAD de $N no conformes"

echo "=== H2: newline final ==="
B=0; for f in $FICHEROS; do [ "$(tail -c1 "$f" | wc -l)" = "1" ] || { B=$((B+1)); echo "     sin newline: $f"; }; done
[ "$B" = 0 ] && ok "H2 9/9" || no "H2 $B sin newline final"

echo "=== H3: puerta de tablas, DOS AMBITOS DECLARADOS (obligacion 75) ==="
for AMB in VIVOS DIRECTORIO; do
  if [ "$AMB" = VIVOS ]; then LST="$FICHEROS"; else LST=$(find . -name '*.md' -not -path './.git/*' | sort); fi
  python3 -I - "$AMB" $LST <<'PY'
import sys, pathlib, re
amb = sys.argv[1]; cab=sep=fil=vac=0
for fn in sys.argv[2:]:
    try: ls = pathlib.Path(fn).read_text(encoding='utf-8', errors='replace').split('\n')
    except Exception: continue
    i = 0
    while i < len(ls)-1:
        if ls[i].lstrip().startswith('|') and re.match(r'^\s*\|[\s:|-]+\|\s*$', ls[i+1] or ''):
            cab+=1; sep+=1; j=i+2; n=0
            while j < len(ls) and ls[j].lstrip().startswith('|'): n+=1; j+=1
            fil+=n
            if n==0: vac+=1
            i=j
        else: i+=1
    # fila marcador-como-dato (obligacion 57)
print(f"     ambito={amb}: cabeceras={cab} separadores={sep} filas-de-datos={fil} TABLAS-SIN-FILA={vac}")
PY
done

echo "=== H4: marcador-como-dato en LINEAS ANADIDAS (obligacion 57) ==="
git diff --no-color -U0 -- '*.md' | grep '^+' | grep -v '^+++' | sed 's/^+//' > /tmp/anadidas.txt
AD=$(wc -l < /tmp/anadidas.txt)
MK=$(grep -ciE '^\|[[:space:]]*(nombre|name|repo|repositorio|licencia|license|descripcion|description|placeholder|ejemplo|TBD|xxx)[[:space:]]*\|' /tmp/anadidas.txt || true)
[ "$MK" = 0 ] && ok "H4 0 sobre $AD lineas anadidas — obligacion 57 pagada" || no "H4 $MK marcadores-como-dato sobre $AD"

echo "=== H5: slugs de LINEAS ANADIDAS vivos por git ls-remote ==="
grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' /tmp/anadidas.txt | sed 's#github\.com/##' | sed 's#\.git$##' | sort -u > /tmp/slugs.txt
V=0; M=0
while read -r s; do [ -z "$s" ] && continue
  if git ls-remote "https://github.com/$s" >/dev/null 2>&1; then V=$((V+1)); else M=$((M+1)); echo "     MUERTO: $s"; fi
done < /tmp/slugs.txt
[ "$M" = 0 ] && ok "H5 $V/$((V+M)) vivos, 0 muertos" || no "H5 $M muertos de $((V+M))"
echo "=== H5b: control negativo ==="
git ls-remote https://github.com/gmilano/repo-inventado-control-100 >/dev/null 2>&1 \
  && no "H5b el control inventado esta VIVO ⇒ el instrumento NO discrimina" \
  || ok "H5b control inventado MUERTO ⇒ el instrumento discrimina"

echo "=== H6: vocabulario de region en TODO el repositorio ==="
FU=$(grep -rhoE '^region: .*' --include='*.md' . | sed 's/^region: //' | grep -vE '^(North America|EMEA|APAC|LATAM|Global)$' | sort | uniq -c)
[ -z "$FU" ] && ok "H6 0 fuera del conjunto cerrado" || { no "H6 valores fuera del conjunto:"; echo "$FU" | sed 's/^/     /'; }
grep -rhoE '^region: .*' --include='*.md' . | sort | uniq -c | sed 's/^/     /'

echo "=== H7: empalmes regionales, caminando HACIA ARRIBA hasta su ### ==="
python3 -I - <<'PY'
import pathlib, re
ls = pathlib.Path('/home/user/education-kb/intel/market.md').read_text(encoding='utf-8').split('\n')
want = ['North America','EMEA','APAC','LATAM','Global']
found = {}
for i,l in enumerate(ls):
    if l.strip() == '### Actualización del pase 100 (`p1138`)':
        for j in range(i-1, -1, -1):
            m = re.match(r'^### (North America|EMEA|APAC|LATAM|Global)\s*$', ls[j])
            if m: found.setdefault(m.group(1), 0); found[m.group(1)] += 1; break
            if re.match(r'^## ', ls[j]): found.setdefault('FUERA-DE-REGION',0); found['FUERA-DE-REGION'] += 1; break
cen = [found.get(r,0) for r in want]
print(f"     censo {'/'.join(map(str,cen))} ({' · '.join(want)})  extraviados={found.get('FUERA-DE-REGION',0)}")
print("     " + ("🟢 1/1/1/1/1 correcto" if cen==[1]*5 and not found.get('FUERA-DE-REGION') else "🔴 CENSO INCORRECTO"))
PY

echo "=== H8: sobre contra la copia de FUERA del repositorio ==="
if cmp -s compose/predicciones_p1138.md "$SOBRE_FUERA"; then
  ok "H8 cmp -s IDENTICO, $(wc -c < compose/predicciones_p1138.md) B, sha256_12 $(sha256sum compose/predicciones_p1138.md | cut -c1-12)"
else no "H8 EL SOBRE CAMBIO tras sellarse"; fi

echo "=== H9: recuento UNICO de las tres series, con OPERADOR declarado (obligacion 75) ==="
T1=$(grep -c '^## `T[0-9]' intel/trends.md); T2=$(grep -hoE '^## `T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)
P1=$(grep -c '^## `P[0-9]' compose/patterns.md); P2=$(grep -hoE '^## `P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
PA=$(grep -hoE '^## `Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
echo "     operador: grep -c '^## \`T[0-9]' ⇒ recuento=$T1   max=$T2"
echo "     operador: grep -c '^## \`P[0-9]' ⇒ recuento=$P1   max=$P2   Pattern max=$PA"
[ "$T2" = 608 ] && [ "$P2" = 846 ] && [ "$PA" = 76 ] && ok "H9 maximos coinciden con lo escrito (T608 · P846 · Pattern 76)" || no "H9 maximos NO coinciden"

echo "=== H10: contador del 1.416 al CERRAR (prediccion 100-P14, abrio en 198) ==="
C=$(grep -rnoE '1[.,]416' --include='*.md' --include='*.sh' --include='*.py' . | wc -l)
echo "     operador identico al del sobre ⇒ $C apariciones (abrio en 198)"
[ "$C" -ge 205 ] && ok "H10 100-P14 ACIERTO: $C >= 205" || no "H10 100-P14 FALLO: $C < 205"

echo
[ "$ROJOS" = 0 ] && echo "PUERTA VERDE (0 rojos)" || echo "PUERTA ROJA: $ROJOS rojos"
