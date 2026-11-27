# Coding Screen Bootcamp

A 3-day interactive course for data interviews (data analyst, analytics engineer, data engineer). You write Python, pandas and SQL in the browser, press **Check**, and hidden tests grade your answer.

**Live:** https://siizhuoo.github.io/agentic-lab/projects/coding-screen-bootcamp/

| Day | Focus |
|---|---|
| 1 | Python data structures: lists, dicts, Counter, sets, sorting and top-K, parsing logs, nested JSON, a small class, ordering tasks in a DAG |
| 2 | Advanced SQL: ROW_NUMBER dedup, LAG and running totals, sessionization, funnels, retention, streaks, and Spark SQL performance talk |
| 3 | pandas cleaning and reshaping, pandas to PySpark translation, and a timed mock interview |

Every lesson ties the Python back to SQL a data person already knows (Counter is GROUP BY + COUNT, set intersection is an INNER JOIN).

## Run it locally (recommended)

Some in-app previews block the in-browser Python runtime. Running a tiny local server avoids that:

- **Mac:** double-click `serve.command` in this folder. It opens http://localhost:8000 in your browser. Keep the Terminal window open while you study. (First time only: if macOS blocks it, right-click it, choose Open, then Open again.)
- **Any computer:** in a terminal, run `python3 -m http.server 8000` from this folder, then open http://localhost:8000.

You need internet the first time you press Run, because the page downloads Python (about 10 MB).

## Your progress

Progress (finished lessons, saved code, quiz answers) is saved in your browser's local storage for `http://localhost:8000`. It survives closing the browser, but it belongs to that browser and that address, which is why the launcher always uses port 8000.

- **My notes** at the bottom of each lesson saves as you type; tick the box to flag a weak spot.
- **Review my notes** collects notes, weak spots, opened hints and solutions, failed checks and missed quiz questions, sorted weakest first, with a Copy all notes button.
- **Export progress** downloads a `bootcamp-progress-<date>.json` backup to your Downloads folder.
- **Import progress** loads a backup, for example in another browser or on another computer.
- **Clean up** erases all progress (click twice to confirm). Export first if you want to keep a copy.

## Editor shortcuts

The code editor is [CodeMirror](https://codemirror.net/5/): line numbers, syntax colors, matching brackets, and automatic indent after a colon.

| Keys | Does |
|---|---|
| Ctrl + Enter (or Cmd + Enter) | Run |
| Tab / Shift + Tab | Indent / unindent the current line or every selected line |
| Cmd + Z / Cmd + Shift + Z | Undo / redo |
| Cmd + / | Comment or uncomment the selected lines |

If the editor can't load (no internet), a plain text box with Tab-to-indent is used instead.

## How it works

- Python, pandas and SQLite run in the browser through [Pyodide](https://pyodide.org). Nothing is sent to a server.
- SQL runs on SQLite with a Redshift layer (`engine/sql_compat.py`) on top, so you write Redshift syntax: `::date`, `CAST(x AS DATE)`, `DATEADD`, `DATEDIFF`, `DATE_TRUNC`, `EXTRACT`, `NVL`, `ILIKE`, `GETDATE()`. `QUALIFY` isn't supported; use a CTE.
- SQL answers are graded by comparing your rows to the expected rows, in any order.
- Progress and code are saved in your browser's local storage.

## Source

This page is built by the [data-interview-bootcamp](../../skills/data-interview-bootcamp/) skill. The lessons live in [`examples/broad-3day/content.py`](../../skills/data-interview-bootcamp/examples/broad-3day/content.py) and the page engine in [`engine/`](../../skills/data-interview-bootcamp/engine/). To rebuild from the repo root:

```bash
python3 skills/data-interview-bootcamp/engine/test_content.py skills/data-interview-bootcamp/examples/broad-3day
python3 skills/data-interview-bootcamp/engine/build.py skills/data-interview-bootcamp/examples/broad-3day projects/coding-screen-bootcamp
```
