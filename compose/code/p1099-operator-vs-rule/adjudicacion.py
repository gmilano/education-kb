"""Corre la puerta de `p1099` sobre las 12 filas LATAM de `snapshot17.p1098.json`
en las CUATRO combinaciones (OPERADOR × REGLA) y emite el *snapshot* del pase."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('gate_p1099', os.path.join(HERE, 'gate.py'))
G = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(G)

SNAP17 = os.path.join(HERE, '..', 'p1098-german-umlaut-fold', 'snapshot17.p1098.json')
UMBRALES = [0.01, 0.1, 0.25, 1 / 3, 0.5, 0.6, 0.75, 0.9, 1.0]


def host_dicts_from_decisivos(decisivos, inventario):
    """Reconstruye `{host, in_production}` para una lista de literales decisivos.
    La bandera se BUSCA en el inventario completo; si el literal no aparece (sólo
    puede pasar con los decisivos de `p1095`, que son de otro extractor) se
    asume `True` y SE DECLARA, porque un decisivo de `p1095` lo era por estar en
    código de producción."""
    flag = {}
    for e in inventario or []:
        flag.setdefault(e['host'], bool(e.get('in_production')))
    out, asumidos = [], []
    for h in decisivos:
        if h in flag:
            out.append({'host': h, 'in_production': flag[h]})
        else:
            out.append({'host': h, 'in_production': True}); asumidos.append(h)
    return out, asumidos


def main():
    d = json.load(open(SNAP17))
    latam = d['filas'][:12]
    # Guarda de población: las 12 LATAM, por slug EXACTO. Una guarda por
    # subcadena ya falló aquí (`OpenBNCC` lleva mayúsculas) y se sustituye por
    # la lista literal, que es lo único auditable.
    ESPERADAS = [
        'blasestevez/unlam-mcp', 'DanfleEG/moodle-mcp-unalm',
        'bernoulli2005/fcefyn-mcp', 'muitomou/moodle-mcp-aula-usm',
        'diegosucasacacohata-wq/ucsp-aula-virtual-mcp', 'EduardoMilani8/mcp-enem',
        'GuilhermeScarpini/agente-bncc-professores', 'dan-paiva/bncc-retrieval',
        'FernandoAlmeidaPinto/enem-extractor', 'reinaldoef-lp/grafo-bncc-matematica',
        'Juinuuuuw/OpenBNCC', 'outcast2020/bncc-arara',
    ]
    assert [r['slug'] for r in latam] == ESPERADAS, [r['slug'] for r in latam]

    operadores = {
        'p1095_decisivos': lambda r: host_dicts_from_decisivos(
            r['decisivos_snapshot'], r.get('hosts')),
        'p1098_inventario': lambda r: host_dicts_from_decisivos(
            r['decisivos_mios'], r.get('hosts')),
    }

    res = {'pase': 'p1099 (pase 61)',
           'poblacion': '12 filas LATAM de snapshot17.p1098.json',
           'operadores': {}, 'asumidos_in_production': {}}

    for opname, build in operadores.items():
        filas, asumidos_all = [], []
        for r in latam:
            hosts, asumidos = build(r)
            asumidos_all += asumidos
            b = G.bucket(hosts, r['slug'])
            fila = {
                'slug': r['slug'],
                'n_entrada': len(hosts),
                'n_clasificables': G.classifiable_total(b),
                'n_campus_prod': len(b['campus_prod']),
                'share': G.campus_share(b),
                'existencial': G.rule_existential(b),
                'inalcanzable_por_la_regla': G.rule_is_unreachable(b),
                'contando': {},
            }
            for u in UMBRALES:
                fila['contando'][f'{u:.4f}'] = G.rule_counting(b, u)
            filas.append(fila)
        cw_ex = sum(1 for f in filas if f['existencial'] == G.CAMPUS_WIRED)
        por_umbral = {}
        for u in UMBRALES:
            k = f'{u:.4f}'
            por_umbral[k] = sum(1 for f in filas if f['contando'][k] == G.CAMPUS_WIRED)
        res['operadores'][opname] = {
            'filas': filas,
            'campus_wired_existencial': cw_ex,
            'pct_existencial': round(100 * cw_ex / 12, 1),
            'campus_wired_contando_por_umbral': por_umbral,
            'pct_contando_por_umbral': {k: round(100 * v / 12, 1)
                                        for k, v in por_umbral.items()},
            'filas_inalcanzables_por_la_regla': sum(
                1 for f in filas if f['inalcanzable_por_la_regla']),
        }
        res['asumidos_in_production'][opname] = sorted(set(asumidos_all))

    out = os.path.join(HERE, 'snapshot.p1099.json')
    json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
    print('escrito', out)

    for opname, o in res['operadores'].items():
        print()
        print('=== OPERADOR', opname, '===')
        print('  existencial  CAMPUS_WIRED = %d/12 = %.1f %%'
              % (o['campus_wired_existencial'], o['pct_existencial']))
        print('  inalcanzables por la regla  = %d/12'
              % o['filas_inalcanzables_por_la_regla'])
        for k in sorted(o['campus_wired_contando_por_umbral'], key=float):
            print('  contando u=%-6s CAMPUS_WIRED = %2d/12 = %5.1f %%'
                  % (k, o['campus_wired_contando_por_umbral'][k],
                     o['pct_contando_por_umbral'][k]))
        print('  in_production asumidos:', len(res['asumidos_in_production'][opname]))


if __name__ == '__main__':
    main()
