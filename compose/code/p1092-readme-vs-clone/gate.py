"""p1092 gate — can the FEDERATION AXIS be read from the README alone?

p1091 computed the axis by CLONING. Nomination #1 of p1092 asks whether the clone step
in recipe P667 is redundant: if the axis is legible in the README, the clone is waste.

This gate encodes rule R (README-only axis) next to the clone-based axis, and repairs
THREE defects of this pass's own first scanner, each pinned by a RED test below.

  D4  TRUNCATED HOST. `https?://([A-Za-z0-9._-]+)` yields `canvas.` out of
      `https://canvas.<school>.edu`, a bare `a`, and `server-` out of prose. A string
      with no dot-separated label, or ending in `.`/`-`, is not a host. Raw scan of
      boyuchengz/canvas-mcp reported 10 REAL_INSTANCE; genuine is 0.
  D5  DOCS / BADGE / INFRA HOST. img.shields.io, semver.org, keepachangelog.com,
      conventionalcommits.org, pypi.org, glama.ai, upload.wikimedia.org, railway.com
      and a vendor's marketing site (www.instructure.com) cannot tie a deployment to
      anyone. p1091's _PRODUCT list caught some; this generalises its D3 to the whole
      class instead of enumerating per repo.
  D6  GLUED HOST. `ams.korea.ac.krhttps` is two hosts concatenated across a markdown
      line break, not a host.

And it adds the mechanism this pass actually found:

  DEAD KNOB. A README may document an override (`CANVAS_BASE_URL`) that NO line of code
  reads. The override does not exist, so retargeting needs a SOURCE EDIT even though the
  prose promises a parameter. A dead knob forces instance_table_in_code = True.
"""

import re

# ---- D6: split a run of glued URLs before anything else --------------------
def split_glued(host):
    """`ams.korea.ac.krhttps` -> `ams.korea.ac.kr`. A second scheme inside the capture
    is a concatenation artefact, never part of the host."""
    return re.split(r'https?', host, maxsplit=1)[0] if re.search(r'.https?', host) else host


# ---- D4: a host needs at least one dot-separated label and a real TLD ------
_TLD = re.compile(r'^[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$')

def wellformed(host):
    h = split_glued((host or '').strip())
    if not h or h.endswith('.') or h.endswith('-') or '.' not in h:
        return False
    return bool(_TLD.match(h))


# ---- D5: hosts that are documentation, badges, packaging or vendor marketing
_DOCS_INFRA = re.compile(
    r'^(img\.shields\.io|semver\.org|keepachangelog\.com|(www\.)?conventionalcommits\.org'
    r'|pypi\.org|npmjs\.(com|org)|glama\.ai|upload\.wikimedia\.org|railway\.(com|app)'
    r'|gagarin\.cloud|(www\.)?instructure\.com|opensource\.org|(www\.)?github\.com'
    r'|raw\.githubusercontent\.com|modelcontextprotocol\.io|nodejs\.org|w3\.org'
    r'|schema\.org|json-schema\.org|mozilla\.org|apache\.org)$', re.I)

def docs_or_infra(host):
    return bool(_DOCS_INFRA.match(split_glued((host or '').strip())))


PLACEHOLDER, PRODUCT, REAL_INSTANCE, MALFORMED = (
    'PLACEHOLDER', 'PRODUCT', 'REAL_INSTANCE', 'MALFORMED')


def classify_host(host, p1091_classify):
    """Layered on p1091's classifier, which stays the AUTHORITY on placeholders and on
    a product's own API host. This adds only what p1091 could not see.

      D7  LAYER ORDER, and it is this pass's own regression, caught by the gate before
          any content file was written. The D4 repair was first applied ABOVE p1091's
          placeholder check, which silently destroyed it: `localhost` has no dot and
          `127.0.0.1` has a numeric TLD, so both came back MALFORMED instead of
          PLACEHOLDER. A repair installed at the wrong layer removes a capability the
          older instrument already had. p1091 is consulted FIRST and keeps its say.
    """
    h = split_glued((host or '').strip())
    if not h:
        raise ValueError('empty host: absence is not classifiable')
    prior = p1091_classify(h)        # D7: p1091 keeps authority over placeholders
    if prior == 'PLACEHOLDER':
        return PLACEHOLDER
    if not wellformed(h):
        return MALFORMED
    if docs_or_infra(h):
        return PRODUCT
    return prior


# ---- the DEAD KNOB ---------------------------------------------------------
def dead_knob(var, readme_text, code_texts):
    """True when the README documents `var` and no code file reads it.
    A documented override that nothing reads is not an override."""
    if not var:
        raise ValueError('no variable named')
    in_readme = var in (readme_text or '')
    in_code = any(var in (t or '') for t in code_texts)
    return in_readme and not in_code


# ---- D8: per-host override coverage ----------------------------------------
_ENV_READ = re.compile(r'os\.environ\.get|os\.getenv|process\.env|getenv\(')

def host_pinned(host, occurrence_lines):
    """A real host is PINNED when the line that DEFINES it carries no environment read.
    Fails SAFE: a host counts as pinned unless the override is visible on its own line.

      D8  PARTIAL OVERRIDE, and this pass's own second regression. The first runner used
          ONE named variable as proxy for "the host table is overridable", so
          SonAIengine/ku-portal-mcp came back PLATFORM_SEEDED: the live `KU_DEPT_URLS`
          masked SEVEN hardcoded core hosts (PORTAL_BASE, SSO_BASE, LMS_BASE,
          MYLMS_BASE, REGISTRAR_BASE, LIBRSV_BASE) that no variable governs.
          `KU_DEPT_URLS` swaps department notice boards WITHIN one university; it cannot
          point the client at a different university. An override that covers PART of
          the host set does not move the axis.
    """
    if not occurrence_lines:
        raise ValueError('no occurrence lines: absence is not classifiable')
    return not any(_ENV_READ.search(ln) for ln in occurrence_lines)


def instance_table_in_code(pinned_flags, has_dead_knob):
    """True when instance N+1 needs a SOURCE EDIT: any real host still pinned, or the
    documented override turns out to be dead."""
    return bool(any(pinned_flags) or has_dead_knob)


# ---- the two axes ----------------------------------------------------------
INSTITUTION, PLATFORM_SEEDED, PLATFORM_PURE = 'INSTITUTION', 'PLATFORM_SEEDED', 'PLATFORM_PURE'

def clone_axis(real_instance_hosts, instance_table_in_code):
    """p1091's axis, unchanged, so the two passes stay comparable."""
    if real_instance_hosts < 0:
        raise ValueError('negative host count')
    if real_instance_hosts == 0:
        return PLATFORM_PURE
    return INSTITUTION if instance_table_in_code else PLATFORM_SEEDED


def readme_axis(names_institution, real_hosts_in_readme, host_is_primary_param):
    """Rule R, sealed in compose/predicciones_p1092.md BEFORE being applied to the
    study object, and shown there to reproduce only 2 of 3 already-measured axes:
    R is blind to PLATFORM_SEEDED by construction, because seeds live in config files,
    not in prose."""
    if names_institution and not host_is_primary_param:
        return INSTITUTION
    if real_hosts_in_readme > 0:
        return PLATFORM_SEEDED
    return PLATFORM_PURE


def agree(readme, clone):
    return readme == clone
