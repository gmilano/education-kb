#!/usr/bin/env python3
"""p1104 — extract published (slug -> licence verdict) pairs from this KB's own tables."""
import re, sys, json, collections

SPDX = (r'BUSL-1\.1|SSPL|Elastic-2\.0|PolyForm[A-Za-z-]*|Commons Clause|'
        r'AGPL-3\.0(?:-or-later|-only)?|LGPL-[23]\.[01](?:-or-later|-only)?|'
        r'GPL-3\.0(?:-or-later|-only)?|GPL-2\.0(?:-or-later|-only)?|'
        r'Apache-2\.0|MIT|BSD-3-Clause|BSD-2-Clause|MPL-2\.0|EPL-2\.0|EUPL-1\.2|'
        r'ODbL-1\.0|CC0-1\.0|CC[ -]BY[ -]SA[ -]4\.0|CC[ -]BY[ -]NC[ -]4\.0|CC[ -]BY[ -]4\.0|'
        r'Unlicense|WTFPL|Zlib|ISC|NOASSERTION|UNKNOWN')
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`\]|/]|$)')

def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def extract(path):
    rows = []
    for ln, line in enumerate(open(path, encoding='utf-8'), 1):
        if not line.lstrip().startswith('|'):
            continue
        cs = cells(line)
        if len(cs) < 2:
            continue
        # separator rows
        if all(re.fullmatch(r':?-{2,}:?', c) for c in cs if c):
            continue
        m = SLUG.search(line)
        if not m:
            continue
        slug = m.group(1).rstrip('.')
        # the licence verdict: first cell that names an SPDX id
        lic_cell = None
        for c in cs:
            if re.search(SPDX, c):
                lic_cell = c
                break
        if lic_cell is None:
            continue
        toks = re.findall(SPDX, lic_cell)
        rows.append({'file': path, 'line': ln, 'slug': slug,
                     'cell': lic_cell, 'tokens': toks, 'row': line.rstrip('\n')})
    return rows

if __name__ == '__main__':
    allrows = []
    for p in sys.argv[1:]:
        allrows += extract(p)
    byslug = collections.defaultdict(list)
    for r in allrows:
        byslug[r['slug']].append(r)
    print(f"rows with slug+licence : {len(allrows)}")
    print(f"distinct slugs         : {len(byslug)}")
    multi = {s: v for s, v in byslug.items() if len({tuple(x['tokens']) for x in v}) > 1}
    print(f"slugs whose published licence TOKENS DISAGREE across rows: {len(multi)}")
    json.dump({'rows': allrows, 'multi': sorted(multi)}, open('extracted.json', 'w'), indent=1)
    for s in sorted(multi)[:25]:
        variants = sorted({tuple(x['tokens']) for x in byslug[s]})
        print(f"  {s}: {variants}")
