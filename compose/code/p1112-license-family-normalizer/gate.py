"""Puerta de familia de licencias — p1112 (pase 74).

Uso:  python3 -I gate.py fixtures/
Falla con codigo != 0 si una invariante medida en este pase deja de cumplirse.
"""
import json
import os
import unicodedata
import sys

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from normalize import collapse, file_digest, identity, url_scheme_census

# (fichero, slug, version declarada, digest de FICHERO medido 2026-12-20)
CORPUS = [
    ("frappe__license.txt", "frappe/lms", "AGPL-3.0", "db1a87ba81e8"),
    ("instructure_canvas-lms__LICENSE", "instructure/canvas-lms", "AGPL-3.0", "57c8ff33c9c0"),
    ("openedx_edx-platform__LICENSE", "openedx/edx-platform", "AGPL-3.0+excepcion", "e12d78569742"),
    ("moodle__COPYING.txt", "moodle/moodle", "GPL-3.0", "8ceb4b9ee5ad"),
    ("chamilo_chamilo-lms__LICENSE", "chamilo/chamilo-lms", "GPL-3.0", "8ceb4b9ee5ad"),
    ("portabilis_i-diario__LICENSE", "portabilis/i-diario", "AGPL-3.0 (pt-BR)", "fe85f94658bf"),
    ("portabilis_i-educar__LICENSE", "portabilis/i-educar", "GPL-2.0", "8177f9751321"),
    ("oec__LICENSE", "openeducat/openeducat_erp", "LGPL-3.0", "528f84036800"),
]


def load(d):
    out = {}
    for name, slug, declared, digest in CORPUS:
        p = os.path.join(d, name)
        with open(p, encoding="utf-8") as fh:
            text = fh.read()
        out[name] = {
            "slug": slug,
            "declared": declared,
            "expected_file_digest": digest,
            "file_digest": file_digest(p),
            "identity": identity(text),
            "raw_bytes": os.path.getsize(p),
            "urls": url_scheme_census(text),
            "text": text,
        }
    return out


