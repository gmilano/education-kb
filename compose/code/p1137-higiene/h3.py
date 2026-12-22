import glob, re
viv = []; arc = []
for p in glob.glob('**/*.md', recursive=True):
    L = open(p, encoding='utf-8', errors='replace').read().split('\n')
    for i, l in enumerate(L):
        if re.match(r'^\|[ :|-]+\|$', l.strip()):
            nxt = L[i+1].strip() if i+1 < len(L) else ''
            if not nxt.startswith('|'):
                (arc if p.startswith('archive/') else viv).append(f'{p}:{i+1}')
print(len(viv), len(arc))
for x in viv: print('     VIVO', x)
for x in arc: print('     ARCHIVO(preexistente, NO tocado)', x)
