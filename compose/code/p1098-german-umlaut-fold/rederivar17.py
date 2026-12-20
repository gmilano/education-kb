"""p1098 — Re-derivacion de las 17 filas desde el inventario COMPLETO. Paga G1097-1 y G1097-3."""
import json, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extractor_hosts as E

BASE = '/tmp/education-kb/compose/code'

def carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def main(clones='/tmp/p1098c17'):
    g95 = carga('g95', BASE + '/p1095-portability-vs-hostcount/gate.py')
    g96 = carga('g96', BASE + '/p1096-controller-axis/gate.py')
    snap96 = json.load(open(BASE + '/p1096-controller-axis/snapshot.p1096.json', encoding='utf-8'))
    snap95 = json.load(open(BASE + '/p1095-portability-vs-hostcount/snapshot.p1095.json', encoding='utf-8'))
    dec95 = {}
    for reg in snap95:
        for f in snap95[reg]['filas']:
            dec95[f['slug']] = f
    filas = []
    for f in snap96['filas']:
        slug = f['slug']; d = os.path.join(clones, slug.replace('/', '_'))
        hosts = E.extraer(d)
        mis_dec = E.decisivos_de(hosts, g95)
        p95r = g95.classify_portability(hosts, slug)
        try:
            p96r = g96.clasificar(dec95[slug]['decisivos'], dec95[slug]['n_hosts']); err = None
        except Exception as ex:
            p96r = None; err = '%s: %s' % (type(ex).__name__, ex)
        filas.append({'slug': slug, 'p1095_snapshot': f['p1095'], 'p1096_snapshot': f['p1096'],
                      'p1095_rederivado': p95r, 'p1096_rederivado': p96r, 'p1096_error': err,
                      'n_hosts_entradas': len(hosts), 'n_hosts_unicos': len({h['host'] for h in hosts}),
                      'n_decisivos_mios': len(mis_dec),
                      'n_decisivos_snapshot': len(dec95[slug]['decisivos']),
                      'decisivos_mios': mis_dec, 'decisivos_snapshot': dec95[slug]['decisivos'],
                      'hosts': hosts})
    return filas

if __name__ == '__main__':
    filas = main()
    print('%-46s %-18s %-18s %-18s %s' % ('slug', 'p1095_snap', 'p1095_REDERIV', 'p1096_snap', 'dec mios/snap'))
    for f in filas:
        marca = '' if f['p1095_rederivado'] == f['p1095_snapshot'] else '  <-- CAMBIA'
        print('%-46s %-18s %-18s %-18s %d/%d%s' % (f['slug'][:46], f['p1095_snapshot'],
              f['p1095_rederivado'], f['p1096_snapshot'], f['n_decisivos_mios'],
              f['n_decisivos_snapshot'], marca))
    rep95 = sum(1 for f in filas if f['p1095_rederivado'] == f['p1095_snapshot'])
    rep96 = sum(1 for f in filas if f['p1096_rederivado'] == f['p1096_snapshot'])
    coinc = sum(1 for f in filas if f['p1095_rederivado'] == f['p1096_snapshot'])
    print('\np1095 RE-DERIVADO reproduce su snapshot : %d/17' % rep95)
    print('p1096 re-derivado reproduce su snapshot : %d/17' % rep96)
    print('COINCIDENCIA p1095_rederivado vs p1096  : %d/17 = %.1f%%' % (coinc, 100.0 * coinc / 17))
    out = {'pase': 'p1098 (pase 60)',
      'obligacion_79': ('PAGADA para la poblacion de las 17: se guarda el INVENTARIO COMPLETO de hosts '
                        'con su bandera in_production y su fichero de origen. Ni snapshot.p1095 ni '
                        'snapshot.p1096 lo guardaban, y por eso G1097-1 no era pagable sin re-clonar.'),
      'operador': ('extractor_hosts.py de p1098 — NO es el de p1095 ni el de p1096 (G1097-2). '
                   'Todo veredicto aqui es propiedad del par (mundo, ESTE extractor).'),
      'precedencia_de_controlador_G1097_3': (
          'LEIDA EN CODIGO de p1096/gate.py y escrita aqui por primera vez: '
          'institucion_unica > (autoridad_publica | operador_compartido) > autor_del_repo > NO_HOST. '
          'Es decir, CAMPUS_WIRED gana a NATIONAL_ENDPOINT y este gana a AUTHOR_API. '
          'Para grafo-bncc-matematica (bncc.dev=autor_del_repo + mec.gov.br=autoridad_publica) '
          'la precedencia da NATIONAL_ENDPOINT.'),
      'reproduccion': {'p1095_rederivado_vs_snapshot': '%d/17' % rep95,
                       'p1096_rederivado_vs_snapshot': '%d/17' % rep96,
                       'coincidencia': '%d/17' % coinc},
      'filas': filas}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
              'snapshot17.p1098.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('snapshot17.p1098.json escrito')
