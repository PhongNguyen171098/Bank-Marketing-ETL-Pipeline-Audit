# 🚀 Project 3: Automated Marketing Pipeline & Data Quality Audit
**Building a Reliable ETL Pipeline with Automated DQ Monitoring for Telemarketing Campaigns.**

---

## 📌 1. Project Context
Marketing departments often struggle with "dirty" lead data, resulting in wasted budget and skewed conversion metrics. This project implements an end-to-end automated pipeline for a **Bank Marketing** dataset. The focus is to proactively identify and isolate data anomalies (Audit) before they reach the BI dashboards, ensuring 100% data reliability for decision-making.

## 📊 2. Dataset: Bank Marketing (Kaggle)
* **Source:** [Bank Marketing Dataset](https://www.kaggle.com/datasets/janiobachmann/bank-marketing-dataset)
* **Scope:** 11,000+ records of phone-based marketing campaigns.
* **Key Challenges:** Handling missing categorical values, out-of-range numerical data (Age), and class imbalance.

---

## 🛠 3. Key Implementation Steps

### A. Python-Driven ETL Pipeline
Developed a robust Python script using **Pandas** to automate the extraction, transformation, and loading process.
* **Automated Cleaning:** Standardized job titles, marital status, and handled null values using business-logic imputation.
* **Outlier Mitigation:** Identified and capped extreme values in financial balance and campaign duration to prevent skewed analysis.

### B. Automated Data Quality (DQ) Audit
Integrated a "Gatekeeper" module within the pipeline to log data health metrics:
* **Rule-Based Validation:** Enforced age constraints (18-100) and mandatory field checks.
* **Audit Logging:** Automatically generates a `dq_audit_log.csv` for every run, tracking the number of failed records and the reasons for exclusion.

### C. Conversion Rate Optimization (CRO) Analysis
Leveraged cleaned data to identify high-performing customer segments:
* **Demographic Insight:** Analyzed conversion rates by job type and education level.
* **Strategic Outcome:** Identified that students and retirees have a 15% higher conversion rate, allowing for targeted budget reallocation.

---

## 🏗 4. Pipeline Architecture & Flow
The system follows a modern Data Engineering workflow:

1.  **Ingestion:** Loading raw CSV lead data.
2.  **Validation (The Audit Layer):** Scanning for logic errors and missing PII.
3.  **Transformation:** Normalizing data for SQL-based analytical tools (Dremio/PostgreSQL).
4.  **Reporting:** Outputting clean datasets and Quality Dashboards.



---

## 📂 5. Project Directory
* `etl_pipeline.py`: The core Python engine for data cleaning and automation.
* `marketing_insights.sql`: Advanced SQL queries for conversion and demographic analysis.
* `dq_audit_log.csv`: An example output of the automated quality audit system.

---
**Author:** Phong Nguyen  
**Role:** Data Governance Specialist / Data Analyst