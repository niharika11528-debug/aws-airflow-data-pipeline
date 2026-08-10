# Enterprise Cloud E-Commerce Data Pipeline (AWS & Apache Airflow)

An automated, production-grade ETL (Extract, Transform, Load) data engineering pipeline that ingests live marketplace API records, structures them using an orchestration dependency matrix, executes data transformations, and loads optimized dimensional datasets into cloud analytics architecture.

## 🏗️ Data Architecture Workflow Matrix
```text
[Public API Source]
        │
        ▼ (Scheduled by Apache Airflow)
[Task 1: extract_api_to_s3] ───(Uploads Raw JSON/Parquet)───> [AWS S3 Lake (Bronze)]
        │
        ▼ (Dependency Trigger: >>)
[Task 2: transform_staging_data] ───(Cleans Titles & Flags Prices)───> [Warehouse Analytical Tier (Silver/Parquet)]
        │
        ▼ (Push Validation)
[GitHub Actions CI Workflow] ───(Compiles DAGs & Syntax Check)───> [Production Deployment Build]
```

## 🛠️ Data Infrastructure Stack
* **Orchestration Architecture:** Apache Airflow (Task Sequence Dependencies, Execution Window Management)
* **Cloud Infrastructure Layer:** Amazon Web Services (AWS S3 Storage buckets, Boto3 SDK programmatic clients)
* **Transformation & Processing Engine:** Python Processing (Pandas DataFrames, Text Normalization, Algorithmic Pricing Flags)
* **Storage Formats:** Parquet (Columnar Storage Compression, PyArrow Engine Optimization)
* **CI/CD Quality Control:** GitHub Actions (Automated Core Syntax Validation Gates)

## 📁 Updated Repository Layout Schema
* `dags/` — Core Apache Airflow automation logic and multi-task pipeline dependency mapping.
* `src/extract/` — S3 bucket provisioning configurations and cloud resource connection utilities.
* `src/transform/` — Modular computing logic for title formatting and premium product flag filtering.
* `.github/workflows/` — Continuous Integration orchestration configuration running test suite compilations.
* `requirements.txt` — Explicit production tracking versions for python modules.

---
*Developed completely via mobile terminal infrastructure interfaces to demonstrate versatile engineering and version-control competencies.*
