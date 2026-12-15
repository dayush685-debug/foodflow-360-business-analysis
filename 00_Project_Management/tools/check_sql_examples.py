"""Execute every ```sql block in the SQL interview questions against the synthetic practice database
and write each block's actual result on the line after it. Fails (exit 1) if any query errors.

Usage: python -I check_sql_examples.py "<repository root>"
Reads : Portfolio/Interview_Preparation/sql/foodflow_practice.sql (synthetic data)
Writes: Portfolio/Interview_Preparation/FF-PORT-004D_SQL_and_Data_Analysis.md (Result lines only)
"""
import re, sqlite3, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(sys.argv[1])
SQL = ROOT / "Portfolio/Interview_Preparation/sql/foodflow_practice.sql"
DOC = ROOT / "Portfolio/Interview_Preparation/FF-PORT-004D_SQL_and_Data_Analysis.md"
MARK = "- *Result on the practice data (generated):* "

db = sqlite3.connect(":memory:")
db.executescript(SQL.read_text(encoding="utf-8"))

def fmt(v):
    if isinstance(v, float) and v.is_integer(): return str(int(v))
    return "NULL" if v is None else str(v)

lines = DOC.read_text(encoding="utf-8").split("\n")
out, i, n, errors = [], 0, 0, []
while i < len(lines):
    out.append(lines[i])
    if lines[i].strip() == "```sql":
        block = []
        i += 1
        while lines[i].strip() != "```":
            block.append(lines[i]); out.append(lines[i]); i += 1
        out.append(lines[i])                      # closing fence
        if i + 1 < len(lines) and lines[i + 1].startswith(MARK): i += 1   # drop the old result line
        n += 1
        try:
            cur = db.execute("\n".join(block))
            cols = [d[0] for d in cur.description]
            rows = cur.fetchall()
            if not rows: res = "0 rows"
            else:
                shown = [", ".join(f"{c}={fmt(v)}" for c, v in zip(cols, r)) for r in rows[:6]]
                res = f"{len(rows)} row{'s' if len(rows) != 1 else ''}: " + " · ".join(f"({s})" for s in shown) + (" …" if len(rows) > 6 else "")
        except sqlite3.Error as e:
            res = f"ERROR {e}"; errors.append((n, str(e)))
        out.append(MARK + res)
    i += 1
DOC.write_text("\n".join(out), encoding="utf-8")
print(f"{n} queries executed, {len(errors)} errors")
for e in errors: print("  query", *e)
sys.exit(1 if errors else 0)
