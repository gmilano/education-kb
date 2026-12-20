#!/usr/bin/env python3
"""p1104 — gate tests. Negative controls are marked NEG and must NOT fire."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I drops it
from gate import norm_spdx, flags_for_cell, disagreements

ok = fail = 0
def assert_eq(label, got, want):
    global ok, fail
    if got == want:
        ok += 1; print(f"  🟢 {label}")
    else:
        fail += 1; print(f"  🔴 {label}\n       got : {got!r}\n       want: {want!r}")

def has(label, cell, toks, cls):
    assert_eq(label, cls in flags_for_cell(cell, toks), True)
def hasnt(label, cell, toks, cls):   # NEGATIVE CONTROL
    assert_eq("NEG " + label, cls in flags_for_cell(cell, toks), False)

print("== norm_spdx: identity folding (the C2 boundary) ==")
assert_eq("two spellings of CC BY-SA 4.0 collapse",
          norm_spdx('CC BY-SA 4.0'), norm_spdx('CC-BY-SA-4.0'))
assert_eq("CC BY-SA 4.0 -> canonical", norm_spdx('CC BY-SA 4.0'), 'CC-BY-SA-4.0')
assert_eq("backticked+bold MIT normalises", norm_spdx('`**MIT**`'), 'MIT')
assert_eq("apache lowercase", norm_spdx('apache-2.0'), 'Apache-2.0')
assert_eq("ODbL pretty form", norm_spdx('ODBL-1.0'), 'ODbL-1.0')
# C2: suffixes are EXACT ids and must survive normalisation
assert_eq("GPL-3.0-or-later KEEPS suffix", norm_spdx('GPL-3.0-or-later'), 'GPL-3.0-or-later')
assert_eq("GPL-3.0-only KEEPS suffix", norm_spdx('GPL-3.0-only'), 'GPL-3.0-only')
assert_eq("C2: -or-later != bare  (NOT folded)",
          norm_spdx('GPL-3.0-or-later') != norm_spdx('GPL-3.0'), True)
assert_eq("AGPL not swallowed by GPL", norm_spdx('AGPL-3.0'), 'AGPL-3.0')
assert_eq("LGPL not swallowed by GPL", norm_spdx('LGPL-3.0'), 'LGPL-3.0')
assert_eq("CC-BY-4.0 distinct from CC-BY-SA-4.0",
          norm_spdx('CC BY 4.0') != norm_spdx('CC BY-SA 4.0'), True)
assert_eq("BUSL recognised", norm_spdx('BUSL-1.1'), 'BUSL-1.1')

print("== C1 — shields.io double dash ==")
has("badge Apache--2.0 flagged",
    '![lic](https://img.shields.io/badge/licence-Apache--2.0-green)', ['Apache-2.0'], 'C1_BADGE_DOUBLE_DASH')
hasnt("plain Apache-2.0 cell not flagged", '**Apache-2.0** · 11,357 B', ['Apache-2.0'], 'C1_BADGE_DOUBLE_DASH')
hasnt("a markdown table separator is not a badge", 'MIT --- see note', ['MIT'], 'C1_BADGE_DOUBLE_DASH')

print("== C2 — SPDX suffix present ==")
has("-or-later flagged", '`GPL-3.0-or-later`', ['GPL-3.0'], 'C2_SPDX_SUFFIX_PRESENT')
has("-only flagged", '`GPL-3.0-only`', ['GPL-3.0'], 'C2_SPDX_SUFFIX_PRESENT')
hasnt("bare GPL-3.0 not flagged", '`GPL-3.0`', ['GPL-3.0'], 'C2_SPDX_SUFFIX_PRESENT')

print("== C3 — code/data split ==")
has("Code: MIT. Data: CC BY-SA 4.0",
    'Code: MIT. Data: CC BY-SA 4.0', ['MIT', 'CC BY-SA 4.0'], 'C3_CODE_DATA_SPLIT')
hasnt("prose mentioning data but no split", 'MIT — ships a dataset loader', ['MIT'], 'C3_CODE_DATA_SPLIT')

print("== C3b — subtree ==")
has("legacy_ subtree flagged", 'MIT, but `legacy_reference/` is GPL-2.0',
    ['MIT', 'GPL-2.0'], 'C3b_SUBTREE')
hasnt("NEG plain path is not a subtree claim", 'MIT · `main/LICENSE` · 1,078 B', ['MIT'], 'C3b_SUBTREE')

print("== C3c — link destination only ==")
has("token only in link destination",
    '[licence](https://spdx.org/licenses/MIT.html)', ['MIT'], 'C3c_LINK_DESTINATION_ONLY')
hasnt("token in prose AND a link", '**MIT** — see [file](https://x/LICENSE)', ['MIT'], 'C3c_LINK_DESTINATION_ONLY')

print("== C6 — permissive masks restrictive ==")
has("MIT + AGPL in one cell", '**MIT** core, `ee/` is **AGPL-3.0**',
    ['MIT', 'AGPL-3.0'], 'C6_PERMISSIVE_MASKS_RESTRICTIVE')
has("MIT + BUSL in one cell", 'package.json says **MIT**, file is **BUSL-1.1**',
    ['MIT', 'BUSL-1.1'], 'C6_PERMISSIVE_MASKS_RESTRICTIVE')
hasnt("NEG two permissives do not mask", '**MIT** and **Apache-2.0**',
      ['MIT', 'Apache-2.0'], 'C6_PERMISSIVE_MASKS_RESTRICTIVE')
hasnt("NEG two restrictives do not mask", '**GPL-3.0** / **AGPL-3.0**',
      ['GPL-3.0', 'AGPL-3.0'], 'C6_PERMISSIVE_MASKS_RESTRICTIVE')

print("== C7 — mention, not grant ==")
has("'mentions the LGPL' flagged", 'GPL-2.0 text that mentions the LGPL-2.1',
    ['GPL-2.0', 'LGPL-2.1'], 'C7_MENTION_NOT_GRANT')
hasnt("NEG single token cannot be a mention conflict",
      'GPL-2.0, which mentions nothing else', ['GPL-2.0'], 'C7_MENTION_NOT_GRANT')

print("== p1104 — content licence published as software ==")
has("bare CC-BY-SA-4.0 cell flagged", '**CC BY-SA 4.0**', ['CC BY-SA 4.0'], 'P1104_CONTENT_AS_SOFTWARE')
has("bare ODbL cell flagged", '`ODbL-1.0`', ['ODbL-1.0'], 'P1104_CONTENT_AS_SOFTWARE')
hasnt("NEG ODbL DECLARED as a database licence",
      '🔴 `ODbL-1.0` — a *database* licence on a curriculum graph, not software',
      ['ODbL-1.0'], 'P1104_CONTENT_AS_SOFTWARE')
hasnt("NEG CC declared as curriculum", 'CC BY 4.0 — curriculum content, not code',
      ['CC BY 4.0'], 'P1104_CONTENT_AS_SOFTWARE')
hasnt("NEG software licence never flagged as content", '**MIT**', ['MIT'], 'P1104_CONTENT_AS_SOFTWARE')

print("== p1104 — null verdict ==")
has("NOASSERTION flagged", '`NOASSERTION`', ['NOASSERTION'], 'P1104_NULL_VERDICT')
has("UNKNOWN flagged", '`UNKNOWN`', ['UNKNOWN'], 'P1104_NULL_VERDICT')
hasnt("NEG a real grant is not a null verdict", '**Apache-2.0**', ['Apache-2.0'], 'P1104_NULL_VERDICT')

print("== disagreements: SET not SEQUENCE (this pass's own first defect) ==")
same = [{'slug': 'a/b', 'tokens': ['MIT'], 'cell': '', 'file': 'f', 'line': 1},
        {'slug': 'a/b', 'tokens': ['MIT', 'MIT'], 'cell': '', 'file': 'f', 'line': 2}]
assert_eq("NEG ('MIT',) vs ('MIT','MIT') is NOT a disagreement", disagreements(same), {})
spell = [{'slug': 'c/d', 'tokens': ['CC BY-SA 4.0'], 'cell': '', 'file': 'f', 'line': 1},
         {'slug': 'c/d', 'tokens': ['CC-BY-SA-4.0'], 'cell': '', 'file': 'f', 'line': 2}]
assert_eq("NEG two SPELLINGS of one id are NOT a disagreement", disagreements(spell), {})
real = [{'slug': 'e/f', 'tokens': ['GPL-3.0'], 'cell': '', 'file': 'f', 'line': 1},
        {'slug': 'e/f', 'tokens': ['AGPL-3.0'], 'cell': '', 'file': 'f', 'line': 2}]
assert_eq("GPL-3.0 vs AGPL-3.0 IS a disagreement", len(disagreements(real)), 1)
suf = [{'slug': 'g/h', 'tokens': ['GPL-3.0'], 'cell': '', 'file': 'f', 'line': 1},
       {'slug': 'g/h', 'tokens': ['GPL-3.0-or-later'], 'cell': '', 'file': 'f', 'line': 2}]
assert_eq("C2: bare vs -or-later IS a disagreement", len(disagreements(suf)), 1)


print("== C8 — multi-slug rows (new class, p1104) ==")
from gate import is_multi_slug, slugs_in_row, disagreements_single_slug
MULTI = ('| **Moodle · Canvas · Open edX** | https://github.com/moodle/moodle · '
         'https://github.com/instructure/canvas-lms | GPL-3.0 / AGPL-3.0 |')
assert_eq("a 3-platform comparison row IS multi-slug", is_multi_slug(MULTI), True)
assert_eq("and it names 2 resolvable slugs", len(slugs_in_row(MULTI)), 2)
SINGLE = '| https://github.com/pascalhubacher/ilias-mcp | AGPL-3.0 | `server.py:36` |'
assert_eq("NEG a one-repo row is NOT multi-slug", is_multi_slug(SINGLE), False)
assert_eq("NEG the same slug twice is still ONE repo",
          is_multi_slug('[x](https://github.com/a/b) and https://github.com/a/b'), False)
multi_rows = [{'slug':'moodle/moodle','tokens':['GPL-3.0'],'cell':'','file':'f','line':1,'row':SINGLE.replace('pascalhubacher/ilias-mcp','moodle/moodle')},
              {'slug':'moodle/moodle','tokens':['GPL-3.0','AGPL-3.0'],'cell':'','file':'f','line':2,'row':MULTI}]
assert_eq("a disagreement caused ONLY by a multi-slug row disappears when C8 is applied",
          (len(disagreements(multi_rows)), len(disagreements_single_slug(multi_rows))), (1, 0))

print(f"\n=== {ok+fail} asserts · {ok} verdes · {fail} rojos ===")
sys.exit(1 if fail else 0)
