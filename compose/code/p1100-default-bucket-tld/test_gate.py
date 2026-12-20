# -*- coding: utf-8 -*-
"""Puerta EJECUTADA del pase 62 (`p1100`). Un aserto por afirmación publicada.

    python3 -I test_gate.py /ruta/a/public_suffix_list.dat
"""
import importlib.util
import json
import os
import sys
from collections import Counter

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _cargar('gate_p1100', os.path.join(_AQUI, 'gate.py'))
PSL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_AQUI, 'public_suffix_list.dat')
SNAP17 = os.path.join(_AQUI, '..', 'p1098-german-umlaut-fold', 'snapshot17.p1098.json')

ROJOS, VERDES = [], []


def check(nombre, cond, detalle):
    (VERDES if cond else ROJOS).append(nombre)
    print('  %s %-4s %s' % ('\U0001f7e2' if cond else '\U0001f534', nombre, detalle))


def hosts_de(fila, campo, politica):
    """El inventario registra literales REPETIDOS con banderas CONTRADICTORIAS.
    `politica` dice con cuál se queda. `p1099` usó `setdefault` = `primero`."""
    flag = {}
    for e in (fila.get('hosts') or []):
        h, p = e['host'], bool(e.get('in_production'))
        if politica == 'primero':
            flag.setdefault(h, p)
        elif politica == 'ultimo':
            flag[h] = p
        elif politica == 'or':
            flag[h] = flag.get(h, False) or p
        elif politica == 'and':
            flag[h] = flag.get(h, True) and p
        else:
            raise ValueError('politica desconocida: no se adivina')
    return [{'host': h, 'in_production': flag.get(h, True)}
            for h in (fila.get(campo) or [])]


FILAS = json.load(open(SNAP17, encoding='utf-8'))['filas']
LATAM = FILAS[:12]

print('\u2014 A. El instrumento: la lista REAL de TLD, leida POR BYTES \u2014')
TLDS = G.tlds_reales(PSL)
check('A1', len(TLDS) > 1000,
      'TLD de una etiqueta en la seccion ICANN de la PSL = %d' % len(TLDS))
check('A2', all(t in TLDS for t in ('id', 'name', 'info', 'app', 'page', 'dk', 'lt', 'is'))
      and not any(t in TLDS for t in ('os', 'db', 'ei', 'em', 'subject')),
      '.id .name .info .app .page .dk .lt .is REALES; .os .db .ei .em .subject NO')

cp47 = []
ac47 = 0
for r in LATAM:
    cp, _ = G.cubo_por_defecto(hosts_de(r, 'decisivos_mios', 'primero'), r.get('slug'))
    cp47 += cp
    ac47 += sum(1 for h in cp if G.g1095.academic_host(h))
check('A3', len(cp47) == 47 and ac47 == 8,
      'reproduce el 47/8 de p1099 bajo SU politica (primero) ⇒ el corte LATAM=12 '
      'es el suyo (campus_prod=%d, academicos=%d)' % (len(cp47), ac47))

print('\u2014 B. 62-P1: los SEIS literales que G1099-1 llama "no anfitriones" \u2014')
SEIS = ['c.id', 'p.id', 't.id', 'm.id', 'archivo.name', 'ruta.name']
viven6 = [h for h in SEIS if G.tld_es_real(h, TLDS)]
check('B1', len(viven6) == 6,
      'sobreviven %d de 6 a la validacion de TLD real ⇒ 62-P1 ACERTADA si son 6'
      % len(viven6))
check('B2', G.tld_de('c.id') == 'id' and G.tld_de('archivo.name') == 'name',
      'la causa es el TLD, no el literal: .id es Indonesia y .name es generico')

print('\u2014 C. 62-P2 y 62-P6: cuanto RETIRA de verdad el remedio que pide la nominacion \u2014')
viven, muertos = G.reparto_tld(cp47, TLDS)
pct = 100.0 * len(muertos) / len(cp47)
check('C1', len(viven) >= 40,
      'sobreviven %d de %d (%.1f %%) ⇒ 62-P2 ACERTADA si >=40'
      % (len(viven), len(cp47), 100.0 * len(viven) / len(cp47)))
check('C2', pct < 20.0,
      'el remedio retira el %.1f %% (<20 %%) ⇒ la premisa de la nominacion #1 '
      'CAE, 62-P6 ACERTADA' % pct)
check('C3', sorted(set(muertos)) == ['bncc.db', 'etapas.ei', 'etapas.em',
                                      'result.ok', 'resultado.ok', 'self.ce', 'self.df'],
      'y los 7 que retira son atributos de codigo, NO los que G1099-1 nombra: %s'
      % sorted(set(muertos)))
check('C4', 100.0 * (len(cp47) - ac47) / len(cp47) > 80.0,
      'el ruido que la nominacion queria quitar SIGUE ahi: %d de %d sin marcador '
      'academico (%.1f %%)' % (len(cp47) - ac47, len(cp47),
                               100.0 * (len(cp47) - ac47) / len(cp47)))

