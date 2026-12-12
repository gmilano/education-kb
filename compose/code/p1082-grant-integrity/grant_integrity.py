#!/usr/bin/env python3
"""p1082 — PUERTA DE INTEGRIDAD DE LA CONCESION (education KB, pase 44).

Responde la pregunta que `license.spdx_id` NO responde:
  "el texto de licencia servido por este repo es el texto CANONICO de esa
   licencia, o es una copia MUTADA que un escaner declarara limpia?"

Tres defectos que este modulo existe para cazar, los tres medidos en p1082:
  (1) FALSO POSITIVO DE ESCANER: HKUDS/DeepTutor sirve un Apache-2.0 con TRES
      mutaciones en el texto normativo y la API dice `Apache-2.0` limpio.
  (2) DELTA QUE NO SE LOCALIZA: frappe/lms sirve un AGPL-3 con 627 B MENOS que
      la canonica y la diferencia NO esta en ninguna seccion: son 627
      caracteres de sangria. Un delta de bytes NO implica clausula ausente.
  (3) ATRIBUCION DESPOJADA: una copia puede ser byte-identica en la CONCESION y
      haber borrado la linea `Copyright` del titular. Apache-2.0 §4 lo exige.

Regla de orden heredada de `technology` pase 38 y MANTENIDA aqui:
la comprobacion de CLAUSULA OPERATIVA va ANTES que las de familia, porque el
texto de GPL-3.0 nombra la LGPL y la AGPL dentro de si mismo.
"""
import hashlib, re

# ---------------------------------------------------------------- normalizacion

def sha12(b):
    if isinstance(b, str): b = b.encode()
    return hashlib.sha256(b).hexdigest()[:12]

def norm_rstrip(t):
    """Regla DECLARADA: quita blancos por la DERECHA y lineas vacias.
    NO quita la sangria -> sensible a un re-sangrado (ver `collapse`)."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    return '\n'.join(l.rstrip() for l in t.split('\n') if l.strip())

def collapse(t):
    """Regla DECLARADA: colapsa TODO run de blancos (saltos incluidos) a un
    espacio. INVARIANTE a sangria -> es la que sobrevive a un de-sangrado."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    return re.sub(r'\s+', ' ', t).strip()

