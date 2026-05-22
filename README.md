#  ETL Pipeline Project (CSV → Parquet → BigQuery)

## Overview
This project implements an end-to-end ETL pipeline that extracts open healthcare data, cleans and transforms it using Python, stores it in Parquet format, and loads it into Google BigQuery for analysis.

## Architecture Diagram

![ETL Architecture](images/architecture_diagram.png)

---

## Architecture

CSV Data  
→ Extract (Python)  
→ Transform (Data Cleaning + Feature Engineering)  
→ Load to Parquet  
→ Load to BigQuery  
→ SQL Analysis

---

##  Tech Stack
- Python
- Pandas
- NumPy
- PyArrow
- Google BigQuery
- SQL
- Logging

---

##  Project Structure

etl-project/
│
├── data/
│ ├── raw/
│ └── processed/
│
├── src/
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ └── pipeline.py
│
├── sql/
│ └── analysis_queries.sql
│
├── logs/
│ └── pipeline.log
│
├── requirements.txt
└── README.md


```bash
pip install -r requirements.txt