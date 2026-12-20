"""Puerta del pase 57 (`p1095`).

NO mide el sustrato: mide LA PREGUNTA. El eje de federación de `p1091`-`p1094`
cuenta literales de *host* y emite `INSTITUTION` cuando hay al menos uno. La
pregunta de un encargo es otra: **¿tengo que CAMBIAR ese literal para apuntar a un
cliente nuevo?** Las dos respuestas difieren, y este pase mide en cuántas filas.

Hallazgo que obliga a esta puerta: las cinco reparaciones de `p1094` retiraron
**14 de 37** literales (37,8 %) de la población LATAM de `p1093` y voltearon
**CERO** veredictos — porque `clone_axis` es un **UMBRAL en `n > 0`**, no un
recuento. Un instrumento sesgado cuyo sesgo no puede alcanzar el veredicto
reproduce la cifra vieja exactamente, y la reproduce **sin validarla**.
"""
import re

# ---- clases de destino -----------------------------------------------------
# El orden es el de COSTE DE PORTACIÓN para un encargo, de más caro a gratis.
CAMPUS_WIRED      = 'CAMPUS_WIRED'       # host de UNA institución, en codigo de produccion
NATIONAL_ENDPOINT = 'NATIONAL_ENDPOINT'  # endpoint estatal: IGUAL para todo cliente del pais
AUTHOR_API        = 'AUTHOR_API'         # servicio propio del autor: se sustituye, no se re-apunta
VENDOR_TOOLING    = 'VENDOR_TOOLING'     # cadena de herramientas / proveedor LLM: no se toca
TEST_ONLY         = 'TEST_ONLY'          # el unico host real vive solo en pruebas
NO_HOST           = 'NO_HOST'            # sin literal alguno

# ---- D1: TLD DE ESTADO, NO DE CAMPUS ---------------------------------------
# `basenacionalcomum.mec.gov.br` es el MEC brasileño: el MISMO endpoint para
# cualquier colegio de Brasil. El eje lo cuenta como `INSTITUTION` igual que
# `miel.unlam.edu.ar`, que es UNA universidad. Para un encargo no se parecen en
# nada: el primero NO se re-apunta jamás, el segundo se re-apunta siempre.
_STATE_HOST = re.compile(
    r'\.(gov|gob|gouv|go)\.[a-z]{2}$|\.(gov|gob|gouv)$|\.mec\.|inep\.|'
    r'basenacionalcomum|dapodik|pddikti|parcoursup',
    re.I)

def state_endpoint(host):
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    return bool(_STATE_HOST.search(str(host).strip().lower().rstrip('.')))

# ---- D2: CADENA DE HERRAMIENTAS Y PROVEEDOR DE MODELO ----------------------
# 🥇 El caso que mató una fila de `55-L5`: `FernandoAlmeidaPinto/enem-extractor`
# salió `INSTITUTION` y su ÚNICO literal es `astral.sh`, el instalador de `uv`,
# en `setup.sh:18` (`curl -LsSf https://astral.sh/uv/install.sh | sh`). Su
# inventario COMPLETO de hosts es `astral.sh`, `docs.astral.sh`,
# `pymupdf.readthedocs.io`, `python-pillow.org`: cuatro URL de herramientas y
# CERO campus. `R2` de `p1094` no lo caza porque no vive en un *lockfile*.
_VENDOR_HOST = frozenset({
    'nodejs.org', 'api.github.com', 'docs.github.com', 'objects.githubusercontent.com',
    'python.org', 'www.python.org', 'docker.com', 'hub.docker.com', 'json-schema.org',
    'astral.sh', 'docs.astral.sh', 'pypi.org', 'files.pythonhosted.org',
    'registry.npmjs.org', 'npmjs.com', 'www.npmjs.com', 'crates.io',
    'github.com', 'raw.githubusercontent.com', 'gitlab.com', 'glama.ai',
    'static.modelcontextprotocol.io', 'vercel.app', 'readthedocs.io',
    'python-pillow.org', 'pymupdf.readthedocs.io', 'eslint.org',
    'dotenvx.com', 'feross.org', 'tidelift.com', 'opencollective.com',
    'ko-fi.com', 'www.patreon.com', 'paulmillr.com', 'youtube.com',
    'www.youtube.com', 'meet.google.com', 'aistudio.google.com',
    'api.deepseek.com', 'api.openai.com', 'api.anthropic.com',
    'generativelanguage.googleapis.com', 'googleapis.com',
})
_VENDOR_SUFFIX = ('.readthedocs.io', '.vercel.app', '.netlify.app',
                  '.googleapis.com', '.github.io')

