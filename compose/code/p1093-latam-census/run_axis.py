"""Nominación #2 de `p1092`: medir `54-L2` EN POBLACIÓN.

`54-L2` (hipótesis, `n = 3`): el NOMBRE del repositorio predice el eje de federación
mejor que el `README`. Aquí se contrasta `inst_marker_in_slug` (regla de la nominación)
contra `clone_axis` de `p1092`, que es la AUTORIDAD medida sobre el clon.

NO se reescribe el clasificador de ejes: se IMPORTA el de `p1092`, que a su vez
importa la autoridad de `p1091`. Reescribirlo rompería la comparabilidad entre pases.
"""
import os, re, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__))

# 🔴 `D10` — DEFECTO MÍO, CAZADO POR EL `ImportError` Y SE CONSERVA ESCRITO.
# Mi primera versión hacía `sys.path.insert` de los TRES directorios de puerta y luego
# `from gate import ...`. Los tres se llaman `gate.py`, así que el ORDEN DE INSERCIÓN
# decidía qué módulo respondía: `p1092/gate.py` ganaba y mi propio `gate` quedaba
# INVISIBLE. ⇒ Un espacio de nombres plano sobre ficheros homónimos es la misma
# enfermedad que `T298` describe para los tokens: HOMOGRAFÍA, aquí de nombre de módulo.
# Reparación: cargar CADA puerta por RUTA EXPLÍCITA, y no tocar `sys.path`.
import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

g91 = _load('g91', os.path.join(HERE, '..', 'p1091-federation-axis', 'gate.py'))
g92 = _load('g92', os.path.join(HERE, '..', 'p1092-readme-vs-clone', 'gate.py'))
g93 = _load('g93', os.path.join(HERE, 'gate.py'))
inst_marker_in_slug = g93.inst_marker_in_slug

CODE_EXT = ('.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.go', '.rb', '.php',
            '.json', '.yml', '.yaml', '.env', '.toml', '.sh', '.cfg', '.ini')
URL = re.compile(r'https?://([A-Za-z0-9._-]+)')

def measure(root):
    readme, code_texts, lines_of = '', [], {}
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git', 'node_modules', '.venv', 'dist', 'build')]
        for fn in files:
            p = os.path.join(dirpath, fn)
            try: txt = open(p, encoding='utf-8', errors='ignore').read()
            except Exception: continue
            if fn.lower().startswith('readme'): readme += txt
            if fn.endswith(CODE_EXT):
                code_texts.append(txt)
                for ln in txt.splitlines():
                    for h in URL.findall(ln):
                        lines_of.setdefault(h, []).append(ln)
    real = {}
    for h, lns in lines_of.items():
        try: k = g92.classify_host(h, g91.classify_hostpin)
        except ValueError: continue
        if k == g92.REAL_INSTANCE: real[h] = lns
    pinned = [g92.host_pinned(h, lns) for h, lns in real.items()]
    # mando muerto: toda variable *_URL / *_BASE documentada en el README
    knobs = set(re.findall(r'\b([A-Z][A-Z0-9_]{3,}(?:_URL|_BASE|_BASE_URL|_HOST|_DOMAIN))\b', readme))
    dead = [v for v in knobs if g92.dead_knob(v, readme, code_texts)]
    itc = g92.instance_table_in_code(pinned, bool(dead))
    return {'real_hosts': sorted(real), 'n_real': len(real), 'pinned': pinned,
            'dead_knobs': sorted(dead), 'instance_table_in_code': itc,
            'axis': g92.clone_axis(len(real), itc)}

if __name__ == '__main__':
    # 🔴 `D12`: la primera version derivaba el *slug* del NOMBRE DEL DIRECTORIO, que se
    # habia creado con `tr '/' '__'`. `tr` traduce CARACTER A CARACTER: no produce `__`,
    # produce `_`. El patron `*__*` caso CERO directorios y el recorrido salio VACIO
    # imprimiendo una tabla con cabecera y sin filas — un cero de INSTRUMENTO que se
    # habria publicado como «ningun repositorio tiene host real». Reparacion: MANIFIESTO
    # explicito dir -> slug leido de `remote.origin.url`, sin adivinar del nombre.
    base, manifest = sys.argv[1], sys.argv[2]
    pairs = [ln.strip().split('|') for ln in open(manifest) if ln.strip()]
    out = []
    for dname, slug in pairs:
        d = os.path.join(base, dname)
        m = measure(d)
        m['slug'] = slug
        m['inst_in_slug'] = inst_marker_in_slug(slug)
        out.append(m)
    print(json.dumps(out, ensure_ascii=False, indent=1))
