# EXAMPLE course content: a broad 3-day data interview bootcamp on product analytics data.
# One instance of the data-interview-bootcamp skill. Write fresh content and seed data for every new course.
# Each lesson: id, title, mins, body (HTML), cells, quiz.
# Cell kinds: "py" (plain Python), "pd" (pandas), "sql" (Redshift syntax on SQLite via engine/sql_compat.py).

TITLE = "Coding Screen Bootcamp"
SUBTITLE = "Three days back to basics: Python data structures, advanced SQL, pandas and PySpark, with code that runs and checks itself right here."
STORAGE_KEY = "data-interview-bootcamp-v1"  # one key per course, so two courses on localhost:8000 don't overwrite each other

SEED_SQL = """
CREATE TABLE users (user_id TEXT, country TEXT, signup_date TEXT);
INSERT INTO users VALUES
 ('u1','US','2026-11-01'),('u2','JP','2026-11-01'),('u3','US','2026-11-02'),
 ('u4','FR','2026-11-02'),('u5','US','2026-11-03');
CREATE TABLE events (user_id TEXT, event_time TEXT, event_name TEXT, item_id TEXT);
INSERT INTO events VALUES
 ('u1','2026-11-01 09:00:00','view','p1'),('u1','2026-11-01 09:05:00','click','p1'),
 ('u1','2026-11-01 09:06:00','save','p1'),('u1','2026-11-01 09:50:00','view','p2'),
 ('u1','2026-11-02 10:00:00','view','p3'),('u1','2026-11-03 08:00:00','view','p1'),
 ('u1','2026-11-03 08:10:00','click','p1'),
 ('u2','2026-11-01 12:00:00','view','p2'),('u2','2026-11-01 12:20:00','view','p3'),
 ('u2','2026-11-01 12:21:00','click','p3'),('u2','2026-11-04 18:00:00','view','p1'),
 ('u3','2026-11-02 07:00:00','view','p1'),('u3','2026-11-02 07:01:00','view','p1'),
 ('u3','2026-11-02 07:02:00','click','p1'),('u3','2026-11-03 07:30:00','view','p2'),
 ('u3','2026-11-04 07:45:00','view','p3'),('u3','2026-11-04 07:46:00','save','p3'),
 ('u4','2026-11-02 20:00:00','view','p2'),
 ('u5','2026-11-03 11:00:00','view','p4'),('u5','2026-11-03 11:40:00','view','p4'),
 ('u5','2026-11-03 11:41:00','click','p4'),('u5','2026-11-03 11:42:00','save','p4');
"""

TABLES_HTML = """
<div class="tables">
<p class="small"><b>Practice tables</b> (every SQL cell runs against these):</p>
<p class="small"><code>users(user_id, country, signup_date)</code>: 5 users signed up Nov 1 to 3.<br>
<code>events(user_id, event_time, event_name, item_id)</code>: 22 events, <code>event_name</code> is view, click or save.</p>
<details><summary class="small"><b>Write Redshift SQL here.</b> What's supported, and how does it look in Spark SQL?</summary>
<p class="small">Queries run on SQLite in your browser with a Redshift layer on top, so Redshift syntax works: <code>::date</code>, <code>CAST(x AS DATE)</code>, <code>DATEADD</code>, <code>DATEDIFF</code>, <code>DATE_TRUNC</code>, <code>EXTRACT</code> / <code>DATE_PART</code>, <code>NVL</code>, <code>ILIKE</code>, <code>GETDATE()</code>. Not supported: <code>QUALIFY</code> (use a CTE), <code>LISTAGG</code>.</p>
<div class="scroll"><table class="cmp"><thead><tr><th>Task</th><th>Redshift (here)</th><th>Spark SQL</th></tr></thead><tbody>
<tr><td>Date from a timestamp</td><td><code>t::date</code></td><td><code>to_date(t)</code></td></tr>
<tr><td>Add 1 day</td><td><code>DATEADD(day, 1, t)</code></td><td><code>date_add(t, 1)</code></td></tr>
<tr><td>Days between</td><td><code>DATEDIFF(day, a, b)</code></td><td><code>datediff(b, a)</code> (note the order)</td></tr>
<tr><td>Minutes between</td><td><code>DATEDIFF(minute, a, b)</code></td><td><code>(unix_timestamp(b) - unix_timestamp(a)) / 60</code></td></tr>
<tr><td>Start of day or week</td><td><code>DATE_TRUNC('week', t)</code></td><td><code>date_trunc('week', t)</code></td></tr>
<tr><td>Filter on a window function</td><td>CTE, then <code>WHERE rn = 1</code></td><td>CTE, or <code>QUALIFY</code> on Databricks</td></tr>
<tr><td>Integer division <code>5 / 2</code></td><td>2</td><td>2.5</td></tr>
</tbody></table></div>
</details>
</div>
"""

DAYS = []

