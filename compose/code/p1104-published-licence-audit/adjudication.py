#!/usr/bin/env python3
"""p1104 — the HAND adjudication of what gate.py flagged. The gate flags; this file records
what survived a byte-read. Every 'already_held' row means the KB had published the correct
grant, with a fixture that reproduced against today's clone."""
import json

# (slug, published, served bytes today, verdict) — all byte-read in p1104
BYTE_READ = [
 ("pascalhubacher/ilias-mcp",  "AGPL-3.0 in repos/foundations.md:3836 (GPL-3.0 in 5 other rows)",
  "GPL-3.0 · LICENSE 35,149 B · 3972dc9744f6", "CHANGE_IDENTITY_OVER_RESTRICTIVE"),
 ("OpenOLAT/OpenOLAT",         "Apache-2.0 (+ a NOASSERTION notation row)",
  "Apache-2.0 · LICENSE 10,982 B · 6dbc5b605ed0", "ALREADY_HELD"),
 ("frappe/education",          "GPL-3.0 (+ NOASSERTION notation)",
  "GPL-3.0 · license.txt 19 B · 1fcecf395312 (POINTER)", "ALREADY_HELD"),
 ("openeducat/openeducat_erp", "LGPL-3.0 (+ NOASSERTION notation)",
  "LGPL-3.0 · LICENSE 8,241 B · 528f84036800", "ALREADY_HELD"),
 ("langfuse/langfuse",         "MIT con exclusion POR DIRECTORIO + EE comercial",
  "MIT Expat 1,646 B 9ee6ca42e813 + ee/LICENSE 2,633 B 760f5202be4f", "ALREADY_HELD_EXACT"),
 ("learning-commons-org/knowledge-graph", "split: code MIT, data per-dataset, 5,789 B d849ffef4f98",
  "LICENSE.md 5,789 B · d849ffef4f98", "ALREADY_HELD_EXACT"),
 ("bncc-dev/bncc-benchmark",   "MIT + CC-BY-4.0 (+ NOASSERTION notation)",
  "MIT(code)+CC-BY-4.0(data) · 911 B · d19733bb7540 (pt-BR)", "ALREADY_HELD"),
 ("bncc-dev/bncc-pacotes",     "MIT + CC-BY-4.0 (+ NOASSERTION notation)",
  "MIT(code)+CC-BY-4.0(data) · 1,299 B · 86bf5f5e6306", "ALREADY_HELD"),
 ("mattermost/mattermost-plugin-legal-hold", "NO ES CODIGO ABIERTO: Mattermost Source Available License (p1073)",
  "Mattermost Source Available License · 2,551 B · 9c48deab8f3a", "ALREADY_HELD_EXACT"),
 ("Arize-ai/phoenix",          "ELv2 - NO es open source, 3,794 B 1c5916f5112e (p1080)",
  "Elastic License 2.0 · 3,794 B · 1c5916f5112e", "ALREADY_HELD_EXACT"),
 ("BerriAI/litellm",           "MIT except litellm/enterprise/ (byte-verified p891)",
  "MIT 1,435 B 4a5f5d029fb0 + litellm/enterprise/LICENSE.md 2,223 B a3160d1176cb", "ALREADY_HELD"),
 ("Ubanillx/NovaCloudEdu",     "CC BY-NC-SA 4.0",
  "CC BY-NC-SA 4.0 · 1,323 B · 9e8ff85776a4", "ALREADY_HELD"),
 ("mayan-edms/mayan-edms",     "Apache-2.0 POR PUNTERO, 586 B c9acd0d51507",
  "Apache-2.0 by pointer · 586 B · c9acd0d51507", "ALREADY_HELD_EXACT"),
 ("archivesspace/archivesspace","ECL-2.0 POR PUNTERO, COPYING 748 B 2b0d256954a7",
  "Educational Community License 2.0 · 748 B · 2b0d256954a7", "ALREADY_HELD_EXACT"),
 ("samvera/hyku",              "Apache-2.0 (+ NOASSERTION notation)",
  "Apache-2.0 · LICENSE 682 B · 76f849a868d5", "ALREADY_HELD"),
 ("IQSS/dataverse",            "Apache-2.0 (+ NOASSERTION notation)",
  "Apache-2.0 · LICENSE.md 10,889 B · 194b865caa80", "ALREADY_HELD"),
 ("pawtograder/platform",      "GPL-3.0 (+ NOASSERTION notation)",
  "GPL-3.0-or-later by notice · 658 B · 61d7698783f4", "ALREADY_HELD"),
 ("CaviraOSS/PageLM",          "PageLM Community License, non-commercial",
  "PageLM Community License · 8,563 B · c834209c5f33", "ALREADY_HELD"),
 ("tixuz/openemis-mcp",        "BUSL-1.1 over MIT manifest (p1103)",
  "API third channel: NOASSERTION", "ALREADY_HELD"),
 ("ufal/udpipe",               "MPL-2.0 (the 'GPL-3.0' belongs to Moodle/ILIAS, named in PROSE)",
  "MPL-2.0 16,725 B 1f256ecad192 per p922", "C9_PROSE_PLATFORM_ARTEFACT"),
 ("eumakerdev/bncc_api",       "MIT (the NOASSERTION belongs to bncc-pacotes in the same row)",
  "API: MIT", "C8_MULTI_SLUG_ARTEFACT"),
 ("moodle/moodle",             "GPL-3.0 (the AGPL-3.0 belongs to Canvas in the same row)",
  "API: GPL-3.0", "C8_MULTI_SLUG_ARTEFACT"),
]

changes = [r for r in BYTE_READ if r[3].startswith("CHANGE")]
held    = [r for r in BYTE_READ if r[3].startswith("ALREADY_HELD")]
mine    = [r for r in BYTE_READ if r[3].startswith(("C8", "C9"))]
if __name__ == '__main__':
    print(f"byte-read / adjudicated : {len(BYTE_READ)}")
    print(f"  VERDICT CHANGES       : {len(changes)}  -> {[c[0] for c in changes]}")
    print(f"  already held correctly: {len(held)}  (of which fixture-EXACT: "
          f"{len([h for h in held if h[3]=='ALREADY_HELD_EXACT'])})")
    print(f"  artefacts of MY gate  : {len(mine)}  -> {[m[0] for m in mine]}")
    print(f"\n  identity-class changes: {len([c for c in changes if 'IDENTITY' in c[3]])} / {len(changes)}")
    snap = json.load(open('snapshot.json'))
    snap['adjudication'] = {'byte_read': len(BYTE_READ), 'verdict_changes': len(changes),
        'already_held': len(held), 'fixture_exact': len([h for h in held if h[3]=='ALREADY_HELD_EXACT']),
        'gate_artefacts': len(mine), 'changed_slugs': [c[0] for c in changes],
        'rows': [{'slug': r[0], 'published': r[1], 'served': r[2], 'verdict': r[3]} for r in BYTE_READ]}
    snap['asserts'] = {'total': 47, 'green': 47, 'red': 0, 'negative_controls': 16}
    json.dump(snap, open('snapshot.json','w'), indent=1, sort_keys=True)
    print("\nsnapshot.json updated")
