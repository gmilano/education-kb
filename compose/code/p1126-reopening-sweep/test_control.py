#!/usr/bin/env python3
"""p1126 — `P806` corrido sobre el HISTORICO ENTERO de lagunas (nominacion 1 del `p1125`).

El `p1125` encontro UNA reapertura buscando UN objeto a mano. La pregunta no medida es
cuantas mas hay. Este control la contesta por OBJETO, no por identificador.

OPERADOR, declarado:
  - las lagunas se declaran en `intel/market.md`; una LINEA DE MENCION es cualquier linea con
    un `G<pase>-<n>`.
  - una laguna tiene CIERRE si alguna de sus lineas de mencion casa cerrad|cierra|cerro|closed.
  - OBJETO = palabras de >=5 letras de su linea de DECLARACION (la primera mencion), menos una
    lista de parada PUBLICADA.
  - REAPERTURA = par (A con cierre, B sin cierre) con prefijo(B) > prefijo(A), misma banda de
    magnitud, y >= UMBRAL palabras de objeto compartidas.
  - el recuento que se publica es POR OBJETO (lagunas A distintas), no por par.

LIMITE DECLARADO: el prefijo del identificador es el pase que la DECLARO, no el que la cerro
(`G1099-3` se cerro en el `p1100`). Ordenar por prefijo es una aproximacion CONSERVADORA.

LIMITE MAS IMPORTANTE, y se dice antes del numero: el UMBRAL se calibro sobre UN caso
conocido-verdadero (`G1099-3`). Un umbral calibrado sobre su propio control positivo no es
independiente: el recuento es una COTA INFERIOR con instrumento afinado, no una medicion limpia.
Por eso se publican los DOS umbrales.

    python3 test_control.py            # controles (offline)
    python3 test_control.py --sweep    # + barrido real
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
GID = re.compile(r'\bG(\d{1,4})-(\d{1,2})\b')
MARK = re.compile(r'[`*_#\[\]()|>:;,."\'/]|[\U0001F300-\U0001FAFF]|[\u2190-\u27BF]|[—–]')
CLOSE = re.compile(r'cerrad|cierra|cerr\u00f3|cerro|closed', re.I)

# lista de parada PUBLICADA: vocabulario generico de esta KB que, si no se quita, empareja
# cualquier laguna con cualquier otra.
STOP = set("""laguna lagunas abierta abiertas cerrada cerradas cierre declarada declarado regional
region regiones pierna piernas censo censado censados medido medida medidos midio pase pases
repositorio repositorios licencia licencias fichero ficheros bytes slugs slug estante tabla
tablas fila filas ninguna ninguno nunca sigue queda vuelve vuelven salieron salio nada todo
todos todas otra otras otro otros este esta estos estas aquel aquella sobre entre porque
primera primero segunda segundo tercera tercero cuarta cuarto quinta quinto sexta sexto
instrumento instrumentos control controles numero numeros material sustantivo devolvio devuelve
consulta consultas busqueda busquedas global globales unico unica recuperado publica publicado
cobertura silencio""".split())


ok = True
checks = 0
fails = []


def check(label, got, want):
    global ok, checks
    checks += 1
    if got != want:
        ok = False
        fails.append(label)
        print(f"  RED  {label}: got {got!r}, want {want!r}")
    else:
        print(f"  ok   {label}: {got!r}")


def obj_of(line):
    t = MARK.sub(' ', GID.sub(' ', line)).lower()
    t = re.sub(r'\d+', ' ', t)
    t = (t.replace('\u00e1', 'a').replace('\u00e9', 'e').replace('\u00ed', 'i')
          .replace('\u00f3', 'o').replace('\u00fa', 'u').replace('\u00f1', 'n'))
    return {w for w in t.split() if len(w) >= 5 and w not in STOP}


def build(lines):
    """-> {gid: dict(pref, decl_line, decl_text, obj, closed)}"""
    g = {}
    for n, ln in enumerate(lines, 1):
        for m in GID.finditer(ln):
            gid = m.group(0)
            e = g.setdefault(gid, dict(pref=int(m.group(1)), decl_line=n,
                                       decl_text=ln.strip(), obj=obj_of(ln), closed=False))
            if CLOSE.search(ln):
                e['closed'] = True
    return g


def band(p):
    return 0 if p < 200 else 1


def sweep(g, threshold):
    pairs = []
    for ga, a in g.items():
        if not a['closed']:
            continue
        for gb, b in g.items():
            if ga == gb or b['closed']:
                continue
            if band(a['pref']) != band(b['pref']) or b['pref'] <= a['pref']:
                continue
            shared = a['obj'] & b['obj']
            if len(shared) >= threshold:
                pairs.append((ga, gb, sorted(shared)))
    objs = {}
    for ga, gb, sh in pairs:
        objs.setdefault(ga, []).append((gb, sh))
    return pairs, objs


# ---------------- controles ----------------
print("== CONTROL POSITIVO: el caso conocido-verdadero del `p1125` ==")
fx = [''] * 1
fx += ["- **`G1099-3`** - Oriente Medio y Africa: CERO repositorios en todo el censo de esta KB."]
fx += [''] * 20
fx += ["- **`G1117-6`** - Africa y Oriente Medio salieron casi vacios. Lo unico recuperado: 25"]
fx += [''] * 20
fx += ["- **`G1118-6`** - Africa y Oriente Medio casi vacios otra vez. EMEA aqui significa Europa."]
fx += [''] * 20
fx += ["- **`G1120-3`** - Oriente Medio y Africa siguen sin material sustantivo. La busqueda global"]
fx += [''] * 20
fx += ["- **`G1124-2`** - Oriente Medio y Africa: la pierna EMEA no devolvio nada de 2026."]
fx += [''] * 5
fx += ["**`G1099-3`** cerrada: el cero de Oriente Medio y Africa era del instrumento."]
gfx = build(fx)
check("fixture/lagunas", len(gfx), 5)
check("fixture/G1099-3-cerrada", gfx['G1099-3']['closed'], True)
check("fixture/G1117-6-abierta", gfx['G1117-6']['closed'], False)
pairs, objs = sweep(gfx, 2)
check("positivo/objetos-reabiertos", len(objs), 1)
check("positivo/reaperturas-de-G1099-3", len(objs.get('G1099-3', [])), 4)
check("positivo/objeto-compartido", 'oriente' in pairs[0][2] and 'africa' in pairs[0][2], True)

print("== CONTROL NEGATIVO: dos lagunas SIN objeto comun no se emparejan ==")
fx2 = ["- **`G700-1`** - cerrada: el cubo por defecto de classify_portability emitia CAMPUS_WIRED",
       '', '', "- **`G900-2`** - Oriente Medio y Africa salieron vacios de esta pierna"]
pairs2, objs2 = sweep(build(fx2), 2)
check("negativo/objetos", len(objs2), 0)

print("== CONTROL DE ORDEN: una laguna ANTERIOR no puede reabrir una POSTERIOR ==")
fx3 = ["- **`G900-1`** - cerrada: Oriente Medio y Africa cero repositorios",
       '', "- **`G800-1`** - Oriente Medio y Africa vacios otra vez"]
pairs3, objs3 = sweep(build(fx3), 2)
check("orden/objetos", len(objs3), 0)

print("== CONTROL DE BANDA: prefijos de magnitud distinta no se comparan ==")
fx4 = ["- **`G62-1`** - cerrada: Oriente Medio y Africa cero repositorios",
       '', "- **`G900-9`** - Oriente Medio y Africa vacios otra vez"]
pairs4, objs4 = sweep(build(fx4), 2)
check("banda/objetos", len(objs4), 0)

print("== CONTROL DE PARADA: vocabulario generico SOLO no debe emparejar ==")
fx5 = ["- **`G700-1`** - cerrada: la pierna regional no devolvio material sustantivo",
       '', "- **`G900-2`** - la pierna regional no devolvio material sustantivo"]
pairs5, objs5 = sweep(build(fx5), 2)
check("parada/objetos", len(objs5), 0)

print(f"\n{checks} asertos, {'TODOS VERDES' if ok else str(len(fails)) + ' EN ROJO: ' + ', '.join(fails)}")
if not ok:
    print("INSTRUMENTO RECHAZADO: no se publica ningun numero del barrido.")
    sys.exit(1)

# ---------------- barrido real ----------------
if '--sweep' in sys.argv:
    with open(os.path.join(KB, 'intel', 'market.md'), encoding='utf-8', errors='replace') as fh:
        lines = fh.read().split('\n')
    g = build(lines)
    closed = [k for k, v in g.items() if v['closed']]
    print(f"\n== BARRIDO REAL ==\n  lagunas distintas: {len(g)} | con cierre: {len(closed)} | sin cierre: {len(g)-len(closed)}")
    for th, nombre in ((3, 'AFINADO (>=3 palabras compartidas)'), (5, 'ESTRICTO (>=5)')):
        pairs, objs = sweep(g, th)
        print(f"\n  --- umbral {nombre} ---")
        print(f"  pares marcados: {len(pairs)} | OBJETOS distintos reabiertos: {len(objs)}")
        for ga, lst in sorted(objs.items(), key=lambda kv: -len(kv[1]))[:14]:
            sh = sorted(set(w for _, s in lst for w in s))
            print(f"   {ga:10s} reabierta x{len(lst):2d} por {[b for b,_ in lst][:6]}")
            print(f"      objeto compartido: {sh[:7]}")
            print(f"      decl: {g[ga]['decl_text'][:120]}")
if "--v2" not in sys.argv:
    sys.exit(0)

# =====================================================================================
# v2 — EL CONTROL DE FIXTURE PASO Y EL CORPUS REAL SEGUIA ROTO. Se conserva `build` v1
# ARRIBA, en rojo sobre el corpus, porque ese es el hallazgo: un control de FIXTURE no es
# un control de CORPUS. Dos defectos que el fixture no podia ver:
#   D1 «declaracion = primera mencion» eligio para `G1099-3` la linea 5874, una referencia
#      cruzada 13.000 lineas ANTES de su declaracion real (19245), con objeto de 2 palabras.
#   D2 «tiene cierre si ALGUNA linea de mencion lleva palabra de cierre» marco CERRADAS las
#      CUATRO reaperturas, porque el `p1125` escribio SOBRE su cierre y las nombro ahi.
#      Un predicado de estado que cualquier pase posterior puede voltear no es un estado.
# =====================================================================================

BULLET = re.compile(r'^\s{0,3}[-*]\s')
# D3: el cierre de `G1099-3` vive en una linea donde el id es el SUJETO pero no hay vinneta
# (`**`G1099-3`** (el cero ... era del instrumento`). Un estado se fija donde el id es sujeto.
SUBJECT = re.compile(r'^\s{0,3}(?:[-*]\s*)?(?:[\U0001F300-\U0001FAFF\u2190-\u27BF\uFE0F]\s*)*\**`?G\d{1,4}-\d{1,2}`?\**')
DECLFORM = re.compile(r'LAGUNA[^.]{0,40}DECLARADA|\U0001F195')
STATUS_CLOSE = re.compile(r'\bCERRADA\b|\bCERRADAS\b|\bCLOSED\b|\bse cierra\b', re.I)
STATUS_OPEN = re.compile(r'SIGUE ABIERTA|QUEDA ABIERTA|ABIERTA\b|RECLASIFICADA', re.I)
# D4: el CUARTO dispositivo sintactico. El cierre de `G1099-3` no esta en su linea ni en una
# vinneta: lo lleva un PARRAFO DE ENTRADA previo (`CERRADAS en este pase:`) y el id cae en la
# linea SIGUIENTE. Cuatro dispositivos distintos para un mismo estado.
LEADIN = re.compile(r'CERRADAS?\s+en\s+este\s+pase', re.I)


def build_v2(lines):
    """Declaracion = la linea de FORMA DE DECLARACION con el objeto MAS informativo.
    Estado = se evalua SOLO sobre lineas de forma de estado donde el id es el sujeto
    (vinneta o forma de declaracion), nunca sobre prosa que lo cita."""
    cand = {}
    for n, ln in enumerate(lines, 1):
        for m in GID.finditer(ln):
            gid = m.group(0)
            is_decl = bool(BULLET.match(ln) or DECLFORM.search(ln) or SUBJECT.match(ln))
            cand.setdefault(gid, []).append((n, ln.strip(), is_decl, int(m.group(1))))
    g = {}
    for gid, rows in cand.items():
        decls = [r for r in rows if r[2]] or rows
        best = max(decls, key=lambda r: len(obj_of(r[1])))
        closed = False
        opened = False
        for n, ln, is_decl, pref in rows:
            # D4: ventana de parrafo de entrada. `lines` es 1-indexada via enumerate.
            win = ' '.join(lines[max(0, n - 3):n])
            if LEADIN.search(win):
                closed = True
            if not is_decl:
                continue                      # <- D2: la prosa NO fija el estado
            if STATUS_CLOSE.search(ln):
                closed = True
            if STATUS_OPEN.search(ln):
                opened = True
        g[gid] = dict(pref=best[3], decl_line=best[0], decl_text=best[1],
                      obj=obj_of(best[1]), closed=closed and not opened)
    return g


def sweep_v2(g, threshold):
    pairs = []
    for ga, a in g.items():
        if not a['closed']:
            continue
        for gb, b in g.items():
            if ga == gb or b['closed']:
                continue
            if band(a['pref']) != band(b['pref']) or b['pref'] <= a['pref']:
                continue
            shared = a['obj'] & b['obj']
            if len(shared) >= threshold:
                pairs.append((ga, gb, sorted(shared)))
    objs = {}
    for ga, gb, sh in pairs:
        objs.setdefault(ga, []).append((gb, sh))
    return pairs, objs


if '--v2' in sys.argv:
    with open(os.path.join(KB, 'intel', 'market.md'), encoding='utf-8', errors='replace') as fh:
        L = fh.read().split('\n')
    print("\n== CONTROL POSITIVO **A NIVEL DE CORPUS** (v1 lo suspendia) ==")
    g1 = build(L)
    g2 = build_v2(L)
    ok_v2 = True
    def c2(label, got, want):
        global ok_v2
        flag = 'ok  ' if got == want else 'RED '
        if got != want: ok_v2 = False
        print(f"  {flag} {label}: got {got!r} want {want!r}")
    # ROJOS CONSERVADOS: documentan el defecto de v1 sobre el corpus real. NO cuentan como
    # fallo del instrumento v2; borrarlos seria borrar el hallazgo.
    def conserved(label, got, want):
        print(f"  {'ROJO-CONSERVADO' if got != want else 'ok  '} {label}: got {got!r} want {want!r}")
    conserved("v1/G1099-3 cerrada", g1['G1099-3']['closed'], True)
    conserved("v1/G1117-6 deberia estar ABIERTA (v1 la cree cerrada: defecto D2)",
              g1['G1117-6']['closed'], False)
    conserved("v1/G1099-3 decl_line deberia ser 19477 (v1 eligio una referencia cruzada: D1)",
              g1['G1099-3']['decl_line'], 19477)
    c2("v2/G1099-3 cerrada", g2['G1099-3']['closed'], True)
    c2("v2/G1117-6 abierta", g2['G1117-6']['closed'], False)
    c2("v2/G1118-6 abierta", g2['G1118-6']['closed'], False)
    c2("v2/G1120-3 abierta", g2['G1120-3']['closed'], False)
    c2("v2/G1124-2 abierta", g2['G1124-2']['closed'], False)
    sh = {k: sorted(g2['G1099-3']['obj'] & g2[k]['obj']) for k in
          ['G1117-6', 'G1118-6', 'G1120-3', 'G1124-2']}
    print(f"  objeto de G1099-3 (v2, linea {g2['G1099-3']['decl_line']}): {sorted(g2['G1099-3']['obj'])[:9]}")
    for k, v in sh.items():
        print(f"  compartido con {k}: {v}")
    c2("v2/>=3 de las 4 comparten >=2 palabras", sum(1 for v in sh.values() if len(v) >= 2) >= 3, True)
    print(f"\n  CONTROL DE CORPUS: {'VERDE' if ok_v2 else 'ROJO'}")
    if not ok_v2:
        print("  INSTRUMENTO v2 RECHAZADO TAMBIEN: no se publica numero.")
        sys.exit(1)
    closed = [k for k, v in g2.items() if v['closed']]
    print(f"\n== BARRIDO REAL v2 ==\n  lagunas: {len(g2)} | con cierre: {len(closed)} | abiertas: {len(g2)-len(closed)}")
    for th in (2, 3, 5):
        pairs, objs = sweep_v2(g2, th)
        print(f"\n  --- umbral >={th} palabras compartidas ---")
        print(f"  pares: {len(pairs)} | OBJETOS distintos reabiertos: {len(objs)}")
        for ga, lst in sorted(objs.items(), key=lambda kv: -len(kv[1]))[:12]:
            print(f"   {ga:10s} x{len(lst):2d} por {[b for b,_ in lst][:6]}")
            print(f"      compartido: {sorted(set(w for _,s in lst for w in s))[:7]}")
            print(f"      decl({g2[ga]['decl_line']}): {g2[ga]['decl_text'][:110]}")
    sys.exit(0)
