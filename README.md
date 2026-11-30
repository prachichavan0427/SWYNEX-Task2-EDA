# SWYNEX Technologies – Task 2: Exploratory Data Analysis

## Contents
- `cleaned_sales_data.csv`: cleaned Task 1 dataset used for this analysis (10,000 rows)
- `eda_analysis.py`: reproducible Python EDA script
- `SWYNEX_Task2_EDA_Report.pdf`: report with descriptive statistics, charts and insights
- `*_summary.csv`: supporting grouped summaries
- `*.png`: chart images
- `eda_insights.txt`: concise insight list

## Run
Install dependencies:
```bash
pip install pandas matplotlib
```
Then run:
```bash
python eda_analysis.py
```

## Important data notes
- This is a synthetic dataset, not real company/customer data.
- The supplied CSV contains 11 columns; the Task 1 PDF summary states 10. Verify this discrepancy with the original task owner.
- 01 Jan 2025 appears as a repeated fallback date; Task 1 notes that invalid/missing dates were assigned this date.
- Sales_Amount totals include every order status, including Pending and Cancelled; do not interpret the total as collected revenue.
- October 2026 is a partial month (data ends 13 Oct 2026).
