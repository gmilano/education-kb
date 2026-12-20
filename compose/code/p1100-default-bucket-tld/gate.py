# -*- coding: utf-8 -*-
"""Puerta del pase 62 (`p1100`) — el CUBO POR DEFECTO de `classify_portability`.

Paga la nominación `#1` de `p1099` (`G1099-1`), que pide dos cosas concretas:

  (1) «que el extractor valide TLD contra una lista real antes de emitir»
  (2) «di si el `41,7 %` aguanta también con la rama `else` puesta en
      `INDETERMINADO`»

y ESTRENA la obligación 84 (propuesta por `p1099`): la premisa de la nominación
se enuncia como PROPOSICIÓN COMPROBABLE y se comprueba ANTES de gastar el
presupuesto en el remedio.

🔴 **La lista real NO se trae de `data.iana.org`: esa máquina está bloqueada por
la política de red de esta sesión (`CONNECT` ⇒ `403`, medido en este pase).** Se
trae de un clon POR BYTES de `publicsuffix/list` (la Public Suffix List de
Mozilla, cuya sección ICANN es la zona raíz delegada), que SÍ se sirve por el
proxy de git. El instrumento se declara porque el resultado es propiedad del par
(mundo, instrumento) — `80-L4` de `travel`, extendida por `62-L2` de
`technology`.
"""
import importlib.util
import os
import re

_AQUI = os.path.dirname(os.path.abspath(__file__))

# 🔴 `D-propio-62-1`, cazado por el intérprete EN ROJO en la primera ejecución:
# el módulo heredado se llama `gate.py` y ESTE fichero también. Un
# `sys.path.insert` + `import gate` devuelve EL PROPIO MÓDULO, no el heredado,
# y entonces `g1095.local_host` no existe. Se carga POR RUTA, que es la única
# forma que no depende de quién ganó el nombre.
def _cargar_p1095():
    ruta = os.path.join(_AQUI, '..', 'p1095-portability-vs-hostcount', 'gate.py')
    if not os.path.exists(ruta):
        raise ValueError('gate.py de p1095 ausente: sin el heredado no hay '
                         'nada que reparar y no se sustituye por una copia')
    spec = importlib.util.spec_from_file_location('gate_p1095', ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g1095 = _cargar_p1095()

INDETERMINADO = 'INDETERMINADO'


# ---- la lista real de TLD, leída por bytes del clon de la PSL --------------
def tlds_reales(ruta_psl):
    """Conjunto de TLD de UNA sola etiqueta, de la sección ICANN de la PSL.

    🔴 Sólo la sección ICANN. La sección PRIVATE de la PSL lleva sufijos de
    proveedor (`github.io`, `vercel.app`) que NO son delegaciones de la zona
    raíz; meterlos haría pasar por TLD cosas que no lo son.
    """
    if not os.path.exists(ruta_psl):
        raise ValueError('PSL ausente: la ausencia de instrumento no es '
                         'clasificable (no se sustituye por una lista a mano)')
    dentro = False
    out = set()
    with open(ruta_psl, encoding='utf-8') as fh:
        for linea in fh:
            s = linea.strip()
            if s.startswith('// ===BEGIN ICANN DOMAINS==='):
                dentro = True
                continue
            if s.startswith('// ===END ICANN DOMAINS==='):
                dentro = False
                continue
            if not dentro or not s or s.startswith('//'):
                continue
            s = s.lstrip('*.').lstrip('!')
            if '.' in s:
                continue          # sufijo multi-etiqueta: no es un TLD
            if re.fullmatch(r'[a-z0-9-]+', s) or s.startswith('xn--'):
                out.add(s)
    if not out:
        raise ValueError('PSL leída pero sin sección ICANN: instrumento roto')
    return out


def tld_de(host):
    h = str(host).strip().lower().rstrip('.')
    if '.' not in h:
        return None
    return h.rsplit('.', 1)[-1]


def tld_es_real(host, tlds):
    t = tld_de(host)
    if t is None:
        return False
    return t in tlds


# ---- el cubo por defecto, aislado ------------------------------------------
def cubo_por_defecto(hosts, slug=None):
    """Devuelve los literales que CAEN en la rama `else` de la línea 207.

    Reproduce la cascada de `classify_portability` LETRA A LETRA y devuelve
    `(campus_prod, campus_test)` en vez de un veredicto. Es el instrumento que
    `G1099-1` necesitaba y que `p1099` no tenía: sin él, el `83,0 %` de ruido
    sólo se podía estimar.
    """
    if hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    campus_prod, campus_test = [], []
    for e in hosts:
        h = e.get('host')
        if h is None or not str(h).strip():
            raise ValueError('host vacío: la ausencia no es clasificable')
        prod = bool(e.get('in_production'))
        if g1095.local_host(h) or g1095.template_host(h):
            continue
        if g1095.vendor_tooling(h):
            continue
        if g1095.state_endpoint(h):
            continue
        acad = g1095.academic_host(h)
        if slug is not None and not acad and g1095.author_api_by_slug(h, slug):
            continue
        if g1095.author_api(h, acad):
            continue
        (campus_prod if prod else campus_test).append(h)
    return campus_prod, campus_test


# ---- (2) la rama `else` puesta en INDETERMINADO ----------------------------
def classify_portability_else_indeterminado(hosts, slug=None):
    """`classify_portability` con la rama de caída emitiendo `INDETERMINADO`.

    🔴 Consecuencia ESTRUCTURAL, medida antes de sellar el sobre: `campus_prod`
    se puebla en UNA SOLA línea del original (la 207, la rama `else`). Por tanto
    esta variante no «mueve» el `CAMPUS_WIRED`: lo hace INALCANZABLE. La
    pregunta de la nominación no tiene contenido empírico.
    """
    if hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    if len(hosts) == 0:
        return g1095.NO_HOST
    indet, state, author, vendor = [], [], [], []
    for e in hosts:
        h = e.get('host')
        if h is None or not str(h).strip():
            raise ValueError('host vacío: la ausencia no es clasificable')
        if g1095.local_host(h) or g1095.template_host(h):
            continue
        if g1095.vendor_tooling(h):
            vendor.append(h); continue
        if g1095.state_endpoint(h):
            state.append(h); continue
        acad = g1095.academic_host(h)
        if slug is not None and not acad and g1095.author_api_by_slug(h, slug):
            author.append(h); continue
        if g1095.author_api(h, acad):
            author.append(h); continue
        indet.append(h)
    if indet:
        return INDETERMINADO
    if state:
        return g1095.NATIONAL_ENDPOINT
    if author:
        return g1095.AUTHOR_API
    if vendor:
        return g1095.VENDOR_TOOLING
    return g1095.NO_HOST


# ---- (1) el remedio que la nominación pide, aplicado al cubo ---------------
def reparto_tld(literales, tlds):
    """Parte el cubo en `(sobreviven, rechazados)` por validación de TLD real."""
    viven, muertos = [], []
    for h in literales:
        (viven if tld_es_real(h, tlds) else muertos).append(h)
    return viven, muertos
