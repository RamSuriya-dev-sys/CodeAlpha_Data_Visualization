# Retail Sales Data Visualization

**CodeAlpha Data Analytics Internship — Data Visualization Project**

---

## 1. Project Overview
This project transforms 1,000 retail supermarket transaction records into 10 clear, publication-ready visualizations using **Python**, **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn**. It covers end-to-end data validation, datetime preparation, automated high-resolution chart generation (`300 DPI`), and a comprehensive business report backed directly by the dataset.

---

## 2. Project Objectives
- Validate and prepare the raw Supermarket Sales dataset safely without altering the original CSV.
- Extract calendar features (`Day`, `Month`, `Month_Name`, `Weekday`) for chronological trend analysis.
- Build a modular Python visualization script (`src/visualizations.py`) that exports 10 formatted PNG charts.
- Uncover category, geographic, payment, customer segment, temporal, and correlation insights.
- Present clear findings and actionable business recommendations in a final technical report.

---

## 3. Technology Stack
- **Language:** Python (compatible with Python 3.13.5+)
- **Data Processing:** Pandas (`>=2.2.0,<3.0.0`), NumPy (`>=2.0.0,<3.0.0`)
- **Visualization:** Matplotlib (`>=3.9.0,<4.0.0`), Seaborn (`>=0.13.0,<1.0.0`)
- **IDE:** Antigravity

---

## 4. Project Structure

```text
CodeAlpha_Data_Visualization/
│
├── data/
│   ├── raw/
│   │   └── supermarket_sales.csv         # Original raw dataset (1,000 x 17)
│   └── processed/
│       └── cleaned_sales.csv             # Prepared dataset with parsed dates (1,000 x 21)
│
├── outputs/
│   └── figures/                          # 10 exported 300 DPI PNG visualizations
│       ├── sales_by_product_line.png
│       ├── sales_by_city.png
│       ├── monthly_sales_trend.png
│       ├── daily_sales_trend.png
│       ├── payment_distribution.png
│       ├── customer_type_distribution.png
│       ├── gross_income_by_product_line.png
│       ├── sales_distribution.png
│       ├── sales_vs_gross_income.png
│       └── correlation_heatmap.png
│
├── reports/
│   └── Final_Visualization_Report.md     # Complete analytical report with embedded charts
│
├── src/
│   ├── validate_data.py                  # Raw dataset quality inspection script
│   ├── data_preparation.py               # Data cleaning & calendar feature engineering
│   └── visualizations.py                 # Automated 10-chart Matplotlib/Seaborn generator
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 5. Dataset Source
- **Dataset:** Supermarket Sales CSV
- **Source URL:** https://raw.githubusercontent.com/selva86/datasets/master/supermarket_sales.csv
- **Local Paths:** `data/raw/supermarket_sales.csv` (raw) and `data/processed/cleaned_sales.csv` (prepared)
- **Records:** `1,000` transactions spanning **January 1, 2019 – March 30, 2019** across three cities (**Yangon**, **Mandalay**, **Naypyitaw**) and six product lines.

---

## 6. How to Install Dependencies

1. Open the `CodeAlpha_Data_Visualization` folder in your terminal.
2. Create a Python virtual environment:
   ```powershell
   python -m venv .venv
   ```
   *(On Windows, if bare `python` is not on your PATH, use the full path to your installed Python executable, e.g., `C:\Users\<user>\AppData\Local\Programs\Python\Python314\python.exe -m venv .venv`.)*
3. Activate the virtual environment:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   *(macOS/Linux: `source .venv/bin/activate`)*
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

---

## 7. How to Run Data Preparation

Validate the raw CSV (optional):
```powershell
python src/validate_data.py
```

Run the data preparation script to parse `Date`, extract `Day`/`Month`/`Month_Name`/`Weekday`, and create `data/processed/cleaned_sales.csv`:
```powershell
python src/data_preparation.py
```

---

## 8. How to Generate Charts

Run the visualization pipeline to generate all 10 charts at `300 DPI` inside `outputs/figures/`:
```powershell
python src/visualizations.py
```

---

## 9. Preview of Visualizations

| Product Line Revenue | City-Wise Sales |
| :---: | :---: |
| ![Sales by Product Line](outputs/figures/sales_by_product_line.png) | ![Sales by City](outputs/figures/sales_by_city.png) |

| Monthly Sales Trend | Daily Sales Trend |
| :---: | :---: |
| ![Monthly Sales Trend](outputs/figures/monthly_sales_trend.png) | ![Daily Sales Trend](outputs/figures/daily_sales_trend.png) |

| Payment Method Distribution | Customer Type Distribution |
| :---: | :---: |
| ![Payment Method Distribution](outputs/figures/payment_distribution.png) | ![Customer Type Distribution](outputs/figures/customer_type_distribution.png) |

| Gross Income by Product Line | Sales Distribution |
| :---: | :---: |
| ![Gross Income by Product Line](outputs/figures/gross_income_by_product_line.png) | ![Sales Distribution](outputs/figures/sales_distribution.png) |

| Sales vs. Gross Income | Correlation Heatmap |
| :---: | :---: |
| ![Sales vs. Gross Income](outputs/figures/sales_vs_gross_income.png) | ![Correlation Heatmap](outputs/figures/correlation_heatmap.png) |

---

## 10. Final Report
Read the full analytical report—including chart-by-chart explanations, quantitative findings, business recommendations, and limitations—in:
- **[reports/Final_Visualization_Report.md](reports/Final_Visualization_Report.md)**

---

## 11. Key Findings
- **Total Q1 Performance:** **$322,966.75** in total revenue, **$15,379.37** in gross income, and **5,510** units sold across 1,000 invoices (mean **$322.97**, median **$253.85**, average rating **6.97 / 10.0**).
- **Top & Bottom Product Lines:** **Food and beverages** led revenue (**$56,144.84**) and gross income (**$2,673.56**), while **Health and beauty** ranked lowest (**$49,193.74** revenue / **$2,342.56** gross income).
- **City Performance:** **Naypyitaw (Branch C)** led with **$110,568.71** (`34.24%`), ahead of **Yangon (Branch A, $106,200.37)** and **Mandalay (Branch B, $106,197.67)**.
- **Monthly & Daily Trends:** **January** led monthly sales (**$116,291.87**), **February** dipped (**$97,219.37**), and **March** rebounded (**$109,455.51**). The single highest-revenue day was **Saturday, March 9, 2019** (**$7,474.05**).
- **Payments & Customers:** **Ewallet** (`345` tx, `34.5%`) and **Cash** (`344` tx, `34.4%`, highest revenue **$112,206.57**) led **Credit card** (`311` tx, `31.1%`). Customer types were balanced (**Member:** `501` tx / `50.1%`; **Normal:** `499` tx / `49.9%`).
- **Key Drivers:** `Quantity` correlates more strongly with `Total` (`r = 0.71`) than `Unit price` (`r = 0.63`), `gross income` scales linearly at `4.7619%` of `Total` (`r = 1.00`), and `Rating` has virtually no correlation with spend (`r = -0.04`).