# ---------------------------------------------------------------- DAY 1
DAYS.append({
 "id": "d1", "title": "Day 1", "theme": "Python for data people",
 "goal": "Solve the kind of problem a coding screen opens with, using only lists, dicts, sets and sorting.",
 "lessons": [
 {
  "id": "d1-start", "title": "How to use this course", "mins": 10,
  "body": """
<p class="lead">Three days, about three hours each. Every lesson has a short idea, a worked example you can run, and an exercise that checks itself.</p>
<ul>
<li><b>Run</b> executes your code right here in the page. Python, pandas and SQL all run in your browser; nothing is sent anywhere.</li>
<li><b>Check</b> runs hidden tests against your answer, like an interviewer trying edge cases.</li>
<li><b>Hint</b> and <b>Solution</b> are there when you're stuck. Rule of thumb: try for 15 minutes, take the hint, try 10 more, then read the solution and retype it tomorrow from memory.</li>
<li><b>My notes</b> sits at the bottom of every lesson: jot down built-in functions you didn't know and mistakes you made, or flag the lesson as a weak spot.</li>
<li><b>Review my notes</b> (top of the page) collects your notes, flagged lessons, and every exercise where you opened the hint or solution or failed a check, weakest first. Use it at the end of each day.</li>
<li>Your code, notes and progress are saved in this browser.</li>
</ul>
<div class="analogy"><b>The one idea behind the whole course:</b> you already think in SQL. Most coding screen problems are a GROUP BY, a JOIN, a DISTINCT or an ORDER BY ... LIMIT, written in Python instead. Each lesson shows you the SQL you already know next to the Python you're learning.</div>
<p>The first time you press Run, the page downloads Python (about 10 MB). That takes 10 to 30 seconds once, then it's instant.</p>
<p><b>Day 1:</b> Python data structures. <b>Day 2:</b> advanced SQL and Spark SQL. <b>Day 3:</b> pandas, PySpark, and a timed mock interview.</p>
""",
  "cells": [
   {"id": "c-hello", "kind": "py", "title": "Warm-up: press Run",
    "starter": "items = ['cat', 'dog', 'cat', 'bird']\nprint(len(items), 'items')\nprint('first:', items[0], '| last:', items[-1])\n",
    "solution": "", "tests": "", "hint": ""}
  ], "quiz": []
 },
 {
  "id": "d1-lists-dicts", "title": "Lists and dicts", "mins": 30,
  "body": """
<p class="lead">A list is an ordered column. A dict is a lookup table keyed by a primary key. Knowing which to reach for is half of most screen problems.</p>
<table class="cmp"><thead><tr><th>Task</th><th>List</th><th>Dict</th></tr></thead><tbody>
<tr><td>Is X in here?</td><td>Slow: checks every item, O(n)</td><td>Instant, O(1)</td></tr>
<tr><td>Get by position</td><td><code>items[0]</code></td><td>Not applicable</td></tr>
<tr><td>Get by key</td><td>Not applicable</td><td><code>d["u1"]</code></td></tr>
<tr><td>SQL cousin</td><td>A column</td><td>A table with a primary key</td></tr>
</tbody></table>
<div class="analogy"><b>Analogy:</b> a list is a notebook; to find a name you flip every page. A dict is the index at the back; you jump straight to the page. Many "make it faster" follow-ups are just "swap the notebook for the index".</div>
<pre><code>counts = {}
for e in ["click", "view", "click"]:
    counts[e] = counts.get(e, 0) + 1   # GROUP BY e, COUNT(*)
# {'click': 2, 'view': 1}

user_country = {"u1": "US"}
user_country.get("u9", "NA")          # safe lookup, like COALESCE</code></pre>
<p>Edge cases interviewers always try: an <b>empty</b> input, <b>one</b> item, and <b>ties</b>. Decide what to return for each before you code.</p>
""",
  "cells": [
   {"id": "c-mostfreq", "kind": "py", "title": "Exercise: most frequent item",
    "prompt": "Return the item that appears most often. Ties go to the alphabetically smallest item. Empty list returns None.",
    "starter": "def most_frequent(items):\n    # your code here\n    pass\n",
    "solution": "def most_frequent(items):\n    if not items:\n        return None\n    counts = {}\n    for x in items:\n        counts[x] = counts.get(x, 0) + 1\n    best = max(counts.values())\n    return min(k for k, v in counts.items() if v == best)\n",
    "tests": "check('basic', most_frequent(['a','b','a','c','a']), 'a')\ncheck('tie goes alphabetical', most_frequent(['y','x','y','x','z']), 'x')\ncheck('empty list', most_frequent([]), None)\ncheck('single item', most_frequent(['item_9']), 'item_9')\n",
    "hint": "Build a counts dict first. Then find the highest count with max(counts.values()), and among the keys with that count pick min()."}
  ],
  "quiz": [
   {"q": "You need to check, millions of times, whether a user_id was already seen. Which structure?",
    "options": ["A list", "A set or dict", "A sorted list"], "answer": 1,
    "why": "Membership in a set or dict is O(1). A list checks every item, O(n), which turns a loop into O(n squared)."}
  ]
 },
 {
  "id": "d1-collections", "title": "Counter, defaultdict, set", "mins": 30,
  "body": """
<p class="lead">Three shortcuts from the standard library that turn 6 lines into 1. Interviewers expect you to know them.</p>
<table class="cmp"><thead><tr><th>Tool</th><th>What it does</th><th>SQL cousin</th></tr></thead><tbody>
<tr><td><code>Counter(items)</code></td><td>Counts everything; <code>.most_common(k)</code> gives the top k</td><td>GROUP BY + COUNT + ORDER BY + LIMIT</td></tr>
<tr><td><code>defaultdict(list)</code></td><td>Groups values under a key with no "if key not in" checks</td><td>GROUP BY with ARRAY_AGG</td></tr>
<tr><td><code>set(a) &amp; set(b)</code></td><td>Items in both</td><td>INNER JOIN on the key</td></tr>
<tr><td><code>set(a) - set(b)</code></td><td>In a, not in b</td><td>LEFT JOIN ... WHERE b.key IS NULL</td></tr>
</tbody></table>
<pre><code>from collections import Counter, defaultdict

Counter(["click", "view", "click"]).most_common(1)   # [('click', 2)]

by_user = defaultdict(list)
for user, item in [("u1", "p1"), ("u2", "p2"), ("u1", "p3")]:
    by_user[user].append(item)
# {'u1': ['p1', 'p3'], 'u2': ['p2']}</code></pre>
""",
  "cells": [
   {"id": "c-minutes", "kind": "py", "title": "Exercise: total minutes per user",
    "prompt": "Given a list of (user_id, minutes) pairs, return a dict of total minutes per user.",
    "starter": "def total_minutes(sessions):\n    pass\n",
    "solution": "from collections import defaultdict\n\ndef total_minutes(sessions):\n    totals = defaultdict(int)\n    for user, minutes in sessions:\n        totals[user] += minutes\n    return dict(totals)\n",
    "tests": "check('basic', total_minutes([('u1',10),('u2',5),('u1',7)]), {'u1':17,'u2':5})\ncheck('empty', total_minutes([]), {})\n",
    "hint": "defaultdict(int) starts every new key at 0, so totals[user] += minutes just works."},
   {"id": "c-common", "kind": "py", "title": "Exercise: users in both lists",
    "prompt": "Return a sorted list of user_ids that appear in both lists, with no duplicates.",
    "starter": "def common_users(a, b):\n    pass\n",
    "solution": "def common_users(a, b):\n    return sorted(set(a) & set(b))\n",
    "tests": "check('basic', common_users(['u1','u2','u3'], ['u3','u1','u9']), ['u1','u3'])\ncheck('duplicates', common_users(['u1','u1'], ['u1']), ['u1'])\ncheck('none shared', common_users(['u1'], ['u2']), [])\n",
    "hint": "Think INNER JOIN: turn both lists into sets and take the intersection with &."}
  ],
  "quiz": [
   {"q": "What does Counter(['a','b','a']).most_common(1) return?",
    "options": ["'a'", "[('a', 2)]", "{'a': 2}"], "answer": 1,
    "why": "most_common returns a list of (item, count) pairs, even when you ask for one."}
  ]
 },
 {
  "id": "d1-sorting", "title": "Sorting and top-K", "mins": 30,
  "body": """
<p class="lead">ORDER BY in Python is <code>sorted(items, key=...)</code>. The key is a function that says what to sort on. Return a tuple to sort on several columns.</p>
<pre><code>rows = [("p2", 5), ("p1", 5), ("p3", 9)]

sorted(rows, key=lambda r: r[1])              # ORDER BY count
sorted(rows, key=lambda r: (-r[1], r[0]))     # ORDER BY count DESC, item ASC
# [('p3', 9), ('p1', 5), ('p2', 5)]</code></pre>
<div class="analogy"><b>Trick worth remembering:</b> to sort one column descending and another ascending, negate the number: <code>(-count, name)</code>. That's how you break ties alphabetically.</div>
<p>For top-K on huge data, <code>heapq.nlargest(k, items, key=...)</code> avoids sorting everything: O(n log k) instead of O(n log n). Mention it as your follow-up even if you use sorted().</p>
""",
  "cells": [
   {"id": "c-topk", "kind": "py", "title": "Exercise: top K items",
    "prompt": "events is a list of item IDs like ['p1', 'p2', 'p1'], one entry each time someone engaged with that item. Return the k items that appear most often, most frequent first. If two items appear equally often, put the alphabetically smaller one first.",
    "starter": "def top_k_items(events, k):\n    pass\n",
    "solution": "from collections import Counter\n\ndef top_k_items(events, k):\n    counts = Counter(events)\n    return sorted(counts, key=lambda p: (-counts[p], p))[:k]\n",
    "tests": "check('basic', top_k_items(['p1','p2','p1','p3','p2','p1'], 2), ['p1','p2'])\ncheck('tie alphabetical', top_k_items(['b','a','b','a','c'], 2), ['a','b'])\ncheck('k bigger than data', top_k_items(['p1'], 5), ['p1'])\ncheck('empty', top_k_items([], 3), [])\n",
    "hint": "Count with Counter, then sorted(counts, key=lambda p: (-counts[p], p)) and slice the first k."}
  ],
  "quiz": [
   {"q": "Interviewer: 'There are a billion events and k is 10. Can you do better than sorting?'",
    "options": ["No, sorting is optimal", "Use a heap of size k: O(n log k)", "Use a list and check every item"], "answer": 1,
    "why": "A heap that only keeps the k best items costs O(n log k). With k=10 that's almost linear."}
  ]
 },
 {
  "id": "d1-strings", "title": "Parsing logs", "mins": 30,
  "body": """
<p class="lead">Coding screens often dress problems up as logs. That means splitting strings, skipping bad lines, then counting.</p>
<pre><code>line = "2026-11-01T10:00:00 u1 click item_9"
ts, user, action, item = line.split()   # split on whitespace
line.strip()                            # trim edges
"click" in line                          # substring check
line.startswith("2026-11")              # prefix check</code></pre>
<div class="analogy"><b>Your edge:</b> data people clean messy data every day. Say it out loud in the interview: "I'll skip blank or malformed lines and keep a count of them." That's exactly the data-quality instinct they want to hear.</div>
""",
  "cells": [
   {"id": "c-logs", "kind": "py", "title": "Exercise: clicks per user from raw logs",
    "prompt": "Each line is 'timestamp user action item'. Count lines where action is 'click', per user. Skip blank lines and lines without exactly 4 parts.",
    "starter": "def clicks_per_user(lines):\n    pass\n",
    "solution": "def clicks_per_user(lines):\n    counts = {}\n    for line in lines:\n        parts = line.split()\n        if len(parts) != 4:\n            continue\n        _, user, action, _ = parts\n        if action == 'click':\n            counts[user] = counts.get(user, 0) + 1\n    return counts\n",
    "tests": "logs = ['2026-11-01T10:00 u1 click p9', '2026-11-01T10:01 u2 view p1', '', '2026-11-01T10:02 u1 click p3', 'garbage', '2026-11-01T10:05 u2 click p1']\ncheck('basic', clicks_per_user(logs), {'u1':2,'u2':1})\ncheck('no clicks', clicks_per_user(['t u1 view p1']), {})\n",
    "hint": "parts = line.split(); if len(parts) != 4: continue. Then unpack and count only when action == 'click'."}
  ], "quiz": []
 },
 {
  "id": "d1-nested", "title": "Nested data (JSON)", "mins": 30,
  "body": """
<p class="lead">Event data is usually a list of dicts with dicts and lists inside. The skill is flattening it: one output row per item, exactly like EXPLODE in Spark SQL.</p>
<pre><code>event = {"user": "u1", "props": {"page": "home", "items": ["p1", "p2"]}}

event["props"]["page"]              # 'home'
event.get("props", {}).get("x")     # safe: None instead of a crash
for item in event["props"]["items"]:
    print(event["user"], item)       # one row per item = EXPLODE</code></pre>
<div class="analogy"><b>SQL translation:</b> <code>SELECT user, item FROM events LATERAL VIEW explode(props.items) t AS item</code> is the same as a loop inside a loop.</div>
""",
  "cells": [
   {"id": "c-flatten", "kind": "py", "title": "Exercise: explode nested events",
    "prompt": "Return a list of (user, page, item) tuples, one per item, in input order. Events with no items produce no rows. A missing 'items' key counts as empty.",
    "starter": "def flatten(events):\n    pass\n",
    "solution": "def flatten(events):\n    rows = []\n    for e in events:\n        props = e.get('props', {})\n        for item in props.get('items', []):\n            rows.append((e['user'], props.get('page'), item))\n    return rows\n",
    "tests": "ev = [{'user':'u1','props':{'page':'home','items':['p1','p2']}}, {'user':'u2','props':{'page':'search','items':[]}}, {'user':'u3','props':{'page':'board'}}, {'user':'u4','props':{'page':'home','items':['p9']}}]\ncheck('basic', flatten(ev), [('u1','home','p1'),('u1','home','p2'),('u4','home','p9')])\ncheck('empty', flatten([]), [])\n",
    "hint": "Two loops: for each event, for each item in event['props'].get('items', []), append a tuple. Use .get so a missing key doesn't crash."}
  ], "quiz": []
 },
 {
  "id": "d1-class", "title": "Design a small class", "mins": 35,
  "body": """
<p class="lead">"Implement a class that..." shows up often in coding screens (a common one: a Sparse Matrix class). It's data modeling: pick the storage, then write the methods.</p>
<pre><code>class Counter2:
    def __init__(self):          # runs when you create one
        self.counts = {}         # the storage you chose

    def add(self, key):          # a method
        self.counts[key] = self.counts.get(key, 0) + 1

c = Counter2()
c.add("p1")</code></pre>
<div class="analogy"><b>Analogy:</b> a sparse vector is like a wide table where most cells are 0. You'd never store all the zeros in a warehouse; you'd store (column, value) only where value is nonzero. Same here: store a dict of index to value.</div>
""",
  "cells": [
   {"id": "c-sparse", "kind": "py", "title": "Exercise: SparseVector",
    "prompt": "Build SparseVector(nums) that stores only nonzero values, and dot(other) that returns the dot product with another SparseVector of the same length.",
    "starter": "class SparseVector:\n    def __init__(self, nums):\n        pass\n\n    def dot(self, other):\n        pass\n",
    "solution": "class SparseVector:\n    def __init__(self, nums):\n        self.vals = {i: v for i, v in enumerate(nums) if v != 0}\n\n    def dot(self, other):\n        small, big = (self, other) if len(self.vals) <= len(other.vals) else (other, self)\n        return sum(v * big.vals.get(i, 0) for i, v in small.vals.items())\n",
    "tests": "a = SparseVector([1,0,0,2,3]); b = SparseVector([0,3,0,4,0])\ncheck('dot', a.dot(b), 8)\ncheck('stores only nonzeros', len(a.vals) if hasattr(a,'vals') else 3, 3)\ncheck('all zeros', SparseVector([0,0]).dot(SparseVector([5,5])), 0)\n",
    "hint": "In __init__, keep a dict {index: value} for nonzero values only. In dot, loop over one dict and look up the same index in the other with .get(i, 0)."}
  ],
  "quiz": [
   {"q": "Follow-up: 'One vector has 10 nonzeros, the other has a million.' How do you make dot() fast?",
    "options": ["Loop over the big one", "Loop over the small one and look up in the big one", "Convert both to lists"], "answer": 1,
    "why": "Looping over the smaller dict and doing O(1) lookups in the bigger one costs 10 steps instead of a million."}
  ]
 },
 {
  "id": "d1-dag", "title": "Stretch: order tasks in a DAG", "mins": 35,
  "body": """
<p class="lead">If you've worked with Airflow, you already understand this one. Given tasks and their upstreams, produce an order where every task runs after its upstreams. It's called topological sort.</p>
<ol>
<li>Count each task's unfinished upstreams.</li>
<li>Start with tasks that have zero upstreams (put them in a queue).</li>
<li>Pop one, add it to the order, and lower the count of everything downstream of it. Any task that reaches zero joins the queue.</li>
<li>If some tasks never reach zero, there's a cycle. Airflow would refuse that DAG too.</li>
</ol>
<pre><code>from collections import deque
q = deque(["a"]); q.append("b"); q.popleft()   # 'a', first in, first out</code></pre>
""",
  "cells": [
   {"id": "c-dag", "kind": "py", "title": "Exercise: task_order",
    "prompt": "deps maps each task to a list of its upstream tasks. Return a list with every task in a valid run order. Raise ValueError if there's a cycle.",
    "starter": "def task_order(deps):\n    pass\n",
    "solution": "from collections import deque\n\ndef task_order(deps):\n    tasks = set(deps)\n    for ups in deps.values():\n        tasks.update(ups)\n    remaining = {t: 0 for t in tasks}\n    downstream = {t: [] for t in tasks}\n    for t, ups in deps.items():\n        for u in ups:\n            remaining[t] += 1\n            downstream[u].append(t)\n    q = deque(sorted(t for t in tasks if remaining[t] == 0))\n    order = []\n    while q:\n        t = q.popleft()\n        order.append(t)\n        for d in downstream[t]:\n            remaining[d] -= 1\n            if remaining[d] == 0:\n                q.append(d)\n    if len(order) != len(tasks):\n        raise ValueError('cycle')\n    return order\n",
    "tests": "def _valid(order, deps):\n    pos = {t:i for i,t in enumerate(order)}\n    return all(pos[u] < pos[t] for t,ups in deps.items() for u in ups)\nd = {'load':['extract'], 'transform':['load'], 'report':['transform','load'], 'extract':[]}\no = task_order(d)\ncheck('every task once', sorted(o) if o else o, ['extract','load','report','transform'])\ncheck('valid order', _valid(o, d) if o else False, True)\ntry:\n    task_order({'a':['b'], 'b':['a']})\n    check('cycle raises ValueError', 'no error', 'ValueError')\nexcept ValueError:\n    check('cycle raises ValueError', 'ValueError', 'ValueError')\n",
    "hint": "Build remaining = number of upstreams per task and downstream = who depends on each task. Queue the zeros, pop, decrement downstream, queue new zeros. If the order is shorter than the task count, raise ValueError."}
  ], "quiz": []
 }
 ]
})

