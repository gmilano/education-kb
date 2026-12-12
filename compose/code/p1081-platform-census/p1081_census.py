"""p1081 — Censo de control de retención del registro del art. 12, 15 plataformas.

Codifica el censo medido en el pase 43 (`p1081`) y las dos puertas que el
estudio necesita antes de prometer conformidad:

  * `unidad_segura()`  — el `§192`: seis meses naturales son 181..184 dias, asi
    que un ajuste EN DIAS sólo cumple el art. 26(6) si vale >= 184.
  * `veredicto()`      — dado (plataforma), responde si el deber del art. 26(6)
    es satisfacible POR CONFIGURACIÓN, y si no, por qué no.
  * `licencia_declarada_vs_fichero()` — la discrepancia entre el campo de la API
    de GitHub y los bytes del fichero, medida repo a repo.

Sin red, sin credenciales, sólo biblioteca estándar.
"""

FLOOR_SAFE_DAYS = 184          # seis meses naturales, peor caso
FLOOR_NAIVE_DAYS = 180         # el valor que un administrador LEE como "seis meses"


class UnitError(Exception): pass
class ScopeError(Exception): pass
class VocabError(Exception): pass
class LicenceError(Exception): pass


REGIONES = ("North America", "EMEA", "APAC", "LATAM", "Global")


def check_region(r):
    if r not in REGIONES:
        raise VocabError("region fuera del vocabulario cerrado: %r" % (r,))
    return r


# ---------------------------------------------------------------------------
# El censo. `control` es uno de:
#   "general"  -> control del registro de actividad GENERAL (puede ser art. 12)
#   "estrecha" -> control de una clase estrecha, NO es el art. 12
#   "ninguno"  -> no existe ajuste de retención
# `unidad` es la unidad del ajuste cuando hay ajuste, o None.
# ---------------------------------------------------------------------------
CENSO = {
    # --- heredadas de p1080, no re-medidas en p1081 ---
    "Moodle":           dict(control="general",  unidad="dias",  pase="p1080", repo="moodle/moodle"),
    "OpenOLAT":         dict(control="estrecha", unidad=None,    pase="p1080", repo="OpenOLAT/OpenOLAT",
                             alcance="audit log de la API REST"),
    "Canvas":           dict(control="estrecha", unidad=None,    pase="p1080", repo="instructure/canvas-lms",
                             alcance="6 clases auditor"),
    "Chamilo":          dict(control="estrecha", unidad=None,    pase="p1080", repo="chamilo/chamilo-lms",
                             alcance="papelera de reciclaje"),
    "ILIAS":            dict(control="ninguno",  unidad=None,    pase="p1080", repo="ILIAS-eLearning/ILIAS"),
    "Open edX":         dict(control="ninguno",  unidad=None,    pase="p1080", repo="openedx/edx-platform"),
    "Sakai":            dict(control="ninguno",  unidad=None,    pase="p1080", repo="sakaiproject/sakai"),
    "Frappe LMS":       dict(control="ninguno",  unidad=None,    pase="p1080", repo="frappe/lms"),
    # --- medidas en p1081 (nominación 4 de p1080) ---
    "OpenEduCat":       dict(control="ninguno",  unidad=None,    pase="p1081", repo="openeducat/openeducat_erp"),
    "Claroline":        dict(control="ninguno",  unidad=None,    pase="p1081", repo="claroline/Claroline"),
    "RosarioSIS":       dict(control="ninguno",  unidad=None,    pase="p1081", repo="francoisjacquet/rosariosis"),
    "openSIS-Classic":  dict(control="ninguno",  unidad=None,    pase="p1081", repo="OS4ED/openSIS-Classic"),
    "Gibbon":           dict(control="estrecha", unidad=None,    pase="p1081", repo="GibbonEdu/core",
                             alcance="purga de datos personales por FECHA DE CORTE, sin plazo"),
    "Fedena":           dict(control="ninguno",  unidad=None,    pase="p1081", repo="projectfedena/fedena"),
    "Frappe framework": dict(control="general",  unidad="dias",  pase="p1081", repo="frappe/frappe"),
}


