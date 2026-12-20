"""Asertos de la puerta `p1102`. Se EJECUTAN; los rojos se publican como rojos."""
import json
import os
import subprocess
import sys

# `python3 -I` implica `-P`: la carpeta del propio script NO entra en `sys.path`,
# asi que un test que importa a su hermano tiene que anadirla a mano. Medido en
# `p1102`: sin esta linea el test muere con `ModuleNotFoundError: No module named
# 'gate'` y un lector descuidado lo leeria como "la puerta no existe".
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gate

CLONES = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('P1102_CLONES', '')
RESULTS = []


def check(name, cond, detail=''):
    RESULTS.append((name, bool(cond), detail))


# ---- A. NORMALIZADOR Apache-2.0 -------------------------------------------------
snap = json.load(open(os.path.join(os.path.dirname(__file__), 'snapshot.json'),
                     encoding='utf-8'))
ap = snap['apache']

check('A1 bcgov crudo = 11.357 B (huella de p1101)',
      ap['bcgov/EDUC-SOAM-API']['raw_bytes'] == 11357,
      str(ap['bcgov/EDUC-SOAM-API']['raw_bytes']))
check('A2 meska crudo = 11.340 B (TERCER valor: refuta la constante)',
      ap['OmarAxis/meska-brain']['raw_bytes'] == 11340,
      str(ap['OmarAxis/meska-brain']['raw_bytes']))
check('A3 los dos COLAPSAN al normalizar (la constante es RECUPERABLE)',
      ap['collapse'] is True)
check('A4 ambos normalizan al MISMO valor 11.357',
      ap['bcgov/EDUC-SOAM-API']['normalised_bytes']
      == ap['OmarAxis/meska-brain']['normalised_bytes'] == 11357)
check('A5 el delta crudo es exactamente -17 B',
      ap['OmarAxis/meska-brain']['raw_bytes']
      - ap['bcgov/EDUC-SOAM-API']['raw_bytes'] == -17)

# ---- B. CONTROL NEGATIVO: el normalizador NO debe borrar diferencias reales -----
base = (b'                        http://www.apache.org/licenses/\n'
        b'   Copyright [yyyy] [name of copyright owner]\n'
        b'   You may not use this file except in compliance with the License.\n')
modern = base.replace(b'http://', b'https://').replace(
    b'[yyyy] [name of copyright owner]', b'2026 Meska AI')
tampered = base.replace(b'may not', b'may')
check('B1 colapsa esquema+apendice (positivo)',
      gate.normalise_apache(base) == gate.normalise_apache(modern))
check('B2 NO colapsa un cuerpo normativo alterado (control negativo)',
      gate.normalise_apache(base) != gate.normalise_apache(tampered),
      'si esto cae, el normalizador es demasiado agresivo y miente')

# ---- C. CANALES DE LICENCIA ------------------------------------------------------
ch = snap['channels']
jt = ch['JoyTim-777/claude-education-skills']
check('C1 claude-education-skills NO tiene fichero de licencia',
      jt['file'] is None)
check('C2 declara ISC en package.json (lo que lee npm y todo SCA)',
      jt['package_json'] == 'ISC')
check('C3 declara CC BY-SA 4.0 en el README (incompatible con C2)',
      jt['readme'] == 'CC BY-SA 4.0')
check('C4 la puerta la marca como CONTRADICCION',
      'JoyTim-777/claude-education-skills' in snap['contradictions'])
check('C5 CONTROL NEGATIVO: meska-brain NO se marca (un solo canal coherente)',
      'OmarAxis/meska-brain' not in snap['contradictions'])
check('C6 CONTROL NEGATIVO: openeducat NO se marca',
      'OpenEduCat/openeducat_erp' not in snap['contradictions'])
check('C7 ausencia NO es contradiccion (None no contradice)',
      gate.contradiction({'file': None, 'file_bytes': None,
                          'package_json': None, 'readme': 'MIT'}) is False)
check('C8 ISC vs CC-BY-SA se detecta como familias distintas',
      gate.contradiction({'file': None, 'file_bytes': None,
                          'package_json': 'ISC', 'readme': 'CC BY-SA 4.0'}) is True)

# ---- D. NOMINACION 2: openeducat, medido sobre el clon --------------------------
if CLONES and os.path.isdir(os.path.join(CLONES, 'openeducat_erp')):
    oe = os.path.join(CLONES, 'openeducat_erp')
    curp = subprocess.run(['grep', '-ri', 'CURP', oe], capture_output=True).stdout
    siged = subprocess.run(['grep', '-ri', 'SIGED', oe], capture_output=True).stdout
    check('D1 `64-P1`: CURP = 0 coincidencias en TODO el clon',
          curp.strip() == b'', f'{len(curp.splitlines())} lineas')
    check('D2 `64-P2`: SIGED = 0 coincidencias en TODO el clon',
          siged.strip() == b'', f'{len(siged.splitlines())} lineas')
    check('D3 `64-P4`: la licencia es LGPL-3 (fichero, 8.241 B)',
          ch['OpenEduCat/openeducat_erp']['file_bytes'] == 8241)
    check('D4 el fichero LICENSE invoca un COPYRIGHT que NO EXISTE',
          not os.path.exists(os.path.join(oe, 'COPYRIGHT'))
          and b'COPYRIGHT file' in open(os.path.join(oe, 'LICENSE'), 'rb').read())
else:
    check('D* clon de openeducat disponible', False, 'NO ENCONTRADO: asertos D no corridos')

# ---- informe ---------------------------------------------------------------------
green = sum(1 for _, ok, _ in RESULTS if ok)
red = len(RESULTS) - green
for name, ok, detail in RESULTS:
    print(f"{'🟢' if ok else '🔴'} {name}" + (f'  [{detail}]' if detail else ''))
print(f"\nTOTAL: {green} verdes / {red} rojos / {len(RESULTS)} asertos")
sys.exit(0 if red == 0 else 1)
