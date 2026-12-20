#!/usr/bin/env python3
"""
p1104 — the seven defect classes of `p1103` (`C1`-`C7`), turned on the licence verdicts
this KB has ALREADY PUBLISHED.

`65-L1`: a channel detector punishes precision. `65-L5`: it identifies by global substring.
Neither law was ever applied to the ~1,200 verdicts sitting in this base's own tables.

Deliberately conservative: this module FLAGS, it does not ADJUDICATE. Every verdict change
in `p1104` was confirmed by hand or by served bytes, never by this file alone.
"""
import re, collections

# ---------------------------------------------------------------- SPDX identity (C2 / C5)
CONTENT_LICENCES = {'CC0-1.0', 'CC-BY-4.0', 'CC-BY-SA-4.0', 'CC-BY-NC-4.0', 'ODbL-1.0'}
SOURCE_AVAILABLE = {'BUSL-1.1', 'SSPL', 'Elastic-2.0', 'Commons-Clause'}
NULL_VERDICTS = {'NOASSERTION', 'UNKNOWN'}

def norm_spdx(tok):
    """Canonicalise a published licence token to one SPDX-ish spelling.

    `C2` says `-or-later` / `-only` are EXACT ids and must NOT be folded away: they are
    kept. What IS folded is punctuation/case, because `CC BY-SA 4.0` and `CC-BY-SA-4.0`
    are the same grant written two ways, and `p1103` had no way to see that.
    """
    t = tok.strip().strip('`*').strip()
    t = re.sub(r'\s+', '-', t)
    t = t.replace('CC-BY', 'CC-BY').replace('cc-by', 'CC-BY')
    up = t.upper()
    for canon in ('BUSL-1.1', 'AGPL-3.0', 'LGPL-3.0', 'LGPL-2.1', 'GPL-3.0', 'GPL-2.0',
                  'APACHE-2.0', 'BSD-3-CLAUSE', 'BSD-2-CLAUSE', 'MPL-2.0', 'EPL-2.0',
                  'EUPL-1.2', 'ODBL-1.0', 'CC0-1.0', 'CC-BY-SA-4.0', 'CC-BY-NC-4.0',
                  'CC-BY-4.0', 'UNLICENSE', 'WTFPL', 'ZLIB', 'ISC', 'MIT',
                  'NOASSERTION', 'UNKNOWN', 'SSPL', 'ELASTIC-2.0'):
        if up.startswith(canon):
            suffix = ''
            rest = up[len(canon):]
            if rest.startswith('-OR-LATER'):
                suffix = '-or-later'          # C2: preserved, never folded
            elif rest.startswith('-ONLY'):
                suffix = '-only'
            pretty = {'APACHE-2.0': 'Apache-2.0', 'BSD-3-CLAUSE': 'BSD-3-Clause',
                      'BSD-2-CLAUSE': 'BSD-2-Clause', 'ODBL-1.0': 'ODbL-1.0',
                      'UNLICENSE': 'Unlicense', 'ZLIB': 'Zlib',
                      'ELASTIC-2.0': 'Elastic-2.0'}.get(canon, canon)
            return pretty + suffix
    return t

