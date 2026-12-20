"""Puerta del pase 56 (`p1094`).

NO mide educación: mide EL INSTRUMENTO con el que esta KB lleva seis pases
(`p1089`–`p1093`) contando literales de *host* y adjudicando el eje de federación.

Las tres reparaciones salen de medir las 4 filas LATAM que `p787` borró y que la
nominación `#1` de `p1093` mandó restaurar. Las tres fallan PERMISIVO: inventan
literales de *host* REALES donde no los hay, y por tanto empujan el veredicto hacia
`INSTITUTION` (campus-cableado). Es el mismo género que la obligación 67 nombró para
`gh api` y `travel` 80 para `curl -sI`.
"""
import re, os

# ---- R1: TLD RESERVADOS POR RFC 2606 / RFC 6761 ----------------------------
# El detector heredado (`p1091`) escribe `example\.(com|org|net|edu)`: caza
# `example.com` y NO caza `client.example`. Pero RFC 2606 §2 reserva el TLD
# `.example` ENTERO, no el segundo nivel. Medido en `andreferrazz/escoladobreno-mcp`:
# `client.example` y `x.example` salieron `REAL_INSTANCE`, y ambos viven en `test/`.
_RFC_RESERVED_TLD = re.compile(r'\.(example|test|invalid|localhost)$', re.I)

def rfc_reserved(host):
    """True si el host usa un TLD reservado para documentación/pruebas."""
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    return bool(_RFC_RESERVED_TLD.search(str(host).strip().rstrip('.')))


# ---- R2: FICHEROS DE METADATO DE DEPENDENCIAS ------------------------------
# El recorrido heredado incluye `.json` en `CODE_EXT`, así que entra en
# `package-lock.json`. Medido en `KaioBorgesDev/siga-mcp`: `feross.org`,
# `tidelift.com`, `www.patreon.com` y `opencollective.com` salieron `REAL_INSTANCE`.
# Son campos `funding` del GRAFO DE DEPENDENCIAS de npm. No los escribió el autor y
# no son instancias de nada: `5` literales «reales» de los que `4` eran de npm.
_DEP_METADATA = {
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'npm-shrinkwrap.json',
    'composer.lock', 'cargo.lock', 'go.sum', 'poetry.lock', 'gemfile.lock',
    'pipfile.lock', 'flake.lock',
}

def dependency_metadata(path):
    """True si el fichero es metadato de dependencias y no código del autor."""
    if path is None or not str(path).strip():
        raise ValueError('ruta vacía: la ausencia no es clasificable')
    return os.path.basename(str(path)).lower() in _DEP_METADATA


# ---- R3: EL HOST DE DOCUMENTACIÓN ES MONOLINGÜE ----------------------------
# 🥇 La reparación que más cambia. `p1091` reconoce `school.edu` como host de
# documentación. No reconoce `instituicao.edu`, que es LA MISMA PALABRA en portugués.
# Medido en `bzsantos/adaptive-Llama-agente-tutor`: `api.tutor.instituicao.edu` salió
# `REAL_INSTANCE` ⇒ `INSTITUTION`. Es un host INVENTADO en un fichero de ejemplo.
#
# 📌 Y el sesgo tiene DIRECCIÓN: un detector de marcadores de documentación escrito
# sólo en inglés sobre-informa `INSTITUTION` exactamente en los repositorios que NO
# publican en inglés — es decir, en LATAM y APAC. Es `55-L1` (la variable es el
# vocabulario) reaparecida DENTRO del instrumento en vez de dentro de la consulta.
_DOC_STEM = (
    'school', 'example', 'sample', 'demo', 'test', 'myschool',
    # español
    'escuela', 'colegio', 'universidad', 'instituto', 'institucion',
    'ejemplo', 'miescuela', 'miuniversidad', 'aulavirtual',
    # portugués
    'escola', 'faculdade', 'universidade', 'instituicao', 'instituição',
    'exemplo', 'minhaescola',
    # francés / alemán / italiano
    'ecole', 'universite', 'schule', 'hochschule', 'scuola', 'universita',
    # indonesio / malayo
    'sekolah', 'kampus', 'universitas', 'contoh',
)
_ACADEMIC_TLD = ('.edu', '.ac', '.edu.br', '.edu.mx', '.edu.ar', '.ac.id', '.sch.id')

def doc_host(host):
    """True si el host es un host de DOCUMENTACIÓN inventado, en cualquier idioma.

    Exige las DOS cosas: una raíz de documentación Y un TLD académico/genérico.
    No basta la raíz sola: `escuela.gov.co` podría ser un organismo real.
    """
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    labels = h.split('.')
    if not any(stem in labels for stem in _DOC_STEM):
        return False
    return any(h.endswith(t) for t in _ACADEMIC_TLD)


