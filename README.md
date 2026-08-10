# Cloud E-Commerce Data Pipeline (AWS & Apache Airflow)

An automated, production-ready data engineering pipeline that ingests live marketplace API records, transforms the structures into schema-conforming datasets, and loads optimized historical data files securely into cloud storage architecture.

## 🏗️ Architecture Design Overview
```text
[Public API Data] ──(Orchestrated via Airflow)──> [AWS Storage Layer (S3)] ──> [GitHub Actions CI Validation]
```

## 🛠️ Data Infrastructure Stack
* **Orchestration Engine:** Apache Airflow (DAG Workflows, Partitioning Engine)
* **Cloud Storage & SDKs:** Amazon Web Services (AWS S3 Storage Layer, Boto3 Client Integration)
* **CI/CD Automation Pipeline:** GitHub Actions (Automated Code Quality & Syntax Compilation Checks)
* **Data Processing Libraries:** Python Core (Pandas Core Framework, PyArrow Data Formats)

## 📁 Repository Schema Layout
* `dags/` — Core Apache Airflow automation and processing DAG workflows.
* `src/extract/` — Infrastructure configurations and storage layer setup components.
* `.github/workflows/` — Automated syntax validation and code integration pipelines.
* `requirements.txt` — Frozen production environment software versions and packages.

---
*Developed completely via mobile terminal infrastructure interfaces to demonstrate versatile engineering and version-control competencies.*
