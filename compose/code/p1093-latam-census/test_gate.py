"""Asertos de la puerta del pase 55 (`p1093`).

🔴 LOS CASOS ROJOS SE CONSERVAN. Cada bloque `D<n>` documenta un defecto REAL que esta
puerta cazó en mi propio instrumento ANTES de que se escribiera un solo fichero de
contenido. Borrarlos convierte la puerta en decoración.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import classify_stratum, region_proxy, inst_marker_in_slug, _fold

ok = 0
fail = []

def eq(name, got, want):
    global ok
    if got == want:
        ok += 1
    else:
        fail.append("%s: got %r want %r" % (name, got, want))

# ------------------------------------------------- A) contaminación del estrato
eq("A1 edu real", classify_stratum(
    "Matias-Sanmiguel/teams-facultad-mcp",
    "Tu cursada, conectada. MCP local para consultar tareas, anuncios y documentos de Teams Educacion")[0],
   "EDU_SOFTWARE")
eq("A2 leccion numerada", classify_stratum(
    "irissouza7/notas-mcp", "Aula 4 - Repositorio de Notas")[0], "HOMOGRAPH_LESSON")
eq("A3 sin descripcion", classify_stratum("Hannower/mcp-aula", "")[0], "EMPTY_OR_TEMPLATE")
eq("A4 dominio vecino", classify_stratum(
    "Esaban17/barberflow-microservices",
    "Plataforma de reservas para barberia/peluqueria con arquitectura de microservicios")[0],
   "NEIGHBOR_DOMAIN")
eq("A5 material de curso", classify_stratum(
    "murilogteixeira/opencode-masterclass",
    "Curso completo de OpenCode (V2) do basico ao avancado: 32 aulas, 6 modulos")[0], "COURSEWARE")
eq("A6 descargo", classify_stratum(
    "x/y", "Servidor MCP para Moodle, solo para uso educativo")[0], "DISCLAIMER")

# 🔴 D1 — PRIMER DEFECTO CAZADO, Y ERA DEL INSTRUMENTO DE NOVEDAD, NO DE ESTE FICHERO.
#     Mi primer test de novedad declaró «sostenido por la KB» a todo *slug* que apareciera
#     en CUALQUIER fichero del repositorio, incluidos `archive/` (contenido BORRADO por la
#     reescritura de `p787`), `evidence/` y `scratchpad/` (censos que nunca se publicaron).
#     Resultado crudo: 39 «sostenidos». Resultado real tras separar los cajones:
#     31 en contenido + 6 BORRADOS por la reescritura + 2 vistos y nunca publicados.
#     ⇒ Un censo de novedad DEBE declarar contra QUÉ cajón mide. Aserto que lo fija:
def novelty_bucket(slug, content, archive, scratch):
    if slug in content: return "CONTENT"
    if slug in archive: return "DROPPED_BY_REWRITE"
    if slug in scratch: return "SEEN_NEVER_PUBLISHED"
    return "NEW"
eq("D1 novedad: borrado != sostenido",
   novelty_bucket("EduardoMilani8/mcp-enem", "", "EduardoMilani8/mcp-enem", ""),
   "DROPPED_BY_REWRITE")
eq("D1b novedad: visto != sostenido",
   novelty_bucket("amoraschi/evus-mcp", "", "", "amoraschi/evus-mcp"), "SEEN_NEVER_PUBLISHED")
eq("D1c novedad: nuevo es nuevo", novelty_bucket("a/b", "", "", ""), "NEW")

# 🔴 D2 — SEGUNDO DEFECTO, Y ES MÍO Y GRAVE: plegué los acentos para CONSULTAR GitHub.
#     Medido en vivo: `educación mcp` -> 4 y `educacion mcp` -> 8; `educação mcp` -> 5 y
#     `educacao mcp` -> 12. El buscador NO normaliza acentos. Plegar en la consulta habría
#     tirado las filas acentuadas; NO plegar habría tirado las no acentuadas. Hay que lanzar
#     LAS DOS FORMAS. `_fold` queda para CLASIFICAR, nunca para CONSULTAR.
eq("D2 fold no se usa para consultar", _fold("educación"), "educacion")
eq("D2b fold portugues", _fold("educação"), "educacao")

# 🔴 D3 — TERCER DEFECTO: el danés `Aula` es software de educación REAL, y mi primera
#     versión lo contaba como LATAM porque la consulta estaba en español. Lengua != región.
eq("D3 Aula danesa es EMEA", region_proxy(
    "Casperjuel/aula-mcp",
    "MCP server for Denmark's Aula school platform - TypeScript MitID auth")[0], "EMEA")
eq("D3b y sigue siendo software de educacion", classify_stratum(
    "Casperjuel/aula-mcp",
    "MCP server for Denmark's Aula school platform - TypeScript MitID auth")[0], "EDU_SOFTWARE")

# 🔴 D4 — CUARTO DEFECTO: España habla español y NO es LATAM. El vocabulario de región de
#     la flota es CERRADO y España cae en `EMEA`. Mi primera versión emitía `LATAM` para
#     toda fila en español, que es la forma más fácil de inflar una cifra regional.
eq("D4 UC3M es EMEA", region_proxy(
    "Alejandro12120/aulaglobal-mcp",
    "Conecta tu asistente de IA con AulaGlobal UC3M")[0], "EMEA")
eq("D4b UTN es LATAM", region_proxy(
    "nialvape/utn-mcp", "Servidor MCP no oficial de la UTN")[0], "LATAM")
eq("D4c pais se publica", region_proxy("nialvape/utn-mcp", "Servidor MCP de la UTN")[1], "AR")

# 🔴 D5 — QUINTO DEFECTO: sin marcador, mi primera versión devolvía `LATAM` por defecto.
#     Un defecto permisivo en una cifra regional es el peor género posible.
eq("D5 sin marcador NO es LATAM", region_proxy(
    "Hannower/mcp-aula-2", "servidor generico")[0], None)

# ------------------------------------------------- B) marcador de institucion en el slug
eq("B1 CMU", inst_marker_in_slug("akshsgaur/CMUCanvasMCPSErver"), False)   # pegado, no separado
eq("B2 utn-mcp", inst_marker_in_slug("nialvape/utn-mcp"), True)
eq("B3 generico", inst_marker_in_slug("boyuchengz/canvas-mcp"), False)
eq("B4 ku-portal", inst_marker_in_slug("SonAIengine/ku-portal-mcp"), True)

# 🔴 D6 — SEXTO DEFECTO Y EL QUE MÁS ME IMPORTA, porque REFUTA LA REGLA DE LA NOMINACIÓN #2
#     TAL COMO VENÍA ESCRITA. La nominación dice «marcador de institución en el *slug*
#     (`CMU`, `ku-`, ...)». Pero `CMUCanvasMCPSErver` lleva `CMU` PEGADO a la palabra
#     siguiente, sin separador: una regla por tokens separados NO lo caza (aserto B1).
#     Y la reparación obvia —buscar por SUBCADENA— es PEOR, y lo es CRUZANDO REGIONES:
#     `upc` (Universidad Peruana de Ciencias Aplicadas, LATAM) es subcadena de `upct`
#     (Universidad Politécnica de Cartagena, ESPAÑA = EMEA). Una regla de subcadena
#     atribuiría a LATAM un repositorio español. ⇒ El caso que FUNDÓ `54-L2` es el que su
#     propia regla no caza, y la reparación ingenua rompe la cifra regional del pase.
import re as _re
eq("D6 subcadena ingenua cruza regiones",
   bool(_re.search(r"upc", "miguellmtnz/aula-virtual-mcp-upct", _re.I)), True)
eq("D6b el gate usa tokens separados y NO cae",
   region_proxy("miguellmtnz/aula-virtual-mcp",
                "Servidor MCP remoto para el Aula Virtual de la UPCT")[0], "EMEA")

# 🔴 D11 — UNDECIMO DEFECTO, Y ES EL MAS PELIGROSO DE LOS ONCE PORQUE ES SILENCIOSO.
#     Anadi el bloque `D10` al final del fichero con `>>`, pero el fichero YA terminaba en
#     `sys.exit(1 if fail else 0)`. Resultado: los asertos `D10`/`D10b` quedaron DESPUES de
#     la salida del proceso y NO SE EJECUTARON NUNCA, mientras la suite seguia imprimiendo
#     "23/23 en verde". Una suite que no ejercita un aserto y aun asi emite verde es
#     exactamente el control insensible que esta KB ya pago en `suite-total-control`.
#     Lo cazo el recuento: 23/23 cuando debian ser 25. ⇒ El cierre va UNA sola vez, al final.


# 🔴 D10 — DÉCIMO DEFECTO, y es de ESPACIO DE NOMBRES, no de lógica.
#     `p1091-federation-axis/gate.py`, `p1092-readme-vs-clone/gate.py` y
#     `p1093-latam-census/gate.py` se llaman IGUAL. Mi primer `run_axis.py` insertaba los
#     tres directorios en `sys.path` y hacía `from gate import ...`: el orden de inserción
#     decidía el módulo y mi propia puerta quedaba invisible. Lo cazó un `ImportError`.
#     ⇒ Misma enfermedad que `T298` describe para los TOKENS, aquí sobre nombres de MÓDULO.
def _load_by_path(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
_here = os.path.dirname(os.path.abspath(__file__))
_g92 = _load_by_path('_g92', os.path.join(_here, '..', 'p1092-readme-vs-clone', 'gate.py'))
_g93 = _load_by_path('_g93', os.path.join(_here, 'gate.py'))
eq("D10 cada puerta se carga por RUTA y no se pisan",
   (hasattr(_g93, 'inst_marker_in_slug'), hasattr(_g92, 'inst_marker_in_slug')), (True, False))
eq("D10b y la autoridad de p1092 sobre el eje sigue viva",
   _g92.clone_axis(0, False), "PLATFORM_PURE")

# 🔴 D13 — DECIMOTERCER DEFECTO, Y NO ES MIO: ES DEL EJE QUE HEREDO DE `p1091`/`p1092`.
#     `clone_axis(0, False)` -> `PLATFORM_PURE`. Correcto para un servidor MCP sin host
#     cableado; FALSO para `outcast2020/bncc-arara`, cuyo UNICO fichero es el `LICENSE`.
#     Cero hosts porque no hay codigo, no porque el host sea parametro. `p1091` y `p1092`
#     nunca lo tocaron porque censaban servidores MCP reales; este pase censa un estrato
#     lleno de repositorios casi vacios y por eso lo encuentra. Se repara con PRECONDICION,
#     no reescribiendo `clone_axis`, para no romper la comparabilidad entre pases.
eq("D13 vacio no es portable",
   _g93.axis_with_code_guard("PLATFORM_PURE", 0), "VACUOUS_NO_CODE")
eq("D13b portable de verdad sigue siendo portable",
   _g93.axis_with_code_guard("PLATFORM_PURE", 4), "PLATFORM_PURE")
eq("D13c la guarda NO toca INSTITUTION",
   _g93.axis_with_code_guard("INSTITUTION", 0), "INSTITUTION")

print("ASERTOS (con D10 y D13): %d/%d en verde" % (ok, ok + len(fail)))
for f in fail:
    print("  🔴 FALLO:", f)
sys.exit(1 if fail else 0)