# ---- R4: EL RESOLUTOR NO ES UN INSTRUMENTO VÁLIDO AQUÍ ---------------------
# 🔴 Defecto cazado EN MI PROPIO CANDIDATO, antes de usarlo. Mi primera idea para
# separar host inventado de host real fue resolver DNS. Medido en este entorno:
# `instituicao.edu` NO RESUELVE (correcto), `school.edu` NO RESUELVE (correcto) y
# `siga.cps.sp.gov.br` TAMPOCO RESUELVE — y ése es el campus real del Centro Paula
# Souza, el literal más genuinamente institucional de las cuatro filas.
# ⇒ El resolutor dice NO A TODO y habría clasificado TODO host real como inventado:
# un cero de instrumento con el signo contrario al de R1/R2/R3.
# La discriminación tiene que ser LÉXICA. Se deja escrito para que ningún pase lo reintente.
RESOLVER_IS_BLIND = True


# ---- clasificador compuesto ------------------------------------------------
PLACEHOLDER, PRODUCT, REAL_INSTANCE, DEP_NOISE = (
    'PLACEHOLDER', 'PRODUCT', 'REAL_INSTANCE', 'DEP_NOISE')

def classify_host_repaired(host, path, prior_classify):
    """Capa sobre el clasificador heredado. `prior_classify` CONSERVA la autoridad
    sobre lo que ya sabía: sólo se añade lo que no podía ver (`D7` de `p1092`)."""
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    if path is not None and dependency_metadata(path):
        return DEP_NOISE
    h = str(host).strip()
    prior = prior_classify(h)
    if prior == PLACEHOLDER:
        return PLACEHOLDER
    if rfc_reserved(h):
        return PLACEHOLDER
    if doc_host(h):
        return PLACEHOLDER
    return prior


# ---- R5: DIRECTORIO DE TERCEROS Y FICHERO MINIFICADO ----------------------
# 🥇 La reparación con más alcance, y la encontró el ABSURDO de la cifra, no un test.
# El eje de federación se calibró en `p1091`–`p1093` sobre CONECTORES MCP: repos de
# 1 a 50 ficheros donde un literal de *host* sí significa «a qué campus apunta esto».
# Aplicado a una aplicación web Laravel/CodeIgniter el instrumento SATURA:
# `adhiariyadi/Sistem-Informasi-Akademik-Sekolah-Laravel` dio **164 literales
# «REALES»** y la muestra es `api.jquery.com`, `bugs.webkit.org`, `24ways.org`,
# `blog.stevenlevithan.com` — documentación de las librerías JS EMPAQUETADAS.
# NINGUNO es un campus. El eje emitió `INSTITUTION` para 11 de 14 y el veredicto
# NO SIGNIFICA NADA.
#
# 📌 Por eso R5 viene acompañada de una DECLARACIÓN DE DOMINIO DE VALIDEZ: una
# medida no hereda su validez de haber funcionado antes, la hereda de la CLASE DE
# ARTEFACTO sobre la que se calibró.
_VENDOR_DIR = {
    'vendor', 'vendors', 'bower_components', 'third_party', 'thirdparty',
    'node_modules', 'bundle', 'bundles', 'libs', 'lib_external', 'plugins',
    'assets', 'public', 'static', 'dist', 'build', 'min', 'adminlte',
}
_MINIFIED = ('.min.js', '.min.css', '-min.js', '.bundle.js', '.pack.js')

def vendored(path):
    """True si la ruta es de un tercero empaquetado y no código del autor."""
    if path is None or not str(path).strip():
        raise ValueError('ruta vacía: la ausencia no es clasificable')
    p = str(path).replace('\\', '/').lower()
    if any(p.endswith(m) for m in _MINIFIED):
        return True
    return any(seg in _VENDOR_DIR for seg in p.split('/')[:-1])


# Clase de artefacto sobre la que el eje de `p1091`-`p1093` está CALIBRADO.
AXIS_CALIBRATED_ON = 'MCP_CONNECTOR'

def axis_applicable(n_code_files, n_hosts):
    """El eje NO es aplicable a cualquier repositorio. Devuelve (bool, motivo).

    No es un umbral estético: es la frontera medida en este pase entre el conector
    MCP (decenas de ficheros, 0-5 literales) y la aplicación web empaquetada
    (cientos de ficheros, 150-230 literales de documentación de librerías).
    """
    if n_code_files is None or n_hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    if n_hosts > 25:
        return False, f'SATURADO: {n_hosts} literales — propio de activos empaquetados, no de campus'
    if n_code_files > 400:
        return False, f'FUERA DE DOMINIO: {n_code_files} ficheros de código — no es un conector'
    return True, 'dentro del dominio de calibración'
