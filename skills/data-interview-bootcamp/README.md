# data-interview-bootcamp (skill)

An agent skill that builds an interactive, self-checking interview prep course for data roles (data analyst, analytics engineer, data engineer), tailored to a job description and that company's interview format.

You choose the length and the scope: a broad 3-day course, a 2-day Spark deep dive, a 1-day SQL refresher.

**Use it:** add this folder to your agent's skills (for Claude, upload it as a skill), then ask something like *"Build me a 2-day PySpark prep course for this analytics engineer role: <job link>"*.

**What you get:** a single web page where Python, pandas and SQL run in the browser, exercises check themselves, your notes and weak spots are collected for review, and a timed mock interview closes the course.

## What's in this folder

| Path | What it is |
|---|---|
| `SKILL.md` | The method: how to scope, design, test and ship a course |
| `engine/template.html` | Page layout, styles and the in-browser Python and SQL runner |
| `engine/build.py` | Turns a course's `content.py` into one `index.html` |
| `engine/test_content.py` | Runs every solution against its tests before building |
| `engine/sql_compat.py` | Redshift syntax on top of SQLite, used by the page, build and tests |
| `examples/broad-3day/` | One finished course, for reference only. New courses get new content and new practice data. |

## Build a course by hand

```bash
python3 engine/test_content.py path/to/my-course          # expect "fails 0"
python3 engine/build.py path/to/my-course path/to/output   # writes output/index.html
```

`my-course/` only needs a `content.py`. The live result of the example is [Coding Screen Bootcamp](../../projects/coding-screen-bootcamp/).
