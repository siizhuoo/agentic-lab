"""Build a course page from a content folder.

Usage: python3 build.py <content_dir> <out_dir>
  content_dir  folder with content.py (DAYS, SEED_SQL, EXAMPLES)
  out_dir      where index.html is written
"""
import os, json, sys, sqlite3, io, contextlib

if len(sys.argv) != 3:
    sys.exit(__doc__)
CONTENT_DIR, OUT_DIR = (os.path.abspath(a) for a in sys.argv[1:])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CONTENT_DIR)
import html as _html
import content as _content
from content import DAYS, SEED_SQL, EXAMPLES
TITLE = getattr(_content, 'TITLE', 'Data Interview Bootcamp')
SUBTITLE = getattr(_content, 'SUBTITLE', '')
STORAGE_KEY = getattr(_content, 'STORAGE_KEY', 'data-interview-bootcamp-v1')
SQL_COMPAT = open(os.path.join(HERE, 'sql_compat.py')).read()
_compat = {}
exec(SQL_COMPAT, _compat)

def run_sql(q):
    con = sqlite3.connect(':memory:'); con.executescript(SEED_SQL); _compat['_register'](con)
    cur = _compat['_run_query'](con, q)
    return {"cols": [d[0] for d in cur.description], "rows": [list(r) for r in cur.fetchall()]}

for day in DAYS:
    for les in day['lessons']:
        for c in les['cells']:
            if c['kind'] == 'py' and c['id'] in EXAMPLES:
                ns = {}; exec(c['solution'], ns)
                ex = EXAMPLES[c['id']]
                c['examples'] = [[call, repr(eval(call, ns))] for call in ex['calls']]
                c['example_note'] = ex.get('note', '')
            elif c['kind'] == 'pd':
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    exec(c['solution'], {})
                c['example_output'] = buf.getvalue().rstrip()
            elif c['kind'] == 'sql' and c['solution']:
                c['expected'] = run_sql(c['solution'])

PRACTICE = {t: run_sql(f"SELECT * FROM {t}") for t in ("users", "events")}
data = json.dumps({"days": DAYS, "seed": SEED_SQL, "practice": PRACTICE, "sqlcompat": SQL_COMPAT, "key": STORAGE_KEY}, ensure_ascii=False).replace('</', '<\\/')
html = open(os.path.join(HERE, 'template.html')).read().replace('__TITLE__', _html.escape(TITLE)).replace('__SUBTITLE__', _html.escape(SUBTITLE)).replace('__COURSE__', data)
os.makedirs(OUT_DIR, exist_ok=True)
open(os.path.join(OUT_DIR, 'index.html'), 'w').write(html)
# extract main script for syntax check
start = html.index('<script>\n{') + len('<script>')
end = html.index('</script>', start)
open(os.path.join(OUT_DIR, 'main.check.js'), 'w').write(html[start:end])
print(len(html), 'bytes ->', os.path.join(OUT_DIR, 'index.html'))
