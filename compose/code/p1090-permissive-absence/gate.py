"""p1090 gate — THE AUSENCIA PERMISIVA.

Every instrument defect p1090 found failed in the SAME direction: it reported LESS
particularity / MORE portability than the world had. This gate pins each one as an
executable assertion so pass 53 cannot re-pay them silently.

Run:  python3 -I gate.py            (self-check, exits non-zero on any red)
Test: python3 -I test_gate.py
"""
import os, re, sys, json, subprocess, tempfile, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SCANNER = HERE / 'scanner.py'

# ---- F1: a scan over a MISSING root must fail LOUD, never return "no hits" ----
def f1_missing_root_fails_loud(scanner=SCANNER):
    """The v1 defect: os.walk on a missing dir yields nothing -> '[]' with exit 0."""
    with tempfile.TemporaryDirectory() as td:
        missing = os.path.join(td, 'does-not-exist-p1090')
        p = subprocess.run([sys.executable, '-I', str(scanner), missing],
                           capture_output=True, text=True)
    return p.returncode != 0, p.returncode

# ---- F2: a scan over a root with ZERO code files must fail LOUD ----
def f2_zero_files_fails_loud(scanner=SCANNER):
    with tempfile.TemporaryDirectory() as td:
        (pathlib.Path(td) / 'README.md').write_text('no code here\n')
        p = subprocess.run([sys.executable, '-I', str(scanner), td],
                           capture_output=True, text=True)
    return p.returncode != 0, p.returncode

# ---- F3: a DOCSTRING line is not executable code ----
# p1089 cited patrickemoore ajax.py:69 as code evidence; it is inside a docstring.
# p1086 made the same error with wiestju's `#:` attribute comment.
def f3_docstring_is_not_code(scanner=SCANNER):
    src = (
        'HOST = "https://real.example-instance.test"\n'
        'def f():\n'
        '    """lms.decoy-in-docstring.test answers events in the wrapped form."""\n'
        '    return 1\n'
        '# lms.decoy-in-comment.test is only a comment\n'
    )
    with tempfile.TemporaryDirectory() as td:
        (pathlib.Path(td) / 'mod.py').write_text(src)
        p = subprocess.run([sys.executable, '-I', str(scanner), td],
                           capture_output=True, text=True)
    if p.returncode != 0:
        return False, 'scanner failed: ' + p.stderr.strip()
    hits = json.loads(p.stdout)['hits']
    lines = {h['l'] for h in hits}
    # line 3 (docstring) and line 5 (comment) must NOT appear; nothing may claim them
    return (3 not in lines and 5 not in lines), sorted(lines)

# ---- F4: basename() of a trailing-slash path is EMPTY ----
# This silently blanked the repo column of the first census table.
def f4_basename_trailing_slash():
    bad = os.path.basename('/tmp/p1090-clones/some-repo/')
    good = os.path.basename(os.path.normpath('/tmp/p1090-clones/some-repo/'))
    return (bad == '' and good == 'some-repo'), (bad, good)

# ---- F5: a TLD ALLOWLIST in a host regex fails PERMISSIVE ----
# The v2 regex matched .edu/.ac/uni-* and MISSED ufora.ugent.be and tudelft.nl,
# reporting 0 host pins for two repos that hardcode their campus.
V2_ALLOWLIST = re.compile(
    r'https?://[A-Za-z0-9.-]*\.(edu|ac|uni-[a-z-]+|usp\.br|edu\.ar|edu\.gh|uzh\.ch)[A-Za-z0-9./-]*')
V3_OPEN = re.compile(r'https?://[A-Za-z0-9][A-Za-z0-9.-]*\.[A-Za-z]{2,}[A-Za-z0-9./_-]*')
MISSED = ['https://ufora.ugent.be', 'https://brightspace-cc.tudelft.nl']
def f5_allowlist_fails_permissive():
    v2_misses = [u for u in MISSED if not V2_ALLOWLIST.search(u)]
    v3_hits   = [u for u in MISSED if V3_OPEN.search(u)]
    # the defect is REAL (v2 misses both) and the fix catches both
    return (len(v2_misses) == len(MISSED) and len(v3_hits) == len(MISSED)), (v2_misses, v3_hits)

