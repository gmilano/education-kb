#!/usr/bin/env bash
# Puerta de higiene del pase 101 (p1139). Corre ANTES del commit.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md
compose/predicciones_p1139.md"
HOY="2026-12-22"
echo "=============== H1 frontmatter de los ficheros TOCADOS ==============="
n=0; ok=0
for f in $FICHEROS; do
  n=$((n+1))
  h1=$(sed -n '1p' "$f"); reg=$(sed -n '/^region:/{s/region: *//;p;q}' "$f")
  upd=$(sed -n '/^updated:/{s/updated: *//;p;q}' "$f")
  ind=$(sed -n '/^industry:/{s/industry: *//;p;q}' "$f")
  bad=""
  [ "$h1" = "---" ] || bad="$bad sin-apertura"
  [ "$ind" = "education" ] || bad="$bad industry=$ind"
  case "$reg" in "North America"|EMEA|APAC|LATAM|Global) ;; *) bad="$bad region=$reg";; esac
  [ "$upd" = "$HOY" ] || bad="$bad updated=$upd"
  if [ -z "$bad" ]; then ok=$((ok+1)); else echo "  ROJO $f:$bad"; fi
done
echo "  H1: $ok/$n conformes"
echo "=============== H2 newline final ==============="
ok=0; for f in $FICHEROS; do [ -n "$(tail -c1 "$f")" ] && echo "  ROJO $f sin newline final" || ok=$((ok+1)); done
echo "  H2: $ok/$n con newline final"
echo "=============== H3 puerta de tablas, DOS AMBITOS DECLARADOS ==============="
for ambito in VIVOS DIRECTORIO; do
  if [ "$ambito" = VIVOS ]; then LST="$FICHEROS"; else LST=$(find . -name '*.md' -not -path './.git/*'); fi
  python3 -I - "$ambito" $LST <<'PYEOF'
import sys
amb=sys.argv[1]; sep=hdr=rows=sinfila=0
for p in sys.argv[2:]:
    try: L=open(p,encoding="utf-8").read().split("\n")
    except Exception: continue
    for i,l in enumerate(L):
        s=l.strip()
        if s.startswith("|") and set(s.replace("|","").replace(" ","")) <= set("-:") and s.count("|")>=2:
            sep+=1
            nxt=L[i+1].strip() if i+1<len(L) else ""
            if not nxt.startswith("|"): sinfila+=1
        elif s.startswith("|"): rows+=1
print(f"  {amb}: separadores={sep} filas={rows} TABLAS-SIN-FILA={sinfila}")
PYEOF
done
echo "=============== H5 slugs de LINEAS ANADIDAS, vivos por ls-remote ==============="
git diff --no-color -U0 -- $FICHEROS 2>/dev/null | grep '^+' | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' \
 | sed 's|github.com/||' | sed 's/[.),`*]*$//' | sort -u > /tmp/p1139_slugs.txt
tot=$(wc -l < /tmp/p1139_slugs.txt); viv=0; mue=0
while read -r s; do
  [ -z "$s" ] && continue
  if git ls-remote --exit-code "https://github.com/$s" >/dev/null 2>&1; then viv=$((viv+1)); else mue=$((mue+1)); echo "  MUERTO: $s"; fi
done < /tmp/p1139_slugs.txt
echo "  H5: $viv vivos / $mue muertos de $tot distintos"
echo "=============== H5b control negativo ==============="
git ls-remote --exit-code "https://github.com/gmilano/repo-inventado-control-101" >/dev/null 2>&1 \
 && echo "  ROJO control VIVO" || echo "  VERDE control MUERTO => el instrumento discrimina"
echo "=============== H6 vocabulario de region en TODO el repositorio ==============="
grep -rhoE '^region: .*' --include='*.md' . | sed 's/region: *//' | sort | uniq -c | sort -rn \
 | awk '{c=$1; $1=""; sub(/^ /,""); ok=($0=="Global"||$0=="EMEA"||$0=="APAC"||$0=="LATAM"||$0=="North America"); printf "  %-16s %5d  %s\n", $0, c, (ok?"OK":"<<< FUERA DEL CONJUNTO")}'
echo "=============== H7 empalmes regionales, caminando HACIA ARRIBA ==============="
python3 -I - <<'PYEOF'
L=open("intel/market.md",encoding="utf-8").read().split("\n")
regs=["North America","EMEA","APAC","LATAM","Global"]; found={r:0 for r in regs}
for i,l in enumerate(L):
    if l.strip()=="### Actualización del pase 101 (`p1139`)":
        for j in range(i-1,-1,-1):
            s=L[j].strip()
            if s.startswith("### ") and s[4:] in regs:
                found[s[4:]]+=1; break
            if s.startswith("## "): break
print("  censo:", " · ".join(f"{r}={found[r]}" for r in regs),
      "=> EXTRAVIADOS" if sum(found.values())!=5 else "=> 5/5, 0 extraviados")
PYEOF
echo "=============== H8 sobre contra la copia de FUERA del repositorio ==============="
EXT=/tmp/claude-0/-home-user-globant-kb/5fca1d45-734f-5f69-8f09-46408e7722c3/scratchpad/predicciones_p1139.SELLADO.md
if cmp -s compose/predicciones_p1139.md "$EXT"; then
  echo "  VERDE cmp -s IDENTICO · $(stat -c%s compose/predicciones_p1139.md) B · sha256_12 $(sha256sum compose/predicciones_p1139.md | cut -c1-12)"
else echo "  ROJO el sobre CAMBIO respecto a la copia sellada"; fi
echo "=============== H9 maximos de serie, con operador declarado ==============="
printf "  T=%s  P=%s  Pattern=%s  pase=%s\n" \
 "$(grep -hoE '^## `T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)" \
 "$(grep -hoE '^## `P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)" \
 "$(grep -hoE '^## `Pattern [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)" \
 "$(grep -hoiE '^## (🥇|🔴| )*pase [0-9]+' agents/top.md | grep -oE '[0-9]+' | sort -n | tail -1)"
echo "=============== H10 puerta del pase, re-ejecutada ==============="
python3 -I compose/code/p1139-ficha-vs-arbol/test_ficha.py | tail -1
echo "=============== H11 orden de los trending: las fechas deben BAJAR ==============="
for f in agents/trending.md repos/trending.md; do
  python3 -I -c "
import re,sys
ds=re.findall(r'^## \`(\d{4}-\d{2}-\d{2})\`', open('$f',encoding='utf-8').read(), re.M)
print('  $f:', 'VERDE descendente' if ds==sorted(ds,reverse=True) else 'ROJO NO descendente', f'({len(ds)} fechas, primera {ds[0]})')"
done
