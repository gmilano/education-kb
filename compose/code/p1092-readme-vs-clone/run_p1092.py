import importlib.util, re, os, json, sys
def _load(n,p):
    sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
HERE=os.path.dirname(os.path.abspath(__file__))
g=_load('g1092',os.path.join(HERE,'gate.py'))
g91=_load('g1091',os.path.join(os.path.dirname(HERE),'p1091-federation-axis','gate.py'))

HOST=re.compile(r'https?://([A-Za-z0-9._-]+)')
SKIP_D={'.git','node_modules','dist','build','__pycache__','.venv'}
SKIP_F={'package-lock.json','uv.lock'}
SKIP_E={'.lock','.png','.svg','.jpg','.ico','.woff','.woff2'}

def texts(root, only_code=False):
    for dp,dn,fn in os.walk(root):
        dn[:]=[d for d in dn if d not in SKIP_D]
        for f in fn:
            if f in SKIP_F or os.path.splitext(f)[1] in SKIP_E: continue
            if only_code and not f.endswith(('.py','.js','.ts','.mjs','.json','.toml')): continue
            p=os.path.join(dp,f)
            try: yield os.path.relpath(p,root), open(p,encoding='utf-8',errors='replace').read()
            except Exception: pass

TARGETS=[('boyuchengz/canvas-mcp','boyuchengz_canvas-mcp','CANVAS_BASE_URL'),
         ('SonAIengine/ku-portal-mcp','SonAIengine_ku-portal-mcp','KU_DEPT_URLS'),
         ('akshsgaur/CMUCanvasMCPSErver','akshsgaur_CMUCanvasMCPSErver','CANVAS_BASE_URL')]
snap={}
for slug,dirn,var in TARGETS:
    root=os.path.join('/tmp/clones-p1092',dirn)
    buckets={}
    for rel,t in texts(root):
        for h in HOST.findall(t):
            buckets.setdefault(g.classify_host(h,g91.classify_hostpin),{}).setdefault(g.split_glued(h),set()).add(rel)
    real=buckets.get(g.REAL_INSTANCE,{})
    readme=open(os.path.join(root,'README.md'),encoding='utf-8',errors='replace').read()
    code=[t for _,t in texts(root,only_code=True)]
    dead=g.dead_knob(var,readme,code)
    # instance table in code: real hosts appear in SOURCE files, and no live override
    # D8: adjudicate per host, on its own DEFINING line
    pinned={}
    for h in real:
        lines=[]
        for rel,t in texts(root, only_code=True):
            for ln in t.splitlines():
                if h in ln: lines.append(ln)
        if lines: pinned[h]=g.host_pinned(h,lines)
    table_in_code=g.instance_table_in_code(list(pinned.values()), dead)
    axis=g.clone_axis(len(real),table_in_code)
    snap[slug]={'real_instance_hosts':sorted(real),'n_real':len(real),
                'malformed_discarded':sorted(buckets.get(g.MALFORMED,{})),
                'product_discarded':sorted(buckets.get(g.PRODUCT,{})),
                'placeholders':sorted(buckets.get(g.PLACEHOLDER,{})),
                'override_var':var,'dead_knob':dead,
                'pinned_per_host':pinned, 'n_pinned':sum(1 for v in pinned.values() if v),
                'instance_table_in_code':table_in_code,'clone_axis':axis,
                'n_plus_one_cost':g91.n_plus_one_cost(axis)}
    print(f"### {slug}")
    print(f"  REAL hosts ({len(real)}): {sorted(real)}")
    print(f"  discarded MALFORMED: {sorted(buckets.get(g.MALFORMED,{}))}")
    print(f"  discarded PRODUCT/docs: {len(buckets.get(g.PRODUCT,{}))}")
    print(f"  {var} dead knob: {dead}   pinned hosts: {sum(1 for v in pinned.values() if v)}/{len(pinned)}   table_in_code: {table_in_code}")
    print(f"  CLONE AXIS: {axis}")
json.dump(snap,open(os.path.join(HERE,'snapshot.p1092.json'),'w'),indent=1,ensure_ascii=False,sort_keys=True)
print("\nsnapshot written")
