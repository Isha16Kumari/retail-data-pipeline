# Retail Data Pipeline

A simple end-to-end retail data pipeline built with PySpark.

## Project Structure

```
retail-data-pipeline
├── data
│   ├── raw
│   │   └── sales_data.csv
│   └── processed
├── notebooks
│   ├── ingestion.py
│   ├── transformation.py
│   └── validation.py
├── scripts
│   └── pipeline_runner.py
└── README.md
```

## Overview

This project demonstrates a typical data engineering pipeline:

1. **Data Ingestion** – read raw CSV data into Spark
2. **Data Cleaning** – remove nulls, filter invalid rows, drop duplicates
3. **Data Transformation** – compute analytics tables (sales by region, category, month)
4. **Data Validation** – run basic data quality checks
5. **Data Storage** – persist results as Parquet files

## Tech Stack

- Python 3.x
- Apache Spark (PySpark)

## Getting Started

### 1) Setup Python + PySpark

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
pip install pyspark
```

### 2) Run the pipeline

From the project root:

```bash
python scripts/pipeline_runner.py
```

### 3) Inspect output

Processed output will be written to:

- `data/processed/sales_by_region`
- `data/processed/sales_by_category`
- `data/processed/monthly_sales`

## Notes

- The sample dataset is located at `data/raw/sales_data.csv`.
- This project is designed to be a lightweight showcase for interview/demo purposes.

## GitHub

Create a GitHub repository named `retail-data-pipeline` and push this project there.

```bash
git init
git add .
git commit -m "Initial commit: retail data pipeline"
# Create repo on GitHub and add remote
git remote add origin git@github.com:<your-username>/retail-data-pipeline.git
git push -u origin main
```

Then update your resume:

`GitHub: github.com/<your-username>/retail-data-pipeline`
