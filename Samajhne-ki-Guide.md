# India Sales Dashboard — Hinglish guide

## Project kya karta hai?
Ye ek imaginary Indian electronics store ka 2025 sales project hai. Data practice ke liye banaya gaya hai. Har row ek order hai. Dashboard mein revenue, profit, margin aur orders dekh sakte ho.

## Sabse pehle dashboard kholo
1. ZIP extract karo.
2. dashboard.html ko double-click karo. Browser mein khulega.
3. Region, category ya month select karo. Saare cards aur charts us selection ke hisaab se update honge.
4. Reset filters se poora data wapas dikhega.

## Indian number format
- ₹1,000 = ek hazaar
- ₹1,00,000 = ek lakh
- ₹1,00,00,000 = ek crore
- Chart ke L ka matlab lakh hai. Example 2.5L = ₹2,50,000.

## Data ka matlab
- sales.csv Excel mein bhi khol sakte ho.
- order_id = har order ki unique ID
- order_date = order ki date
- region = North, South, East ya West
- category = product group
- quantity = kitne items bike
- unit_price = ek item ka selling price discount se pehle
- unit_cost = ek item ki cost
- discount = 0.10 ka matlab 10% discount
- revenue = quantity × unit_price × (1 − discount)
- profit = revenue − quantity × unit_cost

Example: 2 items, price ₹1,000 each, 10% discount aur cost ₹600 each.
Revenue = 2 × 1,000 × 0.90 = ₹1,800.
Profit = 1,800 − 2 × 600 = ₹600.
Margin = 600 / 1,800 × 100 = 33.3%.

## SQL kya karta hai?
analysis.sql mein queries hain. GROUP BY se month, region ya category ke orders ek saath group hote hain. SUM revenue aur profit jodta hai. COUNT orders ginta hai. ORDER BY sabse zyada revenue wale group ko upar laata hai.

## Python kya karta hai?
analyze.py CSV padhta hai, SQLite mein data load karta hai aur queries se summary.json banata hai. Python 3 install ho to project folder mein terminal khol kar python analyze.py run karo. Iske liye extra packages nahi chahiye.

## Power BI mein kaise banayein?
power-bi.md ke steps follow karo. Power BI Desktop mein sales.csv import karo, DAX measures banao aur cards, charts aur slicers add karo. HTML dashboard ek working preview hai. Native .pbix report abhi included nahi hai. Public link ke liye report ko Power BI service mein publish karna hoga aur sharing access set karna hoga.

## Interview mein kaise explain karein?
“Maine synthetic Indian retail sales data use kiya. Python se CSV ko SQLite mein load kiya aur SQL se monthly, regional aur category summaries nikali. Dashboard mein revenue, profit aur margin ko filters ke saath dikhaya. Power BI ke liye DAX measures aur report design bhi diya.”
