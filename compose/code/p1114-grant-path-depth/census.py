#!/usr/bin/env python3
"""Censo p1114: aplica gate.classify a TODA ruta de concesion publicada en la KB."""
import re, sys, os, glob, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import classify

ROOTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
os.chdir(ROOTDIR)
FILES = [f for f in glob.glob('**/*.md', recursive=True)
         if not f.startswith(('archive/', 'scratchpad/'))]
LICFILE = re.compile(r'`([^`]*(?:LICEN[CS]E|COPYING|COPYRIGHT|UNLICENSE)[^`]*)`', re.I)

counts = collections.Counter()
examples = collections.defaultdict(list)
total = 0
for f in FILES:
    for n, line in enumerate(open(f, errors='replace'), 1):
        if not line.startswith('|'):
            continue
        for m in LICFILE.finditer(line):
            v = m.group(1)
            if ' ' in v.strip():
                continue
            total += 1
            k = classify(v)
            counts[k] += 1
            if len(examples[k]) < 4:
                examples[k].append(f'{v}  <- {f}:{n}')

print(f'celdas de tabla con cadena de concesion: {total}\n')
for k, c in counts.most_common():
    print(f'  {k:<20} {c:>6}  ({100*c/total:5.1f} %)')
decidible = counts['REPO_ROOT'] + counts['REPO_NESTED']
print(f'\n--- Solo rutas de REPO decidibles: {decidible} ---')
if decidible:
    print(f'  RAIZ   : {counts["REPO_ROOT"]:>5} ({100*counts["REPO_ROOT"]/decidible:.1f} %)')
    print(f'  ANIDADA: {counts["REPO_NESTED"]:>5} ({100*counts["REPO_NESTED"]/decidible:.1f} %)')
print(f'  INDECIDIBLES aparte: {counts["UNDECIDABLE"]}')
print('\n--- ejemplos ---')
for k in ('REPO_NESTED', 'REPO_ROOT', 'UNDECIDABLE'):
    print(f'{k}:')
    for e in examples[k]:
        print(f'    {e}')
json.dump({'total': total, 'counts': dict(counts)},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'snapshot.json'), 'w'),
          indent=1, ensure_ascii=False)
