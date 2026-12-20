# 1. Retail Sales Data Visualization — Final Project Report

**Program:** CodeAlpha Data Analytics Internship  
**Project Name:** `CodeAlpha_Data_Visualization`  
**Dataset:** Supermarket Sales (`data/raw/supermarket_sales.csv` → `data/processed/cleaned_sales.csv`)  
**Period Covered:** January 1, 2019 – March 30, 2019 (Q1 2019, 89 active sales days)  

---

## 2. Introduction

Retail businesses generate thousands of point-of-sale records every month, yet raw spreadsheet tables alone rarely make trends, anomalies, or customer habits obvious to decision-makers. **Data visualization** bridges the gap between raw transactional records and clear business strategy by turning numerical summaries into intuitive charts.

This report documents the end-to-end **Retail Sales Data Visualization** project built as part of the **CodeAlpha Data Analytics Internship**. Starting from 1,000 raw supermarket invoices across three branches (**Branch A – Yangon**, **Branch B – Mandalay**, and **Branch C – Naypyitaw**), the project validates and prepares the dataset (`src/data_preparation.py`), generates 10 publication-ready charts (`src/visualizations.py`), and translates every visual pattern into concrete, data-backed business recommendations.

---

## 3. Project Objectives

1. **Validate and prepare** the raw Supermarket Sales dataset safely without altering the original source CSV.
2. **Design and automate** a clean, reproducible Python visualization pipeline (`src/visualizations.py`) that exports high-resolution charts (`300 DPI`) into `outputs/figures/`.
3. **Evaluate product, geographic, customer, and payment performance** across all 1,000 transactions.
4. **Analyze temporal sales patterns** across months and individual days of Q1 2019.
5. **Investigate distribution shapes and variable relationships** (invoice skewness, sales vs. gross income, and feature correlations).
6. **Deliver actionable business insights** and transparent limitations grounded strictly in the observed numbers.

---

## 4. Dataset Description

