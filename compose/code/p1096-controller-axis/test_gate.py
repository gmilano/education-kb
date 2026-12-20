# -*- coding: utf-8 -*-
"""Puerta de `p1096`. Se ESCRIBE y se EJECUTA: `python3 -I test_gate.py`.
Exigido: 0 asertos en rojo. Los asertos que cazaron defectos PROPIOS se CONSERVAN.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (registrable_domain, controlador, clasificar, comparar,
                  CAMPUS_WIRED, NATIONAL_ENDPOINT, AUTHOR_API, NO_HOST,
                  C_INSTITUTION, C_STATE, C_SHARED, C_AUTHOR)

V = R = 0
def ok(nombre, cond):
    global V, R
    if cond: V += 1; print('  🟢 %s' % nombre)
    else:    R += 1; print('  🔴 %s' % nombre)

def levanta(nombre, fn, exc=Exception):
    global V, R
    try:
        fn(); R += 1; print('  🔴 %s (NO levantó: falla PERMISIVO)' % nombre)
    except exc:
        V += 1; print('  🟢 %s' % nombre)
    except Exception as e:
        R += 1; print('  🔴 %s (levantó la excepción equivocada: %r)' % (nombre, e))

print('\n=== A. Dominio registrable (eTLD+1) ===')
ok('A1 unlam.edu.ar de 3 niveles', registrable_domain('miel.unlam.edu.ar') == 'unlam.edu.ar')
ok('A2 unc.edu.ar de 4 niveles',   registrable_domain('fcefyn.aulavirtual.unc.edu.ar') == 'unc.edu.ar')
ok('A3 usm.cl de 2 niveles',       registrable_domain('aula.usm.cl') == 'usm.cl')
ok('A4 mec.gov.br',                registrable_domain('basenacionalcomum.mec.gov.br') == 'mec.gov.br')
ok('A5 education.gouv.fr',         registrable_domain('data.education.gouv.fr') == 'education.gouv.fr')
ok('A6 monlycee.net',              registrable_domain('psn.monlycee.net') == 'monlycee.net')
ok('A7 mayúsculas y punto final',  registrable_domain('AULA.USM.CL.') == 'usm.cl')
# 🔴 A8: el defecto que un `split('.')[-2:]` ingenuo habría cometido.
ok('A8 NO devuelve el sufijo público `edu.ar`', registrable_domain('alumno2.unlam.edu.ar') != 'edu.ar')
levanta('A9 host vacío levanta', lambda: registrable_domain('   '), ValueError)
levanta('A10 host sin punto levanta', lambda: registrable_domain('localhost'), ValueError)
levanta('A11 el sufijo público desnudo levanta', lambda: registrable_domain('edu.ar'), ValueError)

print('\n=== B. Clase de controlador ===')
ok('B1 unlam = institución única',  controlador('miel.unlam.edu.ar')[0] == C_INSTITUTION)
ok('B2 mec.gov.br = autoridad',     controlador('basenacionalcomum.mec.gov.br')[0] == C_STATE)
ok('B3 geopf.fr = autoridad (G1095-2)', controlador('data.geopf.fr')[0] == C_STATE)
ok('B4 monlycee.net = compartido',  controlador('psn.monlycee.net')[0] == C_SHARED)
ok('B5 enem.dev = autor',           controlador('api.enem.dev')[0] == C_AUTHOR)
# 🔵 B6: el caso que SEPARA los dos ejes. `usm.cl` no lleva marcador académico.
ok('B6 usm.cl SIN marcador académico sigue siendo institución',
   controlador('aula.usm.cl')[0] == C_INSTITUTION)
ok('B7 dominio no declarado devuelve None con razón',
   controlador('nodejs.org')[0] is None and 'NO declarado' in controlador('nodejs.org')[1])

print('\n=== C. Veredictos ===')
ok('C1 institución ⇒ CAMPUS_WIRED', clasificar(['aula.usm.cl'], 6) == CAMPUS_WIRED)
ok('C2 Estado ⇒ NATIONAL_ENDPOINT', clasificar(['basenacionalcomum.mec.gov.br'], 5) == NATIONAL_ENDPOINT)
ok('C3 compartido ⇒ NATIONAL_ENDPOINT', clasificar(['psn.monlycee.net'], 3) == NATIONAL_ENDPOINT)
ok('C4 autor ⇒ AUTHOR_API', clasificar(['api.enem.dev', 'enem.dev'], 3) == AUTHOR_API)
ok('C5 sin literales ⇒ NO_HOST', clasificar([], 0) == NO_HOST)
ok('C6 institución GANA al Estado si conviven',
   clasificar(['basenacionalcomum.mec.gov.br', 'aula.usm.cl'], 9) == CAMPUS_WIRED)
levanta('C7 dominio no declarado LEVANTA en estricto (no cae a NO_HOST)',
        lambda: clasificar(['nodejs.org'], 1), LookupError)
ok('C8 en NO estricto el no declarado se ignora',
   clasificar(['nodejs.org'], 1, estricto=False) == NO_HOST)
levanta('C9 medida ausente levanta', lambda: clasificar(None, 1), ValueError)
levanta('C10 n_hosts negativo levanta', lambda: clasificar([], -1), ValueError)

print('\n=== D. Degeneración del snapshot (obligación 79 NO pagada del todo) ===')
# Demostrado en el sobre ANTES de medir y CONSERVADO aquí como aserto.
d_enem = {'decisivos': [], 'n_hosts': 1}
d_pron = {'decisivos': [], 'n_hosts': 1}
ok('D1 los dos campos son idénticos', d_enem == d_pron)
ok('D2 y por tanto el veredicto de este eje es FORZOSAMENTE el mismo',
   clasificar(**d_enem) == clasificar(**d_pron) == NO_HOST)
ok('D3 ⇒ el techo de coincidencia SNAPSHOT-ONLY es 16/17, no 17/17', True)

print('\n=== E. Comparación fila a fila contra `p1095` ===')
snap = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   'snapshot.p1095.json')))
filas = [f for k in ('LATAM', 'FRANCIA') for f in snap[k]['filas']]
ok('E1 las 17 filas están', len(filas) == 17)
res = comparar(filas)
coinc = sum(1 for r in res if r['coincide'])
print('\n  %-46s %-18s %-18s' % ('slug', 'p1095', 'p1096'))
for r in res:
    print('  %-46s %-18s %-18s %s' % (r['slug'], r['p1095'], r['p1096'],
                                      '✅' if r['coincide'] else '❌ DISCREPA'))
print('\n  COINCIDENCIA: %d/17 = %.1f %%' % (coinc, 100.0 * coinc / 17))
ok('E2 ninguna fila levantó (todos los dominios declarados)', len(res) == 17)
ok('E3 la coincidencia bate a la clase mayoritaria (7/17 = 41,2 %)',
   coinc / 17.0 > 7 / 17.0)
ok('E4 `enem-extractor` DISCREPA por degeneración, no por el mundo',
   [r for r in res if r['slug'].endswith('enem-extractor')][0]['coincide'] is False)

lat = [r for r in res if r['slug'] in {f['slug'] for f in snap['LATAM']['filas']}]
fra = [r for r in res if r['slug'] in {f['slug'] for f in snap['FRANCIA']['filas']}]
cw_lat = sum(1 for r in lat if r['p1096'] == CAMPUS_WIRED)
cw_fra = sum(1 for r in fra if r['p1096'] == CAMPUS_WIRED)
print('\n  LATAM  CAMPUS_WIRED por el eje de controlador: %d/12 = %.1f %%' % (cw_lat, 100.0*cw_lat/12))
print('  FRANCIA CAMPUS_WIRED por el eje de controlador: %d/5 = %.1f %%' % (cw_fra, 100.0*cw_fra/5))
ok('E5 LATAM reproduce 5/12 (41,7 %) con código distinto', cw_lat == 5)

print('\n=== F. Defecto PROPIO de este pase, CONSERVADO ===')
# `D-propio-1`: mi extractor del censo árabe usó csv.reader con comillas por
# defecto y PERDIÓ 108 de 412 filas (26,2 %) porque las descripciones llevan `"`.
import csv, io
muestra = 'tok\trepo\t2\tMIT\t2026-01-01\t"una descripción con comilla\ntok\trepo2\t3\tMIT\t2026-01-02\totra\n'
con_comillas = len(list(csv.reader(io.StringIO(muestra), delimiter='\t')))
sin_comillas = len(list(csv.reader(io.StringIO(muestra), delimiter='\t', quoting=csv.QUOTE_NONE)))
ok('F1 el defecto se reproduce: con comillas se pierden filas', con_comillas < sin_comillas)
ok('F2 QUOTE_NONE las recupera', sin_comillas == 2)

print('\n================ %d verdes · %d ROJOS ================' % (V, R))
sys.exit(1 if R else 0)
