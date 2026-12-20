# -*- coding: utf-8 -*-
"""`p1096` (pase 58) — SEGUNDO INSTRUMENTO sobre las 17 filas de `G1095-1`.

NO comparte código con `p1095-portability-vs-hostcount/gate.py`: no lo importa, no
copia sus listas de sufijos y no usa su noción de «marcador académico».

EJE DISTINTO. `p1095` pregunta «¿QUÉ ES este literal?» y lo resuelve por listas de
sufijos (`.edu.`, `.gouv.fr`, `_VENDOR_SUFFIX`...) más una regla de coincidencia con
el *slug*. Este instrumento pregunta otra cosa:

    ¿QUIÉN CONTROLA el nombre DNS registrable, y CUÁNTOS CLIENTES DISTINTOS lo comparten?

El coste de portación es una función del número de clientes que comparten el nombre:
  · 1 institución          ⇒ hay que cambiarlo por cada cliente  ⇒ CAMPUS_WIRED
  · muchas instituciones   ⇒ no se toca dentro de esa jurisdicción ⇒ NATIONAL_ENDPOINT
  · el autor del repo      ⇒ se sustituye entero, no se re-apunta  ⇒ AUTHOR_API
  · ninguno                ⇒ nada que portar                      ⇒ NO_HOST

🔴 Y por eso NO reproduce `VENDOR_TOOLING`: bajo este eje una cadena de herramientas
NO es un *host* de cliente en absoluto, así que no compite por el veredicto. La clase
no existe aquí, y esa ausencia es DECLARADA, no un olvido.
"""

CAMPUS_WIRED      = 'CAMPUS_WIRED'
NATIONAL_ENDPOINT = 'NATIONAL_ENDPOINT'
AUTHOR_API        = 'AUTHOR_API'
NO_HOST           = 'NO_HOST'

# Clases de CONTROLADOR (no de sufijo).
C_INSTITUTION = 'institucion_unica'
C_STATE       = 'autoridad_publica'
C_SHARED      = 'operador_compartido'
C_AUTHOR      = 'autor_del_repo'

# ---------------------------------------------------------------------------
# Sufijos públicos MULTIETIQUETA relevantes para esta población. Se enumeran
# porque `host.split('.')[-2:]` es FALSO para `unlam.edu.ar`: daría `edu.ar`,
# que no es un dominio registrable sino un sufijo público.
_MULTI_SUFFIX = ('edu.ar', 'edu.pe', 'gov.br', 'com.br', 'edu.br',
                 'gouv.fr', 'ac.uk', 'edu.mx', 'gob.mx')


def registrable_domain(host):
    """eTLD+1. `fcefyn.aulavirtual.unc.edu.ar` -> `unc.edu.ar`."""
    if host is None or not str(host).strip():
        raise ValueError('host vacío: la ausencia no es clasificable')
    h = str(host).strip().lower().rstrip('.')
    for suf in _MULTI_SUFFIX:
        if h == suf:
            raise ValueError('el host ES un sufijo público, no un dominio: %r' % host)
        if h.endswith('.' + suf):
            etiquetas = h[: -(len(suf) + 1)].split('.')
            return etiquetas[-1] + '.' + suf
    partes = h.split('.')
    if len(partes) < 2:
        raise ValueError('host sin punto, no es un nombre registrable: %r' % host)
    return '.'.join(partes[-2:])