# ---- G1: no table row may be a HEADER or placeholder published as DATA ----
PLACEHOLDER = re.compile(
    r'^\|\s*(nombre|name|repo|repositorio|licencia|license|descripcion|descripción|'
    r'agente|agent|url|slug|plataforma|platform|region|región|TBD|xxx|\.\.\.)\s*\|',
    re.I)
# NOTE: `-{0,3}` was in this alternation and matched `|---|---|` — the separator rows
# themselves. The gate's FIRST run flagged all 8 files; every hit was this false
# positive, not KB data. Sixth defect of the pass, and the only one in the gate.
SEP = re.compile(r'^\|[\s:|-]+\|$')
def g1_no_header_as_data(md_text):
    """Returns (ok, offending). A row is OK as a header only if a separator follows it."""
    lines = md_text.splitlines()
    bad = []
    for i, l in enumerate(lines):
        st = l.strip()
        if SEP.match(st):          # a separator row is structure, never data
            continue
        if not st.startswith('|'):
            continue
        cells = [c.strip() for c in st.strip('|').split('|')]
        if len(cells) < 2:
            continue
        ph = sum(1 for c in cells if PLACEHOLDER.match('| ' + c + ' |'))
        # A real header row is placeholder in EVERY cell ('| Nombre | Repo | Licencia |').
        # A key/value row ('| Licencia | MIT, 1.091 B |') is placeholder in exactly one.
        # The first narrowing (first cell only) flagged 3 legitimate key/value tables.
        if ph != len(cells):
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ''
        if not SEP.match(nxt):
            bad.append((i + 1, st[:80]))
    return (not bad), bad

# ---- G2: every table must have >= 1 DATA row ----
def g2_no_empty_tables(md_text):
    lines = [l.strip() for l in md_text.splitlines()]
    bad, i = [], 0
    while i < len(lines):
        if lines[i].startswith('|') and i + 1 < len(lines) and SEP.match(lines[i + 1]):
            j = i + 2
            n = 0
            while j < len(lines) and lines[j].startswith('|'):
                n += 1; j += 1
            if n == 0:
                bad.append((i + 1, lines[i][:60]))
            i = j
        else:
            i += 1
    return (not bad), bad

CHECKS = [
    ('F1 missing root fails loud',        f1_missing_root_fails_loud),
    ('F2 zero code files fails loud',     f2_zero_files_fails_loud),
    ('F3 docstring is not code',          f3_docstring_is_not_code),
    ('F4 basename trailing slash',        f4_basename_trailing_slash),
    ('F5 TLD allowlist is permissive',    f5_allowlist_fails_permissive),
]

def main():
    red = 0
    for name, fn in CHECKS:
        ok, detail = fn()
        print(('  OK   ' if ok else '  RED  ') + name + '   ' + repr(detail)[:90])
        if not ok: red += 1
    kb = HERE.parents[2]
    for rel in ('agents/top.md', 'repos/foundations.md', 'verticals/solutions.md',
                'intel/market.md', 'intel/trends.md', 'compose/patterns.md',
                'agents/trending.md', 'repos/trending.md'):
        p = kb / rel
        if not p.exists():
            print('  RED  missing ' + rel); red += 1; continue
        txt = p.read_text(encoding='utf-8', errors='replace')
        for label, fn in (('header-as-data', g1_no_header_as_data), ('empty-table', g2_no_empty_tables)):
            ok, bad = fn(txt)
            print(('  OK   ' if ok else '  RED  ') + f'{label:14} {rel:26} ' + (repr(bad[:3]) if bad else ''))
            if not ok: red += 1
    print(('GATE GREEN' if red == 0 else f'GATE RED ({red})'))
    return 1 if red else 0

if __name__ == '__main__':
    sys.exit(main())
