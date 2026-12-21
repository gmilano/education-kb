"""Puerta del pase 80 (`p1118`) — censo por CONTENIDO con el VOCABULARIO DE SUN (`G1117-1`).

Lo que esta puerta establece, y por que existe cada funcion:

1. `classify_hit` — un *hit* de `grep` NO es una restriccion. El clasificador de la PRIMERA
   version de este pase probaba `^\\s*(/\\*|\\*|//|#)` sobre la linea y por eso NO veia el
   `chat.js` de `chamilo` (la restriccion que el `p1117` DEMOSTRO): esa linea esta DENTRO de un
   bloque `/* */` pero no empieza por marcador. El control F4 lo reproduce EN ROJO.
2. `is_benign_boilerplate` — el propio texto de la GPL dice «allowed only occasionally and
   noncommercially»: es un PERMISO, no una restriccion. Sin esta exclusion el censo informa
   `10` falsos positivos en `chamilo` y `0` verdaderos: INVIERTE la verdad.
3. `liveness` — `curl -sI https://github.com/{slug}` NO discrimina en esta sesion: devuelve
   `403` para repos VIVOS y para repos INEXISTENTES. El estadistico tiene CERO bits.
4. `mit_size` — la constante del `p1117`: `1.057 B + len(TITULAR)`.
"""
import re

LICENCE_PATH = re.compile(
    r'(LICEN[SC]E|COPYING|NOTICE|UNLICENSE|\.license\.txt|licen[sc]e\.(txt|html|md))', re.I)

# Texto de la PROPIA licencia libre que CONCEDE una alternativa. No es restriccion.
BENIGN = (
    re.compile(r'allowed only (occasionally and noncommercially|for noncommercial distribution)', re.I),
    re.compile(r'"licenseCCBYN', re.I),          # catalogo de licencias seleccionables de H5P
    re.compile(r'licenseCCBYNC(SA)?"\s*:', re.I),
    # Etiqueta de un SELECTOR de licencia de CONTENIDO (Moodle, Open edX): el nombre de una
    # licencia CC entre comillas, en un fichero de codigo, de idioma o de test, es una CADENA DE
    # INTERFAZ para que el AUTOR elija licencia para SU material. No concede ni restringe nada
    # sobre el codigo que el arbol embarca. Mina #388 vista por SEGUNDA vez en este pase.
    re.compile(r'Creative Commons\s*-\s*NonCommercial', re.I),
    re.compile(r'gettext\(\s*[\'"]Noncommercial[\'"]\s*\)', re.I),
    re.compile(r'\bcc-nc(-nd|-sa)?(-4\.0)?\b', re.I),
)

HEADER_LINES = 30   # region de cabecera, POR POSICION y sin exigir marcador de comentario

SUN_TERMS = ("internal use only", "for internal use", "may not be redistributed",
             "not be redistributed", "confidential and copyrighted",
             "not for redistribution", "evaluation purposes only", "personal use only")
OLD_TERMS = ("non-commercial", "noncommercial", "non commercial")


def is_benign_boilerplate(text):
    """True si la linea es texto de concesion de una licencia libre, no una restriccion."""
    return any(p.search(text) for p in BENIGN)


def classify_hit(path, lineno, text):
    """-> 'LICENCE_FILE' | 'HEADER_REGION' | 'CODE_BODY' | 'BENIGN'.

    Solo `LICENCE_FILE` y `HEADER_REGION` son CANDIDATOS a restriccion embarcada.
    `CODE_BODY` es el modismo de visibilidad de API ('this method is for internal use only'),
    que es un HOMOGRAFO del termino de licencia y NO una restriccion.
    """
    if is_benign_boilerplate(text):
        return 'BENIGN'
    if LICENCE_PATH.search(path):
        return 'LICENCE_FILE'
    if lineno <= HEADER_LINES:
        return 'HEADER_REGION'
    return 'CODE_BODY'


def classify_hit_BROKEN_marker(path, lineno, text):
    """La version ROTA del clasificador, CONSERVADA para que el control F4 la ejecute en rojo.

    Exige que la linea EMPIECE por marcador de comentario. Dentro de un bloque `/* */` las
    lineas interiores no lo llevan ⇒ se pierde la cabecera de `chat.js`.
    """
    marker = re.compile(r'^\s*(/\*|\*|//|#|<!--|;|--)')
    if LICENCE_PATH.search(path):
        return 'LICENCE_FILE'
    if lineno <= 40 and marker.search(text):
        return 'HEADER_REGION'
    return 'CODE_BODY'


def liveness(curl_head_code, ls_remote_ok):
    """Veredicto de existencia de un repo.

    El enunciado del disparo ordena `curl -sI` y dice «un 404 no es un hallazgo». En esta sesion
    `curl` NO PUEDE producir un 404 sobre `github.com`: el proxy de ambito devuelve `403`
    SIEMPRE. ⇒ el unico operador con poder discriminante es `git ls-remote`.
    """
    return 'ALIVE' if ls_remote_ok else 'DEAD'


def discriminating_power(observations):
    """observations: [(curl_code, ls_remote_ok, truth_alive), ...] -> (bits_curl, bits_lsremote).

    Devuelve cuantos de los casos separa cada operador. `0` = el operador no distingue nada.
    """
    curl_codes_alive = {c for c, _, t in observations if t}
    curl_codes_dead = {c for c, _, t in observations if not t}
    curl_separates = len(curl_codes_alive & curl_codes_dead) == 0 and bool(observations)
    ls_separates = all((r is True) == t for _, r, t in observations)
    return (1 if curl_separates else 0), (1 if ls_separates else 0)


def mit_size(holder):
    """Constante medida en el `p1117`: tamano de un `LICENSE` MIT = 1.057 B + len(TITULAR)."""
    return 1057 + len(holder)


def count_cjk(text):
    return len(re.findall(r'[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af]', text or ''))
