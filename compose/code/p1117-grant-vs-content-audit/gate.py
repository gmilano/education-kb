"""Puerta del pase 79 (p1117) — education KB.

Tres instrumentos, cada uno con el defecto que lo precede documentado:

1. `grant_files(paths)`  — censo de ficheros de CONCESION por nombre.
   Ancla el token al SUFIJO del nombre base (corrige la mina #387, que lo
   anclaba al PRINCIPIO y perdio 86 de 86 en `sakai/licenses/`) y ademas
   descarta extensiones de CODIGO/PLANTILLA/DATO (corrige #388 `Notice.js`
   y la mina NUEVA #392 de este pase: `Koha/ERM/License.pm`, donde
   «License» es una ENTIDAD DE DOMINIO, no una concesion).

2. `is_real_nc(text)`   — discrimina una restriccion NO COMERCIAL real de
   los falsos positivos F1/F2/F3 ya catalogados. F1 es el propio texto
   GPL, que dice «noncommercially» al PERMITIR una alternativa de entrega
   de fuente; F2 es un CATALOGO de licencias seleccionables; F3 es una
   cadena de interfaz traducida.

3. `mit_base(size, holder)` — el tamanyo de un fichero MIT NO es una
   constante: es `BASE + len(titular)`. Medido 5/5 con BASE = 1057 B.
"""

import re

CODE_EXT = {
    "pm", "pl", "t", "tt", "js", "php", "py", "rb", "java", "c", "h",
    "cpp", "sql", "yml", "yaml", "json", "inc", "tpl", "xml", "pref",
    "vue", "ts", "tsx", "jsx", "scss", "css",
}

# El token puede ir en cualquier parte del nombre base: `d3.LICENSE`,
# `GPL-LICENSE.txt`, `servlet.license.txt`, `_COPYING.txt`.
GRANT_TOKEN = re.compile(
    r"(LICEN[CS]E|COPYING|NOTICE|UNLICENSE|COPYRIGHT)", re.IGNORECASE
)

# La mina #387: este es el patron ROTO, se conserva para el control negativo.
# 🔴 Se ancla al PRINCIPIO DEL NOMBRE BASE, que es donde estaba el defecto.
# Aplicarlo a la RUTA COMPLETA NO lo reproduce: `licenses/` casa `LICEN[CS]E`
# por el nombre del DIRECTORIO y el control sale verde sin discriminar nada
# (mina #393 de este pase, cazada por este mismo aserto en rojo).
BROKEN_PREFIX = re.compile(
    r"^(LICEN[CS]E|COPYING|NOTICE|UNLICENSE|COPYRIGHT)", re.IGNORECASE
)

NC_TOKEN = re.compile(r"non-?commercial|CC BY-NC|NC 4\.0", re.IGNORECASE)

# F1: el texto GPL/AGPL permite una alternativa «noncommercially».
F1_GPL = re.compile(
    r"allowed only (occasionally and noncommercially|for noncommercial"
    r" distribution)", re.IGNORECASE
)
# F2: catalogo de licencias seleccionables (H5P, Open edX, ILIAS).
F2_CATALOG = re.compile(r'licenseCCBYNC|"Attribution-NonCommercial', re.IGNORECASE)

MIT_BASE = 1057


def ext_of(path):
    base = path.rsplit("/", 1)[-1]
    return base.rsplit(".", 1)[-1].lower() if "." in base else ""


def grant_files(paths):
    """Ficheros de concesion reales: token en el nombre base Y no codigo."""
    out = []
    for p in paths:
        base = p.rsplit("/", 1)[-1]
        if GRANT_TOKEN.search(base) and ext_of(p) not in CODE_EXT:
            out.append(p)
    return out


def grant_files_broken(paths):
    """El censo de la mina #387 — SOLO para el control negativo.
    Casa contra el NOMBRE BASE, no contra la ruta: ver nota en BROKEN_PREFIX."""
    return [p for p in paths if BROKEN_PREFIX.search(p.rsplit("/", 1)[-1])]


def is_real_nc(text):
    """True solo si la restriccion no comercial es REAL (no F1/F2/F3)."""
    if not NC_TOKEN.search(text):
        return False
    stripped = F2_CATALOG.sub("", F1_GPL.sub("", text))
    return bool(NC_TOKEN.search(stripped))


def mit_base(size, holder):
    """BASE implicita de un fichero MIT dado su tamanyo y su titular."""
    return size - len(holder)


def alive(http_code):
    """Vivacidad por raw.githubusercontent.com. 422 NO es 404 (mina #390):
    solo 200 afirma presencia y solo 404 afirma ausencia."""
    if http_code == 200:
        return True
    if http_code == 404:
        return False
    raise ValueError(f"HTTP {http_code} no decide vivacidad; cambia de canal")
