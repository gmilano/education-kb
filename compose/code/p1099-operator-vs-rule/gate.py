"""Puerta del pase 61 (`p1099`).

Mide UNA cosa y la mide contra la deuda `G1098-2`, que pedía re-medir el `41,7 %`
LATAM «con un clasificador que CUENTE en vez de umbralizar».

🔴 El hallazgo pre-sellado de este pase es que esa deuda está MAL ESPECIFICADA, y
que se puede demostrar sin red: sobre un conjunto de talla `≤1`, «¿existe algún
`campus_prod`?» y «¿qué FRACCIÓN son `campus_prod`?» son LA MISMA FUNCIÓN. Bajo el
operador que produjo el `41,7 %` (los `decisivos` de `p1095`), 10 de las 12 filas
LATAM tienen `≤1` decisivo ⇒ la regla de decisión no puede alcanzarlas.

Por eso esta puerta NO compara «umbral vs recuento» a secas: compara el par
(OPERADOR, REGLA) en las CUATRO combinaciones, que es lo único que distingue
una propiedad del mundo de una propiedad del instrumento.

Reutiliza los PREDICADOS de `p1095/gate.py` LETRA A LETRA (no los reescribe), de
modo que la única diferencia entre las dos reglas es la regla.
"""
import importlib.util
import json
import os
import re
import sys

# `p1095` también llama `gate` a su módulo: importarlo por `sys.path` colisiona
# con ÉSTE. Se carga por RUTA EXPLÍCITA y con otro nombre de módulo.
_P1095 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      '..', 'p1095-portability-vs-hostcount', 'gate.py')
_spec = importlib.util.spec_from_file_location('gate_p1095', os.path.abspath(_P1095))
g1095 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g1095)

CAMPUS_WIRED = g1095.CAMPUS_WIRED
NATIONAL_ENDPOINT = g1095.NATIONAL_ENDPOINT
AUTHOR_API = g1095.AUTHOR_API
VENDOR_TOOLING = g1095.VENDOR_TOOLING
TEST_ONLY = g1095.TEST_ONLY
NO_HOST = g1095.NO_HOST


# ---------------------------------------------------------------------------
# 1. El REPARTO en cubos. Es común a las dos reglas, y por eso las dos reglas
#    son comparables: lo único que cambia después es cómo se lee este reparto.
# ---------------------------------------------------------------------------
def bucket(hosts, slug=None):
    """Reparte igual que `classify_portability` de `p1095`, pero DEVUELVE EL
    REPARTO en vez de un veredicto. Copia la secuencia de predicados de `p1095`
    en el mismo orden; cualquier divergencia aquí invalidaría la comparación."""
    if hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    b = {'campus_prod': [], 'campus_test': [], 'state': [],
         'author': [], 'vendor': [], 'discarded': []}
    for e in hosts:
        h = e.get('host')
        if h is None or not str(h).strip():
            raise ValueError('host vacío: la ausencia no es clasificable')
        prod = bool(e.get('in_production'))
        if g1095.local_host(h) or g1095.template_host(h):
            b['discarded'].append(h); continue
        if g1095.vendor_tooling(h):
            b['vendor'].append(h); continue
        if g1095.state_endpoint(h):
            b['state'].append(h); continue
        acad = g1095.academic_host(h)
        if slug is not None and not acad and g1095.author_api_by_slug(h, slug):
            b['author'].append(h); continue
        if g1095.author_api(h, acad):
            b['author'].append(h); continue
        (b['campus_prod'] if prod else b['campus_test']).append(h)
    return b


def _tail_precedence(b):
    """La cola de precedencia de `p1095`, idéntica, para cuando la cabeza
    (`CAMPUS_WIRED`) no se dispara."""
    if b['state']:
        return NATIONAL_ENDPOINT
    if b['author']:
        return AUTHOR_API
    if b['campus_test']:
        return TEST_ONLY
    if b['vendor']:
        return VENDOR_TOOLING
    return NO_HOST


# ---------------------------------------------------------------------------
# 2. Las DOS reglas de decisión sobre el MISMO reparto.
# ---------------------------------------------------------------------------
def rule_existential(b):
    """La regla de `p1095`: basta UNO. Es la que produjo el `41,7 %`."""
    if not any(b[k] for k in ('campus_prod', 'campus_test', 'state',
                              'author', 'vendor')):
        return NO_HOST
    if b['campus_prod']:
        return CAMPUS_WIRED
    return _tail_precedence(b)


def classifiable_total(b):
    """`total_decisivos` del enunciado de `G1098-2`: todo lo que compite por el
    veredicto. Lo DESCARTADO (`local`/`plantilla`) no compite y no cuenta."""
    return (len(b['campus_prod']) + len(b['campus_test']) + len(b['state'])
            + len(b['author']) + len(b['vendor']))


def campus_share(b):
    """`|campus_prod| / total_decisivos`. `None` cuando no hay denominador."""
    tot = classifiable_total(b)
    if tot == 0:
        return None
    return len(b['campus_prod']) / tot


