# Gojek Review Analytics

Starter implementation for the Gojek review analytics MVP.

## What is included

- Google Play review scraping entrypoint
- review cleaning pipeline
- sentiment analysis with a Transformers model and a lightweight fallback
- curated outputs for dashboard consumption

## Project layout

```text
gojek-review-analytics/
├── data/
│   ├── raw/
│   ├── clean/
│   └── curated/
├── dashboard/
├── notebooks/
├── scripts/
├── src/
└── requirements.txt
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the pipeline

```bash
python scripts/run_pipeline.py --app-id com.gojek.app --max-reviews 1000
```

The pipeline writes:

- raw reviews to `data/raw/`
- cleaned reviews to `data/clean/`
- curated analytics outputs to `data/curated/`

## Dashboard inputs

The curated Parquet and JSON files can be connected to Power BI or Looker Studio.
