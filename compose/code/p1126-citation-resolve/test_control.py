#!/usr/bin/env python3
"""p1126 — ¿RESUELVEN las citas por NÚMERO DE LÍNEA que esta KB publica?

`P806` paso 2 manda localizar una laguna por su OBJETO. Pero la NARRATIVA de esta KB la cita
por NÚMERO DE LÍNEA (`G1118-6` (`22468`)). Este control mide si esa citación resuelve.

Afirmación central, y es NEGATIVA: una cita por línea escrita por el MISMO pase que luego
inserta texto por encima queda rancia ANTES de llegar al commit, y ningún control de esta KB
lo mira, porque todos comparan la KB con el MUNDO y aquí la discrepancia es KB-contra-KB.

Forma de cita medida (B): ``​`G<id>` (`NNNN`)`` => ¿aparece G<id> en la línea NNNN de
intel/market.md?  Forma (A): ``ruta.md:NNNN`` => ¿aparece algún G<id> en esa línea?

    python3 test_control.py            # controles de fixture (offline)
    python3 test_control.py --sweep    # + barrido del corpus real
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.normpath(os.path.join(HERE, '..', '..', '..'))

FORM_B = re.compile(r'`(G\d{1,4}-\d{1,2})`\s*\(`(\d{3,6})`\)')
FORM_A = re.compile(r'`?([a-z]+/[a-z-]+\.md):(\d{3,6})`?')
GID = re.compile(r'\bG\d{1,4}-\d{1,2}\b')

ok = True
checks = 0
fails = []


def check(label, got, want):
    global ok, checks
    checks += 1
    if got != want:
        ok = False
        fails.append(f"{label}: got {got!r}, want {want!r}")
        print(f"  RED  {label}: got {got!r}, want {want!r}")
    else:
        print(f"  ok   {label}: {got!r}")


def lines_of(path):
    with open(path, encoding='utf-8', errors='replace') as fh:
        return fh.read().split('\n')


def resolve_form_b(text, target_lines):
    """Returns (total, resolved, broken[list of (gid, cited, actual_lines)])."""
    total = resolved = 0
    broken = []
    index = {}
    for n, ln in enumerate(target_lines, 1):
        for m in GID.finditer(ln):
            index.setdefault(m.group(0), []).append(n)
    for m in FORM_B.finditer(text):
        gid, cited = m.group(1), int(m.group(2))
        total += 1
        hits = index.get(gid, [])
        if cited in hits:
            resolved += 1
        else:
            broken.append((gid, cited, hits))
    return total, resolved, broken


# ---------------- fixture controls ----------------
# Los numeros de linea de los fixtures son de >=3 digitos A PROPOSITO: la forma de cita real
# de esta KB lo es, y un fixture con `2` deja pasar un regex que no veria ninguna cita real.
# (Ese fue el primer rojo de este control, y por eso el caso se CONSERVA.)
def pad(n, payload, where):
    """Lista de n lineas con `payload` en la linea `where` (1-indexada)."""
    out = [f"relleno {i}" for i in range(1, n + 1)]
    out[where - 1] = payload
    return out

print("== CONTROL POSITIVO: una cita que SI resuelve ==")
tgt = pad(500, "aqui vive G9-1 declarada", 412)
t, r, b = resolve_form_b("ver `G9-1` (`412`) en el fichero", tgt)
check("positivo/total", t, 1)
check("positivo/resueltas", r, 1)
check("positivo/rotas", len(b), 0)

print("== CONTROL NEGATIVO: desplazamiento constante de +142 lineas ==")
tgt2 = pad(700, "aqui vive G9-1 declarada", 412 + 142)
t, r, b = resolve_form_b("ver `G9-1` (`412`) en el fichero", tgt2)
check("negativo/total", t, 1)
check("negativo/resueltas", r, 0)
check("negativo/rotas", len(b), 1)
check("negativo/desplazamiento", b[0][2][0] - b[0][1], 142)

print("== CONTROL DE INSTRUMENTO: cita a un id que NO existe en el destino ==")
t, r, b = resolve_form_b("ver `G77-7` (`412`) ", tgt)
check("inexistente/rotas", len(b), 1)
check("inexistente/sin-candidatos", b[0][2], [])

print("== CONTROL DE FORMA: texto sin ninguna cita no debe inventar ninguna ==")
t, r, b = resolve_form_b("aqui no hay ninguna cita de laguna", tgt)
check("vacio/total", t, 0)

print("== CONTROL DE DIGITOS: una cita de 1-2 digitos NO es forma real y no debe contarse ==")
t, r, b = resolve_form_b("ver `G9-1` (`2`) ", pad(500, "aqui vive G9-1 declarada", 2))
check("digitos/total", t, 0)

print(f"\n{checks} asertos, {'TODOS VERDES' if ok else str(len(fails)) + ' EN ROJO'}")

# ---------------- real sweep ----------------
if '--sweep' in sys.argv:
    print("\n== BARRIDO DEL CORPUS REAL ==")
    market = lines_of(os.path.join(KB, 'intel', 'market.md'))
    grand_t = grand_r = 0
    allbroken = []
    for rel in ['agents/top.md', 'agents/trending.md', 'repos/foundations.md',
                'repos/trending.md', 'verticals/solutions.md', 'intel/market.md',
                'intel/trends.md', 'compose/patterns.md']:
        p = os.path.join(KB, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding='utf-8', errors='replace').read()
        t, r, b = resolve_form_b(text, market)
        grand_t += t
        grand_r += r
        allbroken += [(rel,) + x for x in b]
        if t:
            print(f"  {rel:26s} citas={t:3d} resuelven={r:3d} rotas={t-r:3d}")
    print(f"  {'TOTAL':26s} citas={grand_t:3d} resuelven={grand_r:3d} rotas={grand_t-grand_r:3d}")
    if grand_t:
        print(f"  tasa de resolucion: {100.0*grand_r/grand_t:.1f}%")
    offs = {}
    for rel, gid, cited, hits in allbroken:
        if hits:
            d = min(hits, key=lambda h: abs(h - cited)) - cited
            offs.setdefault(d, []).append(gid)
    print("\n  DESPLAZAMIENTOS (actual - citada), solo citas rotas CON candidato:")
    for d, gids in sorted(offs.items(), key=lambda kv: -len(kv[1])):
        print(f"    {d:+6d} lineas  x{len(gids):3d}  {sorted(set(gids))[:8]}")
    nohit = [x for x in allbroken if not x[3]]
    print(f"\n  citas rotas SIN ningun candidato en destino: {len(nohit)}")
    for rel, gid, cited, _ in nohit[:10]:
        print(f"    {rel}: `{gid}` (`{cited}`) -> ese id no aparece en intel/market.md")

sys.exit(0 if ok else 1)
