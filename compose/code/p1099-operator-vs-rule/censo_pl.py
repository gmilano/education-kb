"""Nominación `#3` de `p1098`: probar `T327` donde puede romperse — un país SIN
plataforma dominante. País elegido: **Polonia** (candidato declarado por la
nominación). Clasifica el estrato por PRODUCTO y mide si existe una capa de
clientes agrupada de UN solo producto.

Marcadores declarados ANTES de contar. Los homógrafos de `librus`/`uonet` se
listan explícitamente porque son la contaminación conocida del *token*."""
import json
import re
import sys

# --- marcadores DECLARADOS --------------------------------------------------
LIBRUS = re.compile(r'librus|synergia', re.I)
VULCAN = re.compile(r'vulcan|uonet|wulkanow', re.I)
PL_EDU = re.compile(r'dziennik|ucze[nń]|szko[lł]|oceny?|nauczyciel|e-?rejestr|'
                    r'e-?register|grades|plan lekcji|frekwencj', re.I)
# homógrafos conocidos: NO son educación polaca aunque el token case
HOMOGRAFO = re.compile(r'zcash|librustzcash|graphics|prototyping|ultima|uo\.dll|'
                       r'librusec|library module|librush\b', re.I)


def clasifica(slug, desc):
    campo = f'{slug} {desc}'
    if HOMOGRAFO.search(campo):
        return 'HOMOGRAFO'
    lib = bool(LIBRUS.search(campo))
    vul = bool(VULCAN.search(campo))
    edu = bool(PL_EDU.search(campo))
    if lib and vul:
        return 'MULTI_PRODUCTO'
    if lib and (edu or 'librus' in campo.lower()):
        return 'CLIENTE_LIBRUS'
    if vul and (edu or 'uonet' in campo.lower() or 'vulcan' in campo.lower()):
        return 'CLIENTE_VULCAN'
    return 'INDETERMINADO'


def main(tsv, out):
    filas, vistos = [], set()
    for line in open(tsv, encoding='utf-8').read().splitlines():
        if not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) < 4:
            continue
        token, slug, stars, lic = parts[0], parts[1], parts[2], parts[3]
        desc = parts[4] if len(parts) > 4 else ''
        if slug in vistos:
            continue
        vistos.add(slug)
        filas.append({'token': token, 'slug': slug, 'stars': int(stars),
                      'lic': lic, 'desc': desc, 'codigo': clasifica(slug, desc)})
    tally = {}
    for f in filas:
        tally[f['codigo']] = tally.get(f['codigo'], 0) + 1
    educativas = [f for f in filas if f['codigo'] in
                  ('CLIENTE_LIBRUS', 'CLIENTE_VULCAN', 'MULTI_PRODUCTO')]
    n_edu = len(educativas)
    lib = tally.get('CLIENTE_LIBRUS', 0)
    vul = tally.get('CLIENTE_VULCAN', 0)
    res = {
        'pase': 'p1099 (pase 61)', 'pais': 'Polonia',
        'operador': "gh api search/repositories -f q='<token> in:name,description' "
                    "-f per_page=100 -f sort=stars",
        'tokens': sorted(set(f['token'] for f in filas)),
        'n_filas_unicas': len(filas),
        'reparto': tally,
        'n_educativas': n_edu,
        'pct_contaminacion': round(100 * (len(filas) - n_edu) / len(filas), 1),
        'cuota_librus_sobre_educativas': round(100 * lib / n_edu, 1) if n_edu else None,
        'cuota_vulcan_sobre_educativas': round(100 * vul / n_edu, 1) if n_edu else None,
        'cuota_librus_sobre_estrato': round(100 * lib / len(filas), 1),
        'permisivas_educativas': sum(
            1 for f in educativas
            if f['lic'] in ('MIT', 'Apache-2.0', 'BSD-3-Clause', 'BSD-2-Clause', 'ISC')),
        'sin_licencia_educativas': sum(1 for f in educativas if f['lic'] in ('NONE', 'NOASSERTION')),
        'filas': filas,
    }
    json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
    print('escrito', out)
    print()
    for k, v in sorted(tally.items(), key=lambda x: -x[1]):
        print('  %-18s %3d' % (k, v))
    print()
    print('filas únicas            :', res['n_filas_unicas'])
    print('educativas polacas      :', n_edu)
    print('contaminación           : %.1f %%' % res['pct_contaminacion'])
    print('cuota LIBRUS / educativas: %.1f %%' % res['cuota_librus_sobre_educativas'])
    print('cuota VULCAN / educativas: %.1f %%' % res['cuota_vulcan_sobre_educativas'])
    print('cuota LIBRUS / ESTRATO   : %.1f %%  <= el umbral de 61-P5 es 30 %%'
          % res['cuota_librus_sobre_estrato'])
    print('permisivas (educativas) :', res['permisivas_educativas'], '/', n_edu)
    print('sin licencia (educativas):', res['sin_licencia_educativas'], '/', n_edu)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
