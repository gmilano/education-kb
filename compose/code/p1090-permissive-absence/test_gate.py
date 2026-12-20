"""Tests for the p1090 gate. Run: python3 -I test_gate.py

Each test pins a defect p1090 actually committed, so pass 53 cannot re-pay it.
Every one of the five instrument defects failed in the SAME direction: PERMISSIVE.
"""
import importlib.util, pathlib, sys

_spec = importlib.util.spec_from_file_location('gate', pathlib.Path(__file__).with_name('gate.py'))
gate = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(gate)

FAILS = []
def check(name, cond, detail=''):
    print(('  OK   ' if cond else '  FAIL ') + name + ('   ' + str(detail)[:80] if detail else ''))
    if not cond: FAILS.append(name)

# --- the five instrument defects -------------------------------------------
ok, rc = gate.f1_missing_root_fails_loud()
check('F1 missing root exits non-zero (v1 returned [] with exit 0)', ok, 'rc=%s' % rc)

ok, rc = gate.f2_zero_files_fails_loud()
check('F2 zero code files exits non-zero', ok, 'rc=%s' % rc)

ok, lines = gate.f3_docstring_is_not_code()
check('F3 docstring and comment lines are not code (p1089 cited a docstring)', ok, lines)

ok, pair = gate.f4_basename_trailing_slash()
check('F4 basename("a/b/") == "" and normpath fixes it', ok, pair)

ok, pair = gate.f5_allowlist_fails_permissive()
check('F5 TLD allowlist misses ufora.ugent.be / tudelft.nl; open regex catches both', ok, pair)

# --- the table gate, controlled in BOTH directions -------------------------
ok, bad = gate.g1_no_header_as_data('| Nombre | Repo | Licencia |\n\nprose\n')
check('G1a a REAL header-as-data row is CAUGHT', (not ok) and bad, bad)

ok, bad = gate.g1_no_header_as_data('| Nombre | Repo | Licencia |\n|---|---|---|\n| F | github.com/a/b | MIT |\n')
check('G1b a well-formed table is NOT flagged', ok, bad)

ok, bad = gate.g1_no_header_as_data('| Dato | Medición |\n|---|---|\n| Licencia | MIT, 1.091 B |\n')
check('G1c a key/value table is NOT flagged (3 false positives in run 2)', ok, bad)

ok, bad = gate.g1_no_header_as_data('| rol | repo | licencia | nota |\n|---|---|---|---|\n| agente | github.com/a/b | MIT | x |\n')
check('G1d "agente" as a legitimate CELL VALUE is NOT flagged', ok, bad)

ok, bad = gate.g1_no_header_as_data('|---|---|---|\n')
check('G1e a bare separator row is NOT flagged (false positive in run 1)', ok, bad)

ok, bad = gate.g2_no_empty_tables('| a | b |\n|---|---|\n\nprose\n')
check('G2a a table with zero data rows is CAUGHT', (not ok) and bad, bad)

ok, bad = gate.g2_no_empty_tables('| a | b |\n|---|---|\n| 1 | 2 |\n')
check('G2b a table with data rows is NOT flagged', ok, bad)

print(('TESTS GREEN' if not FAILS else 'TESTS RED: ' + ', '.join(FAILS)))
sys.exit(1 if FAILS else 0)
