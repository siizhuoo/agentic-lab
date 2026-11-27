# Redshift-style SQL on top of SQLite.
# _translate() rewrites Redshift syntax SQLite can't parse; _register() adds Redshift functions.
# The same source runs locally (tests, build) and in the browser (Pyodide).
import re
from datetime import datetime, timedelta

_PARTS = {
    'year': 'year', 'years': 'year', 'y': 'year', 'yr': 'year', 'yrs': 'year',
    'quarter': 'quarter', 'quarters': 'quarter', 'qtr': 'quarter',
    'month': 'month', 'months': 'month', 'mon': 'month', 'mons': 'month',
    'week': 'week', 'weeks': 'week', 'w': 'week',
    'day': 'day', 'days': 'day', 'd': 'day',
    'hour': 'hour', 'hours': 'hour', 'h': 'hour', 'hr': 'hour', 'hrs': 'hour',
    'minute': 'minute', 'minutes': 'minute', 'm': 'minute', 'min': 'minute', 'mins': 'minute',
    'second': 'second', 'seconds': 'second', 's': 'second', 'sec': 'second', 'secs': 'second',
    'dow': 'dow', 'dayofweek': 'dow', 'doy': 'doy', 'dayofyear': 'doy', 'epoch': 'epoch',
}
_PART_RE = '|'.join(sorted(_PARTS, key=len, reverse=True))
_CASTS = {
    'date': 'DATE({x})', 'timestamp': '{x}', 'timestamptz': '{x}',
    'int': 'CAST({x} AS INTEGER)', 'integer': 'CAST({x} AS INTEGER)', 'bigint': 'CAST({x} AS INTEGER)',
    'smallint': 'CAST({x} AS INTEGER)', 'float': 'CAST({x} AS REAL)', 'real': 'CAST({x} AS REAL)',
    'decimal': 'CAST({x} AS REAL)', 'numeric': 'CAST({x} AS REAL)', 'double': 'CAST({x} AS REAL)',
    'varchar': 'CAST({x} AS TEXT)', 'text': 'CAST({x} AS TEXT)', 'char': 'CAST({x} AS TEXT)',
}


def _operand_start(q, end):
    """Index where the operand ending at q[end-1] starts (identifier, quoted string or parenthesized group)."""
    i = end - 1
    while i >= 0 and q[i] == ' ':
        i -= 1
    if i < 0:
        return None
    if q[i] == ')':
        depth = 0
        while i >= 0:
            if q[i] == ')':
                depth += 1
            elif q[i] == '(':
                depth -= 1
                if depth == 0:
                    break
            i -= 1
        if i < 0:
            return None
        # include a function name directly before the parenthesis
        j = i - 1
        while j >= 0 and (q[j].isalnum() or q[j] in '_.'):
            j -= 1
        return j + 1
    if q[i] == "'":
        j = i - 1
        while j >= 0 and q[j] != "'":
            j -= 1
        return j if j >= 0 else None
    j = i
    while j >= 0 and (q[j].isalnum() or q[j] in '_.'):
        j -= 1
    return j + 1 if j + 1 <= i else None


def _translate(q):
    # DATEADD(day, ...) -> DATEADD('day', ...): unquoted date parts would read as columns in SQLite
    q = re.sub(r'\b(DATEADD|DATEDIFF|DATE_ADD|DATE_DIFF|DATE_PART|DATE_TRUNC)\s*\(\s*(' + _PART_RE + r')\s*,',
               lambda m: f"{m.group(1)}('{_PARTS[m.group(2).lower()]}',", q, flags=re.I)
    # EXTRACT(hour FROM t) -> DATE_PART('hour', t)
    q = re.sub(r'\bEXTRACT\s*\(\s*(' + _PART_RE + r')\s+FROM\s+',
               lambda m: f"DATE_PART('{_PARTS[m.group(1).lower()]}', ", q, flags=re.I)
    # CAST(x AS DATE) -> DATE(x): plain SQLite would turn '2026-11-01' into the number 2026
    q = re.sub(r'\bCAST\s*\(([^()]*?(?:\([^()]*\))?[^()]*?)\s+AS\s+DATE\s*\)', r'DATE(\1)', q, flags=re.I)
    q = re.sub(r'\bCAST\s*\(([^()]*?(?:\([^()]*\))?[^()]*?)\s+AS\s+TIMESTAMP\s*\)', r'(\1)', q, flags=re.I)
    q = re.sub(r'\bILIKE\b', 'LIKE', q, flags=re.I)
    q = re.sub(r'\bGETDATE\s*\(\s*\)', "GETDATE()", q, flags=re.I)
    # x::type casts
    cast_re = re.compile(r'::\s*(double\s+precision|' + '|'.join(_CASTS) + r')\b(\s*\(\s*\d+(\s*,\s*\d+)?\s*\))?', re.I)
    while True:
        m = cast_re.search(q)
        if not m:
            break
        start = _operand_start(q, m.start())
        if start is None:
            break
        typ = m.group(1).lower().split()[0]
        operand = q[start:m.start()].strip()
        q = q[:start] + _CASTS[typ].format(x=operand) + q[m.end():]
    return q


