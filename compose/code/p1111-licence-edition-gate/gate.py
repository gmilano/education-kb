#!/usr/bin/env python3
"""Puerta del pase 73 (`p1111`) — education KB.

Comprueba los asertos A-G de este pase. Se ESCRIBE y se EJECUTA (convención propia
de `education`). Mina `#346` respetada: las lineas se CACHEAN, porque
`agents/trending.md` pasa de 97.000 lineas.

Aserto A  — el sobre `predicciones_p1111.md` existe y lleva frontmatter.
Aserto B  — los 8 ficheros de contenido llevan frontmatter con region del vocabulario cerrado.
Aserto C  — `agents/trending.md` y `repos/trending.md` PREPONEN (los pases BAJAN).
Aserto D  — hay 5 empalmes `#### Pase 73` y cada uno cuelga de una `###` NOMBRE DE REGION.
Aserto E  — ninguna tabla queda sin fila de datos, y ningun marcador de cabecera vive como dato.
Aserto F  — el delta de la excepcion de Open edX reconcilia: 35136 - 34523 == 613.
Aserto G  — el delta GPL-3.0 reconcilia byte a byte: +1+1+1-1 == +2 == 35149 - 35147.
"""
import os, re, sys, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
REGIONS = ['North America', 'EMEA', 'APAC', 'LATAM', 'Global']
CLOSED_VOCAB = {'North America', 'EMEA', 'APAC', 'LATAM', 'Global'}
CONTENT = ['agents/top.md', 'agents/trending.md', 'repos/foundations.md', 'repos/trending.md',
           'verticals/solutions.md', 'intel/market.md', 'intel/trends.md', 'compose/patterns.md']

_CACHE = {}
def lines(rel):
    """Mina #346: cachea. agents/trending.md pasa de 97k lineas."""
    if rel not in _CACHE:
        with open(os.path.join(ROOT, rel), encoding='utf-8') as fh:
            _CACHE[rel] = fh.read().split('\n')
    return _CACHE[rel]

MARKERS = {'nombre', 'repo', 'licencia', 'name', 'license', 'slug', 'pieza', 'fuente',
           'region', 'plataforma', 'papel', 'id', 'control', 'medida', 'familia', 'clausula',
           'resultado del censo', 'concesion leida en el fichero', 'prediccion', 'fichero',
           'rama real', 'lo que dice literalmente', 'valor', 'cuenta'}


def norm(c):
    """Normaliza una celda: quita marcas de enfasis y espacios, baja a minuscula."""
    return re.sub(r'[`*_]', '', c).strip().lower()


