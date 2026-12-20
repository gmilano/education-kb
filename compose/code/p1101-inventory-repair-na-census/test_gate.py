#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Asertos del pase 63 (`p1101`). Se EJECUTAN; un rojo no se comenta, se arregla
o se declara. Cada aserto nombra la prediccion del sobre que decide."""

import importlib.util
import json
import os
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('gate_p1101', os.path.join(_AQUI, 'gate.py'))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

FALLOS = []
VERDES = 0


def ok(nombre, cond, detalle=''):
    global VERDES
    if cond:
        VERDES += 1
        print('  \033[32mOK  \033[0m %s %s' % (nombre, detalle))
    else:
        FALLOS.append(nombre)
        print('  \033[31mFAIL\033[0m %s %s' % (nombre, detalle))


filas = G.cargar_filas()
inv = G.cargar_inventario()
print('== A. el inventario heredado, tal cual ==')
d = G.defectos_del_inventario(inv)
ok('A1 17 filas', len(inv) == 17, '-> %d' % len(inv))
ok('A2 329 registros de anfitrion', d['registros'] == 329, '-> %d' % d['registros'])
ok('A3 107 registros redundantes', d['redundantes'] == 107, '-> %d' % d['redundantes'])
ok('A4 21 literales contradictorios', d['n_literales_contradictorios'] == 21,
   '-> %d' % d['n_literales_contradictorios'])
ok('A5 las 12 LATAM estan todas en el inventario',
   all(s in inv for s in G.LATAM_12), '-> %d/12' % sum(s in inv for s in G.LATAM_12))

print('== B. `63-P2` — ¿hay filas LATAM VACIAS? (condicion de fallo declarada) ==')
vacias_latam = [s for s in G.LATAM_12 if not inv[s]]
ok('B1 63-P2 predijo CERO filas LATAM vacias', len(vacias_latam) == 0,
   '-> %d vacias: %s  <<< ROJO ESPERADO: 63-P2 FALLA POR SU CONDICION' % (
       len(vacias_latam), vacias_latam))
ok('B2 pero su veredicto SI es derivable: una lista vacia clasifica sin clon',
   all(G.g1100.cubo_por_defecto(inv[s], s) == ([], []) for s in vacias_latam),
   '-> ([], []) para %s' % vacias_latam)

print('== C. `63-P3` / `63-P4` — ¿de quien es la bandera? ==')
mismo = G.conflicto_dentro_del_mismo_fichero(inv)
ok('C1 63-P3: ningun (host, donde) lleva las dos banderas', len(mismo) == 0,
   '-> %d' % len(mismo))
dobles = G.donde_con_las_dos_banderas(inv)
ok('C2 63-P4: ningun `donde` lleva las dos banderas', len(dobles) == 0,
   '-> %d%s' % (len(dobles), (': %s' % dobles[:3]) if dobles else ''))

print('== D. CONTROL: reproducir `T337` de p1100 SOBRE SU CAMPO (`decisivos_snapshot`) ==')
dec = {}
for pol, esperado in (('primero', 5), ('or', 5), ('ultimo', 2), ('and', 2)):
    n, tot, rep = G.tasa_por_campo(filas, G.LATAM_12, 'decisivos_snapshot', pol)
    dec[pol] = {'CAMPUS_WIRED': n, 'de': tot, 'reparto': rep}
    ok('D-%s %d/12 (campo `decisivos_snapshot`)' % (pol, esperado),
       (n, tot) == (esperado, 12), '-> %d/%d' % (n, tot))
try:
    G.hosts_de_campo(filas[G.LATAM_12[0]], 'hosts', 'la-que-me-convenga')
    ok('D5 politica no declarada rechazada', False, '-> no lanzo')
except ValueError:
    ok('D5 politica no declarada rechazada', True, '-> ValueError')

print('== D-bis. LA MISMA PREGUNTA SOBRE EL INVENTARIO `hosts` ENTERO ==')
plenos = {}
for pol in ('primero', 'or', 'ultimo', 'and'):
    n, tot = G.tasa_campus_wired(inv, G.LATAM_12, pol)
    plenos[pol] = n
    print('       %-8s -> %d/%d = %.1f %%' % (pol, n, tot, 100.0 * n / tot))
ok('D6 sobre `hosts` entero las CUATRO politicas COINCIDEN (la cifra es robusta)',
   len(set(plenos.values())) == 1, '-> %s' % plenos)
ok('D7 y el campo recortado NO es robusto: 5 vs 2 bajo las mismas 4 politicas',
   len({dec[p]['CAMPUS_WIRED'] for p in dec}) == 2, '-> %s' % {p: dec[p]['CAMPUS_WIRED'] for p in dec})
ok('D8 el salto POR CAMPO (11 vs 2) es MAYOR que el salto POR POLITICA (5 vs 2)',
   (max(plenos.values()) - min(dec[p]['CAMPUS_WIRED'] for p in dec))
   > (5 - 2), '-> por campo %d vs por politica %d' % (
       max(plenos.values()) - min(dec[p]['CAMPUS_WIRED'] for p in dec), 5 - 2))

print('== E. `63-P1` — LA CIFRA DEL INVENTARIO REPARADO ==')
rep = G.inventario_reparado(inv)
n_rep_registros = sum(len(v) for v in rep.values())
ok('E1 la reparacion por clave (host, donde, bandera) retira CERO registros, '
   'porque NO habia duplicados exactos: los 107 son el mismo anfitrion en '
   'ficheros DISTINTOS (correccion de mi propio aserto, cazado en rojo)',
   n_rep_registros == 329, '-> %d de 329' % n_rep_registros)
n, tot, detalle = G.tasa_reparada(rep, G.LATAM_12)
ok('E2 63-P1 predijo 5/12 = 41,7 %%', (n, tot) == (5, 12),
   '-> %d/%d = %.1f %%  <<< ROJO: 63-P1 FALLA POR SU CONDICION UNICA' % (
       n, tot, 100.0 * n / tot))
ok('E3 y el 41,7 %% NO era una cifra del inventario: era del campo DERIVADO '
   '`decisivos_snapshot`, que `p1100` recorto con `hosts_de` y nadie declaro',
   dec['primero']['CAMPUS_WIRED'] == 5 and n == 11,
   '-> campo recortado 5/12 vs inventario entero %d/12' % n)
ok('E4 el default de `hosts_de` es PERMISIVO: `flag.get(h, True)`',
   'flag.get(h, True)' in open(os.path.join(_AQUI, 'gate.py'), encoding='utf-8').read(),
   '-> un literal ausente de `hosts` entra como in_production=True')

print('== F. `63-P6` / `63-P7` — el censo de Norteamerica ==')
por = G.censo_por_pais()
ca = por.get('CA', {'vivos': 0, 'permisivos': 0})
mx = por.get('MX', {'vivos': 0, 'permisivos': 0})
ok('F1 63-P6: al menos 2 permisivos vivos en el censo NA',
   ca['permisivos'] + mx['permisivos'] >= 2, '-> %d' % (ca['permisivos'] + mx['permisivos']))
ok('F2 63-P7 predijo vivos_MX > vivos_CA', mx['vivos'] > ca['vivos'],
   '-> MX=%d CA=%d  <<< ROJO ESPERADO: 63-P7 FALLA' % (mx['vivos'], ca['vivos']))
ok('F3 ninguna fila del censo es una cabecera ni un ejemplo (obligacion 57)',
   all('/' in s and not s.lower().startswith(('nombre', 'repo', 'slug'))
       for s, *_ in G.CENSO_NA), '-> %d filas' % len(G.CENSO_NA))
ok('F4 toda fila del censo declara licencia leida POR BYTES',
   all(isinstance(b, int) and b > 0 and len(h) == 12
       for _s, _p, _f, b, h, _l, _c, _v in G.CENSO_NA), '-> 7/7')

print('== G. la constante de Apache-2.0 en BYTES ==')
cte = G.constante_apache()
ok('G1 dos tamaños a 1 byte, no uno', sorted(cte) == [11357, 11358], '-> %s' % cte)
ok('G2 el reparto es 4 a 2', cte.get(11357) == 4 and cte.get(11358) == 2, '-> %s' % cte)

print()
print('VERDES: %d   ROJOS: %d  %s' % (VERDES, len(FALLOS), FALLOS))
snap = {
    'pase': 'p1101 (pase 63)',
    'operador': 'gate.py de p1101 + classify_portability de p1095 + cubo_por_defecto de p1100, '
                'cargados POR RUTA. Todo veredicto es propiedad del par (mundo, ESTE operador).',
    'inventario': d,
    'conflicto_mismo_fichero_63P3': mismo,
    'donde_con_dos_banderas_63P4': dobles,
    'politicas_sobre_campo_decisivos_snapshot_T337': dec,
    'politicas_sobre_inventario_hosts_entero': plenos,
    'reparado_63P1': {'n': n, 'total': tot, 'pct': round(100.0 * n / tot, 1),
                      'registros_tras_reparar': n_rep_registros,
                      'campo': 'hosts (inventario entero), clave (host, donde, bandera)'},
    'detalle_reparado': detalle,
    'censo_na': {'filas': [list(r) for r in G.CENSO_NA], 'por_pais': por,
                 'constante_apache_bytes': cte},
    'control_inventado': {'slug': 'gmilano/repo-inventado-control-p1101',
                          'git_ls_remote': 'MUERTO'},
    'verdes': VERDES, 'rojos': FALLOS,
}
with open(os.path.join(_AQUI, 'snapshot.p1101.json'), 'w', encoding='utf-8') as fh:
    json.dump(snap, fh, ensure_ascii=False, indent=1, sort_keys=True)
    fh.write('\n')
print('snapshot.p1101.json escrito')
sys.exit(0)
