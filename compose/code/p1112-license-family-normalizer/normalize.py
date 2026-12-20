"""Normalizador de identidad de licencia — p1112 (pase 74), KB `education`.

Problema que resuelve: un `sha256` sobre el FICHERO servido identifica el FICHERO,
no la LICENCIA. Dos repositorios pueden servir la MISMA concesion con digests
distintos. `p1111` (`73-L2`) atribuyo toda la divergencia a la migracion
`http`->`https` de las URL de la FSF. Este pase MIDIO que en su muestra esa
migracion NO APARECE (0 ocurrencias de `https://` en 5 de 5 ficheros) y que los
ejes reales son otros TRES:

  1. ESPACIO EN BLANCO INICIAL  - `frappe/lms` sirve la AGPL-3.0 sin la sangria
     canonica de la FSF: 627 B menos, texto identico.
  2. REAJUSTE DE LINEA (reflow)  - el apendice «How to Apply» parte los mismos
     renglones en puntos distintos.
  3. IDIOMA                      - `portabilis/i-diario` sirve la AGPL-3.0
     TRADUCIDA AL PORTUGUES. Ningun normalizador de espacios la colapsa, y NO
     DEBE colapsarla: una traduccion de la FSF no es oficial.

Lo que el normalizador debe y NO debe hacer: colapsar el ruido tipografico y
PRESERVAR el texto anadido por el titular (la excepcion de red de edX Inc.).
"""
import hashlib
import re

_WS = re.compile(r"\s+")


def collapse(text: str) -> str:
    """Colapsa todo el espacio en blanco a un unico separador.

    Neutraliza a la vez la sangria (eje 1) y el reajuste de linea (eje 2), que
    son los dos ejes tipograficos medidos. NO toca el contenido textual, asi que
    la excepcion de red sigue cambiando el digest, que es lo que se quiere.
    """
    return _WS.sub(" ", text).strip()


def identity(text: str) -> str:
    """Digest de 12 hex de la IDENTIDAD de la licencia (no del fichero)."""
    return hashlib.sha256(collapse(text).encode("utf-8")).hexdigest()[:12]


def file_digest(path: str) -> str:
    """Digest del FICHERO tal y como se sirve, en bytes. Se publica junto al de
    identidad para que ambos sean auditables por separado."""
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:12]


def url_scheme_census(text: str) -> dict:
    """Cuenta esquemas de URL. Es el instrumento que REFUTA `73-L2`: si la causa
    fuera la migracion `http`->`https`, los ficheros divergentes tendrian
    recuentos distintos de `https://`."""
    return {
        "http": len(re.findall(r"http://", text)),
        "https": len(re.findall(r"https://", text)),
    }
