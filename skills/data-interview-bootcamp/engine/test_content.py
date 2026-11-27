"""Run every solution in a content folder against its tests.

Usage: python3 test_content.py <content_dir>     (expect "fails 0")
"""
import os, sqlite3, sys, json

if len(sys.argv) != 2:
    sys.exit(__doc__)
sys.path.insert(0, os.path.abspath(sys.argv[1]))
from content import DAYS, SEED_SQL
_compat = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sql_compat.py')).read(), _compat)

HARNESS = '''
_res = []
def check(label, got, want):
    _res.append((label, got == want, repr(got)[:120], repr(want)[:120]))
'''
fails = 0
for day in DAYS:
    for les in day['lessons']:
        for c in les['cells']:
            if c['kind'] in ('py', 'pd'):
                if not c['tests']:
                    exec(c['starter'], {})
                    continue
                ns = {}
                exec(HARNESS, ns); exec(c['solution'], ns); exec(c['tests'], ns)
                for label, ok, got, want in ns['_res']:
                    if not ok:
                        fails += 1; print('FAIL', c['id'], label, got, want)
                print(c['id'], 'ok' if all(r[1] for r in ns['_res']) else 'FAILED', len(ns['_res']), 'checks')
                # starter must not pass all tests
                ns2 = {}
                exec(HARNESS, ns2)
                try:
                    exec(c['starter'], ns2); exec(c['tests'], ns2)
                    if ns2['_res'] and all(r[1] for r in ns2['_res']):
                        print('WARN starter passes', c['id'])
                except Exception as e:
                    pass
            elif c['kind'] == 'sql':
                con = sqlite3.connect(':memory:'); con.executescript(SEED_SQL); _compat['_register'](con)
                cur = _compat['_run_query'](con, c['solution']); cols = [d[0] for d in cur.description]
                print(c['id'], cols, cur.fetchall())
                _compat['_run_query'](con, c['starter']) if c['starter'].strip().strip('-').strip() and not c['starter'].strip().startswith('-- tables') else None
print('fails', fails)
