"""Puerta del pase 55 (`p1093`) — censo LATAM en español y portugués.

Dos clasificadores INDEPENDIENTES, y la separación es el punto del pase:

  1. `classify_stratum`  — ¿es software de educación reutilizable? (contaminación del ESTRATO)
  2. `region_proxy`      — ¿de qué región es? (atribución REGIONAL, por PROXY declarado)

Se separan porque el censo en español devuelve software de educación REAL que NO es LATAM
(la plataforma escolar danesa `Aula`, y media docena de universidades españolas). Mezclar
los dos clasificadores convierte «el token está en español» en «la fila es LATAM», que es
exactamente el error que `p1050` ya midió en esta KB y que este pase vuelve a encontrar.

🔴 `55-P6` MEDIDA: `gh api users/{login}` responde HTTP 403 («sessions are bound to their
configured repositories») en 5 de 5 intentos ⇒ NO hay atribución por localización del dueño.
Todo lo que emite `region_proxy` es PROXY y se publica rotulado como tal.
"""

import re
import unicodedata

# --------------------------------------------------------------------------- utilidades

def _fold(s):
    """Minúsculas sin acentos. NO se usa para consultar GitHub: ver `D2` en el README —
    el buscador SÍ distingue acentos, así que plegar en la CONSULTA pierde filas."""
    if s is None:
        s = ""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower())
                   if unicodedata.category(c) != "Mn")


# --------------------------------------------------- 1) contaminación del ESTRATO

# (a) homografía: `aula` = «lección» en pt/es, además del `Aula` producto danés.
#     Se exige que la lección venga NUMERADA o marcada como material de curso.
_RE_LESSON = re.compile(
    r"\baula\s*\d|\baulas?\s+(?:de|do|da|sobre|final|pr[áa]tica)\b|"
    r"\bexerc[íi]cio|\batividade\s+(?:da|das)\s+aula|laborat[óo]rio\s+da\s+aula|"
    r"\bprojeto[- ]aula\b|\bteste[- ]mcp[- ]aula\b", re.I)
_RE_COURSEWARE = re.compile(
    r"\b(curso|masterclass|bootcamp|diplomado|formaç[ãa]o|formaci[óo]n|"
    r"material (?:de|da|do) (?:aula|apoio|curso)|slides?|apuntes|guion|workshop|oficina)\b", re.I)
# 🔴 `D7`: este patrón termina en PREFIJOS (`educativ`, `acad[ée]mic`). Un `\b` de cierre
# exige frontera de palabra justo después del prefijo y por tanto NO casa `educativo`.
# El aserto `A6` lo cazó en rojo. NO volver a poner `\b` al final de un patrón de prefijo.
_RE_DISCLAIMER = re.compile(
    r"\b(s[óo]lo (?:para|con) (?:uso|fines) (?:educativ|acad[ée]mic)|"
    r"apenas para fins (?:educacionais|did[áa]ticos)|"
    r"con fines (?:educativos|did[áa]cticos)|for educational purposes only)", re.I)
_RE_NEIGHBOR = re.compile(
    r"\b(jur[íi]dic|advoga|processos?\b|petiç|tribunal|oab\b|psican[áa]lise|"
    r"barbear|peluquer|fatura|boleta|factura electr|finanç|finanzas|"
    r"banco\b|crm\b|whatsapp|fortinet|cisco|eletromagn|electromagn|openems|"
    r"microprocessador|modelagem 3d|b-rep|recursos humanos|gest[ãa]o de pessoas|"
    r"g[ée]stion de personas|rh\b|telco|saturation)\b", re.I)

