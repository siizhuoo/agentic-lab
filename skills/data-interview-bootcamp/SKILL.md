---
name: data-interview-bootcamp
description: Build an interactive, self-checking interview prep course (Python, SQL, pandas, Spark, product sense) tailored to a data analyst, analytics engineer or data engineer job and its interview format.
---

# Data interview bootcamp

Build a multi-day prep course as one interactive web page where the learner writes Python, pandas and SQL in the browser and hidden tests grade it. Tailor it to one target role and company.

## 1. Scope it first

Collect, from the user or by research:
- **Target role and JD.** Pull the hard skills the JD names (SQL depth, Python, pandas, Spark, orchestration, experimentation, metrics, product sense).
- **Interview format.** Search candidate reports (Glassdoor, 1point3acres, Exponent, blogs) for this company and role: rounds, platform (CoderPad, Karat, HackerRank), difficulty, reported questions. Cite what you used.
- **Duration.** Ask how many days and hours per day; never assume a fixed length. A 1-day refresher, a 2-day deep dive and a 5-day plan are all valid.
- **Scope.** Broad (several tracks) or focused on one topic (for example "2 days of Spark" or "2 days of pandas"). Default to the tracks the JD and interview format weigh most.
- **Starting level.** Fundamentals or interview-ready. If the learner says the plan is too advanced, drop to fundamentals before adding anything harder.
- **SQL dialect** they write at work (Redshift, Snowflake, BigQuery, Spark SQL); see the dialect layer below.
- **Their background.** Use it for analogies, not for content they already know.

## 2. Design the curriculum

- Plan days from a topic library instead of a fixed template. Pick topics from the scope, order them from most familiar to least, and fit them to the duration (about 3 to 5 lessons per 3-hour day).
  - **Python:** lists, dicts, Counter, sets, sorting and top-K, string parsing, nested JSON, classes, DAG ordering
  - **SQL:** joins and fan-out, aggregation, window functions (dedup, LAG, running totals), sessionization, funnels, retention, gaps and islands, NULL handling, EXISTS vs IN
  - **pandas:** cleaning, groupby, merge, pivot and melt, explode, dates
  - **Spark:** Spark SQL, PySpark DataFrame API, partitions and shuffles, skew, joins at scale, caching
  - **Also, when the JD leans that way:** product sense, experimentation, metrics design, data modeling
- A broad course gives each track its own day. A focused course goes deeper on one track: fundamentals, then patterns, then performance and scale, then a mock in that track only.
- Each lesson: a one-line lead, a short worked example, one analogy box, 1 to 2 exercises, an optional 1 to 4 question quiz with explanations.
- **Bridge every concept to what the learner already knows.** For data people: Counter = GROUP BY + COUNT, set intersection = INNER JOIN, defaultdict(list) = ARRAY_AGG, sorted(key=(-n, name)) = ORDER BY n DESC, name; an explode loop = LATERAL VIEW explode.
- Patterns over memorized answers: use reported company questions as practice for each pattern, and say so in the course.
- Edge cases in every exercise: empty input, single item, ties (always specify the tiebreak).
- End with a timed mock (25 min per problem) covering the course's tracks using fresh problems, a talk track (clarify, example, brute force, code, test, complexity, scale follow-up), and an interview-day checklist including questions for the recruiter.

## 3. Write content as data, and test every solution

Reusable tooling lives in this skill's `engine/` folder: `template.html` (page, styles, runner), `build.py`, `test_content.py` and `sql_compat.py`. Each new course only needs its own `content.py`. `examples/broad-3day/content.py` is one finished example (a broad 3-day course on product analytics data): read it for the shape of lessons, cells, tests and seed data, but write new content and new seed data for every course.

Keep all content in a Python module (`content.py`) with `TITLE`, `SUBTITLE`, `STORAGE_KEY` (unique per course, so two courses served from localhost:8000 don't overwrite each other's progress), days, lessons, cells and quizzes. Cell kinds: `py`, `pd` (pandas), `sql` (SQLite). Each checkable cell has `starter`, `solution`, `tests` (py/pd) or a `solution` query (sql), and `hint`.