def main(d):
    rows = load(d)
    fails = []

    def check(tag, cond, detail):
        print(("  OK   " if cond else "  FALLA ") + tag + " :: " + detail)
        if not cond:
            fails.append(tag)

    print("A. El fichero servido reproduce su digest publicado")
    for name, r in rows.items():
        check("A:" + r["slug"], r["file_digest"] == r["expected_file_digest"],
              r["file_digest"] + " vs " + r["expected_file_digest"])

    # NOTA DE PROCEDENCIA, CONSERVADA A PROPOSITO: la primera redaccion de este
    # bloque afirmaba "https:// = 0 en TODO el corpus" y "todos los ficheros usan
    # http://". Se midio sobre CINCO ficheros y se escribio sobre OCHO: la puerta
    # la tumbo en rojo (B1 y B2) y tenia razon. El error es de MUESTRA, el mismo
    # que esta KB le reprocha a sus pases anteriores. Se reescribe ACOTADA y se
    # anade la afirmacion FUERTE que la medida si sostiene (B3/B4).
    print("B. 73-L2: el eje URL no explica la divergencia, y donde aparece esta CONFUNDIDO con el idioma")
    english = [r for r in rows.values() if "pt-BR" not in r["declared"] and r["declared"] != "GPL-2.0"]
    check("B1", all(r["urls"]["https"] == 0 for r in english),
          "los " + str(len(english)) + " ficheros en INGLES de la familia v3 son http-only")
    check("B2", all(r["urls"]["http"] > 0 for r in english),
          "y todos traen al menos una URL http:// : " + str(sorted({r["urls"]["http"] for r in english})))
    idiario = rows["portabilis_i-diario__LICENSE"]
    check("B3", idiario["urls"]["https"] == 1 and idiario["urls"]["http"] == 0,
          "el UNICO fichero del corpus en la edicion https es la TRADUCCION al portugues "
          "=> eje URL y eje IDIOMA estan CONFUNDIDOS en el unico caso donde cualquiera aparece")
    educar = rows["portabilis_i-educar__LICENSE"]
    check("B4", educar["urls"]["http"] == 0 and educar["urls"]["https"] == 0
          and "51 Franklin Street" in collapse(educar["text"]),
          "y en GPL-2.0 el eje URL NO PUEDE existir: no lleva URL, lleva direccion postal")

    print("C. El normalizador COLAPSA el ruido tipografico")
    frappe = rows["frappe__license.txt"]
    canvas = rows["instructure_canvas-lms__LICENSE"]
    check("C1", frappe["identity"] == canvas["identity"],
          "AGPL stock con 627 B de diferencia -> mismo digest de identidad " + frappe["identity"])
    check("C2", frappe["raw_bytes"] != canvas["raw_bytes"],
          "y sus ficheros SIGUEN siendo distintos: " + str(frappe["raw_bytes"]) + " vs " + str(canvas["raw_bytes"]))
    moodle = rows["moodle__COPYING.txt"]
    chamilo = rows["chamilo_chamilo-lms__LICENSE"]
    check("C3", moodle["identity"] == chamilo["identity"],
          "GPL-3.0 en dos repos independientes -> " + moodle["identity"])

    print("D. El normalizador PRESERVA el texto anadido por el titular")
    edx = rows["openedx_edx-platform__LICENSE"]
    check("D1", edx["identity"] != canvas["identity"],
          "la excepcion de red NO se colapsa: " + edx["identity"] + " != " + canvas["identity"])
    check("D2", "is not a work based on our copyrighted work" in collapse(edx["text"]),
          "la clausula sobrevive al normalizador")
    check("D3", edx["raw_bytes"] - canvas["raw_bytes"] == 616,
          "delta de la excepcion = " + str(edx["raw_bytes"] - canvas["raw_bytes"]) + " B")

    print("E. El idioma es un eje que el normalizador NO debe colapsar")
    idi = rows["portabilis_i-diario__LICENSE"]
    check("E1", idi["identity"] not in {canvas["identity"], edx["identity"]},
          "la AGPL en portugues tiene identidad propia: " + idi["identity"])
    # La primera redaccion de E2 quito a mano solo dos acentos ("Ç", "Á") y dejo
    # la "Ú" de "PUBLICA": fallo en rojo por un defecto DEL ASERTO, no del mundo.
    # Se conserva la nota porque el caso es justo el que la puerta debe cazar.
    def _sin_acentos(t):
        return "".join(c for c in unicodedata.normalize("NFD", t)
                       if unicodedata.category(c) != "Mn").upper()
    check("E2", "LICENCA PUBLICA GERAL AFFERO GNU" in _sin_acentos(collapse(idi["text"])),
          "y se reconoce por su propio encabezado, normalizando acentos con unicodedata")

    print("F. OpenEduCat: la concesion es LGPL-3.0 LEIDA, y su fichero MIENTE sobre su contenido")
    oec = rows["oec__LICENSE"]
    check("F1", "GNU LESSER GENERAL PUBLIC LICENSE" in collapse(oec["text"]),
          "declara LGPL-3.0 en el texto servido")
    check("F2", "the text of the GPL is included at the bottom as well" in collapse(oec["text"]),
          "y PROMETE incluir el texto de la GPL")
    check("F3", "GNU GENERAL PUBLIC LICENSE" not in collapse(oec["text"]),
          "pero NO lo incluye: la promesa es falsa y la concesion queda incompleta")

    print("G. GPL-2.0 no se confunde con GPL-3.0 por tamano")
    edu = rows["portabilis_i-educar__LICENSE"]
    check("G1", edu["identity"] != moodle["identity"], "GPL-2.0 != GPL-3.0")
    check("G2", edu["raw_bytes"] < 20000, "y su tamano la delata: " + str(edu["raw_bytes"]) + " B")

    snap = {
        k: {kk: vv for kk, vv in v.items() if kk != "text"} for k, v in rows.items()
    }
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "snapshot.json"), "w") as fh:
        json.dump(snap, fh, indent=2, sort_keys=True)
        fh.write("\n")

    print("\nRESULTADO: " + (("FALLAN " + str(len(fails)) + ": " + ", ".join(fails)) if fails else "TODAS LAS ASERCIONES EN VERDE"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "fixtures"))
