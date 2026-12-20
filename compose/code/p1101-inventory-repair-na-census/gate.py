#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del pase 63 (`p1101`) — DOS cosas, y las dos con asertos:

  (1) **La reparación del inventario** que pedía la nominación `#1` de `p1100`
      (`G1100-8`). `T337` midió `5/12 = 41,7 %` con las políticas `primero`/`or`
      y `2/12 = 16,7 %` con `ultimo`/`and`, y observó que las ocurrencias
      contradictorias van SIEMPRE `True` primero. Este módulo NO elige política:
      repara la CLAVE del inventario a `(slug, host, donde)` y declara la
      agregación, que es lo que `G1100-8` pedía de verdad.

  (2) **El censo de Norteamérica** (nominación `#2`, `G1099-8`, décimo pase sin
      cerrar): Canadá y México por acrónimo administrativo, con liveness por
      `git ls-remote` y licencia LEÍDA POR BYTES del clon somero.

🔴 Lección heredada que este fichero OBEDECE (`D-propio-62-1` de `p1100`): el
módulo heredado se llama `gate.py` y éste también. Se carga POR RUTA.

🔴 Lección heredada de `p1100` (`60-L…`/`T341`): la licencia se lee POR BYTES del
fichero del clon, NUNCA por `gh api`, que sobre un repositorio fuera del ámbito
de la sesión devuelve un cuerpo de rechazo *truthy*.
"""

import collections
import importlib.util
import json
import os

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _cargar_por_ruta(nombre, *partes):
    ruta = os.path.join(_AQUI, *partes)
    if not os.path.exists(ruta):
        raise ValueError('modulo heredado ausente en %s: sin el heredado no hay '
                         'nada que reparar y no se sustituye por una copia' % ruta)
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g1095 = _cargar_por_ruta('gate_p1095', '..', 'p1095-portability-vs-hostcount', 'gate.py')
g1100 = _cargar_por_ruta('gate_p1100', '..', 'p1100-default-bucket-tld', 'gate.py')

RUTA_INV = os.path.join(_AQUI, '..', 'p1098-german-umlaut-fold', 'snapshot17.p1098.json')

# Las 12 filas LATAM que sostienen el `41,7 %` son las doce PRIMERAS de
# `snapshot17`; las cinco ultimas son francesas (`pronote`, `french-school-map`,
# `api-territoire`). Se fija POR NOMBRE y no por indice, porque un indice no
# acredita nada si el fichero se reordena.
LATAM_12 = (
    'blasestevez/unlam-mcp',
    'DanfleEG/moodle-mcp-unalm',
    'bernoulli2005/fcefyn-mcp',
    'muitomou/moodle-mcp-aula-usm',
    'diegosucasacacohata-wq/ucsp-aula-virtual-mcp',
    'EduardoMilani8/mcp-enem',
    'GuilhermeScarpini/agente-bncc-professores',
    'dan-paiva/bncc-retrieval',
    'FernandoAlmeidaPinto/enem-extractor',
    'reinaldoef-lp/grafo-bncc-matematica',
    'Juinuuuuw/OpenBNCC',
    'outcast2020/bncc-arara',
)


def cargar_filas(ruta=RUTA_INV):
    """Las 17 filas ENTERAS, con todos sus campos. Hace falta el campo
    `decisivos_snapshot` y no solo `hosts`, porque el hallazgo central de este
    pase es JUSTAMENTE que no son lo mismo."""
    with open(ruta, encoding='utf-8') as fh:
        d = json.load(fh)
    filas = d['filas']
    if len(filas) != 17:
        raise ValueError('el inventario heredado no lleva 17 filas sino %d' % len(filas))
    return {f['slug']: f for f in filas}


def cargar_inventario(ruta=RUTA_INV):
    return {s: (f.get('hosts') or []) for s, f in cargar_filas(ruta).items()}


# 🔴 EL HALLAZGO CENTRAL DE ESTE PASE, y se deja en el codigo porque es una
# reconstruccion de instrumento ajeno, no una opinion: `p1100` NO midio su
# `41,7 %` sobre el inventario `hosts`. Midio sobre el campo DERIVADO
# `decisivos_snapshot`, tomando las banderas de `hosts` pero recortando la
# POBLACION a ese campo (`hosts_de`, lineas 34-51 de su `test_gate.py`), y
# ademas con `flag.get(h, True)` — un DEFECTO PERMISIVO: un literal que este en
# `decisivos_snapshot` y no en `hosts` entra como `in_production=True`.
def hosts_de_campo(fila, campo, politica):
    """Reproduccion LETRA A LETRA de `hosts_de` de `p1100`, con su default."""
    if politica not in ('primero', 'ultimo', 'or', 'and'):
        raise ValueError('politica no declarada: %r' % (politica,))
    flag = {}
    for e in (fila.get('hosts') or []):
        h, p = e['host'], bool(e.get('in_production'))
        if politica == 'primero':
            flag.setdefault(h, p)
        elif politica == 'ultimo':
            flag[h] = p
        elif politica == 'or':
            flag[h] = flag.get(h, False) or p
        else:
            flag[h] = flag.get(h, True) and p
    return [{'host': h, 'in_production': flag.get(h, True)}
            for h in (fila.get(campo) or [])]


def tasa_por_campo(filas, slugs, campo, politica):
    """La tasa `CAMPUS_WIRED` LEYENDO EL CAMPO QUE SE DECLARE. El campo es
    parametro, no constante, porque es la variable que decide."""
    c = collections.Counter(
        g1095.classify_portability(hosts_de_campo(filas[s], campo, politica), s)
        for s in slugs)
    return c.get(g1095.CAMPUS_WIRED, 0), len(slugs), dict(c)


# ---- (1a) el defecto, medido ------------------------------------------------
def defectos_del_inventario(inv):
    """Cuenta el defecto que `G1100-8` nombra, sin repararlo todavia.

    `registros` = todos. `redundantes` = el mismo literal repetido DENTRO de su
    fila mas alla de la primera aparicion. `literales_contradictorios` = literales
    con banderas `in_production` distintas dentro de su fila.

    🔴 `vacias` NO es un defecto y se cuenta aparte: una lista vacia es una
    AUSENCIA MEDIDA, no un dato que falte. Esta distincion le cuesta a este pase
    la prediccion `63-P2`, y por eso se deja escrita en el codigo.
    """
    registros = 0
    redundantes = 0
    contradictorios = []
    vacias = []
    for slug, hosts in inv.items():
        if not hosts:
            vacias.append(slug)
            continue
        registros += len(hosts)
        cont = collections.Counter(e['host'] for e in hosts)
        redundantes += sum(v - 1 for v in cont.values() if v > 1)
        banderas = collections.defaultdict(set)
        for e in hosts:
            banderas[e['host']].add(bool(e.get('in_production')))
        for h, b in banderas.items():
            if len(b) > 1:
                contradictorios.append((slug, h))
    return {
        'registros': registros,
        'redundantes': redundantes,
        'literales_contradictorios': sorted(contradictorios),
        'n_literales_contradictorios': len(contradictorios),
        'filas_vacias': sorted(vacias),
    }


# ---- (1b) `63-P3` y `63-P4`: ¿de quien es la bandera? ------------------------
def conflicto_dentro_del_mismo_fichero(inv):
    """`63-P3`: pares `(slug, host, donde)` que llevan `True` y `False` a la vez.

    Si sale VACIO, «un literal, una bandera» es un remedio MAL PLANTEADO: la
    contradiccion vive ENTRE ficheros y conceder una sola bandera por literal
    EXIGE tirar informacion.
    """
    malos = []
    for slug, hosts in inv.items():
        banderas = collections.defaultdict(set)
        for e in hosts:
            banderas[(e['host'], e.get('donde'))].add(bool(e.get('in_production')))
        for k, b in banderas.items():
            if len(b) > 1:
                malos.append((slug,) + k)
    return sorted(malos)


def donde_con_las_dos_banderas(inv):
    """`63-P4`, forma fuerte: ¿algun `donde` aparece con las dos banderas?

    Si sale VACIO, `in_production` es funcion de `donde` y de nada mas, y
    entonces la unidad correcta del inventario es el FICHERO.
    """
    banderas = collections.defaultdict(set)
    for slug, hosts in inv.items():
        for e in hosts:
            banderas[(slug, e.get('donde'))].add(bool(e.get('in_production')))
    return sorted(k for k, b in banderas.items() if len(b) > 1)


# ---- (1c) las cuatro politicas de `T337`, reproducidas -----------------------
def aplicar_politica(hosts, politica):
    """Colapsa a UNA bandera por literal con la politica pedida. Reproduce
    `T337` para poder comprobar que este modulo mide lo mismo que `p1100`."""
    if politica not in ('primero', 'ultimo', 'or', 'and'):
        raise ValueError('politica no declarada: %r' % (politica,))
    acc = collections.OrderedDict()
    for e in hosts:
        h, p = e['host'], bool(e.get('in_production'))
        if h not in acc:
            acc[h] = p
        elif politica == 'primero':
            pass
        elif politica == 'ultimo':
            acc[h] = p
        elif politica == 'or':
            acc[h] = acc[h] or p
        else:
            acc[h] = acc[h] and p
    return [{'host': h, 'in_production': p} for h, p in acc.items()]


def tasa_campus_wired(inv, slugs, politica):
    n = 0
    for s in slugs:
        hosts = aplicar_politica(inv[s], politica)
        if g1095.classify_portability(hosts, s) == g1095.CAMPUS_WIRED:
            n += 1
    return n, len(slugs)


# ---- (1d) LA REPARACION ------------------------------------------------------
def inventario_reparado(inv):
    """Clave `(slug, host, donde)`, UN registro por clave, orden preservado.

    No colapsa literales: colapsa DUPLICADOS EXACTOS. La bandera sigue siendo del
    par `(host, donde)`, que es de quien `63-P4` dice que es.
    """
    out = {}
    for slug, hosts in inv.items():
        vistos = set()
        filas = []
        for e in hosts:
            k = (e['host'], e.get('donde'), bool(e.get('in_production')))
            if k in vistos:
                continue
            vistos.add(k)
            filas.append({'host': e['host'], 'donde': e.get('donde'),
                          'in_production': bool(e.get('in_production'))})
        out[slug] = filas
    return out


# 🔴 Correccion de MI PROPIO aserto E1, cazado en rojo en la primera ejecucion:
# predije que la reparacion retiraria los 107 «redundantes» y retiro CERO. Los
# 107 NO son duplicados: son el mismo anfitrion en ficheros DISTINTOS, que es
# exactamente lo que `63-P4` acaba de demostrar que es un dato legitimo. El
# nombre `redundantes` era MIO y estaba mal puesto; se conserva el recuento y se
# renombra su lectura, no el campo, para no romper la comparacion con `p1100`.


def tasa_reparada(inv_rep, slugs):
    """AGREGACION DECLARADA, que es lo que `G1100-8` exigia declarar:

      un repositorio es `CAMPUS_WIRED` si EXISTE al menos un registro
      `(host, donde)` con `in_production = True` cuyo literal caiga en el cubo
      `campus_prod`.

    Se implementa pasando el inventario reparado ENTERO al clasificador
    heredado: como `campus_prod` se puebla en la rama `prod` y basta con que un
    registro la alcance, la semantica existencial sale SOLA. No se elige
    politica: se declara la unidad de agregacion.
    """
    n = 0
    detalle = {}
    for s in slugs:
        prod, test = g1100.cubo_por_defecto(inv_rep[s], s)
        wired = bool(prod)
        detalle[s] = {'campus_prod': sorted(set(prod)), 'campus_test': sorted(set(test)),
                      'CAMPUS_WIRED': wired}
        if wired:
            n += 1
    return n, len(slugs), detalle


# ---- (2) el censo de Norteamerica -------------------------------------------
# Licencias LEIDAS POR BYTES del clon somero (ningun `gh api`, `G1100-6`).
# `pais` es del AUTOR/propietario, no del mercado al que su web dice servir.
CENSO_NA = (
    # slug, pais, fichero, bytes, sha256_12, licencia_por_bytes, ultimo_commit, vivo
    ('bcgov/EDUC-CURRICWS', 'CA', 'LICENSE', 11357, 'c71d239df917', 'Apache-2.0', '2020-12-15', True),
    ('bcgov/EDUC-SOAM-API', 'CA', 'LICENSE', 11357, 'c71d239df917', 'Apache-2.0', '2026-11-30', True),
    ('bcgov/EDUC-EDX-API', 'CA', 'LICENSE', 11357, 'c71d239df917', 'Apache-2.0', '2026-11-30', True),
    ('bcgov/EDUC-STUDENT-ADMIN', 'CA', 'LICENSE', 11357, 'c71d239df917', 'Apache-2.0', '2026-12-16', True),
    ('bcgov/EDUC-GRAD-ADMIN', 'CA', 'LICENSE', 11358, 'cfc7749b96f6', 'Apache-2.0', '2026-12-16', True),
    ('bcgov/EDUC-INSTITUTE-API', 'CA', 'LICENSE', 11358, 'cfc7749b96f6', 'Apache-2.0', '2026-11-30', True),
    ('bcgov/BC-Policy-Framework-For-GitHub', 'CA', 'LICENSE.md', 12826, '5f4c658e6538', 'CC-BY-4.0', '2025-05-16', True),
)

PERMISIVAS = ('Apache-2.0', 'MIT', 'BSD-3-Clause', 'BSD-2-Clause', 'ISC')


def censo_por_pais(censo=CENSO_NA):
    por = collections.defaultdict(lambda: {'vivos': 0, 'permisivos': 0, 'no_software': 0})
    for slug, pais, _f, _b, _h, lic, _c, vivo in censo:
        if not vivo:
            continue
        por[pais]['vivos'] += 1
        if lic in PERMISIVAS:
            por[pais]['permisivos'] += 1
        elif lic.startswith('CC-'):
            por[pais]['no_software'] += 1
    return {k: dict(v) for k, v in por.items()}


def constante_apache(censo=CENSO_NA):
    """La huella de Apache-2.0 en BYTES sobre los ficheros de este censo.

    Dos tamaños a 1 byte de distancia, y el byte es una LINEA EN BLANCO INICIAL:
    el texto de la licencia es identico. Es la misma clase de hallazgo que
    `62-L6` de `technology` (la constante es recuperable si se normaliza), pero
    aqui el ruido NO es la linea de copyright: es un `\\n` de cabecera.
    """
    tam = collections.Counter(b for _s, _p, _f, b, _h, lic, _c, vivo in censo
                              if vivo and lic == 'Apache-2.0')
    return dict(tam)
