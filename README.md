# India Sales Performance Analytics

A small portfolio project using synthetic 2025 retail sales. It demonstrates data preparation in Python, aggregation in SQL, and a dashboard design ready to reproduce in Power BI.

## Explore
Open `dashboard.html` in a browser. Filter by region, category or month. The standalone dashboard runs offline.

## Files
- `sales.csv` — 2,400 synthetic orders, one row per order.
- `analyze.py` — loads the CSV into SQLite and produces `summary.json`.
- `analysis.sql` — monthly, regional and category aggregation queries.
- `summary.json` — results of the Python/SQLite analysis.
- `dashboard.html` — interactive browser dashboard.
- `theme.json` — Power BI report theme.
- `power-bi.md` — Power BI setup and DAX measures.

## Reproduce the analysis
Install Python 3, open a terminal in this folder and run `python analyze.py`. No third-party packages are required. To run `analysis.sql` in a SQLite client, first import `sales.csv` as a table named `sales`, using numeric types for the numeric columns.

## Data notes
Revenue = quantity × unit price × (1 − discount). Profit = revenue − quantity × unit cost. Margin = profit / revenue. All currency values are INR. Data is simulated and does not represent a real business.