# ---------------------------------------------------------------- DAY 2
DAYS.append({
 "id": "d2", "title": "Day 2", "theme": "Advanced SQL and Spark SQL",
 "goal": "Write window-function queries fluently and talk through how you'd make them fast on Spark.",
 "lessons": [
 {
  "id": "d2-rownumber", "title": "ROW_NUMBER: latest record and dedup", "mins": 30,
  "body": TABLES_HTML + """
<p class="lead">The single most asked SQL pattern: rank rows within a group, then keep rank 1. It handles "latest event per user", "dedupe keeping the newest", and "top N per group".</p>
<pre><code>WITH ranked AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_time DESC) AS rn
  FROM events
)
SELECT * FROM ranked WHERE rn = 1;</code></pre>
<table class="cmp"><thead><tr><th>Function</th><th>Ties</th><th>Use it for</th></tr></thead><tbody>
<tr><td>ROW_NUMBER</td><td>Breaks ties arbitrarily: 1, 2, 3</td><td>Exactly one row per group</td></tr>
<tr><td>RANK</td><td>Ties share a rank, then skip: 1, 1, 3</td><td>Leaderboards</td></tr>
<tr><td>DENSE_RANK</td><td>Ties share, no gaps: 1, 1, 2</td><td>"Second highest value"</td></tr>
</tbody></table>
<div class="analogy"><b>Say this in the interview:</b> "I'll add a tiebreaker to the ORDER BY so the result is deterministic." Interviewers listen for that.</div>
""",
  "cells": [
   {"id": "s-latest", "kind": "sql", "title": "Exercise: each user's latest event",
    "prompt": "Return user_id, event_time and event_name of each user's most recent event (one row per user).",
    "starter": "-- your query here\nSELECT user_id, event_time, event_name\nFROM events\nLIMIT 5;\n",
    "solution": "WITH ranked AS (\n  SELECT user_id, event_time, event_name,\n         ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_time DESC) AS rn\n  FROM events\n)\nSELECT user_id, event_time, event_name\nFROM ranked\nWHERE rn = 1;\n",
    "hint": "Wrap the ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_time DESC) in a CTE, then filter rn = 1 outside it. You can't filter on a window function in the same SELECT's WHERE."}
  ],
  "quiz": [
   {"q": "Why can't you write WHERE ROW_NUMBER() OVER (...) = 1 directly?",
    "options": ["Window functions run after WHERE, so you filter them in an outer query or CTE", "ROW_NUMBER isn't allowed in Spark", "It works fine"], "answer": 0,
    "why": "Logical order: FROM, WHERE, GROUP BY, HAVING, window functions, SELECT, ORDER BY. WHERE runs before the window exists. (Some engines add QUALIFY for this.)"}
  ]
 },
 {
  "id": "d2-lag", "title": "LAG, LEAD and running totals", "mins": 30,
  "body": TABLES_HTML + """
<p class="lead">LAG looks at the previous row, LEAD at the next one. Add a frame to SUM and you get running totals. This covers day-over-day change, time between events, and cumulative metrics.</p>
<pre><code>SELECT day, events,
       LAG(events) OVER (ORDER BY day)            AS prev_day,
       SUM(events) OVER (ORDER BY day
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM daily;</code></pre>
<div class="analogy"><b>Analogy:</b> a window function is a spreadsheet formula that looks up or down the column (LAG = the cell above) without collapsing rows the way GROUP BY does.</div>
""",
  "cells": [
   {"id": "s-dod", "kind": "sql", "title": "Exercise: day-over-day change",
    "prompt": "One row per day: day, events (count that day), prev_events (previous day's count) and change (events minus prev_events). The first day has NULLs.",
    "starter": "SELECT event_time::date AS day, COUNT(*) AS events\nFROM events\nGROUP BY 1;\n",
    "solution": "WITH d AS (\n  SELECT event_time::date AS day, COUNT(*) AS events\n  FROM events\n  GROUP BY 1\n)\nSELECT day, events,\n       LAG(events) OVER (ORDER BY day) AS prev_events,\n       events - LAG(events) OVER (ORDER BY day) AS change\nFROM d;\n",
    "hint": "Aggregate to daily counts in a CTE first, then apply LAG(events) OVER (ORDER BY day) on top."}
  ], "quiz": []
 },
 {
  "id": "d2-sessions", "title": "Sessionization", "mins": 35,
  "body": TABLES_HTML + """
<p class="lead">A classic for product analytics teams: a new session starts when a user is idle for more than 30 minutes. Three steps, each a window function or a CASE.</p>
<ol>
<li>LAG the previous event time per user.</li>
<li>Flag a new session when there's no previous event or the gap is over 30 minutes.</li>
<li>SUM the flags: per user for a session count, or as a running SUM for a session id.</li>
</ol>
<p class="small">Minutes between two timestamps: Redshift (here) <code>DATEDIFF(minute, prev_time, event_time)</code>; Spark SQL <code>(unix_timestamp(event_time) - unix_timestamp(prev_time)) / 60</code>.</p>
""",
  "cells": [
   {"id": "s-sessions", "kind": "sql", "title": "Exercise: sessions per user",
    "prompt": "Return user_id and sessions, using a 30-minute inactivity gap.",
    "starter": "SELECT user_id, event_time,\n       LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) AS prev_time\nFROM events;\n",
    "solution": "WITH e AS (\n  SELECT user_id, event_time,\n         LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) AS prev_time\n  FROM events\n),\nflags AS (\n  SELECT user_id,\n         CASE WHEN prev_time IS NULL\n                OR DATEDIFF(minute, prev_time, event_time) > 30\n              THEN 1 ELSE 0 END AS new_session\n  FROM e\n)\nSELECT user_id, SUM(new_session) AS sessions\nFROM flags\nGROUP BY user_id;\n",
    "hint": "The starter gives you step 1. Wrap it in a CTE, add a CASE that returns 1 for a new session, then SUM it GROUP BY user_id."}
  ],
  "quiz": [
   {"q": "To give every event a session_id instead of counting sessions, what do you change?",
    "options": ["Use a running SUM(new_session) OVER (PARTITION BY user_id ORDER BY event_time)", "Use COUNT(DISTINCT user_id)", "Use RANK()"], "answer": 0,
    "why": "A running sum of the new-session flags increases by 1 at each session start, which numbers the sessions 1, 2, 3 per user."}
  ]
 },
 {
  "id": "d2-funnel", "title": "Funnels and retention", "mins": 35,
  "body": TABLES_HTML + """
<p class="lead">Conditional aggregation answers most funnel and retention questions in one pass: put the condition inside the aggregate.</p>
<pre><code>COUNT(DISTINCT CASE WHEN event_name = 'click' THEN user_id END) AS clickers</code></pre>
<p>For retention, LEFT JOIN users to events so users with no later activity still count in the cohort, then flag the activity you care about.</p>
<div class="analogy"><b>Talk like a practitioner:</b> in the interview, mention the definition choices out loud: distinct users or events, calendar day or 24 hours, and how you treat users with no events.</div>
""",
  "cells": [
   {"id": "s-funnel", "kind": "sql", "title": "Exercise: view to click to save funnel",
    "prompt": "Return one row with viewers, clickers and savers (distinct users who did each event).",
    "starter": "SELECT event_name, COUNT(*)\nFROM events\nGROUP BY event_name;\n",
    "solution": "SELECT\n  COUNT(DISTINCT CASE WHEN event_name = 'view'  THEN user_id END) AS viewers,\n  COUNT(DISTINCT CASE WHEN event_name = 'click' THEN user_id END) AS clickers,\n  COUNT(DISTINCT CASE WHEN event_name = 'save'  THEN user_id END) AS savers\nFROM events;\n",
    "hint": "One SELECT, three COUNT(DISTINCT CASE WHEN event_name = '...' THEN user_id END) columns, no GROUP BY."},
   {"id": "s-d1", "kind": "sql", "title": "Exercise: D1 retention by signup cohort",
    "prompt": "For each signup_date: cohort_size and d1_retained (users with any event on the day after signup).",
    "starter": "SELECT u.signup_date, COUNT(*) AS cohort_size\nFROM users u\nGROUP BY u.signup_date;\n",
    "solution": "SELECT u.signup_date,\n       COUNT(DISTINCT u.user_id) AS cohort_size,\n       COUNT(DISTINCT CASE WHEN e.event_time::date = DATEADD(day, 1, u.signup_date)\n                           THEN u.user_id END) AS d1_retained\nFROM users u\nLEFT JOIN events e ON e.user_id = u.user_id\nGROUP BY u.signup_date;\n",
    "hint": "LEFT JOIN events, keep COUNT(DISTINCT u.user_id) for the cohort, and add COUNT(DISTINCT CASE WHEN e.event_time::date = DATEADD(day, 1, u.signup_date) THEN u.user_id END). In Spark: date_add(signup_date, 1)."}
  ],
  "quiz": [
   {"q": "Your retention query joins users to events and the cohort sizes look too big. Most likely cause?",
    "options": ["Join fan-out: one user matches many events, so COUNT(*) counts events, not users", "LEFT JOIN drops users", "DATE() is wrong"], "answer": 0,
    "why": "Joining one-to-many multiplies rows. Count DISTINCT user_id, or aggregate events per user before joining."}
  ]
 },
 {
  "id": "d2-islands", "title": "Stretch: streaks (gaps and islands)", "mins": 30,
  "body": TABLES_HTML + """
<p class="lead">"Longest streak of consecutive active days" is the gaps-and-islands trick. Subtract a row number from the date: consecutive days produce the same result, so you can group on it.</p>
<table class="cmp"><thead><tr><th>day</th><th>row_number</th><th>day minus row_number</th></tr></thead><tbody>
<tr><td>Nov 1</td><td>1</td><td>Oct 31</td></tr><tr><td>Nov 2</td><td>2</td><td>Oct 31</td></tr><tr><td>Nov 3</td><td>3</td><td>Oct 31</td></tr><tr><td>Nov 6</td><td>4</td><td>Nov 2 (new streak)</td></tr>
</tbody></table>
""",
  "cells": [
   {"id": "s-streak", "kind": "sql", "title": "Exercise: longest streak per user",
    "prompt": "Return user_id and longest_streak (most consecutive days with at least one event).",
    "starter": "SELECT DISTINCT user_id, event_time::date AS day\nFROM events\nORDER BY user_id, day;\n",
    "solution": "WITH d AS (\n  SELECT DISTINCT user_id, event_time::date AS day FROM events\n),\ng AS (\n  SELECT user_id, day,\n         DATEADD(day, -ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day), day) AS grp\n  FROM d\n)\nSELECT user_id, MAX(cnt) AS longest_streak\nFROM (SELECT user_id, grp, COUNT(*) AS cnt FROM g GROUP BY user_id, grp)\nGROUP BY user_id;\n",
    "hint": "Distinct user-days, then DATEADD(day, -ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day), day) as a group key: consecutive days land on the same date. Count per group, take the MAX per user. Spark: date_sub(day, row_number)."}
  ], "quiz": []
 },
 {
  "id": "d2-spark", "title": "Spark SQL and making queries fast", "mins": 40,
  "body": """
<p class="lead">For a Staff or Senior screen, writing a correct query isn't enough. Expect the follow-up "this table has billions of rows; how do you make it fast?" Here's what to say.</p>
<table class="cmp"><thead><tr><th>Idea</th><th>What it means</th><th>What to say</th></tr></thead><tbody>
<tr><td>Partition pruning</td><td>Tables are split into folders by a column, usually date</td><td>"Filter on the partition column, dt, so Spark reads only those folders."</td></tr>
<tr><td>Predicate pushdown and column pruning</td><td>Parquet skips columns and row groups you don't need</td><td>"Select only the columns I need and filter early, never SELECT *."</td></tr>
<tr><td>Broadcast join</td><td>Send a small table to every worker instead of shuffling the big one</td><td>"users is small, so I'd broadcast it: /*+ BROADCAST(u) */."</td></tr>
<tr><td>Skew</td><td>One key holds most rows, so one worker does all the work</td><td>"I'd check for hot keys, salt them, or handle them separately."</td></tr>
<tr><td>Shuffle</td><td>Moving data between workers for GROUP BY, JOIN, window functions</td><td>"Aggregate before joining to shrink what gets shuffled."</td></tr>
<tr><td>Fan-out</td><td>One-to-many joins multiply rows</td><td>"Check the grain on both sides before joining."</td></tr>
</tbody></table>
<p><b>Spark SQL for nested event data</b> (what "nested data" in the JD most likely means):</p>
<pre><code>-- struct field access
SELECT event.props.page FROM raw_events;

-- one row per array element
SELECT user_id, item
FROM raw_events
LATERAL VIEW explode(event.items) t AS item;

-- parse a JSON string column
SELECT from_json(payload, 'page STRING, items ARRAY&lt;STRING&gt;') AS p FROM raw;
SELECT get_json_object(payload, '$.page') FROM raw;</code></pre>
<table class="cmp"><thead><tr><th>Redshift (this course)</th><th>Spark SQL</th></tr></thead><tbody>
<tr><td><code>DATEADD(day, 1, t)</code></td><td><code>date_add(t, 1)</code></td></tr>
<tr><td><code>DATEDIFF(day, b, a)</code></td><td><code>datediff(a, b)</code> (days) or <code>unix_timestamp</code> difference (seconds)</td></tr>
<tr><td><code>SUPER</code> type with PartiQL, <code>LISTAGG</code></td><td><code>explode</code>, <code>collect_list</code>, <code>array_contains</code></td></tr>
<tr><td>CTE plus filter on rn (Redshift also has <code>QUALIFY</code>; this course doesn't)</td><td>Same, or <code>QUALIFY rn = 1</code> on Databricks</td></tr>
</tbody></table>
""",
  "cells": [],
  "quiz": [
   {"q": "Your query on a 5 TB events table partitioned by dt is slow. First thing to check?",
    "options": ["Whether the WHERE clause filters on dt so partitions get pruned", "Add more workers", "Rewrite it in Python"], "answer": 0,
    "why": "Without a filter on the partition column, Spark scans every partition. Pruning is the cheapest, biggest win."},
   {"q": "Joining a 2 billion row events table to a 50,000 row items table. Best join strategy?",
    "options": ["Shuffle both tables", "Broadcast the small items table", "Cross join"], "answer": 1,
    "why": "A broadcast join copies the small table to every worker, so the big table never moves."},
   {"q": "One job stage takes 2 hours while every other task finishes in 2 minutes. Likely cause?",
    "options": ["Data skew on a hot key", "Too few columns", "The table is partitioned"], "answer": 0,
    "why": "One straggler task usually means one key (often a null or a bot user) holds a huge share of rows."},
   {"q": "Which turns an array column into one row per element in Spark SQL?",
    "options": ["collect_list", "explode", "from_json"], "answer": 1,
    "why": "explode goes from array to rows; collect_list goes the other way, from rows to an array."}
  ]
 }
 ]
})