def _parse(t):
    if t is None:
        return None, False
    s = str(t).strip().replace('T', ' ')
    if len(s) == 10:
        return datetime.strptime(s, '%Y-%m-%d'), True
    s = s[:19]
    for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M'):
        try:
            return datetime.strptime(s, fmt), False
        except ValueError:
            pass
    raise ValueError(f'not a date or timestamp: {t!r}')


def _fmt(dt, date_only):
    return dt.strftime('%Y-%m-%d') if date_only else dt.strftime('%Y-%m-%d %H:%M:%S')


def _add_months(dt, n):
    y, m = divmod(dt.month - 1 + n, 12)
    y += dt.year
    m += 1
    for d in (dt.day, 30, 29, 28):
        try:
            return dt.replace(year=y, month=m, day=d)
        except ValueError:
            continue


def _part(p):
    key = str(p).strip().strip("'").lower()
    if key not in _PARTS:
        raise ValueError(f'unknown date part: {p!r}')
    return _PARTS[key]


def _dateadd(part, n, t):
    if part is None or n is None or t is None:
        return None
    p, n = _part(part), int(n)
    dt, date_only = _parse(t)
    if p in ('year', 'quarter', 'month'):
        dt = _add_months(dt, n * {'year': 12, 'quarter': 3, 'month': 1}[p])
    else:
        dt = dt + timedelta(**{p + 's' if p != 'week' else 'weeks': n})
    keep_date = date_only and p in ('year', 'quarter', 'month', 'week', 'day')
    return _fmt(dt, keep_date)


def _trunc(dt, p):
    if p == 'year':
        return dt.replace(month=1, day=1, hour=0, minute=0, second=0)
    if p == 'quarter':
        return dt.replace(month=(dt.month - 1) // 3 * 3 + 1, day=1, hour=0, minute=0, second=0)
    if p == 'month':
        return dt.replace(day=1, hour=0, minute=0, second=0)
    if p == 'week':
        d = dt - timedelta(days=dt.weekday())
        return d.replace(hour=0, minute=0, second=0)
    if p == 'day':
        return dt.replace(hour=0, minute=0, second=0)
    if p == 'hour':
        return dt.replace(minute=0, second=0)
    if p == 'minute':
        return dt.replace(second=0)
    return dt


def _datediff(part, a, b):
    """Redshift DATEDIFF: number of part boundaries crossed from a to b."""
    if part is None or a is None or b is None:
        return None
    p = _part(part)
    x, _ = _parse(a)
    y, _ = _parse(b)
    if p == 'year':
        return y.year - x.year
    if p == 'quarter':
        return (y.year - x.year) * 4 + ((y.month - 1) // 3 - (x.month - 1) // 3)
    if p == 'month':
        return (y.year - x.year) * 12 + (y.month - x.month)
    if p == 'week':
        return (_trunc(y, 'week') - _trunc(x, 'week')).days // 7
    secs = (_trunc(y, p) - _trunc(x, p)).total_seconds()
    return int(secs // {'day': 86400, 'hour': 3600, 'minute': 60, 'second': 1}[p])


def _date_trunc(part, t):
    if part is None or t is None:
        return None
    dt, _ = _parse(t)
    return _fmt(_trunc(dt, _part(part)), False)


def _date_part(part, t):
    if part is None or t is None:
        return None
    p = _part(part)
    dt, _ = _parse(t)
    if p == 'dow':
        return (dt.weekday() + 1) % 7  # Redshift: 0 = Sunday
    if p == 'doy':
        return dt.timetuple().tm_yday
    if p == 'epoch':
        return int((dt - datetime(1970, 1, 1)).total_seconds())
    if p == 'week':
        return dt.isocalendar()[1]
    if p == 'quarter':
        return (dt.month - 1) // 3 + 1
    return getattr(dt, p)


def _register(con):
    f = con.create_function
    f('DATEADD', 3, _dateadd, deterministic=True)
    f('DATE_ADD', 3, _dateadd, deterministic=True)
    f('DATEDIFF', 3, _datediff, deterministic=True)
    f('DATE_DIFF', 3, _datediff, deterministic=True)
    f('DATE_TRUNC', 2, _date_trunc, deterministic=True)
    f('DATE_PART', 2, _date_part, deterministic=True)
    f('NVL', 2, lambda a, b: b if a is None else a, deterministic=True)
    f('GETDATE', 0, lambda: datetime.now().strftime('%Y-%m-%d %H:%M:%S'))


def _run_query(con, q):
    return con.execute(_translate(q))
