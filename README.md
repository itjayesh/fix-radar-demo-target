# Expense Tracker (Fix Radar demo target)

A tiny Flask API used as the demo repository for **Fix Radar**
(github.com/<you>/fix-radar). It has two real, unstaged bugs left in on
purpose so Qodo has something genuine to flag and the agent has something
genuine to fix:

1. `expenses_by_category` builds SQL with an f-string instead of a
   parameterized query — a SQL injection.
2. `average_amount` divides by `len(amounts)` with no guard for an empty
   list — `ZeroDivisionError` on `/expenses/average` before any expense is
   added. `test_app.py` encodes the expected (non-crashing) behavior.

Run locally:

```
pip install -r requirements.txt
python app.py
pytest
```