# Señales POSITIVAS de software de educación: si aparecen, pesan contra `COURSEWARE`.
_RE_EDU_SOFTWARE = re.compile(
    r"\b(moodle|canvas|blackboard|classroom|lms\b|sis\b|siu\b|siga\b|"
    r"aula virtual|campus virtual|boletim|notas\b|calificaci|matr[íi]cul|"
    r"curr[íi]cul|bncc|enem\b|paes\b|pau\b|tutor|aprendizaj|aprendizagem|"
    r"docente|profesor|professor|alumno|aluno|estudiante|estudante|"
    r"escola|escuela|colegio|universi|facultad|faculdade|acad[êe]mic|"
    r"ensino|ense[ñn]anza|educa|"
    # 🔴 `D8`: faltaba el INGLÉS. Un censo lanzado en español devuelve descripciones en
    # inglés (la plataforma danesa `Aula` es el caso que lo cazó, aserto `D3b` en rojo):
    # el idioma de la CONSULTA no es el idioma de la DESCRIPCIÓN.
    r"school|student|teacher|learning|education|academic|campus|classroom|"
    r"curricul|gradebook|grades|exam|quiz|enroll)\b", re.I)

STRATUM_KEEP = "EDU_SOFTWARE"
STRATUM_DISCARD = ("HOMOGRAPH_LESSON", "COURSEWARE", "DISCLAIMER",
                   "NEIGHBOR_DOMAIN", "EMPTY_OR_TEMPLATE")


def classify_stratum(slug, desc):
    """Devuelve (veredicto, motivo). Las 5 clases de descarte se fijaron EN EL SOBRE,
    antes de mirar una sola fila."""
    d = desc or ""
    text = _fold(slug + " " + d)

    # (e) vacío o plantilla: sin descripción no hay nada que juzgar.
    if not d.strip():
        return "EMPTY_OR_TEMPLATE", "sin descripcion"

    # (b) cláusula de descargo — se mira ANTES que el dominio vecino, porque la
    #     cláusula aparece EN repositorios de dominio vecino y el motivo útil es la cláusula.
    if _RE_DISCLAIMER.search(d):
        return "DISCLAIMER", "clausula de descargo educativa"

    pos = bool(_RE_EDU_SOFTWARE.search(text))

    # (a) homografía `aula` = lección numerada.
    if _RE_LESSON.search(d):
        return "HOMOGRAPH_LESSON", "aula = leccion, no aula = sala"

    # (d) material de curso. Una señal positiva de software NO lo salva si lo que
    #     se publica es el material; se exige que NO sea material explícito.
    if _RE_COURSEWARE.search(d) and not re.search(
            r"\b(servidor|server|plataforma|platform|api\b|cli\b|conector|connector|"
            r"sistema|dataset|dados abertos|datos abiertos|benchmark)\b", d, re.I):
        return "COURSEWARE", "material de curso, no software"

    # (c) dominio vecino.
    if _RE_NEIGHBOR.search(text) and not pos:
        return "NEIGHBOR_DOMAIN", "dominio vecino"
    if _RE_NEIGHBOR.search(text) and pos:
        # ambos: decide la señal más específica del dominio vecino en la DESCRIPCIÓN.
        if _RE_NEIGHBOR.search(d) and not _RE_EDU_SOFTWARE.search(d):
            return "NEIGHBOR_DOMAIN", "dominio vecino domina la descripcion"

    if not pos:
        return "NEIGHBOR_DOMAIN", "sin senal de educacion"

    return STRATUM_KEEP, "software de educacion"


# --------------------------------------------------- 2) atribución REGIONAL por PROXY

