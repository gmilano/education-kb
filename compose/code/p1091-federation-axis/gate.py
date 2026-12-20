"""p1091 gate — the FEDERATION AXIS, and the three instrument defects it must catch.

p1090's scanner.py answered "is there a host literal / a selector / an id format?".
This pass needs a different question: WHAT DOES THE LITERAL MEAN? Three defects of the
p1090 instrument are fixed here, each pinned by a RED test in test_gate.py:

  D1  _PLACEHOLDER excluded example.(com|org|net|edu) but NOT the `.invalid` TLD nor the
      documentation host `school.edu`. On zs-andy/lms-cli that made 19/19 placeholder
      hosts read as real instance pins -> a 100% false-positive rate on that repo.
  D2  a_SELECTOR matched `from bs4 import BeautifulSoup` and every `find_all`, i.e. the
      ACT of parsing HTML, not a selector tied to a theme. On smlfg/ilias-cli it reported
      37 where 2 are genuine.
  D3  a product's own public API host (canvas.instructure.com) is not an instance pin:
      it is the SAME host for every customer, so it cannot tie a deployment to anyone.

The axis is then computed from REAL instance hosts only.
"""

import re

# ---- D1: placeholder detection, repaired -----------------------------------
_PLACEHOLDER = re.compile(
    r'localhost|127\.0\.0\.1|0\.0\.0\.0'
    r'|\.invalid(?:[/:]|$)'                 # RFC 2606 reserved TLD  <-- D1
    r'|(?:^|//|\.)school\.edu(?:[/:]|$)'    # documentation host     <-- D1
    r'|example\.(com|org|net|edu)'
    r'|your-|my-school|\{\{|\$\{|%s',
    re.I)

# hosts that belong to the PRODUCT, identical for every customer   <-- D3
_PRODUCT = re.compile(
    r'canvas\.instructure\.com|nodejs\.org|schema\.|w3\.org|github\.com'
    r'|githubusercontent|npmjs|pypi\.org|json-schema|modelcontextprotocol'
    r'|mozilla\.org|apache\.org|opensource\.org|mysignins\.microsoft\.com',
    re.I)

PLACEHOLDER, PRODUCT, REAL_INSTANCE = 'PLACEHOLDER', 'PRODUCT', 'REAL_INSTANCE'


def classify_hostpin(host):
    """A host literal is only evidence of instance-tying if it is neither a
    placeholder nor a host the product itself owns."""
    if not host or not host.strip():
        raise ValueError('empty host: absence is not classifiable')
    if _PLACEHOLDER.search(host):
        return PLACEHOLDER
    if _PRODUCT.search(host):
        return PRODUCT
    return REAL_INSTANCE


# ---- D2: a genuine selector is a THEME/PRODUCT MARKUP literal --------------
_GENERIC_PARSE = re.compile(
    r'from bs4 import|import bs4|BeautifulSoup\(|soup\.find|find_all|cheerio|\.select_one\(')
_MARKUP_LITERAL = re.compile(r'''["'`][.#](o_|il_|Mrphs|portlet|block_|yui|region-)[A-Za-z0-9_-]+''')


def genuine_selector(text):
    """True only when the line pins specific MARKUP. The act of parsing HTML is not
    an instance particularity; every scraper does it."""
    if _MARKUP_LITERAL.search(text):
        return True
    if _GENERIC_PARSE.search(text):
        return False
    return False


# ---- the axis --------------------------------------------------------------
INSTITUTION, PLATFORM_SEEDED, PLATFORM_PURE = 'INSTITUTION', 'PLATFORM_SEEDED', 'PLATFORM_PURE'


def federation_axis(real_instance_hosts, instance_table_in_code):
    """real_instance_hosts: count of REAL (non-placeholder, non-product) host literals.
    instance_table_in_code: True when adding instance N+1 requires editing source.

    The claim this gate encodes: the axis is read off the REAL host count, and the
    cost of instance N+1 follows the axis -- NOT the number of instances served.
    """
    if real_instance_hosts < 0:
        raise ValueError('negative host count')
    if real_instance_hosts == 0:
        return PLATFORM_PURE
    if instance_table_in_code:
        return INSTITUTION
    return PLATFORM_SEEDED


def n_plus_one_cost(axis):
    return {PLATFORM_PURE: 'nothing (host is supplied at run time)',
            PLATFORM_SEEDED: 'one config entry, 0 lines of code',
            INSTITUTION: 'a source edit, and outside the institution a new package'}[axis]