def vendor_tooling(host):
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    if h in _VENDOR_HOST:
        return True
    return any(h.endswith(s) for s in _VENDOR_SUFFIX)

# ---- D3: SERVICIO PROPIO DEL AUTOR -----------------------------------------
# `api.enem.dev` y `api.bncc.dev` no son campus: son el servicio que el propio
# autor publica. Se SUSTITUYE por el tuyo; no se re-apunta a un cliente.
_AUTHOR_TLD = ('.dev', '.app', '.io', '.sh', '.xyz', '.me')

def author_api(host, academic):
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    if academic:
        return False
    h = str(host).strip().lower().rstrip('.')
    return any(h.endswith(t) for t in _AUTHOR_TLD)

# ---- D4: HOST ACADEMICO DE UNA SOLA INSTITUCION ----------------------------
# 🔴 Y aquí vive la corrección más dura a `p1094`: su `R3` declara que las tres
# reparaciones «fallan PERMISIVO». `R3` falla **RESTRICTIVO** sobre esta
# población. `fcefyn.aulavirtual.unc.edu.ar` es el aula virtual REAL de la FCEFyN
# de la Universidad Nacional de Córdoba, y está cableado como valor por defecto
# de `MOODLE_URL` en `src/fcefyn_mcp/client.py:36` — la definición exacta de
# campus-cableado. `R3` lo DESCARTA porque `aulavirtual` entró en la lista de
# raíces de documentación en español y `.edu.ar` es TLD académico.
#
# 📌 Y el sesgo vuelve a tener DIRECCIÓN REGIONAL, ahora al revés: una lista de
# marcadores de documentación escrita en la lengua local sobre-descarta
# exactamente los hosts de campus REALES de esa misma región, porque `aula`,
# `aulavirtual`, `escuela` y `universidad` son las palabras que los campus
# hispanoamericanos usan en su propio *hostname*. `p1094` reparó la ceguera en
# una dirección y la recreó en la contraria.
_ACADEMIC_TLD = ('.edu', '.ac', '.edu.br', '.edu.mx', '.edu.ar', '.edu.pe',
                 '.edu.co', '.ac.id', '.sch.id', '.edu.uy', '.ac.uk')
_ACADEMIC_LABEL = re.compile(r'(^|\.)(edu|ac|unc|unlam|usm|ucsp|lamolina)(\.|$)', re.I)

def academic_host(host):
    """TLD académico O etiqueta académica, SIN mirar si la raíz 'parece' genérica."""
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    if any(h.endswith(t) for t in _ACADEMIC_TLD):
        return True
    return bool(_ACADEMIC_LABEL.search(h))


# ---- D5: LO QUE MI PROPIO CLASIFICADOR NO VEÍA (hallazgo de 2.º orden) -----
# 🔴 `D-propio-2`. La primera versión de esta puerta se calibró sobre la
# población LATAM de `p1093` y, aplicada SIN CAMBIOS al estrato francés de este
# mismo pase, emitió `CAMPUS_WIRED` para 4 de 5 filas. Los literales decisivos
# eran: `nodejs.org`, `127.0.0.1`, `api.github.com`, `demo.example` y
# `XXXX.index-education.net`. **Ninguno es un campus.**
#
# 📌 Es `56-L2` reproducida SOBRE MI PROPIO INSTRUMENTO un pase después de que
# esta KB la enunciara para los ajenos: una medida no hereda su validez de haber
# funcionado antes, sino de la CLASE DE ARTEFACTO en que se calibró — y la clase
# aquí no era «conector MCP», era «conector MCP LATAM», porque las listas de
# descarte se habían poblado leyendo LATAM. Se conserva escrito.
_LOCAL_HOST = frozenset({'localhost', '127.0.0.1', '0.0.0.0', '::1', '[::1]',
                         'host.docker.internal', 'backend', 'frontend', 'db'})
_RFC_TLD = re.compile(r'\.(example|test|invalid|localhost)$', re.I)
# Plantilla sin rellenar: `XXXX.index-education.net`, `<tenant>.foo`, `your-school.edu`.
_TEMPLATE = re.compile(
    r'(^|\.)(x{3,}|y{3,}|n{4,}|votre|vos|your|mon-?etablissement|tenant|'
    r'monetablissement|placeholder|changeme|todo)(\.|$)|[<>{}\[\]]|'
    r'^(your|votre)[-_]', re.I)

