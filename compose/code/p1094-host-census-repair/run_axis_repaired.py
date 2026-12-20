"""Re-mide el eje de federación de `p1092`/`p1093` con las reparaciones de `p1094`.

NO reescribe el eje: importa `clone_axis` de `p1092` y `classify_hostpin` de `p1091`.
Lo único que cambia es QUÉ LITERALES LLEGAN al eje — que es exactamente donde estaba
el defecto. Se emiten las DOS cifras (heredada y reparada) para que la diferencia sea
auditable y no haya que creerse ninguna.
"""
import os, re, sys, json, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

g91 = _load('g91', os.path.join(HERE, '..', 'p1091-federation-axis', 'gate.py'))
g92 = _load('g92', os.path.join(HERE, '..', 'p1092-readme-vs-clone', 'gate.py'))
G   = _load('g94', os.path.join(HERE, 'gate.py'))

def _PRIOR(h):
    """Autoridad previa COMPLETA: `p1092` sobre `p1091`, no `p1091` a secas."""
    return g92.classify_host(h, g91.classify_hostpin)

CODE_EXT = ('.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.go', '.rb', '.php',
            '.json', '.yml', '.yaml', '.env', '.toml', '.sh', '.cfg', '.ini')
URL = re.compile(r'https?://([A-Za-z0-9._-]+)')
# `p1088`: un literal dentro de una PRUEBA es evidencia de lo CONTRARIO.
TESTISH = re.compile(r'(^|/)(tests?|__tests__|spec|e2e|fixtures?)(/|$)|\.(test|spec)\.', re.I)

def measure(root):
    readme, code_texts = '', []
    n_code, vendored_hits = [0], [0]
    herencia, reparado, descartes = {}, {}, {'DEP_NOISE': [], 'PLACEHOLDER': []}
    en_prueba = set()
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git', 'node_modules', '.venv', 'dist', 'build')]
        for fn in files:
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root)
            try: txt = open(p, encoding='utf-8', errors='ignore').read()
            except Exception: continue
            if fn.lower().startswith('readme'): readme += txt
            if not fn.endswith(CODE_EXT): continue
            code_texts.append(txt)
            n_code[0] += 1
            # R5: un tercero EMPAQUETADO no es codigo del autor.
            if G.vendored(rel):
                vendored_hits[0] += 1
                continue
            for ln in txt.splitlines():
                for h in URL.findall(ln):
                    # --- cifra HEREDADA (p1092 tal cual, sin ruta) ---
                    try:
                        if g92.classify_host(h, g91.classify_hostpin) == g92.REAL_INSTANCE:
                            herencia.setdefault(h, []).append(ln)
                    except ValueError:
                        pass
                    # --- cifra REPARADA (p1094, con ruta) ---
                    try:
                        # 🔴 `D-propio-2` — `D7` REAPARECIDO EN MI PROPIA PUERTA, y se
                        # conserva escrito. La primera versión pasaba
                        # `g91.classify_hostpin` como `prior`, saltándose la comprobación
                        # `wellformed()` que `p1092` había añadido ⇒ el literal `backend`
                        # (sin punto, de un `docker-compose`) salió `REAL_INSTANCE` y
                        # habría contado como instancia. Una reparación instalada en la
                        # capa equivocada RETIRA una capacidad que el instrumento viejo
                        # ya tenía. El `prior` correcto es el de `p1092`.
                        k = G.classify_host_repaired(h, rel, _PRIOR)
                    except ValueError:
                        continue
                    if k == G.REAL_INSTANCE:
                        reparado.setdefault(h, []).append(ln)
                        if TESTISH.search(rel): en_prueba.add(h)
                    elif k in descartes:
                        if h not in descartes[k]:
                            descartes[k].append(h)

    def eje(hosts):
        pinned = [g92.host_pinned(h, lns) for h, lns in hosts.items()]
        knobs = set(re.findall(r'\b([A-Z][A-Z0-9_]{3,}(?:_URL|_BASE|_BASE_URL|_HOST|_DOMAIN))\b', readme))
        dead = [v for v in knobs if g92.dead_knob(v, readme, code_texts)]
        itc = g92.instance_table_in_code(pinned, bool(dead))
        return g92.clone_axis(len(hosts), itc), dead

    eh, _    = eje(herencia)
    er, dead = eje(reparado)
    aplicable, motivo = G.axis_applicable(n_code[0], len(reparado))
    return {
        'heredado': {'n_real': len(herencia), 'hosts': sorted(herencia), 'eje': eh},
        'reparado': {'n_real': len(reparado), 'hosts': sorted(reparado), 'eje': er,
                     'solo_en_pruebas': sorted(en_prueba)},
        'dominio': {'ficheros_codigo': n_code[0], 'ficheros_terceros': vendored_hits[0],
                    'eje_aplicable': aplicable, 'motivo': motivo},
        'descartados_por_p1094': {k: sorted(v) for k, v in descartes.items() if v},
        'mandos_muertos': sorted(dead),
    }

if __name__ == '__main__':
    base, manifest = sys.argv[1], sys.argv[2]
    out = []
    for ln in open(manifest):
        if not ln.strip(): continue
        dname, slug = ln.strip().split('|')
        m = measure(os.path.join(base, dname)); m['slug'] = slug
        out.append(m)
    print(json.dumps(out, ensure_ascii=False, indent=1))
