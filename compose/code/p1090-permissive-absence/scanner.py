"""p1090 instrument: does EXECUTABLE code encode a particularity of the reference instance?

Strips Python docstrings via AST (the defect that p1089's ajax.py:69 citation fell into)
and strips JS/TS block+line comments. Fails LOUD on a missing root or zero files read.
"""
import os, re, sys, json, ast, io, tokenize

PY = {'.py'}
JSLIKE = {'.ts','.js','.tsx','.jsx','.mjs','.cjs'}
OTHER = {'.php','.java','.go','.rb'}
CODE_EXT = PY | JSLIKE | OTHER

def is_test(p):
    low = p.lower()
    return ('/test' in low or '/tests/' in low or low.endswith('_test.py')
            or '.test.' in low or '.spec.' in low or '/__tests__/' in low
            or '/fixtures/' in low or '/mock' in low or '/example' in low)

def strip_py(src):
    """Return {lineno: text} of EXECUTABLE python lines (no comments, no docstrings)."""
    lines = src.splitlines()
    drop = set()
    # comments via tokenize
    try:
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.COMMENT:
                drop.add(tok.start[0])
    except Exception:
        pass
    # docstrings + bare string-expression statements via AST
    try:
        tree = ast.parse(src)
        for node in ast.walk(tree):
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) \
               and isinstance(node.value.value, str):
                for ln in range(node.lineno, (node.end_lineno or node.lineno) + 1):
                    drop.add(ln)
    except SyntaxError:
        return None  # unparseable: report rather than guess
    return {i: l for i, l in enumerate(lines, 1) if i not in drop and l.strip()}

_BLOCK = re.compile(r'/\*.*?\*/', re.S)
def strip_jslike(src):
    # blank out block comments but keep line numbers
    def blank(m): return re.sub(r'[^\n]', ' ', m.group(0))
    src = _BLOCK.sub(blank, src)
    out = {}
    for i, l in enumerate(src.splitlines(), 1):
        s = l.strip()
        if not s or s.startswith('//'):
            continue
        out[i] = l
    return out

def strip_plain(src):
    out = {}
    for i, l in enumerate(src.splitlines(), 1):
        s = l.strip()
        if not s or s.startswith('#') or s.startswith('//') or s.startswith('*'):
            continue
        out[i] = l
    return out

# ---- the five sealed classes, plus HOSTPIN measured separately -------------
CLASSES = {
 'a_SELECTOR': re.compile(r'''querySelector|getElementById|getElementsBy|BeautifulSoup|soup\.find|find_all|cheerio|\.select_one\(|\bxpath\b|class_=|["'`][.#](o_|il_|Mrphs|portlet|block_|yui|region-)[A-Za-z0-9_-]+'''),
 'b_RUTA':      re.compile(r'''goto\.php|ilias\.php|/direct/|/webservice/rest|/portal/site|/login\.php|/d2l/api|/auth/RepositoryEntry|/dmz/|/ilias/|/access/content|/sakai-|/courses/[^"']*\{|/my/index\.php'''),
 'c_IDP':       re.compile(r'shibboleth|switch-?aai|\bsaml\b|/cas/login|wayf|edu-?ID|ecp\.php|Shib', re.I),
 'd_LOCALE':    re.compile(r'''de_DE|es_ES|pt_BR|tr_TR|Januar|Februar|März|Dezember|enero|febrero|diciembre|["'](Kurse|Meine Kurse|Mis cursos|Dersler)["']|lang\s*=\s*["'](de|es|pt|tr)["']'''),
 'e_IDENT':     re.compile(r'matricula|matrikel|legajo|\bnusp\b|crs_\d|r["\']\^?\\d\{6,\}|\[0-9\]\{6,\}', re.I),
}
# v3: no TLD allowlist. Any absolute http(s) host literal that is NOT a localhost/
# example/placeholder host counts as a candidate pin; placeholders are excluded by name.
_PLACEHOLDER = re.compile(r'localhost|127\.0\.0\.1|0\.0\.0\.0|example\.(com|org|net|edu)|your-|my-school|schema\.|w3\.org|github\.com|githubusercontent|npmjs|pypi\.org|json-schema|modelcontextprotocol|mozilla\.org|apache\.org|opensource\.org|\{\{|\$\{|%s', re.I)
HOSTPIN = re.compile(r'https?://[A-Za-z0-9][A-Za-z0-9.-]*\.[A-Za-z]{2,}[A-Za-z0-9./_-]*')

def scan(root):
    if not os.path.isdir(root):
        sys.stderr.write('FATAL: not a directory: %s\n' % root); sys.exit(3)
    hits, read, unparseable = [], 0, []
    for dp, dn, fns in os.walk(root):
        dn[:] = [d for d in dn if d not in ('.git','node_modules','venv','.venv','dist','build','__pycache__','vendor')]
        for fn in fns:
            ext = os.path.splitext(fn)[1]
            if ext not in CODE_EXT: continue
            p = os.path.join(dp, fn); rel = os.path.relpath(p, root)
            if is_test('/'+rel): continue
            try: src = open(p, encoding='utf-8', errors='replace').read()
            except Exception: continue
            if ext in PY:
                lines = strip_py(src)
                if lines is None:
                    unparseable.append(rel); continue
            elif ext in JSLIKE: lines = strip_jslike(src)
            else: lines = strip_plain(src)
            read += 1
            for ln, text in lines.items():
                for c, rx in CLASSES.items():
                    if rx.search(text):
                        hits.append({'f': rel, 'l': ln, 'c': c, 't': text.strip()[:180]})
                m = HOSTPIN.search(text)
                if m and not _PLACEHOLDER.search(m.group(0)):
                    hits.append({'f': rel, 'l': ln, 'c': 'HOSTPIN', 't': text.strip()[:180], 'host': m.group(0)})
    if read == 0:
        sys.stderr.write('FATAL: 0 code files read under %s - absence NOT affirmable\n' % root); sys.exit(4)
    return {'root': os.path.basename(root), 'files_read': read, 'unparseable': unparseable, 'hits': hits}

if __name__ == '__main__':
    print(json.dumps(scan(sys.argv[1])))
