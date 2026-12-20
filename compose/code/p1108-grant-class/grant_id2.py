"""`grant_id2` — el normalizador de `p1075` MAS los tres ejes de division
ESPURIA que `p1108` midio sobre 43 ficheros de concesion servidos.

NO sustituye a `p1075`: lo ENVUELVE. `p1075` sigue siendo el canal publicado
y sus huellas siguen siendo validas; esto es la capa que se le superpone,
igual que `p1075` se superpuso al canal crudo.

Los tres ejes, cada uno MEDIDO sobre un par real de esta KB:

1. `TITULO` — `The MIT License (MIT)` frente a `MIT License`.
   Par medido: `All-Hands-AI/OpenHands` (1.096 B) y
   `atulchhoda2019/generic-rules-engine` (1.068 B). Divergen en el CARACTER 0.
   El titulo de un fichero de licencia no concede nada.

2. `RUTA DE URL` — `//www.gnu.org/philosophy/why-not-lgpl.html` frente a
   `//www.gnu.org/licenses/why-not-lgpl.html`. Par medido: `moodle/moodle`
   (35.147 B) y `arrobalytics/django-ledger` (35.148 B). Las dos rutas
   apuntan al MISMO ensayo y ninguna de las dos es una clausula.
   🔴 **`p1075` normalizo el ESQUEMA de la URL (`http`->`https`) y dejo la
   RUTA abierta.** Es el mismo patron que esta KB ya se encontro en `p1066`:
   se cierra un eje y se estrena otro.

3. `MARKDOWN-IFICACION` — y aqui `p1108` se corrige A SI MISMO. El eje se
   nombro primero como *«subrayado setext»* a partir de un unico sintoma de
   30 B, y cerrarlo NO fusiono nada. Medido de verdad sobre
   `ponlawat-w/moodle-local_accessibility/LICENSE.md` (35.178 B, GPL-3.0),
   el eje tiene CUATRO sub-ejes y el dominante no era el que se nombro:
     - `## Preamble` y demas encabezados ATX (el que de hecho divergia, car 143)
     - `&ldquo;` / `&rdquo;` x41 cada una = **82 comillas** como entidad HTML
     - `&lt;` / `&gt;` x3 cada una
     - `&copy;` en la linea de titularidad
   📌 **La leccion, dicha contra mi propio arreglo: un eje nombrado desde un
   solo sintoma se arregla como sintoma. El subrayado setext era real y era
   IRRELEVANTE — pesaba 30 B de 679 de divergencia.**

4. `COMILLAS TIPOGRAFICAS` — `(the “Software”)` frente a `(the "Software")`.
   Caso medido: `All-Hands-AI/OpenHands/LICENSE`. 🔴 **Las dos formas
   normalizadas miden EXACTAMENTE 1.020 caracteres y aun asi tienen huellas
   distintas: la divergencia es de TIPOGRAFIA, no de longitud.** Es la prueba
   mas limpia de esta KB de que una longitud sin huella es infalsable y una
   huella sin normalizador es incomparable.

5. `MARCADO EN LINEA DE MARKDOWN` — `* **a)**` frente a `a)`.
   Caso medido: el mismo `LICENSE.md`, car 10.361. Vineta de lista y negrita
   sobre las letras de las condiciones del art. 5 de la GPL-3.0.

6. `COMILLA DE ACENTO GRAVE DE GNU` — el texto canonico de la FSF abre
   comilla con `` ` `` y cierra con `'`; la version Markdown usa `'` en los
   dos extremos. 4 apariciones medidas en el par GPL-3.0 `.md` / `.txt`.

7. `AUTOENLACE DE MARKDOWN` — `<//fsf.org/>` frente a `//fsf.org/`. Los
   angulos son sintaxis de Markdown para hacer la URL pinchable.

🔵 **Los ejes 6 y 7 son los ULTIMOS 4 CARACTERES de divergencia entre dos
ficheros de 34.122 y 34.126 caracteres normalizados. Se cierran igualmente,
porque una huella no distingue entre 4 caracteres y 4.000.**

⚠️ Lo que este modulo NO hace, a proposito: fusionar un ANADIDO que concede.
El rider de `openedx/edx-platform` (*«EdX Inc. wishes to state, in
clarification of the above license terms...»*) sigue separando su clase, y debe.
"""
import hashlib
import re
import sys
import unicodedata

sys.path.insert(0, "compose/code/p1075-licence-identity")
import licence_identity as L  # noqa: E402