# ---------------------------------------------------------------- the seven defect classes
def flags_for_cell(cell, tokens):
    """Return the set of `p1103` defect classes that this PUBLISHED cell is exposed to."""
    f = set()
    norm = [norm_spdx(t) for t in tokens]

    # C1 — shields.io writes a literal '-' as '--'. A cell quoting a badge can publish
    #      'Apache--2.0', and a substring reader sees 'Apache-'.
    if re.search(r'(?:img\.shields\.io|badge/)[^\s)]*--', cell):
        f.add('C1_BADGE_DOUBLE_DASH')

    # C2 — '-or-later' / '-only' are exact ids. A cell that drops them states a
    #      DIFFERENT licence, which is an identity error, not a grant error.
    if re.search(r'-or-later|-only', cell):
        f.add('C2_SPDX_SUFFIX_PRESENT')

    # C3 — code and data licensed separately in one cell.
    if re.search(r'\bcode\b\s*[:=]', cell, re.I) and re.search(r'\bdata\b\s*[:=]', cell, re.I):
        f.add('C3_CODE_DATA_SPLIT')

    # C3b — a differently-licensed SUBTREE declared in the cell.
    if re.search(r'[\w./-]+/\s*(?:subtree|subdirectory|folder)|legacy[_-]|/\*\*', cell, re.I):
        f.add('C3b_SUBTREE')

    # C3c — the licence token only ever appears inside a markdown link DESTINATION,
    #       so the cell never actually states a grant in prose.
    stripped = re.sub(r'\]\([^)]*\)', '', cell)
    if tokens and not re.search('|'.join(re.escape(t) for t in tokens), stripped):
        f.add('C3c_LINK_DESTINATION_ONLY')

    # C6 — a permissive token and a restrictive token in one cell: whichever a max()
    #      picked, one of them is being masked.
    PERMISSIVE = {'MIT', 'Apache-2.0', 'BSD-3-Clause', 'BSD-2-Clause', 'ISC', 'Unlicense', 'Zlib'}
    RESTRICTIVE = {'AGPL-3.0', 'GPL-3.0', 'GPL-2.0', 'LGPL-3.0', 'LGPL-2.1',
                   'EUPL-1.2', 'MPL-2.0'} | SOURCE_AVAILABLE
    ns = set(norm)
    if ns & PERMISSIVE and ns & RESTRICTIVE:
        f.add('C6_PERMISSIVE_MASKS_RESTRICTIVE')

    # C7 — the cell MENTIONS a licence inside the text of another ('GPL-2.0 ... LGPL').
    if re.search(r'\b(?:mentions?|refers? to|names?|cites?)\b', cell, re.I) and len(ns) > 1:
        f.add('C7_MENTION_NOT_GRANT')

    # NEW in p1104 — a CONTENT or DATA licence published as if it were a software grant,
    #      with nothing in the cell saying it is not software. (`66-P3`)
    if ns & CONTENT_LICENCES and not re.search(
            r'\bnot (?:a )?(?:software|code)\b|\bdata(?:base)? licence\b|\bcontent licence\b|'
            r'\bde (?:dato|contenido)\b|\bno es de software\b|\bcurricul', cell, re.I):
        f.add('P1104_CONTENT_AS_SOFTWARE')

    # NEW — a null verdict. `65-L3`: 'UNKNOWN' means OPEN IT, never 'no licence'.
    if ns & NULL_VERDICTS:
        f.add('P1104_NULL_VERDICT')

    return f

# ---------------------------------------------------------------- cross-row disagreement
def disagreements(rows):
    """Slugs whose published licence token SETS differ between rows.

    Compares SETS, not sequences: ('MIT',) and ('MIT','MIT') are the SAME verdict written
    twice, and counting them as a conflict was a defect of this pass's own first extractor.
    """
    by = collections.defaultdict(list)
    for r in rows:
        by[r['slug']].append(frozenset(norm_spdx(t) for t in r['tokens']))
    return {s: sorted(set(v), key=lambda fs: sorted(fs))
            for s, v in by.items() if len(set(v)) > 1}

def audit(rows):
    out = {'flagged': collections.defaultdict(list), 'disagree': disagreements(rows)}
    for r in rows:
        for fl in flags_for_cell(r['cell'], r['tokens']):
            out['flagged'][fl].append((r['slug'], r['file'], r['line']))
    return out

# ---------------------------------------------------------------- C8 (new in p1104)
import re as _re
_SLUG_ALL = _re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`\]|/]|$)')

def slugs_in_row(row):
    """Every repository addressed in one table row."""
    return {m.rstrip('.') for m in _SLUG_ALL.findall(row)}

def is_multi_slug(row):
    """`C8` — a row that compares SEVERAL repositories carries several licences, correctly
    paired to different repositories. A row-level reader that takes 'the first licence it
    sees' mis-attributes them, and does so PRECISELY on the rows that are most informative.
    This is `65-L1` again, one level up: the instrument punishes the richer row."""
    return len(slugs_in_row(row)) > 1

def disagreements_single_slug(rows):
    """Disagreements counted ONLY over rows that address exactly one repository."""
    return disagreements([r for r in rows if not is_multi_slug(r['row'])])
