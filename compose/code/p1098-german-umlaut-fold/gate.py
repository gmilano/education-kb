"""p1098 (pase 60) — Puerta del censo ALEMAN por CLASE DE TOKEN y por CANAL.

Ejes, deliberadamente separados y nunca sumados:
  1. CONTAMINACION  — la fila, ,pertenece al dominio educativo?
  2. REUTILIZABILIDAD — de las educativas, ,puede un tercero construir encima?
  3. CANAL           — ,por que via alcanza el token a la fila: slug, descripcion o ambas?

El defecto es RESTRICTIVO: una fila solo cuenta como reutilizable si esta
nombrada a mano en ADJUDICACION con evidencia en su descripcion.
"""

# --- codigos educativos -------------------------------------------------
PLATAFORMA        = "PLATAFORMA"
AGENTE            = "AGENTE"
DATOS             = "DATOS"
CLIENTE_NO_OFICIAL = "CLIENTE_NO_OFICIAL"   # nuevo en p1098: cliente de plataforma CERRADA
CURSO_MATERIAL    = "CURSO_MATERIAL"
ESCUELA_UNICA     = "ESCUELA_UNICA"
EDUCATIVOS = {PLATAFORMA, AGENTE, DATOS, CLIENTE_NO_OFICIAL, CURSO_MATERIAL, ESCUELA_UNICA}

# --- codigos de contaminacion -------------------------------------------
NOMBRE_PROPIO       = "NOMBRE_PROPIO"         # Schuler / Lehrer como APELLIDO
HOMOGRAFO_SEMANTICO = "HOMOGRAFO_SEMANTICO"   # nuevo en p1098: Pruefung = examen Y verificacion
HOMOGRAFO           = "HOMOGRAFO"             # iserv = iserve/iserver; mebis = MEB turco
PERFIL              = "PERFIL"
SPAM_PLANTILLA      = "SPAM_PLANTILLA"
CONTAMINACION = {NOMBRE_PROPIO, HOMOGRAFO_SEMANTICO, HOMOGRAFO, PERFIL, SPAM_PLANTILLA}

# solo estos codigos pueden ser reutilizables
REUTILIZABLES_POSIBLES = {PLATAFORMA, AGENTE, DATOS, CLIENTE_NO_OFICIAL}

# licencias que Globant puede construir encima sin pedir permiso
PERMISIVAS = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC",
              "CC0-1.0", "Unlicense", "0BSD"}
# copyleft: licenciado SI, permisivo NO
COPYLEFT = {"GPL-3.0", "GPL-2.0", "AGPL-3.0", "LGPL-3.0", "LGPL-2.1", "MPL-2.0",
            "EPL-2.0", "CC-BY-4.0", "CC-BY-SA-4.0"}
SIN_LICENCIA = {"NONE", "", None}
# NOASSERTION no tiene signo (62-L4 de technology): ni concede ni niega, hay que ABRIRLO
AMBIGUAS = {"NOASSERTION"}


def licenciado(lic):
    """,Hay una concesion legible por la API? NOASSERTION NO cuenta: hay que abrirlo."""
    return lic in PERMISIVAS or lic in COPYLEFT


def permisiva(lic):
    return lic in PERMISIVAS


def canal(token, slug, desc):
    """Por que via alcanza el token a la fila. Mide el CANAL, no el mundo.

    Devuelve 'SLUG', 'DESC', 'AMBOS' o 'NINGUNO'.
    """
    t = token.casefold()
    en_slug = t in slug.casefold()
    en_desc = t in (desc or "").casefold()
    if en_slug and en_desc:
        return "AMBOS"
    if en_slug:
        return "SLUG"
    if en_desc:
        return "DESC"
    return "NINGUNO"


def clasificar(fila, adjudicacion):
    """Clasifica UNA fila. Restrictivo por defecto.

    Devuelve (codigo, reutilizable, via).
    """
    slug = fila["slug"]
    if slug in adjudicacion:
        codigo, reut = adjudicacion[slug]
        via = "adjudicado"
        if reut and codigo not in REUTILIZABLES_POSIBLES:
            raise ValueError(
                "fila adjudicada como reutilizable con codigo no reutilizable: %s / %s"
                % (slug, codigo))
        return codigo, bool(reut), via
    # --- defecto restrictivo, sin adjudicar -------------------------------
    tok = fila["token"].casefold()
    # tokens que son APELLIDO aleman corriente => contaminacion onomastica
    if tok in {"schueler", "schüler", "lehrer"}:
        return NOMBRE_PROPIO, False, "defecto"
    # tokens que son homografo de producto no educativo
    if tok in {"iserv", "mebis"}:
        return HOMOGRAFO, False, "defecto"
    # Pruefung sin adjudicar: examen O verificacion, no se sabe => contaminacion
    if tok in {"pruefung", "prüfung", "pruefungen"}:
        return HOMOGRAFO_SEMANTICO, False, "defecto"
    # cualquier otro token aleman sin adjudicar: educativo pero NO reutilizable
    return ESCUELA_UNICA, False, "defecto"


def resumen_por_clase(filas, adjudicacion):
    """Agrega por clase de token. Nunca suma contaminacion con reutilizabilidad."""
    out = {}
    vistos = {}
    for f in filas:
        cl = f["clase"]
        # dedupe por (clase, slug): un repo alcanzado por dos tokens de la MISMA
        # clase cuenta una vez
        k = (cl, f["slug"])
        if k in vistos:
            continue
        vistos[k] = True
        codigo, reut, via = clasificar(f, adjudicacion)
        d = out.setdefault(cl, {"filas": 0, "educativas": 0, "contaminadas": 0,
                                "reutilizables": 0, "reutilizables_licenciadas": 0,
                                "reutilizables_permisivas": 0, "slugs_reut_lic": []})
        d["filas"] += 1
        if codigo in EDUCATIVOS:
            d["educativas"] += 1
        else:
            d["contaminadas"] += 1
        if reut:
            d["reutilizables"] += 1
            if licenciado(f["lic"]):
                d["reutilizables_licenciadas"] += 1
                d["slugs_reut_lic"].append(f["slug"])
            if permisiva(f["lic"]):
                d["reutilizables_permisivas"] += 1
    for cl, d in out.items():
        d["pct_contaminacion"] = round(100.0 * d["contaminadas"] / d["filas"], 1) if d["filas"] else 0.0
        d["cobertura_licencia_pct"] = (
            round(100.0 * d["reutilizables_licenciadas"] / d["reutilizables"], 1)
            if d["reutilizables"] else 0.0)
        d["slugs_reut_lic"].sort()
    return out


def asimetria_de_canal(filas):
    """Reparto por canal dentro de cada clase. Es la prueba del eje de PLEGADO."""
    out = {}
    for f in filas:
        cl = f["clase"]
        v = canal(f["token"], f["slug"], f.get("desc", ""))
        out.setdefault(cl, {"SLUG": 0, "DESC": 0, "AMBOS": 0, "NINGUNO": 0})[v] += 1
    return out
