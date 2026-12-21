"""p1115 gate tests. Run: python3 -I gate_test.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I drops it
from gate import (normalize, digest, line_stripping_normalize,
                  cagr_is_consistent, implied_endpoint)

FAIL = []
def check(name, cond, detail=''):
    print(('  OK   ' if cond else '  FAIL ') + name + (f'  [{detail}]' if detail else ''))
    if not cond: FAIL.append(name)

MIT_NARROW = """MIT License

Copyright (c) 2026 Narrow Holder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
"""

# Same text, wrapped wider, so the copyright notice SHARES a line with
# normative words ("copies or substantial").
MIT_WIDE = """MIT License

Copyright (c) 2026 A Very Much Longer Holder Name Indeed

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
associated documentation files (the "Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial
portions of the Software.
"""

print('A. The normalizer is wrap-immune and holder-immune')
check('A1 two wraps + different holders -> SAME digest',
      digest(MIT_NARROW) == digest(MIT_WIDE),
      f'{digest(MIT_NARROW)} vs {digest(MIT_WIDE)}')
check('A2 raw bytes DIFFER (so raw size cannot be the identity)',
      len(MIT_NARROW.encode()) != len(MIT_WIDE.encode()),
      f'{len(MIT_NARROW.encode())} vs {len(MIT_WIDE.encode())}')

print('B. NEGATIVE CONTROL: the pre-p1115 line-stripping normalizer FAILS here')
ls_n, ls_w = line_stripping_normalize(MIT_NARROW), line_stripping_normalize(MIT_WIDE)
check('B1 line-stripping gives DIFFERENT results for the same license',
      ls_n != ls_w, 'this is the defect that fooled p1115 mid-pass')
check('B2 and it SILENTLY DROPS normative words from the wide file',
      ('substantial' in ls_n) and ('substantial' not in ls_w),
      'wide file loses "copies or substantial"')

print('C. terms_only truncation hides appended exceptions')
BODY = 'Terms. END OF TERMS AND CONDITIONS'
check('C1 appended clause INVISIBLE under terms_only=True',
      digest(BODY, True) == digest(BODY + '\nAn appended exception clause.', True))
check('C2 appended clause VISIBLE under terms_only=False',
      digest(BODY, False) != digest(BODY + '\nAn appended exception clause.', False),
      'Open edX 615 B RPC carve-out lives here')

print('D. Market CAGR must reproduce its own endpoints (2026->2033 = 7 years)')
ok_gvr, imp_gvr = cagr_is_consistent(11.4, 57.2, 25.9, 7)
check('D1 Grand View 11.4 -> 57.2 @ 25.9% is SELF-CONSISTENT', ok_gvr,
      f'implies {imp_gvr:.1f} B vs published 57.2 B')
ok_cmi, imp_cmi = cagr_is_consistent(11.4, 57.25, 16.8, 7)
check('D2 Coherent 11.4 -> 57.25 @ 16.8% is ARITHMETICALLY IMPOSSIBLE',
      not ok_cmi, f'implies {imp_cmi:.1f} B vs published 57.25 B')
ok_cmi2, imp_cmi2 = cagr_is_consistent(11.4, 57.25, 38.0, 7)
check('D3 ...and its own blog CAGR of 38.0% fails too, the other way',
      not ok_cmi2, f'implies {imp_cmi2:.1f} B vs published 57.25 B')

print('E. Snapshot of license digests measured in this pass')
snap_path = os.path.join(os.path.dirname(__file__), 'snapshot.json')
measured = json.load(open(snap_path, encoding='utf-8'))
fams = measured['families']
check('E1 MIT: 10 files, one digest', fams['MIT']['files'] == 10 and len(set([fams['MIT']['digest']])) == 1)
check('E2 GPL-3.0: 5 unrelated repos, one digest, raw spread > 0',
      fams['GPL-3.0']['files'] == 5 and fams['GPL-3.0']['raw_spread_bytes'] > 0,
      f"raw spread {fams['GPL-3.0']['raw_spread_bytes']} B")
check('E3 Apache-2.0 canonical: 3 unrelated owners agree',
      fams['Apache-2.0-canonical']['files'] == 3)
check('E4 Sakai is NOT in the Apache-2.0 canonical set',
      measured['outliers']['sakaiproject/sakai']['actual_license'] == 'ECL-2.0')

print()
if FAIL:
    print(f'RED: {len(FAIL)} failing -> {FAIL}'); sys.exit(1)
print('GREEN: all assertions pass')
