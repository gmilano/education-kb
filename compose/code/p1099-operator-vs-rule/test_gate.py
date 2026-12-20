"""Asertos de la puerta de `p1099`. Se ESCRIBEN y se EJECUTAN.

Convención de esta KB: cada aserto lleva letra y número, y los que nacieron de
un fallo REAL de este mismo pase se CONSERVAN aunque ya estén en verde, porque
su valor es cazar la regresión, no lucir el verde."""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


G = _load('gate_p1099', os.path.join(HERE, 'gate.py'))
SNAP17 = json.load(open(os.path.join(HERE, '..', 'p1098-german-umlaut-fold',
                                     'snapshot17.p1098.json')))
LATAM = SNAP17['filas'][:12]
OK, FAIL = [], []


def check(tag, cond, msg=''):
    (OK if cond else FAIL).append(f'{tag}: {msg}')
    print(('  🟢 ' if cond else '  🔴 ') + tag + (f' — {msg}' if msg else ''))


def hosts_of(r, campo):
    flag = {}
    for e in r.get('hosts') or []:
        flag.setdefault(e['host'], bool(e.get('in_production')))
    return [{'host': h, 'in_production': flag.get(h, True)} for h in r[campo]]


print('— A. El reparto reutiliza los PREDICADOS de p1095, no los reescribe —')
check('A1', G.g1095.CAMPUS_WIRED == 'CAMPUS_WIRED', 'constantes importadas de p1095')
check('A2', G.bucket([{'host': 'miel.unlam.edu.ar', 'in_production': True}],
                     'x/y')['campus_prod'] == ['miel.unlam.edu.ar'],
      'host académico .edu.ar -> campus_prod')
check('A3', G.bucket([{'host': 'basenacionalcomum.mec.gov.br', 'in_production': True}],
                     'x/y')['state'] != [], 'endpoint estatal -> state')

print('— B. El TEOREMA: sobre talla ≤1 las dos reglas son LA MISMA FUNCIÓN —')
for n, (hs, esperado) in enumerate([
        ([], True),
        ([{'host': 'miel.unlam.edu.ar', 'in_production': True}], True),
        ([{'host': 'aula.usm.cl', 'in_production': True},
          {'host': 'virtual.ucsp.edu.pe', 'in_production': True}], True),
        ([{'host': 'aula.usm.cl', 'in_production': True},
          {'host': 'basenacionalcomum.mec.gov.br', 'in_production': True}], False),
], 1):
    b = G.bucket(hs, 'x/y')
    check(f'B{n}', G.rule_is_unreachable(b) is esperado,
          f'inalcanzable={G.rule_is_unreachable(b)} esperado={esperado}')

print('— C. `61-P1`: el par comparable da 5/12 para TODO umbral en (0,1] —')
cuentas = set()
for u in (0.01, 0.1, 0.25, 1 / 3, 0.5, 0.6, 0.75, 0.9, 1.0):
    n = sum(1 for r in LATAM
            if G.rule_counting(G.bucket(hosts_of(r, 'decisivos_snapshot'), r['slug']), u)
            == G.CAMPUS_WIRED)
    cuentas.add(n)
check('C1', cuentas == {5}, f'recuentos observados = {sorted(cuentas)} (se espera sólo 5)')
check('C2', all(G.rule_is_unreachable(G.bucket(hosts_of(r, 'decisivos_snapshot'), r['slug']))
                for r in LATAM), 'las 12 filas son inalcanzables por la regla')

print('— D. 🔴 El sesgo que me hizo fallar `61-P2`: `campus_prod` es el cubo POR DEFECTO —')
for tag, h in (('D1', 'c.id'), ('D2', 'archivo.name'), ('D3', 'ruta.name')):
    b = G.bucket([{'host': h, 'in_production': True}], 'x/y')
    check(tag, b['campus_prod'] == [h],
          f'{h!r} NO es un anfitrión y cae en campus_prod')
check('D4', not G.g1095.academic_host('c.id'),
      'y sin embargo NO lleva marcador académico: el ruido es separable')