def rule_counting(b, u=0.5):
    """La regla que pide `G1098-2`: CUENTA. `CAMPUS_WIRED` sólo si la fracción
    de anfitriones de campus en producción alcanza el umbral `u`."""
    if not 0 < u <= 1:
        raise ValueError('umbral fuera de (0,1]')
    s = campus_share(b)
    if s is None:
        return NO_HOST
    if s >= u:
        return CAMPUS_WIRED
    return _tail_precedence(b)


# ---------------------------------------------------------------------------
# 3. 🔴 El teorema del pase, en código: dónde la regla NO PUEDE alcanzar nada.
# ---------------------------------------------------------------------------
def rule_is_unreachable(b):
    """`True` si NINGUNA elección de `u ∈ (0,1]` puede cambiar el veredicto de
    esta fila respecto de la regla existencial.

    Dos casos, y los dos son ARITMÉTICA, no mundo:
      - `total_decisivos == 0`  ⇒ las dos reglas dan la clase de vacío.
      - `|campus_prod| == total_decisivos` ⇒ la fracción vale `1,00`, que supera
        cualquier `u ≤ 1`; y si `campus_prod` está vacío la fracción vale `0`,
        que no alcanza ningún `u > 0`: en ambos extremos las reglas coinciden.
    """
    tot = classifiable_total(b)
    if tot == 0:
        return True
    n = len(b['campus_prod'])
    return n == 0 or n == tot


# ---------------------------------------------------------------------------
# 4. Licencia POR BYTES (nominación `#2`). No pregunta a la API: lee el fichero.
# ---------------------------------------------------------------------------
_LICENSE_NAMES = re.compile(
    r'^(LICENSE|LICENCE|COPYING|UNLICENSE|LICENSE-MIT|LICENSE\.md|LICENSE\.txt'
    r'|LICENCE\.md|LICENCE\.txt|COPYING\.txt|LICENSE\.rst)$', re.I)


class CloneAusente(Exception):
    """🔴 El directorio del clon no existe. NO es «no tiene licencia»."""


def license_files(root):
    """Ficheros de licencia en la RAÍZ. `git clone` + listar raíz es el único
    instrumento que discrimina: `G1098`/`technology 60` midió que
    `gh api .../contents/{nombre}` devuelve cuerpo de rechazo con `exit 0` y
    por tanto informa PRESENCIA de todo nombre que se le pregunte.

    🔴 FALLA RUIDOSO si el directorio no existe. La primera versión de esta
    función devolvía `[]` y el adjudicador lo imprimió como `NO_FILE` para las
    **27 de 27** filas, porque el guión de clonado usó `tr '/' '__'` —que mapea
    UN carácter a UN carácter— y escribió `Owner_repo` donde el verificador
    buscaba `Owner__repo`. Un instrumento que no distingue «no hay licencia» de
    «he mirado donde no era» informa ausencia con la misma cara en los dos
    casos: es el mismo fallo permisivo que `technology 62` cazó en
    `gh api contents`. El caso se CONSERVA en `test_gate.py` (aserto L7).
    """
    if not os.path.isdir(root):
        raise CloneAusente(root)
    names = os.listdir(root)
    return sorted(n for n in names
                  if _LICENSE_NAMES.match(n) and os.path.isfile(os.path.join(root, n)))


_SIGNATURES = (
    ('Unlicense',    ('this is free and unencumbered software released into the public domain',)),
    ('CC0-1.0',      ('cc0 1.0 universal',)),
    ('Apache-2.0',   ('apache license', 'version 2.0')),
    ('MPL-2.0',      ('mozilla public license', 'version 2.0')),
    ('AGPL-3.0',     ('gnu affero general public license',)),
    ('LGPL-3.0',     ('gnu lesser general public license', 'version 3')),
    ('LGPL-2.1',     ('gnu lesser general public license', 'version 2.1')),
    ('GPL-3.0',      ('gnu general public license', 'version 3')),
    ('GPL-2.0',      ('gnu general public license', 'version 2')),
    ('BSD-3-Clause', ('redistribution and use in source and binary forms',
                      'neither the name')),
    ('BSD-2-Clause', ('redistribution and use in source and binary forms',)),
    ('MIT',          ('permission is hereby granted, free of charge',)),
)


def detect_license_bytes(text):
    """Devuelve el identificador SPDX leído DEL TEXTO, o `NONE` si el fichero
    está vacío, o `UNKNOWN` si no casa ninguna firma. No usa heurística de
    nombre de fichero: sólo el contenido."""
    if text is None:
        return 'NONE'
    low = text.lower()
    if not low.strip():
        return 'NONE'
    for spdx, needles in _SIGNATURES:
        if all(n in low for n in needles):
            return spdx
    return 'UNKNOWN'


def verdict_for_clone(root):
    """`(spdx, fichero, bytes)` leyendo la raíz del clon. Propaga
    `CloneAusente`: la ausencia de clon NO se reporta como ausencia de licencia."""
    files = license_files(root)
    if not files:
        return ('NO_FILE', None, 0)
    path = os.path.join(root, files[0])
    with open(path, 'rb') as fh:
        raw = fh.read()
    return (detect_license_bytes(raw.decode('utf-8', 'replace')), files[0], len(raw))
