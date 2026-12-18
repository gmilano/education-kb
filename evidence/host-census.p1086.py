import re,os,sys,collections
fl=[l.rstrip('\n').split('\t') for l in open('fetchlog.tsv')]
URL=re.compile(rb'https?://([A-Za-z0-9._~-]+(?::\d+)?)')
LH=re.compile(rb'(?:localhost|127\.0\.0\.1|0\.0\.0\.0)(?::(\d+))?',re.I)
NOISE=re.compile(r'(github\.com|githubusercontent|npmjs|pypi|python\.org|nodejs|anthropic|openai\.com|modelcontextprotocol|json-schema|schemas?\.|w3\.org|gnu\.org|opensource\.org|apache\.org|creativecommons|spdx\.org|shields\.io|docs\.astral|astral\.sh|example\.com|example\.org|placeholder|your-|yourdomain|microsoft\.com|visualstudio|vscode|mozilla\.org|wikipedia|stackoverflow|letsencrypt|googleapis|gstatic|fonts\.g|cdn\.|jsdelivr|unpkg|registry\.|hub\.docker|docker\.io|ubuntu\.com|debian\.org|alpinelinux|crates\.io|rust-lang|go\.dev|golang|maven|gradle|semver\.org|keepachangelog|editorconfig|prettier|eslint|typescriptlang|reactjs|vitejs|vitest|pytest|readthedocs|sphinx|mkdocs|swagger|openapi|redocly|postman|sentry\.io|datadog|slack\.com|discord|twitter|x\.com|linkedin|youtube|medium\.com|dev\.to|reddit|t\.me|mailto|localhost)',re.I)
FREE=re.compile(r'(\.fly\.dev|\.vercel\.app|\.railway\.app|\.up\.railway|ngrok|\.onrender\.com|herokuapp|\.netlify\.|glitch\.me|replit|trycloudflare|\.deno\.dev|\.workers\.dev|\.pages\.dev|\.koyeb\.app|\.render\.com|\.cyclic\.app|\.fly\.io)',re.I)
EDU=re.compile(r'(\.edu(\.|$|:)|\.edu$|\.ac\.[a-z]{2}|uni-[a-z]+\.de|\.uni[a-z-]*\.(de|ch|at|it)|\.usp\.br|\.utn\.edu\.ar|kit\.edu|\.unibas\.ch|\.uzh\.ch|\.ethz\.ch|\.ug\.edu\.gh|\.univ-|\.universi|campus|\.hochschule)',re.I)
per=collections.defaultdict(lambda: collections.defaultdict(set))
for slug,path,code,safe in fl:
    p=os.path.join('src_dl',safe)
    if not os.path.exists(p): continue
    b=open(p,'rb').read()
    for m in URL.finditer(b):
        h=m.group(1).decode('utf8','replace')
        if NOISE.search(h): continue
        if FREE.search(h): per[slug]['FREE'].add((h,path))
        elif EDU.search(h): per[slug]['EDU'].add((h,path))
        else: per[slug]['OTHER'].add((h,path))
    for m in LH.finditer(b):
        port=m.group(1).decode() if m.group(1) else '-'
        per[slug]['LOCAL'].add(('localhost:'+port,path))
for slug in sorted(per):
    print('='*8,slug)
    for k in ('FREE','EDU','LOCAL','OTHER'):
        v=per[slug].get(k)
        if not v: continue
        hs=sorted({h for h,_ in v})
        print(f'  {k:6} n={len(hs)}: '+', '.join(hs[:14])+(' ...' if len(hs)>14 else ''))
