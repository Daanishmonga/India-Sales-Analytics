"""Run with Python 3: python analyze.py. Uses only the standard library."""
import csv, sqlite3, json
from pathlib import Path
from collections import defaultdict
base = Path(__file__).resolve().parent
with (base / 'sales.csv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE sales (order_id TEXT PRIMARY KEY, order_date TEXT, region TEXT, category TEXT, quantity INTEGER, unit_price REAL, unit_cost REAL, discount REAL, revenue REAL, profit REAL)')
for r in rows:
    db.execute('INSERT INTO sales VALUES (?,?,?,?,?,?,?,?,?,?)', (r['order_id'],r['order_date'],r['region'],r['category'],int(r['quantity']),float(r['unit_price']),float(r['unit_cost']),float(r['discount']),float(r['revenue']),float(r['profit'])))
db.row_factory = sqlite3.Row
# analysis.sql is the single source of the queries, in this order.
sql = (base / 'analysis.sql').read_text(encoding='utf-8')
statements = [s.strip() for s in sql.split(';') if s.strip()]
names = ['monthly', 'regions', 'categories']
if len(statements) != len(names):
    raise SystemExit(f'Expected {len(names)} queries in analysis.sql, found {len(statements)}.')
queries = dict(zip(names, statements))
result = {key: [dict(row) for row in db.execute(query)] for key,query in queries.items()}
(base / 'summary.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print('Wrote summary.json with monthly, regional and category results.')