print('\u2014 D. 62-P3: la rama else en INDETERMINADO no mueve el 41,7 %: lo ANULA \u2014')
orig = sum(1 for r in LATAM if r.get('p1095_snapshot') == 'CAMPUS_WIRED')
nuevo = sum(1 for r in LATAM
            if G.classify_portability_else_indeterminado(
                hosts_de(r, 'decisivos_snapshot', 'primero'), r.get('slug')) == 'CAMPUS_WIRED')
check('D1', orig == 5, 'el 41,7 %% de partida son %d/12 CAMPUS_WIRED' % orig)
check('D2', nuevo == 0,
      'con la rama else en INDETERMINADO quedan %d/12 = 0,0 %%, no "otro '
      'porcentaje" ⇒ la pregunta de la nominacion no tiene contenido empirico'
      % nuevo)
check('D3', all(G.classify_portability_else_indeterminado(
                hosts_de(r, 'decisivos_snapshot', 'primero'), r.get('slug')) != 'CAMPUS_WIRED'
                for r in FILAS),
      'e inalcanzable para las 17, no solo para las 12: campus_prod se poblaba '
      'en UNA sola linea')

print('\u2014 E. EL HALLAZGO DEL PASE: el 41,7 % es propiedad de la POLITICA DE DUPLICADOS \u2014')
# 🔴 `D-propio-62-2`, cazado por el aserto E1 EN ROJO. Mi primer recuento dio
# 15 y el aserto dio 20: contaba cosas distintas. 15 son los LITERALES
# distintos; 20 son las OCURRENCIAS contradictorias (un literal que aparece
# True,False,False contradice dos veces). Se publican LAS DOS, con su nombre.
distintos, ocurrencias = set(), 0
siempre_true_primero = True
for r in FILAS:
    vistos = {}
    dec = set(r.get('decisivos_mios') or [])
    for e in (r.get('hosts') or []):
        h, p = e['host'], bool(e.get('in_production'))
        if h in vistos and vistos[h] != p and h in dec:
            distintos.add((r['slug'], h))
            ocurrencias += 1
            if not vistos[h]:
                siempre_true_primero = False
        vistos.setdefault(h, p)
check('E1', len(distintos) == 15 and ocurrencias == 20,
      'literales DECISIVOS con bandera contradictoria: %d DISTINTOS en %d '
      'ocurrencias' % (len(distintos), ocurrencias))
check('E2', siempre_true_primero,
      'y las %d ocurrencias van SIEMPRE True-primero/False-despues ⇒ '
      '`setdefault` se queda sistematicamente con el lado CARO' % ocurrencias)
veredictos = {}
for pol in ('primero', 'ultimo', 'or', 'and'):
    c = Counter(G.g1095.classify_portability(
        hosts_de(r, 'decisivos_snapshot', pol), r['slug']) for r in LATAM)
    veredictos[pol] = c.get('CAMPUS_WIRED', 0)
check('E3', veredictos['primero'] == 5 and veredictos['or'] == 5,
      'primero y or ⇒ 5/12 = 41,7 %')
check('E4', veredictos['ultimo'] == 2 and veredictos['and'] == 2,
      'ultimo y and ⇒ 2/12 = 16,7 %')
check('E5', veredictos['primero'] != veredictos['ultimo'],
      'LA CIFRA PUBLICADA COMO CITABLE SE MUEVE 41,7 %% -> 16,7 %% (factor '
      '%.2fx) cambiando SOLO la politica de duplicados, que ningun pase declaro'
      % (veredictos['primero'] / max(1, veredictos['ultimo'])))

print('\u2014 F. Control NEGATIVO: el instrumento sabe decir que no \u2014')
check('F1', not G.tld_es_real('cosa.tldinventado62', TLDS),
      'un TLD inventado es RECHAZADO (si pasara, el filtro no filtra)')
try:
    G.tlds_reales(os.path.join(_AQUI, 'no-existe-62.dat'))
    check('F2', False, 'leer una PSL ausente NO levanto: falla PERMISIVO')
except ValueError:
    check('F2', True, 'PSL ausente ⇒ ValueError, no un conjunto vacio que '
                      'aprobaria todo (la trampa de 61-L9)')
try:
    G.cubo_por_defecto([{'host': '  ', 'in_production': True}])
    check('F3', False, 'un host vacio NO levanto: falla PERMISIVO')
except ValueError:
    check('F3', True, 'host vacio ⇒ ValueError')
try:
    hosts_de(FILAS[0], 'decisivos_mios', 'inventada')
    check('F4', False, 'una politica desconocida NO levanto: falla PERMISIVO')
except ValueError:
    check('F4', True, 'politica desconocida ⇒ ValueError, no un defecto silencioso')

print()
print('ASERTOS: %d verdes, %d ROJOS' % (len(VERDES), len(ROJOS)))
if ROJOS:
    print('ROJOS:', ', '.join(ROJOS))
    sys.exit(1)
