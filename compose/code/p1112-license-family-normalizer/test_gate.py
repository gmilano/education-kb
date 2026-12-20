"""Pruebas del NORMALIZADOR, no del corpus — p1112 (pase 74).

Obligacion heredada de esta KB: una puerta que solo se ejecuta sobre el material
que la motivo no esta comprobada, esta ILUSTRADA. Estas pruebas atacan al
normalizador con casos construidos, incluidos los que DEBEN fallar.

Uso:  python3 -I test_gate.py
"""
import sys

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from normalize import collapse, identity, url_scheme_census

CASES = []


def case(name, fn):
    CASES.append((name, fn))


# --- lo que el normalizador DEBE colapsar -----------------------------------
case("sangria inicial se colapsa",
     lambda: identity("    GNU AFFERO\n  texto") == identity("GNU AFFERO\ntexto"))
case("reajuste de linea se colapsa",
     lambda: identity("published\nby the Free") == identity("published by\nthe Free"))
case("salto de linea terminal se colapsa",
     lambda: identity("texto de licencia\n") == identity("texto de licencia"))
case("CRLF se colapsa a LF",
     lambda: identity("linea uno\r\nlinea dos") == identity("linea uno\nlinea dos"))
case("tabulador y espacio son equivalentes",
     lambda: identity("a\tb") == identity("a b"))
case("lineas en blanco repetidas se colapsan",
     lambda: identity("a\n\n\n\nb") == identity("a\nb"))

# --- lo que el normalizador NO DEBE colapsar (si colapsa, es un FALSO VERDE) --
case("RED: texto anadido por el titular NO se colapsa",
     lambda: identity("licencia") != identity("licencia mas excepcion de red"))
case("RED: una palabra distinta NO se colapsa",
     lambda: identity("version 3 of the License") != identity("version 2 of the License"))
case("RED: traduccion NO se colapsa",
     lambda: identity("GNU AFFERO GENERAL PUBLIC LICENSE")
             != identity("LICENCA PUBLICA GERAL AFFERO GNU"))
case("RED: quitar una clausula NO se colapsa",
     lambda: identity("sin restriccion incluyendo sin limitacion") != identity("sin restriccion"))

# --- el instrumento que refuta 73-L2 ----------------------------------------
case("el censo de esquemas distingue http de https",
     lambda: url_scheme_census("ved http://fsf.org/ y http://gnu.org/")
             == {"http": 2, "https": 0})
case("y no confunde https con http",
     lambda: url_scheme_census("https://fsf.org/") == {"http": 0, "https": 1})
case("RED: un cambio de esquema SI cambia la identidad",
     lambda: identity("http://fsf.org/") != identity("https://fsf.org/"))

# --- propiedades basicas -----------------------------------------------------
case("el digest es estable entre llamadas",
     lambda: identity("mismo texto") == identity("mismo texto"))
case("collapse no deja espacio en los extremos",
     lambda: collapse("   a b   ") == "a b")
case("el digest tiene 12 hex",
     lambda: len(identity("x")) == 12 and all(c in "0123456789abcdef" for c in identity("x")))


def main():
    fails = []
    for name, fn in CASES:
        try:
            ok = bool(fn())
        except Exception as exc:  # noqa: BLE001
            ok = False
            name += " [EXCEPCION: " + repr(exc) + "]"
        print(("  OK   " if ok else "  FALLA ") + name)
        if not ok:
            fails.append(name)
    print("\n" + str(len(CASES) - len(fails)) + "/" + str(len(CASES)) + " pruebas en verde")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
