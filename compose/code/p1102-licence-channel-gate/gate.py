"""p1102 (pase 64) — puerta de licencia por CANALES.

Dos cosas que este pase midio y que no se heredan, se COMPRUEBAN aqui:

  1. NORMALIZADOR Apache-2.0. `p1101` publico la huella 11.357 B / 11.358 B como si
     fuera una constante. NO LO ES: `OmarAxis/meska-brain` sirve 11.340 B y el `diff`
     contra `bcgov/EDUC-SOAM-API` da EXACTAMENTE tres lineas (L3, L189, L195) por dos
     causas ORTOGONALES -- apendice relleno (-19 B) y esquema modernizado a `https`
     (+1 B x2). Neto -17 B. El normalizador de abajo debe COLAPSAR los dos ficheros.

  2. CONTRADICCION ENTRE CANALES. Un repositorio puede declarar DOS licencias
     incompatibles en dos canales distintos y ningun fichero que arbitre:
     `JoyTim-777/claude-education-skills` dice `ISC` en `package.json` (lo que leen
     `npm` y todo escaner de dependencias) y `CC BY-SA 4.0` en el README, SIN
     `LICENSE`. La puerta compara los canales en vez de elegir uno.

Se ejecuta con rutas COMO ARGUMENTOS y bajo `python3 -I`.
"""
import json
import os
import re
import sys

APACHE_MUTABLE = (
    # (patron, sustitucion) -- las TRES lineas que este pase midio como mutables
    (re.compile(rb'https://www\.apache\.org/licenses/'), rb'http://www.apache.org/licenses/'),
    (re.compile(rb'^   Copyright .*$', re.M), rb'   Copyright [yyyy] [name of copyright owner]'),
)


def normalise_apache(raw: bytes) -> bytes:
    """Lleva un Apache-2.0 servido a forma canonica comparable.

    Normaliza esquema (`https` -> `http`) y la linea de copyright del apendice,
    que son las dos causas ORTOGONALES medidas en `p1102`. No toca nada mas:
    un cambio en el cuerpo normativo DEBE seguir diferenciando.
    """
    out = raw
    for pat, repl in APACHE_MUTABLE:
        out = pat.sub(repl, out)
    return out


def licence_channels(repo_dir: str) -> dict:
    """Lee TODOS los canales de licencia de un repositorio clonado, sin elegir."""
    ch = {'file': None, 'file_bytes': None, 'package_json': None, 'readme': None}
    for name in ('LICENSE', 'LICENSE.txt', 'LICENSE.md', 'LICENCE', 'COPYING'):
        p = os.path.join(repo_dir, name)
        if os.path.isfile(p):
            raw = open(p, 'rb').read()
            ch['file'] = name
            ch['file_bytes'] = len(raw)
            break
    pj = os.path.join(repo_dir, 'package.json')
    if os.path.isfile(pj):
        try:
            ch['package_json'] = json.load(open(pj, encoding='utf-8')).get('license')
        except (ValueError, OSError):
            ch['package_json'] = '<ilegible>'
    rm = os.path.join(repo_dir, 'README.md')
    if os.path.isfile(rm):
        txt = open(rm, encoding='utf-8', errors='replace').read()
        for pat in (r'CC[ -]BY[ -]SA[ -]?4\.0', r'\bMIT\b', r'Apache[ -]2\.0',
                    r'\bISC\b', r'BSD[ -]3[ -]Clause', r'[AL]?GPL[ -]?v?3'):
                m = re.search(pat, txt)
                if m:
                    ch['readme'] = m.group(0)
                    break
    return ch


def contradiction(ch: dict) -> bool:
    """¿Declaran dos canales licencias que no son la misma?

    Sin fichero que arbitre, dos canales en desacuerdo es un BLOQUEO de reutilizacion,
    no una curiosidad. `None` no contradice: ausencia no es desacuerdo.
    """
    def fam(v):
        if not v:
            return None
        v = v.upper().replace(' ', '').replace('-', '')
        for k in ('CCBYSA', 'APACHE', 'MIT', 'ISC', 'BSD', 'AGPL', 'LGPL', 'GPL'):
            if k in v:
                return k
        return v
    seen = {fam(ch['package_json']), fam(ch['readme'])} - {None}
    return len(seen) > 1


def main(argv):
    clones = argv[1]
    report = {'apache': {}, 'channels': {}, 'contradictions': []}

    pairs = [('bcgov/EDUC-SOAM-API', 'EDUC-SOAM-API'),
             ('OmarAxis/meska-brain', 'meska-brain')]
    norms = {}
    for slug, d in pairs:
        p = os.path.join(clones, d, 'LICENSE')
        if not os.path.isfile(p):
            continue
        raw = open(p, 'rb').read()
        n = normalise_apache(raw)
        norms[slug] = n
        report['apache'][slug] = {'raw_bytes': len(raw), 'normalised_bytes': len(n)}

    if len(norms) == 2:
        a, b = list(norms.values())
        report['apache']['collapse'] = (a == b)

    for slug, d in [('JoyTim-777/claude-education-skills', 'claude-education-skills'),
                    ('OmarAxis/meska-brain', 'meska-brain'),
                    ('OpenEduCat/openeducat_erp', 'openeducat_erp')]:
        rd = os.path.join(clones, d)
        if not os.path.isdir(rd):
            continue
        ch = licence_channels(rd)
        report['channels'][slug] = ch
        if contradiction(ch):
            report['contradictions'].append(slug)

    json.dump(report, sys.stdout, indent=2, ensure_ascii=False, sort_keys=True)
    sys.stdout.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