# ---------------------------------------------------------------- DAY 3
DAYS.append({
 "id": "d3", "title": "Day 3", "theme": "pandas, PySpark and a mock interview",
 "goal": "Clean and reshape data in pandas, translate it to PySpark, then run a timed mock round.",
 "lessons": [
 {
  "id": "d3-clean", "title": "pandas: inspect and clean", "mins": 35,
  "body": """
<p class="lead">A pandas DataFrame is a table in memory. Cleaning questions test whether you check the data before trusting it, which you already do every day.</p>
<pre><code>import pandas as pd
df.head(); df.info(); df.describe()          # look first
df.isna().sum()                               # nulls per column
df["country"] = df["country"].str.strip().str.upper()
df["country"] = df["country"].fillna("UNKNOWN")
df["signup_date"] = pd.to_datetime(df["signup_date"])
df = df.drop_duplicates(subset="user_id", keep="first")</code></pre>
<div class="analogy"><b>Order matters:</b> strip and standardize text <i>before</i> you dedupe or group, or " us" and "US" count as different countries. Saying that out loud scores points.</div>
<p class="small">The first pandas run downloads pandas (about 15 MB more). Give it 20 seconds.</p>
""",
  "cells": [
   {"id": "p-clean", "kind": "pd", "title": "Exercise: clean a users table",
    "prompt": "clean(df) should: strip spaces and upper-case country, fill missing country with 'UNKNOWN', parse signup_date to datetime, and drop duplicate user_id rows keeping the first. Return the cleaned DataFrame.",
    "starter": "import pandas as pd\n\nraw = pd.DataFrame({\n    'user_id': ['u1', 'u2', 'u2', 'u3', 'u4'],\n    'country': [' us', 'JP ', 'JP', None, 'Us'],\n    'signup_date': ['2026-11-01', '2026-11-01', '2026-11-01', '2026-11-02', '2026-11-03'],\n})\n\ndef clean(df):\n    df = df.copy()\n    # your code here\n    return df\n\nprint(clean(raw))\n",
    "solution": "import pandas as pd\n\nraw = pd.DataFrame({\n    'user_id': ['u1', 'u2', 'u2', 'u3', 'u4'],\n    'country': [' us', 'JP ', 'JP', None, 'Us'],\n    'signup_date': ['2026-11-01', '2026-11-01', '2026-11-01', '2026-11-02', '2026-11-03'],\n})\n\ndef clean(df):\n    df = df.copy()\n    df['country'] = df['country'].str.strip().str.upper().fillna('UNKNOWN')\n    df['signup_date'] = pd.to_datetime(df['signup_date'])\n    df = df.drop_duplicates(subset='user_id', keep='first')\n    return df\n\nprint(clean(raw))\n",
    "tests": "out = clean(raw)\ncheck('row count after dedup', len(out), 4)\ncheck('countries', sorted(out['country'].tolist()), ['JP','UNKNOWN','US','US'])\ncheck('signup_date is datetime', str(out['signup_date'].dtype).startswith('datetime64'), True)\ncheck('raw left unchanged', len(raw), 5)\n",
    "hint": "Chain .str.strip().str.upper().fillna('UNKNOWN') on the country column, use pd.to_datetime, then drop_duplicates(subset='user_id')."}
  ], "quiz": []
 },
 {
  "id": "d3-reshape", "title": "pandas: group, join, explode", "mins": 35,
  "body": """
<p class="lead">Three moves cover most pandas reshaping: <code>groupby</code> (GROUP BY), <code>merge</code> (JOIN) and <code>explode</code> (one row per list item).</p>
<table class="cmp"><thead><tr><th>SQL</th><th>pandas</th></tr></thead><tbody>
<tr><td>GROUP BY a, COUNT(DISTINCT b)</td><td><code>df.groupby("a")["b"].nunique()</code></td></tr>
<tr><td>Several aggregates</td><td><code>df.groupby("a").agg(n=("b", "count"), total=("c", "sum"))</code></td></tr>
<tr><td>LEFT JOIN ... ON key</td><td><code>left.merge(right, on="key", how="left")</code></td></tr>
<tr><td>LATERAL VIEW explode(items)</td><td><code>df.explode("items")</code></td></tr>
<tr><td>Pivot</td><td><code>df.pivot_table(index="a", columns="b", values="c", aggfunc="sum")</code></td></tr>
</tbody></table>
<p>Add <code>.reset_index()</code> after a groupby to turn the result back into a normal table.</p>
""",
  "cells": [
   {"id": "p-dau", "kind": "pd", "title": "Exercise: daily active users by country",
    "prompt": "dau(events, users) returns a DataFrame with columns country, date, dau (distinct users with an event that day), sorted by country then date.",
    "starter": "import pandas as pd\n\nevents = pd.DataFrame({\n    'user_id': ['u1','u1','u2','u3','u1','u3'],\n    'event_time': ['2026-11-01 09:00','2026-11-01 10:00','2026-11-01 12:00','2026-11-02 07:00','2026-11-02 08:00','2026-11-02 09:00'],\n})\nusers = pd.DataFrame({'user_id': ['u1','u2','u3'], 'country': ['US','JP','US']})\n\ndef dau(events, users):\n    pass\n\nprint(dau(events, users))\n",
    "solution": "import pandas as pd\n\nevents = pd.DataFrame({\n    'user_id': ['u1','u1','u2','u3','u1','u3'],\n    'event_time': ['2026-11-01 09:00','2026-11-01 10:00','2026-11-01 12:00','2026-11-02 07:00','2026-11-02 08:00','2026-11-02 09:00'],\n})\nusers = pd.DataFrame({'user_id': ['u1','u2','u3'], 'country': ['US','JP','US']})\n\ndef dau(events, users):\n    e = events.merge(users, on='user_id', how='left')\n    e['date'] = pd.to_datetime(e['event_time']).dt.strftime('%Y-%m-%d')\n    out = (e.groupby(['country', 'date'])['user_id'].nunique()\n             .reset_index(name='dau')\n             .sort_values(['country', 'date'])\n             .reset_index(drop=True))\n    return out\n\nprint(dau(events, users))\n",
    "tests": "out = dau(events, users)\nrows = [(r.country, str(r.date)[:10], int(r.dau)) for r in out.itertuples()]\ncheck('columns', list(out.columns), ['country','date','dau'])\ncheck('values', rows, [('JP','2026-11-01',1), ('US','2026-11-01',1), ('US','2026-11-02',2)])\n",
    "hint": "merge users onto events, make a date column from event_time, then groupby(['country','date'])['user_id'].nunique().reset_index(name='dau')."},
   {"id": "p-explode", "kind": "pd", "title": "Exercise: explode saved items",
    "prompt": "explode_items(df) turns the items list column into one row per item, drops rows with empty lists, and returns columns user and item with a clean 0..n index.",
    "starter": "import pandas as pd\n\nsaves = pd.DataFrame({'user': ['u1','u2','u3'], 'items': [['p1','p2'], [], ['p9']]})\n\ndef explode_items(df):\n    pass\n\nprint(explode_items(saves))\n",
    "solution": "import pandas as pd\n\nsaves = pd.DataFrame({'user': ['u1','u2','u3'], 'items': [['p1','p2'], [], ['p9']]})\n\ndef explode_items(df):\n    out = df.explode('items').dropna(subset=['items'])\n    out = out.rename(columns={'items': 'item'})[['user', 'item']]\n    return out.reset_index(drop=True)\n\nprint(explode_items(saves))\n",
    "tests": "out = explode_items(saves)\ncheck('columns', list(out.columns), ['user','item'])\ncheck('rows', list(map(tuple, out.values.tolist())), [('u1','p1'),('u1','p2'),('u3','p9')])\ncheck('clean index', list(out.index), [0,1,2])\n",
    "hint": "df.explode('items') turns an empty list into NaN, so follow it with dropna(subset=['items']), rename the column, and reset_index(drop=True)."}
  ], "quiz": []
 },
 {
  "id": "d3-pyspark", "title": "PySpark: the same moves at scale", "mins": 30,
  "body": """
<p class="lead">PySpark looks like pandas but runs lazily across many machines. Nothing executes until an action like <code>.show()</code>, <code>.count()</code> or <code>.write</code>. You can't run Spark in this page, so learn the translation and the "why".</p>
<table class="cmp"><thead><tr><th>pandas</th><th>PySpark</th></tr></thead><tbody>
<tr><td><code>df[df.x &gt; 1]</code></td><td><code>df.filter(F.col("x") &gt; 1)</code></td></tr>
<tr><td><code>df["y"] = ...</code></td><td><code>df = df.withColumn("y", ...)</code></td></tr>
<tr><td><code>groupby("a").agg(...)</code></td><td><code>df.groupBy("a").agg(F.countDistinct("b").alias("n"))</code></td></tr>
<tr><td><code>merge(..., how="left")</code></td><td><code>df.join(other, "key", "left")</code></td></tr>
<tr><td><code>explode("items")</code></td><td><code>df.withColumn("item", F.explode("items"))</code></td></tr>
<tr><td><code>drop_duplicates("id")</code></td><td><code>df.dropDuplicates(["id"])</code></td></tr>
<tr><td>Window</td><td><code>w = Window.partitionBy("u").orderBy("t")</code>; <code>F.row_number().over(w)</code></td></tr>
<tr><td><code>to_csv</code></td><td><code>df.write.partitionBy("dt").mode("overwrite").parquet(path)</code></td></tr>
</tbody></table>
<pre><code>from pyspark.sql import functions as F, Window

latest = (events
  .withColumn("rn", F.row_number().over(
      Window.partitionBy("user_id").orderBy(F.col("event_time").desc())))
  .filter("rn = 1"))</code></pre>
<div class="analogy"><b>Analogy:</b> pandas is cooking in your own kitchen: immediate, but limited to one stove. PySpark is writing a recipe for a restaurant kitchen: nothing happens until the order comes in, then many cooks run it in parallel.</div>
""",
  "cells": [],
  "quiz": [
   {"q": "You chain five withColumn calls in PySpark, then nothing seems to run. Why?",
    "options": ["Spark is lazy; transformations run only when an action such as show() or write is called", "withColumn is broken", "You need pandas"], "answer": 0,
    "why": "Transformations build a plan. Actions trigger it. That lets Spark optimize the whole plan at once."},
   {"q": "Which PySpark call matches pandas drop_duplicates(subset='user_id')?",
    "options": ["df.distinct()", "df.dropDuplicates(['user_id'])", "df.filter('user_id')"], "answer": 1,
    "why": "distinct() dedupes on all columns; dropDuplicates takes a subset."}
  ]
 },
 {
  "id": "d3-mock", "title": "Timed mock interview", "mins": 60,
  "body": """
<p class="lead">Two fresh problems, 25 minutes each, like the real round. Start the timer, talk out loud as if someone is listening, and don't open the solution until time's up.</p>
<div id="timer" class="timer"><span id="tclock">25:00</span><button type="button" id="tstart">Start 25 min</button><button type="button" id="treset" class="ghost">Reset</button></div>
<ol class="talk">
<li><b>Clarify:</b> restate it, ask about empty input, ties, output format.</li>
<li><b>Example:</b> walk a tiny input by hand.</li>
<li><b>Brute force first,</b> name its Big-O, then improve.</li>
<li><b>Code</b> while narrating.</li>
<li><b>Test</b> your example and one edge case.</li>
<li><b>Complexity:</b> say time and space.</li>
<li><b>Scale follow-up:</b> "what if it doesn't fit in memory?" Partition by key, aggregate in Spark, write partitioned output.</li>
</ol>
""",
  "cells": [
   {"id": "m-py", "kind": "py", "title": "Mock 1 (Python): each user's most saved item",
    "prompt": "saves is a list of (user, item) pairs. Return a dict mapping each user to the item they saved most often. Ties go to the alphabetically smaller item.",
    "starter": "def top_item_per_user(saves):\n    pass\n",
    "solution": "from collections import defaultdict, Counter\n\ndef top_item_per_user(saves):\n    by_user = defaultdict(Counter)\n    for user, item in saves:\n        by_user[user][item] += 1\n    return {u: min(c, key=lambda p: (-c[p], p)) for u, c in by_user.items()}\n",
    "tests": "s = [('u1','p1'),('u1','p2'),('u1','p1'),('u2','p9'),('u2','p3'),('u3','b'),('u3','a')]\ncheck('basic and ties', top_item_per_user(s), {'u1':'p1','u2':'p3','u3':'a'})\ncheck('empty', top_item_per_user([]), {})\n",
    "hint": "Group by user into a Counter of items: defaultdict(Counter). Then for each user pick min(counter, key=lambda p: (-counter[p], p))."},
   {"id": "m-sql", "kind": "sql", "title": "Mock 2 (SQL): most active user per country",
    "prompt": "For each country, return country, user_id and events for the user with the most events. Ties go to the smaller user_id. Countries whose users have no events can be skipped.",
    "starter": "-- tables: users, events\n",
    "solution": "WITH per_user AS (\n  SELECT u.country, u.user_id, COUNT(*) AS events\n  FROM users u\n  JOIN events e ON e.user_id = u.user_id\n  GROUP BY u.country, u.user_id\n),\nranked AS (\n  SELECT *, ROW_NUMBER() OVER (PARTITION BY country ORDER BY events DESC, user_id) AS rn\n  FROM per_user\n)\nSELECT country, user_id, events FROM ranked WHERE rn = 1;\n",
    "hint": "Aggregate events per (country, user_id) first, then ROW_NUMBER() OVER (PARTITION BY country ORDER BY events DESC, user_id) and keep rn = 1."}
  ],
  "quiz": []
 },
 {
  "id": "d3-ready", "title": "Interview-day checklist", "mins": 15,
  "body": """
<p class="lead">You've done the work. These are the things that decide close calls.</p>
<ul class="checks">
<li>Ask your recruiter the format in writing: general coding or data-focused, Python only or SQL too, CoderPad or Karat, AI tools allowed or not.</li>
<li>Ask whether someone from the hiring team can run the technical round, so it reflects the actual work.</li>
<li>Practice in a plain editor with no autocomplete, since CoderPad has none.</li>
<li>Keep a one-line opener ready that says what you build and who relies on it.</li>
<li>When stuck, think out loud and ask for a hint. Taking a hint costs less than going silent.</li>
<li>End every problem with complexity and a scale follow-up. That's where your pipeline experience shows.</li>
<li>Redo every exercise you needed the solution for, from memory, the night before.</li>
</ul>
""",
  "cells": [], "quiz": []
 }
 ]
})


