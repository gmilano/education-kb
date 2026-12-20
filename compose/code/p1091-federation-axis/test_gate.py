"""RED-first tests. F1-F3 are the defects of p1090's scanner.py; they are kept
because each one actually fired on a repository measured in this pass."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (classify_hostpin, genuine_selector, federation_axis, n_plus_one_cost,
                  PLACEHOLDER, PRODUCT, REAL_INSTANCE,
                  INSTITUTION, PLATFORM_SEEDED, PLATFORM_PURE)

FAILS = []
def check(name, got, want):
    ok = got == want
    print(('  OK   ' if ok else '  FAIL ') + name + '  got=%r want=%r' % (got, want))
    if not ok: FAILS.append(name)

print('D1 — placeholder hosts that p1090 counted as REAL (zs-andy/lms-cli, 19/19):')
check('F1 school.edu is a placeholder',
      classify_hostpin('https://school.edu/'), PLACEHOLDER)
check('F2 .invalid is a placeholder',
      classify_hostpin('https://learn.example.invalid'), PLACEHOLDER)
check('F2b placeholder.invalid',
      classify_hostpin('https://placeholder.invalid'), PLACEHOLDER)
check('F2c adfs.example.invalid/adfs/ls/',
      classify_hostpin('https://adfs.example.invalid/adfs/ls/'), PLACEHOLDER)

print('D3 — the product\'s own host is not an instance pin:')
check('F3 canvas.instructure.com is PRODUCT',
      classify_hostpin('https://canvas.instructure.com/api/v1/accounts/search'), PRODUCT)
check('F3b nodejs.org is PRODUCT',
      classify_hostpin('https://nodejs.org/dist/v'), PRODUCT)

print('positive control — these ARE real instance pins:')
check('F4 ilias.hs-heilbronn.de is REAL',
      classify_hostpin('https://ilias.hs-heilbronn.de'), REAL_INSTANCE)
check('F4b frt.cvg.utn.edu.ar is REAL',
      classify_hostpin('https://frt.cvg.utn.edu.ar'), REAL_INSTANCE)

print('D2 — parsing HTML is not a selector:')
check('F5 bs4 import is NOT a selector',
      genuine_selector('from bs4 import BeautifulSoup'), False)
check('F5b find_all is NOT a selector',
      genuine_selector('rows = soup.find_all("tr")'), False)
check('F6 .il_ContainerItemTitle IS a selector',
      genuine_selector('".il_ContainerItemTitle a",'), True)
check('F6b .il_ItemAlertProperty IS a selector',
      genuine_selector('ALERT_SELECTOR = ".il_ItemAlertProperty"'), True)

print('the axis, measured this pass:')
check('zs-andy/lms-cli  -> PLATFORM_PURE',   federation_axis(0, False), PLATFORM_PURE)
check('smlfg/ilias-cli  -> PLATFORM_SEEDED', federation_axis(3, False), PLATFORM_SEEDED)
check('nialvape/utn-mcp -> INSTITUTION',     federation_axis(50, True), INSTITUTION)

print('the ORDER claim: real hosts 0 < 3 < 50 and cost rises with the axis')
order = [federation_axis(n, c) for n, c in ((0, False), (3, False), (50, True))]
check('order is PURE, SEEDED, INSTITUTION', order,
      [PLATFORM_PURE, PLATFORM_SEEDED, INSTITUTION])
check('N+1 cost of PLATFORM_PURE is nothing',
      n_plus_one_cost(PLATFORM_PURE).startswith('nothing'), True)

print('absence must not be affirmable:')
try:
    classify_hostpin('')
    check('F7 empty host raises', 'no raise', 'ValueError')
except ValueError:
    check('F7 empty host raises', 'ValueError', 'ValueError')

print()
if FAILS:
    print('RED: %d failing -> %s' % (len(FAILS), FAILS)); sys.exit(1)
print('GREEN: all %d assertions pass' % 17)
