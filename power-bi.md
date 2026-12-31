# Build the Power BI report

1. In Power BI Desktop, choose Get data > Text/CSV and select `sales.csv`. Name the table `Sales`.
2. Set `order_date` to Date, `quantity` to Whole number, and price, cost, discount, revenue and profit to Decimal number. Set discount to Percentage if desired.
3. Import `theme.json` under View > Themes > Browse for themes.
4. Create the measures below using New measure. Format revenue and profit as Indian rupee (INR) currency and margin as Percentage.
5. Add four cards for Revenue, Profit, Margin and Orders. Add a column chart with order_date (month from the date hierarchy) on the X-axis and Revenue on the Y-axis. Add a bar chart with region and Revenue. Add a table with category, Units, Revenue, Profit and Margin. Add slicers for region, category and order_date.
6. Save the report as `Sales Performance.pbix`. Publish to a workspace if you have Power BI service access, then share the report link with the intended audience using the appropriate permissions.

```dax
Revenue = SUM(Sales[revenue])
Profit = SUM(Sales[profit])
Margin = DIVIDE([Profit], [Revenue])
Orders = DISTINCTCOUNT(Sales[order_id])
Units = SUM(Sales[quantity])
```

The included HTML dashboard is a working offline preview. A Power BI report file and hosted Power BI link require Power BI Desktop and service access respectively.
