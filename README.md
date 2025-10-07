# 🧠 RMI Data Engineer Assignment

### 👤 Candidate: Sri Harsha K  
**Role:** Data Engineer (GCP + Python + Big Data)

---

## 📌 Overview
This project demonstrates how to build **data pipelines on Google Cloud Platform (GCP)** for the RMI team to process and analyze labour market job posting data.

The assignment includes:
1. **Streaming Ingestion Pipeline** (Pub/Sub → Dataflow → BigQuery)
2. **Batch ELT Pipeline** (BigQuery SQL + Workflow + Scheduler)
3. **Machine Learning Pipeline** (Dataflow batch job using Python model)

---

## 🧩 Part 1 – Ingestion Pipeline
**Goal:** Ingest real-time job postings from Pub/Sub into BigQuery.

**File:** `df_ingestion_pipeline.py`  
**Process:**
- `ReadFromPubSub()` → `WindowInto(60s)` → `ParDo(ParseJobPostings)` → `WriteToBigQuery()`
- Output table: `raw_job_posting`

**CI/CD:**  
- `Dockerfile` – Builds container for pipeline  
- `ingestion_cloudbuild.yaml` – Builds, pushes, and runs Dataflow job  

---

## 🧩 Part 2 – ELT Pipeline
**Goal:** Enrich raw data with minimum salaries using BigQuery.

**SQL Logic:**
```sql
CREATE OR REPLACE TABLE dataset.preprocessed_job_posting AS
SELECT r.*, m.min_salary
FROM dataset.raw_job_posting r
LEFT JOIN dataset.min_wage m
ON r.job_title = m.job_title
AND EXTRACT(MONTH FROM r.posted_date) = m.month;

### Cloud Scheduler (For Workflow trigger)
- **Service:** Google Cloud Scheduler  
- **CRON Expression:** `0 10 * * 1`  
- **Description:** Runs the BigQuery enrichment workflow every Monday at 10 AM.

