"""Pruebas de la puerta del pase 70 (`p1108`).

Prueban el NORMALIZADOR, no el *snapshot*: cada caso es un par de textos que
esta KB midio de verdad, reducido al minimo que reproduce la divergencia.
Se conservan los casos que en algun momento estuvieron EN ROJO, porque son los
que demuestran que la puerta discrimina.
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "p1075-licence-identity"))

import grant_id2 as G2        # noqa: E402
import licence_identity as L  # noqa: E402

MIT_BODY = (
    "Permission is hereby granted, free of charge, to any person obtaining a "
    "copy of this software and associated documentation files (the {q}Software{q}), "
    "to deal in the Software without restriction."
)


class EjesDePresentacion(unittest.TestCase):
    """Los siete ejes, uno a uno, con el par que los descubrio."""

    def test_eje1_titulo(self):
        a = 'The MIT License (MIT)\n\n' + MIT_BODY.format(q='"')
        b = 'MIT License\n\n' + MIT_BODY.format(q='"')
        self.assertNotEqual(L.grant_id(a), L.grant_id(b), "p1075 los separaba")
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje2_ruta_de_url(self):
        a = "please read <//www.gnu.org/philosophy/why-not-lgpl.html>."
        b = "please read <//www.gnu.org/licenses/why-not-lgpl.html>."
        self.assertNotEqual(L.grant_id(a), L.grant_id(b))
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje3_markdownificacion(self):
        a = "## Preamble\n\nThe GNU General Public License is a free license."
        b = "Preamble\n\nThe GNU General Public License is a free license."
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje3c_entidades_html(self):
        a = "the &ldquo;Software&rdquo; and &lt;fsf.org&gt;"
        b = 'the "Software" and <fsf.org>'
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje4_comillas_tipograficas(self):
        a = MIT_BODY.format(q="\u201c")  # abre y cierra con la misma, como OpenHands
        b = MIT_BODY.format(q='"')
        self.assertNotEqual(L.grant_id(a), L.grant_id(b))
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje5_marcado_en_linea(self):
        a = "conditions:\n\n* **a)** The work must carry prominent notices."
        b = "conditions:\n\na) The work must carry prominent notices."
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje6_comilla_grave_de_gnu(self):
        a = "the `Program' refers to any copyrightable work"
        b = "the 'Program' refers to any copyrightable work"
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b))

    def test_eje7_autoenlace_punto_fijo(self):
        """EL CASO QUE ESTUVO EN ROJO: dos capas de angulos, no una."""
        a = "see &lt;<http://www.gnu.org/licenses/>&gt;."
        b = "see <http://www.gnu.org/licenses/>."
        self.assertEqual(G2.grant_id2(a), G2.grant_id2(b),
                         "una sola pasada deja exactamente una capa")


class LoQueNoDebeFusionarse(unittest.TestCase):
    """La otra mitad: un normalizador que lo fusiona todo no sirve de nada."""

    def test_un_anadido_que_concede_separa(self):
        base = "Licensed under the GNU AGPL, see <//www.gnu.org/licenses/>."
        rider = base + (" EdX Inc. wishes to state, in clarification of the "
                        "above license terms, that it does not consider...")
        self.assertNotEqual(G2.grant_id2(base), G2.grant_id2(rider))

    def test_mit_y_agpl_no_colapsan(self):
        mit = MIT_BODY.format(q='"')
        agpl = "GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007"
        self.assertNotEqual(G2.grant_id2(mit), G2.grant_id2(agpl))

    def test_gpl3_y_agpl3_no_colapsan(self):
        gpl = "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007 Everyone"
        agpl = "GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007 Everyone"
        self.assertNotEqual(G2.grant_id2(gpl), G2.grant_id2(agpl))

    def test_restriccion_de_nombre_separa(self):
        """`mbulat/plutus`: MIT + restriccion de uso del NOMBRE. Es otra cosa."""
        mit = MIT_BODY.format(q='"')
        plus = mit + (" The name of the author may not be used to endorse or "
                      "promote products derived from this software.")
        self.assertNotEqual(G2.grant_id2(mit), G2.grant_id2(plus))

    def test_amp_se_desescapa_el_ultimo(self):
        """`&amp;lt;` NO debe convertirse en `<`."""
        self.assertIn("&lt;", G2.unescape_entities("a &amp;lt; b"))


class ContaminacionDelInstrumento(unittest.TestCase):
    """Mina #342, conservada como prueba para que no vuelva en silencio."""

    def test_frankenstyle_de_moodle_parece_un_slug(self):
        import re
        patron = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.()-]+$")
        self.assertTrue(patron.match("logstore_standard/loglifetime"),
                        "casa el patron: por eso hay que resolverlo, no confiar")


if __name__ == "__main__":
    unittest.main(verbosity=2)