# Eje 1 — linea de titulo
_TITLE = re.compile(
    r"^\s*(the\s+)?(gnu\s+)?(affero\s+|lesser\s+)?"
    r"(mit|bsd|apache|gnu|general\s+public|isc|mozilla\s+public)[^\n]{0,60}"
    r"licen[cs]e[^\n]{0,30}$",
    re.IGNORECASE,
)
# Eje 3 — subrayado setext (==== o ----) en una linea propia
_SETEXT = re.compile(r"^\s*[=-]{3,}\s*$")
# Eje 3b — encabezados ATX de Markdown al principio de linea
_ATX = re.compile(r"^\s{0,3}#{1,6}\s+")
# Eje 3c — entidades HTML que un fichero .md sirve en vez del caracter
_ENTITIES = {
    "&ldquo;": '"', "&rdquo;": '"', "&lsquo;": "'", "&rsquo;": "'",
    "&quot;": '"', "&apos;": "'", "&lt;": "<", "&gt;": ">",
    "&copy;": "(c)", "&nbsp;": " ", "&mdash;": "-", "&ndash;": "-",
    "&amp;": "&",   # SIEMPRE el ultimo: des-escapar antes crearia entidades
}
# Eje 4 — comillas y guiones tipograficos
_TYPO = {
    "“": '"', "”": '"', "„": '"', "″": '"',
    "‘": "'", "’": "'", "‚": "'", "′": "'",
    "–": "-", "—": "-", "−": "-", " ": " ",
}
# Eje 5 — marcado EN LINEA de Markdown
_BULLET = re.compile(r"^(\s*)[*+-]\s+")
_EMPH = re.compile(r"(\*\*|__|\*|_)(?=\S)(.+?)(?<=\S)\1")

# Ejes 6 y 7 — comilla grave de la FSF y autoenlace de Markdown
_AUTOLINK = re.compile(r"<((?:https?:)?//[^\s<>]+)>")

# Eje 2 — ruta de URL dentro de gnu.org / fsf.org (el host se conserva)
_GNU_PATH = re.compile(
    r"(//(?:www\.)?(?:gnu\.org|fsf\.org))/[^\s>)\]]*?([a-z0-9_.-]+\.html)",
    re.IGNORECASE,
)


def strip_title(text: str) -> str:
    """Quita la PRIMERA linea si es un titulo de licencia, y su subrayado."""
    lines = text.split("\n")
    for i, ln in enumerate(lines[:4]):
        if ln.strip() and _TITLE.match(ln.strip()):
            del lines[i]
            if i < len(lines) and _SETEXT.match(lines[i]):
                del lines[i]
            break
    return "\n".join(lines)


def strip_setext(text: str) -> str:
    return "\n".join(ln for ln in text.split("\n") if not _SETEXT.match(ln))


def strip_atx(text: str) -> str:
    """Quita los marcadores `#` de encabezado, conservando el texto."""
    return "\n".join(_ATX.sub("", ln) for ln in text.split("\n"))


def unescape_entities(text: str) -> str:
    """Des-escapa las entidades HTML que un `.md` sirve por el caracter.

    ⚠️ `&amp;` va EL ULTIMO: des-escaparlo primero convertiria `&amp;lt;`
    en `<` y eso si cambiaria el texto.
    """
    for ent, ch in _ENTITIES.items():
        text = text.replace(ent, ch)
    return text


def fold_typography(text: str) -> str:
    """Pliega comillas y guiones tipograficos a su forma ASCII."""
    for a, b in _TYPO.items():
        text = text.replace(a, b)
    return text


def strip_inline_markup(text: str) -> str:
    """Quita vinetas de lista y enfasis, conservando el texto que envuelven."""
    out = []
    for ln in text.split("\n"):
        ln = _BULLET.sub(r"\1", ln)
        for _ in range(3):          # anidado: `**_x_**`
            new = _EMPH.sub(r"\2", ln)
            if new == ln:
                break
            ln = new
        out.append(ln)
    return "\n".join(out)


def fold_gnu_quote(text: str) -> str:
    """`` ` `` como comilla de APERTURA de la FSF -> `'`.

    Solo cuando hay un `'` de cierre a menos de 40 caracteres: asi no se
    tocan los acentos graves que delimitan codigo.
    """
    return re.sub(r"`([^`\n']{1,40})'", r"'\1'", text)


def strip_autolinks(text: str) -> str:
    """`<//fsf.org/>` -> `//fsf.org/`, hasta PUNTO FIJO.

    🔴 El punto fijo no es adorno: el texto canonico de la GPL-3.0 YA trae la
    URL entre angulos (`see <//www.gnu.org/licenses/>`), y la version Markdown
    la envuelve OTRA VEZ como `&lt;<//www.gnu.org/licenses/>&gt;`. Tras
    des-escapar quedan DOS capas, y una sola pasada deja exactamente una.
    **Fue el ultimo defecto en pie de este modulo y pesaba 4 caracteres.**
    """
    for _ in range(5):
        new = _AUTOLINK.sub(r"\1", text)
        if new == text:
            return text
        text = new
    return text


def canon_doc_path(text: str) -> str:
    """Reduce la ruta de un ensayo de gnu.org/fsf.org a su nombre de fichero."""
    return _GNU_PATH.sub(r"\1/\2", text)


def normalise_grant2(text: str) -> str:
    t = L._strip_bom(text)
    t = strip_title(t)
    t = strip_setext(t)
    t = strip_atx(t)
    t = unescape_entities(t)
    t = fold_typography(t)
    t = strip_inline_markup(t)
    t = fold_gnu_quote(t)
    t = strip_autolinks(t)
    t = L.strip_appendix(t)
    t = L.strip_holders(t)
    t = canon_doc_path(t)
    t = unicodedata.normalize("NFC", t)
    t = L._SCHEME.sub("//", t)
    return re.sub(r"\s+", " ", t).strip()


def grant_id2(text: str) -> str:
    return hashlib.sha256(
        normalise_grant2(text).encode("utf-8")).hexdigest()[:12]
