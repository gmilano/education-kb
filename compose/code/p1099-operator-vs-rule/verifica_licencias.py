"""Nominación `#2` de `p1098`: abre POR BYTES las 27 permisivas alemanas de
clase A y compara con el campo SPDX que dio `search/repositories`.

Instrumento: `git clone --depth 1` + listar la RAÍZ + leer el fichero. NO se usa
`gh api .../contents/{nombre}`, que `technology 62` midió que devuelve cuerpo de
rechazo con `exit 0` e informa PRESENCIA de cualquier nombre que se le pregunte.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('gate_p1099', os.path.join(HERE, 'gate.py'))
G = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(G)


def main(tsv, clonedir, out):
    filas = []
    for line in open(tsv).read().splitlines()[1:]:
        if not line.strip():
            continue
        slug, lic_api, stars = line.split('\t')
        root = os.path.join(clonedir, slug.replace('/', '__'))
        spdx, fichero, nbytes = G.verdict_for_clone(root)
        filas.append({
            'slug': slug, 'lic_api': lic_api, 'stars': int(stars),
            'spdx_bytes': spdx, 'fichero': fichero, 'bytes': nbytes,
            'coincide': spdx == lic_api,
        })
    cambios = [f for f in filas if not f['coincide']]
    res = {
        'pase': 'p1099 (pase 61)',
        'poblacion': '27 permisivas de clase A del censo alemán de p1098',
        'instrumento': 'git clone --depth 1 + listar raíz + leer bytes',
        'n': len(filas),
        'coinciden': len(filas) - len(cambios),
        'cambios_de_veredicto': len(cambios),
        'filas': filas,
    }
    json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
    print('escrito', out)
    print()
    print('%-48s %-13s %-13s %-7s %s' % ('slug', 'API', 'BYTES', 'bytes', 'fichero'))
    for f in filas:
        marca = '  ' if f['coincide'] else '🔴'
        print('%s %-46s %-13s %-13s %-7s %s'
              % (marca, f['slug'], f['lic_api'], f['spdx_bytes'], f['bytes'], f['fichero']))
    print()
    print('COINCIDEN %d/%d · CAMBIOS DE VEREDICTO %d' % (res['coinciden'], res['n'], res['cambios_de_veredicto']))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
