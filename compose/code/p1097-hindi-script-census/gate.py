"""p1097 (pase 59) — Clasificador del censo hindi por CLASE DE TOKEN.

Mide la nominación #1 de `p1096`: ¿se repite el orden `B > A` (escritura nativa por
encima de nombre de producto) que `58-P2a` midió en árabe?

CLASES DE TOKEN (declaradas en el sobre ANTES de medir):
  B = escritura nativa (devanagari)      शिक्षा, विद्यालय, छात्र, पाठशाला
  A = nombre de producto / acrónimo      diksha, swayam, epathshala, udise
  C = transliteración latina             vidyalaya, shiksha, pathshala

Dos ejes INDEPENDIENTES, y se publican por separado porque miden cosas distintas:
  (1) CONTAMINACIÓN  — ¿la fila es del dominio educativo, sí o no?
  (2) REUTILIZABILIDAD — de las educativas, ¿puede un tercero construir encima?

Un sitio web de UNA escuela es educativo y NO es reutilizable. Confundir los dos ejes
es el error que `p1095` cometió al publicar 3,5 % como contaminación medida cuando era
su cota superior.
"""

# --- Códigos de contaminación (la fila NO es del dominio educativo) ---
NOMBRE_PROPIO = "NOMBRE_PROPIO"      # `Diksha`, `Swayam` son nombres de pila indios
PERFIL = "PERFIL"                    # repo de README/config de perfil de GitHub
HOMOGRAFO = "HOMOGRAFO"              # producto ajeno que comparte el token
SPAM_PLANTILLA = "SPAM_PLANTILLA"    # descripción plantillada "soy un estudiante, ID @xx"
POLITICO = "POLITICO"                # partido/campaña que usa la palabra «educación»

# --- Códigos educativos (la fila SÍ es del dominio) ---
PLATAFORMA = "PLATAFORMA"            # software educativo reutilizable
AGENTE = "AGENTE"                    # asistente/copiloto/agente de IA educativo
DATOS = "DATOS"                      # herramienta sobre datos educativos oficiales
ESCUELA_UNICA = "ESCUELA_UNICA"      # web/app de UNA institución concreta
CURSO_MATERIAL = "CURSO_MATERIAL"    # apuntes/soluciones de UN curso
ONG_FOLLETO = "ONG_FOLLETO"          # web de fundación/ONG, no software

REUTILIZABLE = {PLATAFORMA, AGENTE, DATOS}
EDUCATIVO = REUTILIZABLE | {ESCUELA_UNICA, CURSO_MATERIAL, ONG_FOLLETO}

# Un token cuyo significado en lengua general NO es educativo contamina por construcción.
# Declarado ANTES de contar, no ajustado después.
TOKENS_NOMBRE_DE_PILA = {"diksha", "swayam"}

SIN_LICENCIA = {"NONE", "NOASSERTION", ""}


def es_perfil(slug, desc):
    """Repo de perfil: `usuario/usuario` o `usuario/usuario.github.io`, o descripción de config."""
    owner, _, name = slug.partition("/")
    n = name.lower().removesuffix(".github.io")
    if n == owner.lower():
        return True
    if "config files for my github profile" in desc.lower():
        return True
    return False


def es_spam_plantilla(desc):
    """El cúmulo de `छात्र`: 'नमस्ते, मैं एक छात्र हूं, आईडी @XX'.

    Marcador medido: la descripción contiene 'छात्र' (estudiante) Y una arroba de
    código de país/usuario, sin ninguna palabra de artefacto software.
    """
    if "छात्र" not in desc and "छात्रा" not in desc:
        return False
    return "@" in desc


def clasificar(fila, adjudicacion):
    """Devuelve (codigo, eje) para una fila. `adjudicacion` manda sobre las reglas.

    El orden importa y se declara: la adjudicación explícita primero, luego perfil,
    luego spam, luego nombre de pila, y sólo al final las reglas de dominio.
    """
    slug = fila["slug"]
    desc = fila.get("desc", "") or ""
    tok = fila["token"]

    if slug in adjudicacion:
        return adjudicacion[slug], "adjudicado"
    if es_perfil(slug, desc):
        return PERFIL, "regla"
    if es_spam_plantilla(desc):
        return SPAM_PLANTILLA, "regla"
    if tok in TOKENS_NOMBRE_DE_PILA:
        # Sin adjudicación explícita, un token que es nombre de pila se presume
        # contaminación. FALLA RESTRICTIVO a propósito: prefiere NO contar un
        # artefacto real antes que inflar el rendimiento de la clase.
        return NOMBRE_PROPIO, "presuncion_restrictiva"
    return ESCUELA_UNICA, "defecto_restrictivo"


def licenciado(fila):
    return fila.get("lic", "NONE") not in SIN_LICENCIA


def resumen_por_clase(filas, adjudicacion):
    """Cuenta, por clase de token, los artefactos EDUCATIVOS + LICENCIADOS + REUTILIZABLES.

    Ésta es la cifra que el sobre `59-P1a` predijo, y se calcula con un solo criterio.
    """
    out = {}
    for cls in ("B", "A", "C"):
        sub = [f for f in filas if f["clase"] == cls]
        cod = {f["slug"]: clasificar(f, adjudicacion)[0] for f in sub}
        educativas = [f for f in sub if cod[f["slug"]] in EDUCATIVO]
        reut = [f for f in sub if cod[f["slug"]] in REUTILIZABLE]
        reut_lic = [f for f in reut if licenciado(f)]
        out[cls] = {
            "filas": len(sub),
            "educativas": len(educativas),
            "contaminadas": len(sub) - len(educativas),
            "pct_contaminacion": round(100.0 * (len(sub) - len(educativas)) / len(sub), 1) if sub else 0.0,
            "reutilizables": len(reut),
            "reutilizables_licenciadas": len(reut_lic),
            "cobertura_licencia_pct": round(100.0 * len(reut_lic) / len(reut), 1) if reut else 0.0,
            "slugs_reut_lic": sorted(f["slug"] for f in reut_lic),
        }
    return out


# --- Defecto CAZADO en este pase y conservado a propósito ---------------------
# Mi primer instrumento de verificación por bytes comprobó la PRESENCIA de un fichero
# llamado `LICENSE` y declaró «CON licencia». `me-anurag/Deep-Learning-NPTEL` tiene un
# fichero `LICENSE` de CERO BYTES: el nombre existe y la concesión no.
# Falla PERMISIVO, que es el modo de fallo peor (misma clase que `60-F2` de `technology`).
LICENCIA_BYTES_MINIMOS = 200  # la MIT más corta medida en esta KB ronda los 1.065 B


def concede_por_bytes(nombre_fichero, n_bytes, primeras_lineas=""):
    """¿El fichero de licencia CONCEDE algo? Presencia != concesión.

    Devuelve (bool, motivo). Se verifica por BYTES y por TEXTO, nunca por nombre.
    """
    if not nombre_fichero:
        return False, "SIN_FICHERO"
    if n_bytes == 0:
        return False, "FICHERO_VACIO"          # el caso me-anurag
    if n_bytes < LICENCIA_BYTES_MINIMOS:
        return False, "DEMASIADO_CORTO"
    t = primeras_lineas.lower()
    if "noncommercial" in t or "non-commercial" in t or "by-nc" in t:
        return False, "NO_COMERCIAL"           # el caso ada-nai: CC BY-NC-ND
    if "noderivatives" in t or "nd/4.0" in t:
        return False, "SIN_DERIVADAS"
    return True, "CONCEDE"
