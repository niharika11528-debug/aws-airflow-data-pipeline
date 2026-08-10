# Enterprise Cloud E-Commerce Data Pipeline (AWS, Airflow, & Relational SQL)

An automated, enterprise-grade ETL (Extract, Transform, Load) data engineering pipeline that pulls transaction metrics from a live marketplace API, orchestrates multi-task data logic through a structured dependency loop, executes feature transformations, and populates a high-performance relational warehouse data database.

## 🏗️ Data Architecture Workflow Loop Matrix
```text
[Public API Data Source]
           │
           ▼ (Orchestrated & Scheduled via Apache Airflow)
[Stage 1: extract_api_to_s3] ─────(Saves Raw Parquet Logs)─────> [AWS S3 Lakehouse (Bronze Zone)]
           │
           ▼ (Dependency Routing Rule: >>)
[Stage 2: transform_staging_data] ──(Normalizes Headers & Flags)──> [Structured Cold Storage (Silver Zone)]
           │
           ▼ (Dependency Routing Rule: >>)
[Stage 3: load_to_relational_db] ──(Executes Relational Schemas)──> [SQLite Operational Data Warehouse (Gold Zone)]
           │
           ▼ (Git Version Push Gate)
[GitHub Actions CI/CD Pipeline] ───(Compiles Code & Verifies)───> [Production Verified Release Build]
```

## 🛠️ Data Infrastructure & Technology Stack
* **Orchestration Architecture:** Apache Airflow (Sequential Task Ordering Dependencies, Task Retries, Failure Management)
* **Cloud Storage Tier:** Amazon Web Services (AWS S3 Storage Buckets, Boto3 SDK Programmatic Client Routing)
* **Transformation & Computing Engine:** Python Core Processing (Pandas DataFrames, Object Serialization Tools, Text Normalization)
* **Operational Database Layer:** SQLite Relational Database (Transactional Tables, Dynamic Schema Appending, Schema Assertions)
* **Storage Optimization:** Parquet Formats (Columnar Storage Compression, PyArrow Memory Structuring Engines)
* **CI/CD Quality Assurance:** GitHub Actions (Automated Core Syntax Compilation and Pipeline Testing Integration)

## 📁 Repository Schema Mapping
* `dags/` — Core Apache Airflow automation models and structural pipeline task orchestration scripts.
* `src/extract/` — Provisioning setups and automated remote cloud resource connector scripts.
* `src/transform/` — Analytical computation layer containing column cleanup tools, data type parsing functions, and local SQLite data loading scripts.
* `.github/workflows/` — Automated execution scripts defining cloud integration compilation checks.
* `requirements.txt` — Explicit production ecosystem package dependency blueprints.

---
*Developed completely via mobile terminal infrastructure interfaces to demonstrate versatile engineering and version-control competencies.*