def grant(t):
    """Extrae SOLO la concesion operativa, sin preambulo ni apendice."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    i = t.find('TERMS AND CONDITIONS')
    j = t.find('END OF TERMS AND CONDITIONS')
    if i < 0 or j < 0: return None
    return norm_rstrip(t[i:j + len('END OF TERMS AND CONDITIONS')])

# ------------------------------------------------- constantes fijadas en p1082
# Apache-2.0: concesion operativa, fijada por CUATRO dueños independientes
# (kubernetes, tensorflow, apache/kafka, grpc) sobre CUATRO tamaños crudos
# distintos (11.358 / 13.575 / 30.191 / 11.358).
APACHE20_GRANT = (9986, 'b3d6253ef414')
# AGPL-3.0: fichero completo colapsado, INVARIANTE a sangria. Fijada por
# mastodon/mastodon y nextcloud/server (34.520 B crudos) Y reproducida por
# frappe/lms (33.893 B crudos, de-sangrado).
AGPL30_COLLAPSED = (33687, '0a7e77a9ebe3')
# AGPL-3.0 crudo, constante heredada de p1081 y REPRODUCIDA en p1082.
AGPL30_RAW = (34520, '57c8ff33c9c0')

# Las TRES mutaciones normativas de la estirpe DeepTutor, aisladas con difflib.
DEEPTUTOR_MUTATIONS = [
    ('submitted to the Licensor for inclusion',
     'submitted to Licensor for inclusion', '§1 Contribution'),
    ('received by the Licensor and',
     'received by Licensor and', '§1 Contributor'),
    ('excluding any notices that do not',
     'excluding those notices that do not', '§4(d) NOTICE'),
]
DEEPTUTOR_APPENDIX_MARK = 'Alarm or alarm'

# --------------------------------------------------------------- clasificacion

OPERATIVE = (
    'permission is hereby granted',
    'terms and conditions',
    'you may not use this file',
    'everyone is permitted to copy and distribute',
)

# DEFECTO PROPIO CAZADO AL EJECUTAR EL ARNES, p1082. La lista OPERATIVE asume
# que toda licencia CONCEDE algo con una de esas cuatro formulas. CC0-1.0 no
# concede: RENUNCIA. `GeminiLight/gen-mentor` sirve un CC0 1.0 Universal
# legitimo de 7.048 B y este clasificador lo llamo `NO-ES-LICENCIA`, mientras el
# campo de la API decia `CC0-1.0` y TENIA RAZON. El pase cuya tesis es "el
# detector se equivoca" encontro el caso simetrico: el detector acierta y el
# instrumento PROPIO falla. Se añade la familia de RENUNCIA como operativa.
WAIVER = (
    'creative commons legal code',
    'unconditionally waives',
    'public domain',
    'unlicense',
)

def has_operative_clause(t):
    """PRIMERA puerta. Un fichero que ROUTEA el grant en prosa ("backend =
    MPL-2.0, resto = Apache-2") no contiene ninguna clausula operativa y NO es
    un texto de licencia, aunque nombre licencias.
    Cuenta como operativa tanto una CONCESION como una RENUNCIA (CC0,
    Unlicense): la pregunta es "¿este fichero mueve derechos?", no
    "¿usa mi formula?"."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    low = t.lower()
    return any(k in low for k in OPERATIVE) or any(k in low for k in WAIVER)

def title_of(t, n=160):
    """SEGUNDA puerta: el TITULO, no los nombres que el cuerpo mencione."""
    return collapse(t)[:n].lower()

def classify(t):
    """Devuelve (familia, motivo). Acepta str o bytes (un lector de
    raw.githubusercontent trae bytes) -- defecto que el arnes de p1081 cazo."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    if not t.strip(): return ('VACIO', 'fichero vacio')
    if not has_operative_clause(t):
        return ('NO-ES-LICENCIA', 'sin clausula operativa (puntero o prosa)')
    ti = title_of(t)
    # El orden importa: AGPL antes que GPL, LGPL antes que GPL.
    if 'affero general public license' in ti: return ('AGPL-3.0', 'titulo')
    if 'lesser general public license' in ti: return ('LGPL', 'titulo')
    if 'gnu general public license' in ti:    return ('GPL', 'titulo')
    if 'apache license' in ti:                return ('Apache-2.0', 'titulo')
    if 'mozilla public license' in ti:        return ('MPL-2.0', 'titulo')
    if 'mit license' in ti:                   return ('MIT', 'titulo')
    if 'permission is hereby granted, free of charge' in collapse(t).lower():
        return ('MIT', 'clausula MIT sin titulo')
    if 'bsd' in ti:                           return ('BSD', 'titulo')
    if 'elastic license' in ti:               return ('FUENTE-DISPONIBLE', 'ELv2')
    if 'business source license' in ti:       return ('FUENTE-DISPONIBLE', 'BUSL')
    if 'creative commons' in ti or 'cc0' in ti: return ('CC0/CC', 'titulo')
    if 'unlicense' in ti: return ('Unlicense', 'titulo')
    return ('DESCONOCIDA', 'clausula operativa pero titulo no reconocido')

# ------------------------------------------------------------------ veredictos

def apache_integrity(t):
    """Veredicto de INTEGRIDAD para un Apache-2.0: canonico / mutado / ajeno."""
    g = grant(t)
    if g is None: return ('SIN-CONCESION', [], None)
    size, h = len(g.encode()), sha12(g)
    if (size, h) == APACHE20_GRANT: return ('CANONICO', [], (size, h))
    found = []
    for mutated, canon, where in DEEPTUTOR_MUTATIONS:
        if mutated in g: found.append(where)
    if found: return ('MUTADO-ESTIRPE-DEEPTUTOR', found, (size, h))
    return ('MUTADO-DESCONOCIDO', [], (size, h))

def agpl_integrity(t):
    """Un AGPL-3 de-sangrado sigue siendo AGPL-3: por eso se usa `collapse`."""
    c = collapse(t)
    size, h = len(c.encode()), sha12(c)
    if (size, h) == AGPL30_COLLAPSED: return ('CANONICO-INVARIANTE', (size, h))
    return ('DISTINTO', (size, h))

COPYRIGHT_RE = re.compile(r'^\s*Copyright\s', re.M)

def attribution_kept(t, holder_substr):
    """Apache-2.0 §4(a)/(c): la copia debe CONSERVAR los avisos de copyright
    del titular original. Devuelve (conserva?, lineas_copyright_halladas)."""
    if isinstance(t, bytes): t = t.decode('utf-8', 'replace')
    lines = [l.strip() for l in t.split('\n') if COPYRIGHT_RE.match(l)]
    # Se EXCLUYE la linea de la FSF/plantilla, que no acredita a nadie.
    real = [l for l in lines if 'Free Software Foundation' not in l
            and '<year>' not in l and '[yyyy]' not in l]
    return (any(holder_substr.lower() in l.lower() for l in real), real)

def delta_is_whitespace(a, b):
    """EL TEST BARATO QUE DECIDE SI UN DELTA DE BYTES MERECE INVESTIGACION.
    Si dos ficheros colapsan al MISMO hash, la diferencia es puramente de
    formato y NO hay clausula ausente, por grande que sea el delta."""
    return sha12(collapse(a)) == sha12(collapse(b))