- Python tests call `check(label, got, want)`.
- **Every exercise shows a worked example under its prompt**, generated at build time from the solution so it can never be wrong: Python exercises list 1 to 3 sample calls with `→ result` (keep the calls in an `EXAMPLES` dict with an optional one-line note explaining a tie or edge case), pandas exercises show the printed output of the finished code, and SQL exercises show the expected result table plus an expandable view of the full practice tables.
- **Let the learner write the SQL dialect they use at work.** Real warehouses (Redshift, Snowflake, BigQuery) can't run in a browser, so keep SQLite underneath and add a dialect layer (`sql_compat.py`) that runs in the browser, the build and the tests: (1) translate syntax SQLite can't parse with regexes and a small operand parser (Redshift: `x::date`, `CAST(x AS DATE)`, unquoted date parts in `DATEADD(day, ...)`/`DATEDIFF(minute, ...)`, `EXTRACT(part FROM x)`, `ILIKE`); (2) register the dialect's functions with `con.create_function` (`DATEADD`, `DATEDIFF` with boundary-crossing semantics, `DATE_TRUNC`, `DATE_PART`, `NVL`, `GETDATE`). Unit-test the layer on sample queries, write every solution, starter and hint in that dialect, and label SQL cells with it ("SQL (Redshift)"). Show a collapsible note listing what's supported and not (for example `QUALIFY`), plus a translation table to the target company's dialect (often Spark SQL), including argument-order traps like `datediff(end, start)` in Spark.
- SQL exercises are graded by comparing the learner's result to the solution query's result: same column count, same rows in any order, numbers rounded to 4 places. Seed tables are small inline CREATE/INSERT SQL, designed so each exercise has a clear, hand-checkable answer.
- **Design fresh practice data for every course; never reuse another course's seed.** Match the domain to the target role and JD (for example: events and users for product analytics, orders and customers for e-commerce, impressions and clicks for ads, subscriptions and payments for a subscription business, pipeline runs for data engineering). Keep it to 2 to 4 tables and 10 to 40 rows so the learner can trace answers by hand. Plant the cases each exercise needs: ties, NULLs, duplicates, an entity with no activity (for LEFT JOIN and retention), gaps longer than the session cutoff, consecutive days for streaks, and one-to-many joins that fan out. Write down the expected answer for each exercise before writing its solution, then confirm the solution matches. Use invented IDs and values only, never real company data.
- **Before building the page, run `python3 engine/test_content.py <content_dir>`** that executes every solution with its tests, runs every SQL solution against the seed and prints results, and warns if a starter already passes. Fix anything that fails. Write code that works on both pandas 2.x and 3.x.

## 4. Build the page

Run `python3 engine/build.py <content_dir> <out_dir>`. It writes one self-contained `index.html`; the build injects the content as JSON (`json.dumps(...).replace('</', '<\\/')`) into a `<script type="application/json">` block.

Runtime (loaded lazily on first Run):
- Pyodide from `https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js`, `loadPyodide({indexURL})`.
- `py.loadPackage('sqlite3')` for SQL cells, `py.loadPackage('pandas')` for pandas cells, each once, with status text.
- Run each cell in a fresh namespace: `ns = py.globals.get('dict')()`, `runPythonAsync(code, {globals: ns})`, then `ns.destroy()`. Capture stdout and stderr with `setStdout/setStderr({batched})`.
- SQL: a Python helper opens an in-memory SQLite, runs the seed with `executescript`, executes the query, returns JSON `{cols, rows}`. Show results as a table (cap at 50 rows); on Check, show the expected table when wrong.
- Wrap every load (Pyodide, sqlite3, pandas) in a timeout (90s, 120s for pandas) with a live elapsed-seconds status, a clear error that says how to retry, and a reset so the next Run tries again. Never leave a cell stuck at "Running...".
- If Pyodide can't load, say so in the status line; hints and solutions must still work.

Editor: CodeMirror 5 from cdnjs (`codemirror.min.js` + css, python and sql modes, matchbrackets, closebrackets, comment addons) with line numbers, 4-space indent, Tab / Shift+Tab indenting selections, Ctrl/Cmd+Enter to run, Cmd+/ to comment, native undo/redo, and theme colors from the page's CSS variables (ligatures off). Show the shortcuts next to the Run button. Fall back to a plain textarea if it fails to load; there, insert Tab spaces with `document.execCommand('insertText')` or `setRangeText` so undo still works, never by assigning `.value`. Keep page-level key and input handlers away from CodeMirror's hidden textarea.