# ---------------------------------------------------------------------------
# TABLA DE CONTROLADORES, declarada dominio a dominio CON SU RAZÓN.
# Es auditable a mano y no se infiere de ningún sufijo: la pregunta «cuántos
# clientes comparten este nombre» no tiene respuesta sintáctica.
_CONTROLADOR = {
    # — una sola institución: el literal hay que cambiarlo por cada cliente —
    'unlam.edu.ar':    (C_INSTITUTION, 'Universidad Nacional de La Matanza (AR), una sola'),
    'unc.edu.ar':      (C_INSTITUTION, 'Universidad Nacional de Córdoba (AR), una sola'),
    'lamolina.edu.pe': (C_INSTITUTION, 'Universidad Nacional Agraria La Molina (PE), una sola'),
    'ucsp.edu.pe':     (C_INSTITUTION, 'Universidad Católica San Pablo (PE), una sola'),
    # 🔵 SIN marcador académico en el nombre y AUN ASÍ una sola institución:
    # `usm.cl` es la Universidad Técnica Federico Santa María. El eje de sufijos
    # necesita ver `.edu.`; el de controlador no.
    'usm.cl':          (C_INSTITUTION, 'Universidad Técnica Federico Santa María (CL), una sola'),
    # — autoridad pública: idéntico para todo cliente de la jurisdicción —
    'mec.gov.br':      (C_STATE, 'Ministério da Educação (BR): el mismo para todo Brasil'),
    'education.gouv.fr': (C_STATE, 'Ministère de l’Éducation nationale (FR)'),
    'data.gouv.fr':    (C_STATE, 'portal de datos abiertos del Estado francés'),
    # 🔴 `G1095-2`, declarada por su propio autor: la Géoplateforme es el IGN,
    # es decir el ESTADO francés, y no lleva `.gouv.fr`.
    'geopf.fr':        (C_STATE, 'Géoplateforme del IGN (FR): Estado, sin `.gouv.fr`'),
    # — operador compartido: muchas instituciones, un solo nombre —
    'monlycee.net':    (C_SHARED, 'ENT de toda la región Île-de-France: ~470 liceos'),
    # — API del propio autor: se sustituye entera, no se re-apunta —
    'enem.dev':        (C_AUTHOR, 'API de terceros del autor sobre el ENEM'),
    'bncc.dev':        (C_AUTHOR, 'API de terceros del autor sobre la BNCC'),
    'api-territoire.fr': (C_AUTHOR, 'API del propio autor'),
}


def controlador(host):
    """Clase de controlador del dominio registrable de `host`.
    Devuelve `(clase, razón)` o `(None, razón)` si no está declarado."""
    dom = registrable_domain(host)
    if dom in _CONTROLADOR:
        return _CONTROLADOR[dom]
    return (None, 'dominio %r NO declarado en la tabla de controladores' % dom)


def clasificar(decisivos, n_hosts, estricto=True):
    """Veredicto de portabilidad a partir de los literales DECISIVOS del snapshot.

    `estricto=True` ⇒ un dominio no declarado LEVANTA en vez de caer a NO_HOST.
    Falla RUIDOSO a propósito: `57-L1` dice que un instrumento que no puede
    alcanzar un resultado reproduce el viejo sin validarlo, y caer en silencio a
    NO_HOST es exactamente esa forma de fallo.
    """
    if decisivos is None or n_hosts is None:
        raise ValueError('medida ausente: no es clasificable')
    if int(n_hosts) < 0:
        raise ValueError('n_hosts negativo')
    if len(decisivos) == 0:
        # 🔴 Aquí vive la DEGENERACIÓN del snapshot, demostrada en el sobre:
        # `enem-extractor` (VENDOR_TOOLING) y `mcp-pronotes` (NO_HOST) tienen
        # AMBOS `decisivos=[]` y `n_hosts=1`. Indistinguibles por construcción.
        return NO_HOST
    clases = []
    for h in decisivos:
        cl, razon = controlador(h)
        if cl is None:
            if estricto:
                raise LookupError(razon)
            continue
        clases.append(cl)
    if C_INSTITUTION in clases:
        return CAMPUS_WIRED
    if C_STATE in clases or C_SHARED in clases:
        return NATIONAL_ENDPOINT
    if C_AUTHOR in clases:
        return AUTHOR_API
    return NO_HOST


def comparar(filas_snapshot):
    """Compara veredicto heredado (`p1095`) contra el de este eje, fila a fila."""
    out = []
    for f in filas_snapshot:
        mio = clasificar(f['decisivos'], f['n_hosts'])
        out.append({'slug': f['slug'], 'p1095': f['portabilidad'],
                    'p1096': mio, 'coincide': mio == f['portabilidad']})
    return out