# Mapa INSTITUCIÓN/MARCADOR -> país. Se escribe explícito, repo a repo, porque la
# alternativa (inferir del idioma) es justo el error que este pase mide.
_COUNTRY = [
    # --- LATAM
    (r"\butn\b|unlam|fcefyn|\bunc\b|siglo\s*21|altillo|argentin|\buba\b|universidades argentinas", "AR"),
    (r"bncc|enem\b|fatec|paula souza|\bsiga\b|datajud|\bstj\b|brasil|brazil", "BR"),
    (r"\bpaes\b|\busm\b|\bsii\b|chile|utfsm", "CL"),
    (r"\bunal\b|cesmag|universidad de los andes|uniandes|colombia", "CO"),
    (r"espol|utmach|ecuador", "EC"),
    (r"\bunam\b|tuaulavirtual|m[ée]xico|mexico", "MX"),
    (r"ucsp|unalm|universidad del pacifico|universidad pacifico|\bunac\b|peru|per[úu]", "PE"),
    (r"\buvg\b|universidad del valle de guatemala|guatemala", "GT"),
    # --- EMEA
    (r"\baula\b.*(denmark|danish|danmark|mitid)|(denmark|danish|danmark|mitid).*\baula\b|"
     r"boligsiden|\bdba\b|motorregister", "DK"),
    (r"uc3m|\bupct\b|\buji\b|universidad de sevilla|universidad de extremadura|cvuex|"
     r"aulaglobal|\bruct\b|\bpau\b|espa[ñn]a|spain|pa[íi]s vasco|\bupc\b|dutic", "ES"),
]
_REGION_OF = {
    "AR": "LATAM", "BR": "LATAM", "CL": "LATAM", "CO": "LATAM", "EC": "LATAM",
    "MX": "LATAM", "PE": "LATAM", "GT": "LATAM",
    "DK": "EMEA", "ES": "EMEA",
}


def region_proxy(slug, desc):
    """Devuelve (region, pais, senal). `region` pertenece al vocabulario CERRADO de la
    flota: North America | EMEA | APAC | LATAM | Global. Si nada casa -> (None, None, ...)
    y la fila se publica como NO ATRIBUIDA, nunca como LATAM por defecto."""
    text = _fold((slug or "") + " " + (desc or ""))
    for pat, country in _COUNTRY:
        m = re.search(pat, text, re.I)
        if m:
            return _REGION_OF[country], country, m.group(0).strip()
    return None, None, "sin marcador de pais"


# --------------------------------------------------- 3) marcador de institución en el SLUG
#     (nominación #2: medir `54-L2` en población)

_RE_INST_IN_SLUG = re.compile(
    r"(?:^|[-_/])(utn|unlam|unam|unal|unalm|unac|uvg|uji|uc3m|upct|upc|ucsp|usm|espol|"
    r"utmach|uvg|cesmag|cmu|ku|spbstu|fcefyn|dutic|cvuex|evus|uvg|siglo21|"
    r"fatec|unimcp)(?:[-_/]|$)", re.I)


def inst_marker_in_slug(slug):
    """True si el *slug* lleva un marcador de institución concreta. Es la regla que la
    nominación #2 manda contrastar contra el eje medido por clon."""
    name = (slug or "").split("/")[-1]
    return bool(_RE_INST_IN_SLUG.search(name))


# --------------------------------------------------- 4) 🔴 `D13`: guarda sobre el EJE heredado
#
# `clone_axis(0, False)` de `p1091`/`p1092` devuelve `PLATFORM_PURE`, y es correcto para un
# servidor MCP sin *host* cableado. Pero este pase es el PRIMERO que censa un estrato lleno
# de repositorios casi vacíos, y ahí la regla CONFUNDE DOS COSAS DISTINTAS:
# `outcast2020/bncc-arara` tiene UN fichero — y ese fichero es el `LICENSE`. Cero *hosts*
# porque no hay código, no porque el *host* sea un parámetro.
#
# NO se reescribe `clone_axis`: se le pone una PRECONDICIÓN delante, para que `p1091` y
# `p1092` sigan siendo comparables y la corrección quede atribuida a este pase.

AXIS_VACUOUS = "VACUOUS_NO_CODE"


def axis_with_code_guard(axis, n_code_files):
    """`PLATFORM_PURE` sólo significa «portable» si hay código que portar."""
    if n_code_files < 0:
        raise ValueError("negative file count")
    if axis == "PLATFORM_PURE" and n_code_files == 0:
        return AXIS_VACUOUS
    return axis