# ---------------------------------------------------------------- EXAMPLES
# Sample calls per Python exercise. Outputs are computed from the solution at build time.
EXAMPLES = {
 "c-mostfreq": {"calls": ["most_frequent(['a','b','a','c','a'])", "most_frequent(['y','x','y','x','z'])", "most_frequent([])"],
                "note": "x and y both appear twice, so the alphabetically smaller one, x, wins."},
 "c-minutes": {"calls": ["total_minutes([('u1', 10), ('u2', 5), ('u1', 7)])"], "note": "u1 has two sessions: 10 + 7 = 17."},
 "c-common": {"calls": ["common_users(['u1','u2','u3'], ['u3','u1','u9'])", "common_users(['u1','u1'], ['u1'])"], "note": "Each shared user appears once, sorted."},
 "c-topk": {"calls": ["top_k_items(['p1','p2','p1','p3','p2','p1'], 2)", "top_k_items(['b','a','b','a','c'], 2)"],
            "note": "In the second call a and b both have 2, so the tie goes to a."},
 "c-logs": {"calls": ["clicks_per_user(['2026-11-01T10:00 u1 click p9', '2026-11-01T10:01 u2 view p1', '', '2026-11-01T10:02 u1 click p3', 'garbage'])"],
            "note": "The blank line and 'garbage' are skipped; the view line isn't a click."},
 "c-flatten": {"calls": ["flatten([{'user': 'u1', 'props': {'page': 'home', 'items': ['p1', 'p2']}}, {'user': 'u2', 'props': {'page': 'search', 'items': []}}])"],
               "note": "u1 has two items, so two rows; u2 has none, so no rows."},
 "c-sparse": {"calls": ["SparseVector([1, 0, 0, 2, 3]).dot(SparseVector([0, 3, 0, 4, 0]))"],
              "note": "1x0 + 0x3 + 0x0 + 2x4 + 3x0 = 8. Only position 3 is nonzero in both."},
 "c-dag": {"calls": ["task_order({'extract': [], 'load': ['extract'], 'transform': ['load'], 'report': ['transform', 'load']})"],
           "note": "Any order where every task comes after its upstreams passes."},
 "m-py": {"calls": ["top_item_per_user([('u1','p1'),('u1','p2'),('u1','p1'),('u2','p9'),('u2','p3')])"],
          "note": "u1 saved p1 twice. u2 saved p9 and p3 once each, so the tie goes to p3."},
}