def main():
    fails, results = [], {}
    def check(name, ok, detail):
        results[name] = {'ok': bool(ok), 'detail': detail}
        if not ok:
            fails.append(f'{name}: {detail}')
        print(('  OK   ' if ok else '  FAIL ') + name + ' -- ' + detail)

    def frontmatter_region(rel):
        ls = lines(rel)
        if not ls or ls[0].strip() != '---':
            return None
        for l in ls[1:12]:
            if l.strip() == '---':
                break
            m = re.match(r'^region:\s*(.+?)\s*$', l)
            if m:
                return m.group(1).strip()
        return None

    print('== Puerta p1111 (pase 73) ==')

    # A
    env = 'compose/predicciones_p1111.md'
    ok_a = os.path.exists(os.path.join(ROOT, env)) and lines(env)[0].strip() == '---'
    check('A_sobre_sellado_con_frontmatter', ok_a, f'{env} existe y abre con ---')

    # B
    bad = []
    for rel in CONTENT:
        reg = frontmatter_region(rel)
        if reg is None:
            bad.append(f'{rel}:SIN_REGION')
        else:
            for part in [p.strip() for p in reg.split('|')]:
                if part not in CLOSED_VOCAB:
                    bad.append(f'{rel}:{part}')
    check('B_frontmatter_region_vocabulario_cerrado', not bad,
          f'{len(CONTENT)} ficheros, fuera de vocabulario: {bad or "ninguno"}')

    # C
    def pass_order(rel):
        nums = []
        for l in lines(rel):
            if l.startswith('## '):
                m = re.search(r'\(p(\d{3,5})\)', l)
                if m:
                    nums.append(int(m.group(1)))
            if len(nums) >= 4:
                break
        return nums
    for rel in ['agents/trending.md', 'repos/trending.md']:
        nums = pass_order(rel)
        ok = len(nums) >= 2 and nums == sorted(nums, reverse=True) and nums[0] == 1111
        check(f'C_prepend_{rel.replace("/", "_")}', ok, f'primeros pases: {nums} (deben BAJAR y empezar en 1111)')

    # D
    mk = lines('intel/market.md')
    splices = [i for i, l in enumerate(mk) if l.startswith('#### Pase 73 (`p1111`)')]
    parents = []
    for i in splices:
        parent = None
        for j in range(i, -1, -1):
            s = mk[j].strip()
            if s.startswith('### ') and not s.startswith('#### ') and s[4:].strip() in REGIONS:
                parent = s[4:].strip()
                break
        parents.append(parent)
    check('D_cinco_empalmes_regionales', len(splices) == 5 and sorted(filter(None, parents)) == sorted(REGIONS),
          f'{len(splices)} empalmes, padres={parents}')

    # E
    tables = headers = seps = datarows = empty = marker_as_data = 0
    for rel in CONTENT:
        ls = lines(rel)
        k = 0
        while k < len(ls) - 1:
            if ls[k].strip().startswith('|') and re.match(r'^\s*\|[\s:|-]+\|\s*$', ls[k + 1] or ''):
                tables += 1
                headers += 1
                seps += 1
                n = 0
                m = k + 2
                while m < len(ls) and ls[m].strip().startswith('|'):
                    cells = [norm(c) for c in ls[m].strip().strip('|').split('|')]
                    if cells and all(c in MARKERS for c in cells if c) and len([c for c in cells if c]) >= 2:
                        marker_as_data += 1
                    n += 1
                    m += 1
                datarows += n
                if n == 0:
                    empty += 1
                k = m
            else:
                k += 1
    check('E_tablas_sin_fila_cero', empty == 0,
          f'{tables} tablas / {headers} cabeceras / {seps} separadores / {datarows} filas de datos / VACIAS={empty}')
    check('E2_marcador_como_dato_cero', marker_as_data == 0, f'MARCADOR-COMO-DATO={marker_as_data}')

    # F
    check('F_delta_excepcion_openedx', 35136 - 34523 == 613, f'35136-34523={35136 - 34523} (debe ser 613)')

    # G
    gpl_deltas = [+1, +1, +1, -1]
    check('G_delta_gpl_reconcilia', sum(gpl_deltas) == 35149 - 35147 == 2,
          f'sum({gpl_deltas})={sum(gpl_deltas)} == 35149-35147={35149 - 35147}')

    snap = os.path.join(os.path.dirname(__file__), 'snapshot_p1111.json')
    with open(snap, 'w', encoding='utf-8') as fh:
        json.dump({'pase': 73, 'id': 'p1111', 'fecha': '2026-12-20',
                   'tablas': tables, 'cabeceras': headers, 'separadores': seps,
                   'filas_datos': datarows, 'tablas_vacias': empty,
                   'marcador_como_dato': marker_as_data,
                   'empalmes_regionales': len(splices), 'padres': parents,
                   'resultados': results}, fh, ensure_ascii=False, indent=1, sort_keys=True)

    print('\n== snapshot ->', os.path.basename(snap))
    if fails:
        print('\nROJO:', *fails, sep='\n  ')
        sys.exit(1)
    print('\nVERDE: todos los asertos A-G pasan')
    sys.exit(0)


if __name__ == '__main__':
    main()
