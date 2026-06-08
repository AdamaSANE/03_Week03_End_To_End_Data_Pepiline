# End-to-End Data Pipeline

This project demonstrates a complete beginner-friendly data pipeline in Python.

The pipeline ingests a raw CSV dataset, cleans and preprocesses it, creates new features, performs basic analysis, generates visualizations, saves a processed dataset, and outputs a summary report.

## Project Goal

Build an end-to-end data pipeline that can:

- Ingest a raw dataset
- Clean and preprocess messy data
- Transform the dataset with new calculated columns
- Generate business insights
- Create visualizations
- Save the processed dataset
- Save a summary report
- Optionally run with command-line arguments

## Dataset

The project uses a sample sales dataset located at:

```
data/raw/sales_raw.csv
```

Columns:

- order_id
- customer_name
- product_category
- quantity
- unit_price
- order_date
- region
- payment_method

The raw dataset includes intentional data quality issues such as missing values, duplicates, extra spaces, and invalid dates.

## Project Structure

```
end-to-end-data-pipeline/
├── data/
│   ├── raw/
│   │   └── sales_raw.csv
│   └── processed/
│       └── sales_processed.csv
├── reports/
│   ├── summary_report.txt
│   └── figures/
│       ├── sales_by_region.png
│       ├── sales_by_category.png
│       └── sales_by_month.png
├── pipeline.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Install

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the pipeline (defaults):

```bash
python pipeline.py
```

Or provide custom paths:

```bash
python pipeline.py --input data/raw/sales_raw.csv --processed-output data/processed/sales_processed.csv --report-output reports/summary_report.txt
```

## Outputs

The pipeline generates:

- `data/processed/sales_processed.csv`
- `reports/summary_report.txt`
- `reports/figures/sales_by_region.png`
- `reports/figures/sales_by_category.png`
- `reports/figures/sales_by_month.png`

## Future Improvements

- Add automated tests
- Add logging
- Export report as PDF or HTML
- Add more visualizations or a dashboard (Streamlit)
- Schedule the pipeline (cron / GitHub Actions)

---

Follow the lab instructions to ensure pipeline reproducibility and artifacts generation.
