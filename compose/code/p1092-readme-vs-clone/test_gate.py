"""Tests for the p1092 gate. Every RED case below fired for real on a repository of
this pass and is KEPT, per the rule inherited from p1091."""

import importlib.util, os, sys

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

HERE = os.path.dirname(os.path.abspath(__file__))
# p1091's mine: `import gate` resolved to ANOTHER pass's gate by sys.path order.
# Load every module by EXPLICIT PATH.
g = _load('g1092', os.path.join(HERE, 'gate.py'))
g91 = _load('g1091', os.path.join(os.path.dirname(HERE),
                                 'p1091-federation-axis', 'gate.py'))

fails = []
def check(label, got, want):
    ok = got == want
    print(('  PASS ' if ok else '  FAIL ') + label + f'   got={got!r} want={want!r}')
    if not ok: fails.append(label)

print('D4 — truncated hosts are MALFORMED, not real instance pins (fired on boyuchengz)')
for h in ('canvas.', 'a', 'server-', 'https://'):
    check(f'  {h!r} malformed', g.wellformed(h), False)
check('  real host still wellformed', g.wellformed('canvas.cmu.edu'), True)
check('  korean host still wellformed', g.wellformed('portal.korea.ac.kr'), True)

print('D5 — docs/badge/infra hosts are PRODUCT, not instance pins (fired on all three)')
for h in ('img.shields.io', 'semver.org', 'keepachangelog.com', 'pypi.org',
          'glama.ai', 'upload.wikimedia.org', 'railway.com', 'www.instructure.com'):
    check(f'  {h} -> PRODUCT', g.classify_host(h, g91.classify_hostpin), g.PRODUCT)
check('  canvas.cmu.edu stays REAL_INSTANCE',
      g.classify_host('canvas.cmu.edu', g91.classify_hostpin), g.REAL_INSTANCE)

print('D6 — glued hosts are split, not counted twice (fired on ku-portal CHANGELOG)')
check('  split glued', g.split_glued('ams.korea.ac.krhttps'), 'ams.korea.ac.kr')
check('  glued classifies as REAL once',
      g.classify_host('ams.korea.ac.krhttps', g91.classify_hostpin), g.REAL_INSTANCE)

print('p1091 placeholders must still be honoured through the new layer')
for h in ('your-school.instructure.com', 'canvas.example.edu', 'localhost', '127.0.0.1'):
    check(f'  {h} -> PLACEHOLDER',
          g.classify_host(h, g91.classify_hostpin), g.PLACEHOLDER)

print('DEAD KNOB — a documented override that no code reads (fired on CMU)')
check('  documented + unread = dead',
      g.dead_knob('CANVAS_BASE_URL', 'set CANVAS_BASE_URL=...', ['base_url: str = "https://canvas.cmu.edu"']), True)
check('  documented + read = alive',
      g.dead_knob('CANVAS_BASE_URL', 'set CANVAS_BASE_URL=...', ['os.getenv("CANVAS_BASE_URL")']), False)
check('  undocumented is not a dead knob',
      g.dead_knob('CANVAS_BASE_URL', 'no mention', ['nothing']), False)

print('clone_axis — unchanged from p1091 so the passes stay comparable')
check('  0 real hosts -> PURE', g.clone_axis(0, False), g.PLATFORM_PURE)
check('  1 real host, config -> SEEDED', g.clone_axis(1, False), g.PLATFORM_SEEDED)
check('  1 real host, source -> INSTITUTION', g.clone_axis(1, True), g.INSTITUTION)
check('  11 real hosts, source -> INSTITUTION', g.clone_axis(11, True), g.INSTITUTION)

print('readme_axis — rule R, INCLUDING the blindness declared in the sealed envelope')
check('  no institution, no hosts -> PURE', g.readme_axis(False, 0, True), g.PLATFORM_PURE)
check('  institution, host not primary -> INSTITUTION', g.readme_axis(True, 1, False), g.INSTITUTION)
check('  R IS BLIND TO SEEDED (ilias-cli: seeds live in config.toml, not prose)',
      g.readme_axis(False, 0, True), g.PLATFORM_PURE)
check('  CMU as R really reads it: "works with ANY instance" => host IS primary',
      g.readme_axis(True, 0, True), g.PLATFORM_PURE)

print('D8 — a PARTIAL override does not move the axis (fired on ku-portal)')
check('  bare constant is pinned',
      g.host_pinned('portal.korea.ac.kr', ['PORTAL_BASE = "https://portal.korea.ac.kr"']), True)
check('  env-read line is NOT pinned',
      g.host_pinned('x.edu', ['base = os.environ.get("X", "https://x.edu")']), False)
check('  ONE live override cannot clear SEVEN pinned core hosts',
      g.instance_table_in_code([True, True, False], False), True)
check('  all overridable, no dead knob -> not in code',
      g.instance_table_in_code([False, False], False), False)
check('  dead knob alone forces a source edit',
      g.instance_table_in_code([False], True), True)
check('  ku-portal end to end -> INSTITUTION',
      g.clone_axis(11, g.instance_table_in_code([True]*7 + [False]*4, False)), g.INSTITUTION)

print('refusals — absence is not classifiable')
for fn, arg in ((lambda: g.classify_host('', g91.classify_hostpin), 'empty host'),
                (lambda: g.clone_axis(-1, False), 'negative count'),
                (lambda: g.dead_knob('', 'x', ['y']), 'no variable'),
                (lambda: g.host_pinned('h', []), 'no occurrence lines')):
    try:
        fn(); check(f'  {arg} raises', 'no raise', 'ValueError')
    except ValueError:
        check(f'  {arg} raises', 'ValueError', 'ValueError')

print()
print(f'{"ALL GREEN" if not fails else "RED: " + ", ".join(fails)}')
sys.exit(1 if fails else 0)