print('— E. El filtro ESTRICTO (sólo marcador académico) devuelve 5/12 = 41,7 % —')
estrictos = 0
tot_cp = tot_ac = 0
for r in LATAM:
    b = G.bucket(hosts_of(r, 'decisivos_mios'), r['slug'])
    cp = b['campus_prod']
    ac = [h for h in cp if G.g1095.academic_host(h)]
    tot_cp += len(cp); tot_ac += len(ac)
    if ac:
        estrictos += 1
check('E1', estrictos == 5, f'filas con campus académico real = {estrictos}/12')
# 🔴 Mi primer recuento a mano dio 57/9 porque asumía `in_production=True` para
# TODO literal decisivo. Este aserto usa la bandera REGISTRADA en el inventario
# (los no-producción caen en `campus_test`, no en `campus_prod`) y da 47/8. El
# número bueno es éste; el 57/9 queda declarado como error propio corregido.
check('E2', tot_cp == 47 and tot_ac == 8,
      f'campus_prod={tot_cp} de los que académicos={tot_ac} ⇒ ruido {tot_cp - tot_ac} '
      f'({100 * (tot_cp - tot_ac) / tot_cp:.1f} %)')

print('— F. `61-P2` quedó FALLADA y el aserto lo DEJA ESCRITO —')
n05 = sum(1 for r in LATAM
          if G.rule_counting(G.bucket(hosts_of(r, 'decisivos_mios'), r['slug']), 0.5)
          == G.CAMPUS_WIRED)
check('F1', n05 == 9, f'u=0,5 bajo el operador de p1098 da {n05}/12; predije ≤2 ⇒ FALLO')

print('— L. Licencia por BYTES —')
check('L1', G.detect_license_bytes('Permission is hereby granted, free of charge') == 'MIT')
check('L2', G.detect_license_bytes('Apache License\nVersion 2.0') == 'Apache-2.0')
check('L3', G.detect_license_bytes('') == 'NONE', 'fichero vacío NO es una licencia')
check('L4', G.detect_license_bytes('Copyright 2026 alguien') == 'UNKNOWN',
      'texto sin firma NO se adivina')
check('L5', G.detect_license_bytes(
    'Redistribution and use in source and binary forms\nNeither the name of')
    == 'BSD-3-Clause')
check('L6', G.detect_license_bytes(
    'This is free and unencumbered software released into the public domain')
    == 'Unlicense')
try:
    G.license_files(os.path.join(HERE, 'no-existe-este-directorio-61'))
    check('L7', False, 'un clon AUSENTE debió fallar ruidoso y no falló')
except G.CloneAusente:
    check('L7', True, 'clon ausente ⇒ CloneAusente, NO "NO_FILE" '
                      '(regresión del fallo permisivo de este pase)')

print('— M. La constante MIT, con el normalizador de ATRIBUCIÓN + CABECERA —')
LIC = json.load(open(os.path.join(HERE, 'licencias27.p1099.json')))
CLONES = os.environ.get('P1099_CLONES', '')


def mit_words(text):
    ls = [l for l in text.splitlines()
          if not re.match(r'\s*copyright\s*(\(c\)|©)?\s*\d{4}', l, re.I)]
    ls = [l for l in ls
          if not re.match(r'\s*(the\s+)?mit\s+license(\s*\(mit\))?\s*$', l, re.I)]
    return len(' '.join(ls).split())


check('M1', mit_words('MIT License\n\nCopyright (c) 2026 X\n\nhola mundo') == 2,
      'el normalizador retira atribución Y cabecera')
if CLONES and os.path.isdir(CLONES):
    vals = set()
    for f in LIC['filas']:
        if f['spdx_bytes'] != 'MIT':
            continue
        p = os.path.join(CLONES, f['slug'].replace('/', '__'), f['fichero'])
        if os.path.isfile(p):
            vals.add(mit_words(open(p, encoding='utf-8', errors='replace').read()))
    check('M2', vals == {162}, f'25 ficheros MIT colapsan a {sorted(vals)}')
else:
    print('  ⚪ M2 — omitido: P1099_CLONES no apunta a los clones (no se finge verde)')

print()
print(f'ASERTOS {len(OK)} EN VERDE · {len(FAIL)} EN ROJO')
for f in FAIL:
    print('  ROJO', f)
sys.exit(1 if FAIL else 0)
