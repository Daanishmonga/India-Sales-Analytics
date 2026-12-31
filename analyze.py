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
queries = {
    'monthly': "SELECT substr(order_date,1,7) AS month, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit, COUNT(*) AS orders FROM sales GROUP BY 1 ORDER BY 1",
    'regions': 'SELECT region, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit FROM sales GROUP BY region ORDER BY revenue DESC',
    'categories': 'SELECT category, SUM(quantity) AS units, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC'
}
result = {key: [dict(row) for row in db.execute(query)] for key,query in queries.items()}
(base / 'summary.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print('Wrote summary.json with monthly, regional and category results.')