Features: Run, Check, Hint, Solution ("read it, close it, retype it"), Reset; progress bar; day tabs; lesson sidebar with ticks; auto-mark a lesson done when all its checks pass; quizzes that show the explanation; mock timer; hash routing per lesson (`#d1-sorting`); code, progress and quiz answers saved in localStorage inside try/catch; Export progress (downloads a dated JSON backup), Import progress (file input, validates the file before replacing anything) and Clean up (two-click in-page confirm, never confirm()). Clean up removes only the course's own localStorage key, not the browser cache.

Notes and review: a "My notes" box at the bottom of every lesson (autosaves, plus a "Mark as weak spot" checkbox), and silent struggle tracking per exercise (hint opened, solution opened, failed checks). A "Review my notes" page (`#review`, linked from the header and from the end of each day) shows counts, a day filter, and lessons sorted weakest first with their notes and struggle signals, missed quiz questions, a redo-from-blank tip, and Copy all notes. Export, import and clean up include notes. When the learner pastes their copied notes into chat, explain each item in plain language with a small example, then name the 2 or 3 exercises to redo first.

Design:
- Style "Architect monograph": white and black, concrete panels (#ececea / #d8d8d4), safety yellow #ffe600 on exactly one element (the progress bar); night theme #1a1a19 via light-dark().
- Hanken Grotesk for text, IBM Plex Mono for code (Google Fonts; it has no ligatures, unlike JetBrains Mono or Fira Code, where `>=` renders as one symbol), with ligatures also turned off in CSS (`font-variant-ligatures:none; font-feature-settings:"liga" 0,"calt" 0`) so `>=`, `!=` and `->` show as typed.
- Modest title, progress meter top right, one card per day (auto-fit grid), lesson list left (sticky) and lesson sheet right; stacks under 900px, day cards stack under 600px.
- Plain black buttons, 44px targets, visible focus, passed cells and done lessons marked green or ticked; contrast at least 4.5:1.
- Escape all dynamic text; no alert/confirm; no remote images.

## 5. Check and deliver

- `node --check` the extracted script.
- **Run it locally, not in an in-app preview.** Chat and desktop artifact viewers can block or stall the Pyodide download. Ship the course as a folder with `index.html`, a README, and a launcher:
  - `serve.command` (macOS, double-click): `cd "$(dirname "$0")"`, always use port 8000 (localStorage is tied to the exact address, so a changing port looks like lost progress); if 8000 is busy, just open the URL and explain; otherwise open `http://localhost:8000` and run `python3 -m http.server 8000`. Make it executable.
  - README "Run it locally" section with the double-click steps, the macOS first-run tip (right-click, Open), and the cross-platform `python3 -m http.server 8000` command; note that the first Run needs internet. Add an "Editor shortcuts" table and a "Your progress" section explaining local storage, notes, export, import and clean up.
- For sharing, publish the folder to GitHub and turn on GitHub Pages (Settings, Pages, Deploy from a branch, main, root).
- An artifact preview is fine for showing the design, but don't present it as the place to run code.
- After any fix, tell the learner to hard refresh (Cmd + Shift + R) so the browser drops the cached page.
- When you copy files to the learner's computer, verify they landed: compare checksums (md5) of every file on their side with yours, because a transfer can pick up a stale copy. Only then say the update is in place.
- Give a one-line summary and a table of the days. Say plainly what was verified (local solution tests) and what wasn't (the in-browser runtime, if you couldn't open it in a browser), and ask the user to report the status line text if Run fails.

## Writing rules for the course

Plain language, short sentences, one analogy per lesson, no filler. Every prompt shows what the input looks like in plain words ("a list of item IDs like ['p1', 'p2', 'p1']"), never just a jargon name like item_ids. Explanations say why an answer is right. Never invent company facts or reported questions; cite sources for the interview format section. When the learner asks for an explanation in plainer words, use an everyday analogy first (for example, getting dressed for task ordering), then map it back to code.

Before sharing publicly (GitHub, Pages), make the course generic: remove the learner's employer, internal tool names, target companies, recruiter details and personal lines, and rename company-flavored examples (for example, product-specific nouns) to neutral ones. Re-run the tests after renaming.