- **Source File:** `data/raw/supermarket_sales.csv` ([Raw GitHub Dataset](https://raw.githubusercontent.com/selva86/datasets/master/supermarket_sales.csv))
- **Prepared File:** `data/processed/cleaned_sales.csv`
- **Size:** **1,000 rows × 17 original columns** (**21 columns** after date feature extraction)
- **Overall Totals:** **$322,966.75** in total revenue, **$307,587.38** in cost of goods sold (`cogs`), **$15,379.37** in `Tax 5%` / `gross income`, **5,510** total units sold, and an average customer rating of **6.97 / 10.0** (median **7.00**).

| Column | Data Type (Prepared) | Description |
| :--- | :--- | :--- |
| `Invoice ID` | `object` | Unique invoice identifier (`1,000` unique IDs) |
| `Branch` | `object` | Store branch code (`A`, `B`, `C`) |
| `City` | `object` | Store city (`Yangon`, `Mandalay`, `Naypyitaw`) |
| `Customer type` | `object` | Loyalty status (`Member` or `Normal`) |
| `Gender` | `object` | Customer gender (`Female` or `Male`) |
| `Product line` | `object` | Product category (`6` categories) |
| `Unit price` | `float64` | Price per item (`$10.08` – `$99.96`) |
| `Quantity` | `int64` | Number of items bought (`1` – `10` units) |
| `Tax 5%` | `float64` | 5% tax applied to `cogs` |
| `Total` | `float64` | Total invoice amount including tax (`$10.68` – `$1,042.65`) |
| `Date` | `datetime64[ns]` | Transaction date (`2019-01-01` – `2019-03-30`) |
| `Time` | `object` | Transaction time (`HH:MM`) |
| `Payment` | `object` | Payment mode (`Ewallet`, `Cash`, `Credit card`) |
| `cogs` | `float64` | Cost of goods sold (`Unit price × Quantity`) |
| `gross margin percentage` | `float64` | Constant margin percentage (`4.7619%`) |
| `gross income` | `float64` | Gross income earned per transaction (`equal to Tax 5%`) |
| `Rating` | `float64` | Customer satisfaction rating (`4.0` – `10.0`) |
| `Day`, `Month`, `Month_Name`, `Weekday` | `int32` / `object` | Derived calendar columns added during data preparation |

---

## 5. Tools and Technologies Used

| Tool / Library | Purpose in Project |
| :--- | :--- |
| **Python (3.13.5+ compatible; run on 3.14.5)** | Core programming language and virtual environment (`.venv`) |
| **Pandas (`2.3.3`)** | CSV loading, validation, datetime conversion, grouping, and correlation calculation |
| **NumPy (`2.5.5`)** | Numerical type checks and numeric column selection |
| **Matplotlib (`3.11.2`)** | Figure layout, custom annotations, currency/date formatters, and `300 DPI` PNG export |
| **Seaborn (`0.13.2`)** | Statistical charts (count plots, histograms with KDE, scatter plots, heatmaps) |
| **Antigravity IDE & Markdown** | Development environment and technical documentation |

---

## 6. Data Preparation Process

Implemented in `src/data_preparation.py` without modifying `data/raw/supermarket_sales.csv`:

1. **Data Quality Validation:** Confirmed **0 missing values** across all 17 columns, **0 duplicate rows**, and **0 duplicate `Invoice ID` values**.
2. **Whitespace Cleanup:** Stripped leading and trailing spaces across text columns while preserving original category spelling.
3. **Datetime Parsing:** Converted `Date` from plain text (`MM/DD/YYYY`) to `datetime64[ns]` and verified that all 1,000 rows parsed cleanly.
4. **Calendar Feature Extraction:** Added four meaningful columns (`Day`, `Month`, `Month_Name`, `Weekday`) to support chronological monthly and daily visualizations.
5. **Numeric Enforcement & Record Retention:** Verified numeric types for all financial/rating columns and retained all **1,000 valid transactions** before saving `data/processed/cleaned_sales.csv`.

---

## 7. Visualization Methodology

All 10 visualizations are generated programmatically by `src/visualizations.py` using consistent design standards:
- **Unified Theme:** `seaborn.set_theme(style="whitegrid")` with a clean white canvas, bold titles, labeled axes, and consistent font hierarchy.
- **Readable Formatting:** Monetary axes and value labels use dollar formatting (`$xx,xxx.xx` / `$x,xxx`), daily dates use 7-day tick intervals (`%b %d`), and labels are positioned so no text overlaps bars, lines, or wedges.
- **High-Resolution Export:** Every chart is saved at **300 DPI** with tight bounding boxes inside `outputs/figures/`.
- **Safe Statistical Handling:** Constant zero-variance columns (`gross margin percentage`) are excluded automatically before computing the correlation matrix to avoid `NaN` cells.

---

## 8. All 10 Visualizations

### 8.1 Total Sales Revenue by Product Line
![Total Sales Revenue by Product Line](../outputs/figures/sales_by_product_line.png)

- **Chart Purpose:** Rank all six supermarket product categories by total sales revenue.
- **Data Columns Used:** `Product line`, `Total` (sum).
- **What the Chart Displays:** A sorted vertical bar chart from highest to lowest total revenue with exact dollar annotations above each bar.
- **Actual Findings:** **Food and beverages** generated the highest revenue (**$56,144.84**, `17.38%`), followed by **Sports and travel** (**$55,122.83**, `17.07%`), **Electronic accessories** (**$54,337.53**, `16.82%`), **Fashion accessories** (**$54,305.90**, `16.81%`), **Home and lifestyle** (**$53,861.91**, `16.68%`), and **Health and beauty** (**$49,193.74**, `15.23%`).
- **Practical Business Interpretation:** Five of the six categories sit tightly between `$53.9k` and `$56.1k`, whereas **Health and beauty** lags by nearly `$7,000` behind the leader. Targeted cross-promotions or shelf-placement improvements in Health and beauty offer immediate upside.

---

### 8.2 Total Sales Revenue by City
![Total Sales Revenue by City](../outputs/figures/sales_by_city.png)

- **Chart Purpose:** Compare total sales performance across the chain's three store cities.
- **Data Columns Used:** `City`, `Total` (sum).
- **What the Chart Displays:** A three-bar comparison of total Q1 revenue for **Naypyitaw**, **Yangon**, and **Mandalay**.
- **Actual Findings:** **Naypyitaw** (Branch C) led with **$110,568.71** (`34.24%` across `328` transactions, avg **$337.10**), ahead of **Yangon** (Branch A) at **$106,200.37** (`32.88%`, `340` transactions, avg **$312.35**) and **Mandalay** (Branch B) at **$106,197.67** (`32.88%`, `332` transactions, avg **$319.87**).
- **Practical Business Interpretation:** Naypyitaw leads revenue despite handling the fewest transactions because its shoppers spend **$24.75 more per invoice** than Yangon shoppers. Increasing basket size in Yangon and Mandalay can close this gap.

---

### 8.3 Monthly Sales Revenue Trend
![Monthly Sales Revenue Trend](../outputs/figures/monthly_sales_trend.png)

- **Chart Purpose:** Track month-over-month total revenue trajectory across Q1 2019.
- **Data Columns Used:** `Month`, `Month_Name`, `Total` (sum).
- **What the Chart Displays:** A chronological line chart connecting **January**, **February**, and **March** revenue totals with labeled data markers.
- **Actual Findings:** Revenue peaked in **January** at **$116,291.87** (`352` tx, `$3,751.35/day`), dropped in **February** to **$97,219.37** (`303` tx, `$3,472.12/day`), and rebounded in **March** to **$109,455.51** (`345` tx, `$3,648.52/day`).
- **Practical Business Interpretation:** Part of February's dip reflects having 28 days instead of 31, yet even its **daily run-rate** (`$3,472.12/day`) trailed January (`$3,751.35/day`) and March (`$3,648.52/day`). Mid-quarter February promotions could help stabilize slower post-holiday demand.

---

### 8.4 Daily Sales Revenue Trend
![Daily Sales Revenue Trend](../outputs/figures/daily_sales_trend.png)

- **Chart Purpose:** Reveal day-to-day sales volatility, spikes, and slow days across all 89 active days.
- **Data Columns Used:** `Date`, `Total` (sum).
- **What the Chart Displays:** A daily revenue line plot (`Jan 1 – Mar 30, 2019`) paired with a dashed orange horizontal reference line for the daily average (**$3,628.84**).
- **Actual Findings:** Daily revenue fluctuated widely (median **$3,163.23**, std dev **$1,527.64**), reaching a single-day peak of **$7,474.05** on **2019-03-09 (Saturday)** (`16` transactions) and a single-day low of **$934.24** on **2019-02-13 (Wednesday)** (`8` transactions).
- **Practical Business Interpretation:** Because daily revenue swings by more than 7x between slow weekdays and peak days, flexible cashier scheduling and just-in-time restocking ahead of high-volume days (especially Saturdays) are essential to avoid queues and stockouts.

---

### 8.5 Payment Method Distribution
![Payment Method Distribution](../outputs/figures/payment_distribution.png)

- **Chart Purpose:** Measure the transaction share of each checkout payment method.
- **Data Columns Used:** `Payment` (transaction counts and percentages).
- **What the Chart Displays:** A three-segment donut chart displaying count, percentage share, and total transaction count (`1,000`) in the center.
- **Actual Findings:** **Ewallet** (`345` transactions, **34.5%**, `$109,993.11`) and **Cash** (`344` transactions, **34.4%**, `$112,206.57`) were virtually tied for #1, followed by **Credit card** (`311` transactions, **31.1%**, `$100,767.07`).
- **Practical Business Interpretation:** Customer payments are nearly evenly split across digital wallets, cash, and credit cards—requiring seamless support for all three methods at checkout, with an opportunity to run Ewallet or card cashback campaigns to speed up queue throughput.

---

### 8.6 Customer Type Distribution
![Customer Type Distribution](../outputs/figures/customer_type_distribution.png)

- **Chart Purpose:** Compare transaction volume between loyalty **Member** shoppers and **Normal** (non-member) shoppers.
- **Data Columns Used:** `Customer type`.
- **What the Chart Displays:** A two-bar count plot annotated with exact counts and percentage shares.
- **Actual Findings:** **Member** accounted for **501 transactions (50.1%)** generating **$164,223.44** (avg **$327.79**), while **Normal** accounted for **499 transactions (49.9%)** generating **$158,743.30** (avg **$318.12**).
- **Practical Business Interpretation:** Transaction volume is virtually 50/50 and average spend differs by less than **$10** per invoice, suggesting the current loyalty program does not yet drive dramatically higher shopping frequency or basket size.

---

### 8.7 Gross Income by Product Line
![Gross Income by Product Line](../outputs/figures/gross_income_by_product_line.png)

- **Chart Purpose:** Rank product lines by total gross income earned from highest to lowest.
- **Data Columns Used:** `Product line`, `gross income` (sum).
- **What the Chart Displays:** A sorted horizontal bar chart placing the highest-earning category at the top with dollar labels.
- **Actual Findings:** **Food and beverages** led gross income at **$2,673.56**, followed by **Sports and travel** (**$2,624.90**), **Electronic accessories** (**$2,587.50**), **Fashion accessories** (**$2,586.00**), **Home and lifestyle** (**$2,564.85**), and **Health and beauty** (**$2,342.56**).
- **Practical Business Interpretation:** Because every product line operates on the exact same `4.7619%` gross margin percentage, profit ranking mirrors revenue ranking identically. Growing absolute gross income therefore depends on boosting unit volume and basket size rather than category margin mix.

---

### 8.8 Distribution of Transaction Sales Amounts
![Distribution of Transaction Sales Amounts](../outputs/figures/sales_distribution.png)

- **Chart Purpose:** Examine the shape, central tendency, and spread of individual invoice amounts.
- **Data Columns Used:** `Total`.
- **What the Chart Displays:** A 25-bin histogram with a smooth Kernel Density Estimate (KDE) curve and vertical reference lines for the **Mean ($322.97)** and **Median ($253.85)**.
- **Actual Findings:** Transaction totals are **right-skewed** (skewness = **0.8926**), spanning **$10.68** to **$1,042.65** (IQR: **$124.42** to **$471.35**, std dev **$245.89**). Because the mean (`$322.97`) sits well above the median (`$253.85`), most baskets are small-to-moderate while a smaller tail of large 10-item orders pulls the average upward.
- **Practical Business Interpretation:** Pricing and bundle offers (such as "Spend `$300`+ for a bonus discount") sit right above the typical `$253.85` median basket and can effectively nudge everyday shoppers toward higher-value baskets.

---

### 8.9 Sales Revenue vs. Gross Income by Product Line
![Sales Revenue vs. Gross Income](../outputs/figures/sales_vs_gross_income.png)

- **Chart Purpose:** Inspect the relationship between invoice revenue (`Total`) and `gross income` across product categories.
- **Data Columns Used:** `Total`, `gross income`, `Product line` (hue).
- **What the Chart Displays:** A scatter plot of all 1,000 invoices colored by `Product line`, with an explanatory note on the fixed margin formula.
- **Actual Findings:** All 1,000 transactions fall cleanly along a single straight diagonal line (**Pearson r = 1.0000**) with zero scatter around the line, across every product line.
- **Practical Business Interpretation:** This exact alignment confirms that the supermarket applies a uniform 5% markup/tax structure (`gross income = 4.7619%` of `Total`, or `Total / 21`) across all six product lines—meaning no category currently carries a higher percentage margin than another.

---

### 8.10 Numerical Correlation Heatmap
![Correlation Heatmap](../outputs/figures/correlation_heatmap.png)

- **Chart Purpose:** Summarize linear pairwise relationships across all varying numerical features in one view.
- **Data Columns Used:** `Unit price`, `Quantity`, `Tax 5%`, `Total`, `cogs`, `gross income`, `Rating`, `Day`, `Month` (excluding constant `gross margin percentage`).
- **What the Chart Displays:** An annotated correlation matrix (`-1.00` to `+1.00`) using a diverging blue-to-red color scale.
- **Actual Findings:**
  - `Quantity` correlates strongly with `Total` (**r = 0.71**), whereas `Unit price` has a slightly lower correlation with `Total` (**r = 0.63**).
  - `Unit price` and `Quantity` are virtually independent (**r = 0.01**), showing shoppers buy similar quantities regardless of item price.
  - `Tax 5%`, `Total`, `cogs`, and `gross income` correlate perfectly with one another (**r = 1.00**) due to fixed accounting formulas.
  - `Rating` shows near-zero linear correlation with `Total` (**r = -0.04**), `Unit price` (**r = -0.01**), and `Quantity` (**r = -0.02**).
- **Practical Business Interpretation:** Increasing **units per basket** (`Quantity`) is the single strongest lever for growing invoice totals, while customer satisfaction (`Rating`) depends on service and store experience rather than how much a shopper spends.

---

## 9. Key Findings and Business Insights

1. **Top vs. Bottom Product Lines:** **Food and beverages** led both revenue (**$56,144.84**) and gross income (**$2,673.56**), outperforming lowest-ranked **Health and beauty** (**$49,193.74** revenue / **$2,342.56** gross income) by **$6,951.10** (`14.1%` higher).
2. **City & Branch Leader:** **Naypyitaw (Branch C)** led total sales (**$110,568.71**, `34.24%`) through the highest average basket (**$337.10**), while **Yangon (Branch A, $106,200.37)** and **Mandalay (Branch B, $106,197.67)** were nearly tied (`$2.70` apart). Mandalay also recorded the lowest average rating (**6.82** vs. **7.07** in Naypyitaw and **7.03** in Yangon).
3. **Monthly Trajectory:** **January** was the strongest month (**$116,291.87**), **February** dipped to **$97,219.37** (`-16.4%` total, `-7.4%` per day), and **March** recovered to **$109,455.51**.
4. **Daily High & Low:** Peak daily sales occurred on **Saturday, March 9, 2019** (**$7,474.05**), more than double the **$3,628.84** daily average and 8x the lowest day (**Wednesday, February 13, 2019** at **$934.24**).
5. **Payment Preferences:** **Ewallet** was the most frequently used method (`345` transactions, `34.5%`), practically tied with **Cash** (`344` transactions, `34.4%`), though **Cash** carried slightly higher total dollar volume (**$112,206.57** vs. **$109,993.11**). **Credit card** ranked third (`311` transactions, `31.1%`, **$100,767.07**).
6. **Balanced Loyalty Mix:** **Members** (`501` tx, `50.1%`, **$164,223.44**) and **Normal** shoppers (`499` tx, `49.9%`, **$158,743.30**) contributed almost equally.
7. **Basket Skewness & Margin Structure:** Invoice totals are right-skewed (`mean = $322.97`, `median = $253.85`, `skewness = 0.8926`), and `gross income` scales linearly at exactly `4.7619%` of `Total` (`r = 1.0000`).
8. **Quantity Drives Revenue Most:** `Quantity` (`r = 0.7055`) drives `Total` sales more strongly than `Unit price` (`r = 0.6340`), while `Rating` (`mean = 6.97`) is independent of spending (`r = -0.0364`).

---

## 10. Business Recommendations

1. **Launch Multi-Item Basket Bundles:** Because `Quantity` has the strongest link to invoice total (`r = 0.71`) and typical orders sit around `$253.85`, introduce multi-buy offers (e.g., *"Buy 3+, Get 5% Off"* or `$300` basket thresholds) to lift units per transaction.
2. **Boost Health & Beauty Performance:** Pair *Health and beauty* items with high-traffic *Food and beverages* promotions and add prominent end-cap displays to raise its `15.23%` revenue share toward the `~17%` category average.
3. **Improve Service Experience in Mandalay (Branch B):** Audit checkout wait times, shelf availability, and staff responsiveness in Mandalay (`6.82` avg rating) to bring satisfaction up to Naypyitaw's `7.07` benchmark.
4. **Differentiate the Loyalty Membership Program:** Since `Member` and `Normal` customers currently spend nearly the same amount (`$327.79` vs. `$318.12`), add meaningful Member-only perks (points multipliers, weekend flash deals) to reward retention.
5. **Prepare Staffing & Inventory for Peak Days & Slow Periods:** Allocate extra checkout lanes on high-traffic Saturdays and consider mid-February / mid-week promotional campaigns to smooth daily revenue swings.

---

## 11. Limitations of the Analysis

- **Short Observation Window:** Data covers only **89 days (Q1 2019)**, so full-year seasonality (such as major holidays or summer trends) cannot be observed.
- **No Unique Customer IDs:** Without customer identifiers, repeat visits and individual customer lifetime value cannot be measured.
- **Uniform Margin Percentage:** Every transaction shares a fixed `4.7619%` gross margin percentage, preventing category-level profitability optimization based on cost structure differences.
- **Category-Level Aggregation:** Products are grouped into six broad lines without individual SKU names, brands, or inventory stock levels.

---

## 12. Conclusion

Through systematic validation, clean data preparation, and 10 targeted visualizations, this project uncovered clear operational drivers behind **$322,966.75** in Q1 2019 supermarket sales. Revenue is well distributed across categories and cities, led by **Food and beverages** (**$56,144.84**) and **Naypyitaw** (**$110,568.71**), with **Ewallet** (`34.5%`) and **Cash** (`34.4%`) leading checkout preferences. Most importantly, **transaction quantity (`r = 0.71`)**—not unit price or customer membership status—is the primary driver of larger sales totals, providing management with a clear, data-backed path toward higher revenue through multi-unit bundling, category cross-selling, and branch-level service improvements.
