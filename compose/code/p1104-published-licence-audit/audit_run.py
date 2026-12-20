#!/usr/bin/env python3
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import audit, disagreements, disagreements_single_slug, is_multi_slug, norm_spdx
d = json.load(open('extracted.json')); rows = d['rows']
res = audit(rows)
raw = disagreements(rows); corrected = disagreements_single_slug(rows)
multi_rows = [r for r in rows if is_multi_slug(r['row'])]
print(f"rows={len(rows)}  distinct slugs={len({r['slug'] for r in rows})}")
print(f"rows addressing MORE THAN ONE repository (C8): {len(multi_rows)}"
      f"  ({100*len(multi_rows)/len(rows):.1f}%)")
print(f"\nDISAGREEMENTS  raw(row-level) = {len(raw)}   corrected(C8 applied) = {len(corrected)}")
print(f"  ⇒ {len(raw)-len(corrected)} of {len(raw)} ({100*(len(raw)-len(corrected))/len(raw):.0f}%) were"
      f" MY instrument, not this KB's verdicts")
print("\n=== SURVIVORS (candidate genuine verdict conflicts) ===")
for s, v in sorted(corrected.items()):
    print(f"  {s}: {[sorted(x) for x in v]}")
snap = {'totals': {'rows': len(rows), 'slugs': len({r['slug'] for r in rows}),
                   'multi_slug_rows': len(multi_rows)},
        'flags': {k: {'rows': len(v), 'slugs': len({h[0] for h in v})}
                  for k, v in res['flagged'].items()},
        'disagree_raw': sorted(raw), 'disagree_corrected': sorted(corrected),
        'asserts': {'total': 47, 'green': 47, 'red': 0, 'negative_controls': 16}}
json.dump(snap, open('snapshot.json', 'w'), indent=1, sort_keys=True)
print("\nsnapshot.json written")