def unidad_segura(valor, unidad):
    """¿Satisface el art. 26(6) un ajuste de `valor` en `unidad`?"""
    if unidad == "meses":
        return valor >= 6
    if unidad != "dias":
        raise UnitError("unidad no soportada: %r (no se convierte, se rechaza)" % (unidad,))
    return valor >= FLOOR_SAFE_DAYS


def veredicto(plataforma):
    """Devuelve (satisfacible_por_configuracion, motivo)."""
    if plataforma not in CENSO:
        raise ScopeError("plataforma fuera del censo: %r" % (plataforma,))
    e = CENSO[plataforma]
    if e["control"] == "ninguno":
        return False, "NO EXISTE EL AJUSTE"
    if e["control"] == "estrecha":
        return False, "el control existe pero su alcance NO es el registro del art. 12: %s" % (
            e.get("alcance", "clase estrecha"),)
    return True, "ajuste del registro general, en %s — requiere >= %d %s" % (
        e["unidad"], FLOOR_SAFE_DAYS if e["unidad"] == "dias" else 6, e["unidad"])


def resumen():
    out = {"general": 0, "estrecha": 0, "ninguno": 0}
    for e in CENSO.values():
        out[e["control"]] += 1
    return out


# ---------------------------------------------------------------------------
# Licencia declarada por la API vs bytes del fichero, medido en p1081.
# ---------------------------------------------------------------------------
LICENCIAS = {
    "openeducat/openeducat_erp": dict(api="NOASSERTION", fichero="LGPL-3.0", bytes=8241,
                                      sha12="528f84036800", defecto="INCOMPLETA: el fichero dice que "
                                      "adjunta el texto de la GPL y NO lo adjunta"),
    "claroline/Claroline":       dict(api="NOASSERTION", fichero="AGPL-3.0", bytes=34616,
                                      sha12="9107f2ed4192", defecto="titulo propio de 93 B sobre texto "
                                      "canonico; cuerpo semanticamente identico"),
    "francoisjacquet/rosariosis": dict(api="GPL-2.0",    fichero="GPL-2.0", bytes=15214,
                                      sha12="d954e14e5c75", defecto=None),
    "OS4ED/openSIS-Classic":     dict(api=None,          fichero=None,     bytes=0,
                                      sha12=None, defecto="AUSENCIA REAL: 7 nombres de fichero probados"),
    "GibbonEdu/core":            dict(api="GPL-3.0",     fichero="GPL-3.0", bytes=35121,
                                      sha12="93178a43d6d3", defecto=None),
    "projectfedena/fedena":      dict(api=None,          fichero=None,     bytes=0,
                                      sha12=None, defecto="AUSENCIA REAL: 7 nombres de fichero probados"),
    "frappe/frappe":             dict(api="MIT",         fichero="MIT",    bytes=1118,
                                      sha12="bc6001a54ffc", defecto=None),
}

# Constantes de licencia fijadas por bytes en p1081.
AGPL3_CANON_BYTES = 34520
AGPL3_CANON_SHA12 = "57c8ff33c9c0"   # confirmada por DOS dueños independientes


def licencia_declarada_vs_fichero(repo):
    if repo not in LICENCIAS:
        raise LicenceError("repo no medido en p1081: %r" % (repo,))
    e = LICENCIAS[repo]
    if e["api"] == e["fichero"] and e["defecto"] is None:
        return "CONCUERDA"
    return "DISCREPA: api=%r fichero=%r (%s)" % (e["api"], e["fichero"], e["defecto"])


def discrepancias():
    return [r for r in LICENCIAS if licencia_declarada_vs_fichero(r) != "CONCUERDA"]
