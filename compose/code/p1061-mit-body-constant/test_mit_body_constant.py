"""p1061 / P1061 tests -- stdlib unittest only, no network, no dependencies.

Run from anywhere:
    python3 -m unittest discover -s compose/code/p1061-mit-body-constant -v

P241 NOTE: `p1054`'s suite is documented to be run with `python3 -I`, which strips the
script's own directory from sys.path and makes its `from mit_plus import ...` die with
ModuleNotFoundError from any other cwd.  This suite inserts its own directory explicitly,
so it passes under `-I` AND from any working directory.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import mit_body_constant as M

FIX = os.path.join(HERE, "fixtures")


def read(name):
    with open(os.path.join(FIX, name), "rb") as f:
        return f.read()


CANONICAL = ["agrinho_site", "agentic_star", "clerydata", "convive"]


class TestConstant(unittest.TestCase):
    def test_four_independent_grants_share_one_body_size(self):
        for n in CANONICAL:
            v, b, ln = M.classify(read(n + ".LICENSE"))
            self.assertEqual(b, M.BODY_BYTES, n)
            self.assertEqual(ln, M.BODY_LINES, n)
            self.assertEqual(v, M.VERDICT_CANONICAL, n)

    def test_total_sizes_genuinely_differ(self):
        """The point of the instrument: totals vary, the body does not."""
        totals = {len(read(n + ".LICENSE")) for n in CANONICAL}
        self.assertEqual(totals, {1061, 1068, 1073, 1079})

    def test_body_size_is_total_minus_copyright_line(self):
        for n in CANONICAL:
            d = read(n + ".LICENSE")
            self.assertEqual(M.body_size(d), len(d) - len(M.copyright_line(d).encode("utf-8")))


class TestDeviation(unittest.TestCase):
    def test_safespace_deficit_is_exactly_the_missing_final_newline(self):
        d = read("safespace.LICENSE")
        v, b, ln = M.classify(d)
        self.assertEqual((v, b, ln), (M.VERDICT_NO_FINAL_LF, 1036, 21))
        self.assertFalse(d.endswith(b"\n"))
        # the deficit vanishes once the absent newline is restored
        self.assertEqual(M.body_size(d + b"\n"), M.BODY_BYTES)

    def test_wc_l_would_tell_the_wrong_story(self):
        """wc -l counts newlines: 20 for a 21-line file with no trailing LF."""
        d = read("safespace.LICENSE")
        self.assertEqual(d.count(b"\n"), 20)
        self.assertEqual(len(d.decode().splitlines(True)), 21)

    def test_deviation_still_carries_the_mit_grant_text(self):
        self.assertIn(b"without restriction", read("safespace.LICENSE"))


class TestP1054Regression(unittest.TestCase):
    def test_band_under_fires_on_a_genuine_mit_grant(self):
        """agrinho_site is 1,061 B -- ONE byte below P1054's floor -- and is real MIT."""
        d = read("agrinho_site.LICENSE")
        self.assertEqual(len(d), 1061)
        self.assertTrue(M.p1054_band_would_flag(1061))
        self.assertEqual(M.classify(d)[0], M.VERDICT_CANONICAL)

    def test_long_holder_name_does_not_move_the_body(self):
        """Convive's holder is the longest measured; the band's stated over-fire case."""
        d = read("convive.LICENSE")
        self.assertIn("Alberto", M.copyright_line(d))
        self.assertEqual(M.body_size(d), M.BODY_BYTES)


class TestNegativeControls(unittest.TestCase):
    def test_apache_text_is_not_mit_shaped(self):
        self.assertEqual(M.classify(b"Apache License\nVersion 2.0\n")[0], M.VERDICT_NOT_MIT)

    def test_mit_body_without_copyright_line_is_rejected(self):
        self.assertEqual(
            M.classify(b"MIT License\n\nPermission is hereby granted, free of charge\n")[0],
            M.VERDICT_NOT_MIT)

    def test_empty_file(self):
        self.assertEqual(M.classify(b"")[0], M.VERDICT_NOT_MIT)


if __name__ == "__main__":
    unittest.main()
