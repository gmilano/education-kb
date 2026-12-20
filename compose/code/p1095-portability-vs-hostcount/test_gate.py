"""Asertos del pase 57 (`p1095`). Se ESCRIBEN y se EJECUTAN.

Cada aserto `F*` conserva un defecto REAL cazado en este pase o heredado, con su
fichero y su línea, para que ninguna reparación posterior lo reintroduzca.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def _load(n, p):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

G = _load('g95', os.path.join(HERE, 'gate.py'))
G94 = _load('g94', os.path.join(HERE, '..', 'p1094-host-census-repair', 'gate.py'))

def _raises(fn, *a):
    try: fn(*a)
    except ValueError: return True
    except Exception: return False
    return False

ok = fail = 0
def check(name, cond):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1; print(f'  🔴 FALLA {name}')

# ---------------------------------------------------------------- A: estado
check('A1 MEC brasileño es endpoint ESTATAL', G.state_endpoint('basenacionalcomum.mec.gov.br'))
check('A2 un campus NO es endpoint estatal', not G.state_endpoint('miel.unlam.edu.ar'))
check('A3 inep (examen nacional) es estatal', G.state_endpoint('download.inep.gov.br'))
check('A4 parcoursup (plataforma estatal FR) es estatal', G.state_endpoint('parcoursup.fr'))
# 🔴 `D-propio-1` — AQUÍ VIVÍA UN ASERTO QUE NO PODÍA FALLAR, y se conserva escrito.
# La primera versión de este fichero decía:
#     check('A5 ...', _raises(G.state_endpoint) if False else True)
# `... if False else True` es la constante `True`: el aserto informaba VERDE sin
# ejecutar nada, y además llamaba a `_raises` 60 líneas antes de definirla, cosa
# que el `else True` impedía descubrir. **Falla PERMISIVO**, que es exactamente la
# clase que esta KB lleva cuatro pases cazando en instrumentos ajenos — y el 36.º
# aserto verde del primer arranque era éste. Sustituido por la comprobación real,
# que vive en `G1`.
check('A5 un host académico no se confunde con estatal', not G.state_endpoint('miel.unlam.edu.ar'))

# ------------------------------------------------- B: herramientas y modelo
# 🥇 B1 es EL caso que mata una fila de `55-L5`.
check('B1 astral.sh (instalador uv) es herramienta, no campus', G.vendor_tooling('astral.sh'))
check('B2 api.deepseek.com es proveedor de modelo', G.vendor_tooling('api.deepseek.com'))
check('B3 generativelanguage.googleapis.com es proveedor', G.vendor_tooling('generativelanguage.googleapis.com'))
check('B4 youtube.com no es campus', G.vendor_tooling('youtube.com'))
check('B5 un campus NO es herramienta', not G.vendor_tooling('aula.lamolina.edu.pe'))
check('B6 sufijo .readthedocs.io es documentación', G.vendor_tooling('pymupdf.readthedocs.io'))

# ------------------------------------------------------- C: API del autor
check('C1 api.enem.dev es servicio del autor', G.author_api('api.enem.dev', G.academic_host('api.enem.dev')))
check('C2 api.bncc.dev es servicio del autor', G.author_api('api.bncc.dev', G.academic_host('api.bncc.dev')))
check('C3 un .edu.pe NO es del autor', not G.author_api('aula.lamolina.edu.pe', True))

# ---------------------------------------- D: REGRESIÓN del falso negativo R3
# 🔴🔴 D1/D2 son el hallazgo central sobre el instrumento heredado. `p1094`
# escribió que sus tres reparaciones «fallan PERMISIVO». `R3` falla RESTRICTIVO
# aquí, y sobre el literal más genuinamente institucional de toda la población.
check('D1 `p1094` R3 DESCARTA un campus REAL (defecto conservado)',
      G94.doc_host('fcefyn.aulavirtual.unc.edu.ar') is True)
check('D2 `p1095` lo reconoce como académico (defecto reparado)',
      G.academic_host('fcefyn.aulavirtual.unc.edu.ar') is True)
check('D3 y sigue reconociendo los que `p1094` ya acertaba',
      G.academic_host('virtual.ucsp.edu.pe') and G.academic_host('miel.unlam.edu.ar'))
check('D4 `aula.usm.cl` es académico pese a TLD de país',
      G.academic_host('aula.usm.cl'))

# ------------------------------------------- E: clasificador de portabilidad
check('E1 campus en producción ⇒ CAMPUS_WIRED',
      G.classify_portability([{'host': 'fcefyn.aulavirtual.unc.edu.ar', 'in_production': True}]) == G.CAMPUS_WIRED)
check('E2 sólo endpoint estatal ⇒ NATIONAL_ENDPOINT (no se re-apunta)',
      G.classify_portability([{'host': 'basenacionalcomum.mec.gov.br', 'in_production': True}]) == G.NATIONAL_ENDPOINT)
check('E3 sólo instalador ⇒ VENDOR_TOOLING, NO campus-cableado',
      G.classify_portability([{'host': 'astral.sh', 'in_production': True}]) == G.VENDOR_TOOLING)
check('E4 sólo API del autor ⇒ AUTHOR_API',
      G.classify_portability([{'host': 'api.bncc.dev', 'in_production': True}]) == G.AUTHOR_API)
check('E5 campus sólo en pruebas ⇒ TEST_ONLY (`p1088`: la prueba es evidencia CONTRARIA)',
      G.classify_portability([{'host': 'autenticar.unc.edu.ar', 'in_production': False}]) == G.TEST_ONLY)
check('E6 sin literales ⇒ NO_HOST',
      G.classify_portability([]) == G.NO_HOST)
check('E7 campus en producción GANA a estatal y a herramienta',
      G.classify_portability([
          {'host': 'astral.sh', 'in_production': True},
          {'host': 'basenacionalcomum.mec.gov.br', 'in_production': True},
          {'host': 'aula.lamolina.edu.pe', 'in_production': True}]) == G.CAMPUS_WIRED)
check('E8 estatal GANA a herramienta cuando no hay campus',
      G.classify_portability([
          {'host': 'generativelanguage.googleapis.com', 'in_production': True},
          {'host': 'basenacionalcomum.mec.gov.br', 'in_production': True}]) == G.NATIONAL_ENDPOINT)

# ------------------------------------------- F: el eje es UMBRAL, no RECUENTO
# Enunciado ejecutable de `57-L1`, con las cifras MEDIDAS de este pase.
check('F1 13→5 literales: invisible para el eje', G.axis_is_threshold_not_count(13, 5))
check('F2 3→1 literales: invisible para el eje', G.axis_is_threshold_not_count(3, 1))
check('F3 1→0 literales: ESO sí voltearía el eje', not G.axis_is_threshold_not_count(1, 0))
check('F4 0→0: nada que voltear', not G.axis_is_threshold_not_count(0, 0))

# ------------------------------------- G: la ausencia NO es clasificable
check('G1 host vacío lanza ValueError (estado)', _raises(G.state_endpoint, ''))
check('G2 host None lanza ValueError (herramienta)', _raises(G.vendor_tooling, None))
check('G3 host vacío lanza ValueError (académico)', _raises(G.academic_host, '   '))
check('G4 host vacío dentro del clasificador lanza',
      _raises(G.classify_portability, [{'host': '', 'in_production': True}]))
check('G5 una reparación que AÑADE literales es un error, no un dato',
      _raises(G.axis_is_threshold_not_count, 3, 7))
check('G6 medida ausente lanza', _raises(G.axis_is_threshold_not_count, None, 1))


# ------------- H: REGRESIÓN DE MI PROPIO DEFECTO (`D-propio-2`, D5) ---------
# Los cinco literales con los que mi primera versión emitió `CAMPUS_WIRED` sobre
# el estrato francés. Se conservan uno a uno.
check('H1 127.0.0.1 no es un campus', G.local_host('127.0.0.1'))
check('H2 localhost no es un campus', G.local_host('localhost'))
check('H3 demo.example es plantilla (RFC 2606)', G.template_host('demo.example'))
check('H4 XXXX.index-education.net es PLANTILLA sin rellenar', G.template_host('XXXX.index-education.net'))
check('H5 nodejs.org es herramienta', G.vendor_tooling('nodejs.org'))
check('H6 api.github.com es herramienta', G.vendor_tooling('api.github.com'))
check('H7 un campus real NO es plantilla', not G.template_host('psn.monlycee.net'))
check('H8 un campus real NO es local', not G.local_host('aula.lamolina.edu.pe'))
check('H9 api-territoire.fr es del AUTOR por coincidencia de nombre, no por TLD',
      G.author_api_by_slug('api-territoire.fr', 'mathiasextremo/api-territoire-mcp'))
check('H10 enem.dev es del autor por nombre', G.author_api_by_slug('api.enem.dev', 'EduardoMilani8/mcp-enem'))
check('H11 un campus NO coincide con el nombre del repo',
      not G.author_api_by_slug('aula.lamolina.edu.pe', 'DanfleEG/moodle-mcp-unalm'))
check('H12 🔴 el caso completo: sólo plantilla+local+herramienta ⇒ NO es CAMPUS_WIRED',
      G.classify_portability([
          {'host': 'nodejs.org', 'in_production': True},
          {'host': '127.0.0.1', 'in_production': True},
          {'host': 'api.github.com', 'in_production': True},
          {'host': 'demo.example', 'in_production': True}],
          slug='sairo-cyber/pronoteConnect') != G.CAMPUS_WIRED)
check('H13 🔴 y la plantilla del proveedor tampoco lo es',
      G.classify_portability([{'host': 'XXXX.index-education.net', 'in_production': True}],
          slug='HAL-XP/mcp-pronotes') != G.CAMPUS_WIRED)
check('H14 pero un ENT regional REAL sí lo es',
      G.classify_portability([{'host': 'psn.monlycee.net', 'in_production': True}],
          slug='thomasgreissler/pronote-mcp') == G.CAMPUS_WIRED)
check('H15 LATAM NO REGRESIONA: el campus argentino sigue siendo campus',
      G.classify_portability([{'host': 'fcefyn.aulavirtual.unc.edu.ar', 'in_production': True}],
          slug='bernoulli2005/fcefyn-mcp') == G.CAMPUS_WIRED)
check('H16 LATAM NO REGRESIONA: el MEC sigue siendo estatal',
      G.classify_portability([{'host': 'basenacionalcomum.mec.gov.br', 'in_production': True}],
          slug='dan-paiva/bncc-retrieval') == G.NATIONAL_ENDPOINT)
check('H17 LATAM NO REGRESIONA: astral.sh sigue siendo herramienta',
      G.classify_portability([{'host': 'astral.sh', 'in_production': True}],
          slug='FernandoAlmeidaPinto/enem-extractor') == G.VENDOR_TOOLING)
check('H18 plantilla vacía lanza ValueError', _raises(G.template_host, ''))
check('H19 slug vacío lanza ValueError', _raises(G.author_api_by_slug, 'a.fr', ''))

print(f'\n{ok} verdes · {fail} rojos · {ok + fail} asertos')
sys.exit(1 if fail else 0)