def local_host(host):
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    return str(host).strip().lower().rstrip('.') in _LOCAL_HOST

def template_host(host):
    """True si el literal es una PLANTILLA sin rellenar, no una instancia."""
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    if _RFC_TLD.search(h):
        return True
    return bool(_TEMPLATE.search(h))

def author_api_by_slug(host, slug):
    """🥇 La reparación principista: el servicio del autor se reconoce porque su
    nombre registrable COINCIDE con el del repositorio, no por su TLD.

    `api-territoire.fr` salía `CAMPUS_WIRED` porque `.fr` no está (ni puede
    estar) en `_AUTHOR_TLD`: los campus franceses también son `.fr`. El
    discriminante no es el TLD — es que el *host* se llama como el repo.
    """
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    if slug is None or not str(slug).strip():
        raise ValueError('slug vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    name = str(slug).split('/')[-1].lower()
    core = re.sub(r'(^|[-_])(mcp|api|server|cli|app|py|js|ts|lib|sdk)([-_]|$)', '-', name)
    toks = [t for t in re.split(r'[-_.]+', core) if len(t) >= 4]
    labels = [l for l in h.split('.') if len(l) >= 4]
    # 🔴 Contención, no igualdad: `api-territoire.fr` tiene la etiqueta
    # `api-territoire`, y el token del repo es `territoire`. La igualdad fallaba.
    return any(any(t in l for l in labels) for t in toks)

# ---- clasificador de PORTABILIDAD ------------------------------------------
def classify_portability(hosts, slug=None):
    """`hosts`: lista de dicts {'host': str, 'in_production': bool}.
    `slug`: `owner/repo`, necesario para `author_api_by_slug` (D5).

    Devuelve la clase de COSTE DE PORTACIÓN. A diferencia de `clone_axis`, no es
    un umbral en el recuento: es una pregunta sobre QUÉ es cada literal.
    """
    if hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    if len(hosts) == 0:
        return NO_HOST
    campus_prod, campus_test, state, author, vendor, discarded = [], [], [], [], [], []
    for e in hosts:
        h = e.get('host')
        if h is None or not str(h).strip():
            raise ValueError('host vacío: la ausencia no es clasificable')
        prod = bool(e.get('in_production'))
        # D5 primero: lo que no es una instancia de nada no compite por el veredicto.
        if local_host(h) or template_host(h):
            discarded.append(h); continue
        if vendor_tooling(h):
            vendor.append(h); continue
        if state_endpoint(h):
            state.append(h); continue
        acad = academic_host(h)
        # 🔴 `D-propio-3`, cazado por el aserto H15 EN ROJO. La regla de
        # coincidencia de nombre es CORRECTA para `api-territoire.fr` y RUINOSA
        # para `fcefyn.aulavirtual.unc.edu.ar`: un conector se llama casi siempre
        # como la institución a la que conecta, así que el nombre coincide
        # SIEMPRE en el caso que más importa. ⇒ La regla de `slug` CEDE ante un
        # marcador académico. Un `.edu.ar` es un campus aunque el repo se llame
        # igual; un `.fr` sin marcador académico no lo es.
        if slug is not None and not acad and author_api_by_slug(h, slug):
            author.append(h); continue
        if author_api(h, acad):
            author.append(h); continue
        (campus_prod if prod else campus_test).append(h)
    if campus_prod:
        return CAMPUS_WIRED
    if state:
        return NATIONAL_ENDPOINT
    if author:
        return AUTHOR_API
    if campus_test:
        return TEST_ONLY
    if vendor:
        return VENDOR_TOOLING
    return NO_HOST

# ---- por qué el eje de `p1091`-`p1094` no puede ver esto -------------------
def axis_is_threshold_not_count(n_before, n_after):
    """True si retirar literales NO puede mover el veredicto del eje.

    `clone_axis` emite `PLATFORM_PURE` sólo en `n == 0`. Por tanto una reparación
    que baje `n` sin llegar a 0 es INVISIBLE para el veredicto. Esta función es
    el enunciado ejecutable de `57-L1`.
    """
    if n_before is None or n_after is None:
        raise ValueError('medida ausente: no es clasificable')
    if n_after > n_before:
        raise ValueError('una reparación monótona no puede AÑADIR literales')
    return n_before > 0 and n_after > 0
