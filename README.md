# ETL Pipeline Project

An end-to-end ETL pipeline that extracts open healthcare data, transforms and validates it using Python, stores the processed output in Parquet format, and loads it into Google BigQuery for analytics and reporting.

## Overview

This project demonstrates a production-style ETL workflow built with Python. It includes data extraction, cleaning, transformation, validation, logging, monitoring, and loading into cloud-based analytics infrastructure.

The pipeline is designed to be modular, maintainable, and scalable, making it suitable for data engineering practice and portfolio presentation.

## Architecture

The pipeline follows this flow:

1. Extract raw CSV data from the source
2. Transform the data through cleaning and feature engineering
3. Validate data quality and schema consistency
4. Store processed data in Parquet format
5. Load the final dataset into Google BigQuery
6. Analyze results using SQL queries

## Architecture Diagram

![ETL Architecture](images/architecture_diagram.png)

## Tech Stack

- Python
- Pandas
- NumPy
- PyArrow
- Google BigQuery
- SQL
- Docker
- Logging & Monitoring

## Project Structure

```bash
Etl-Pipeline-Project/
├── data/
│   ├── raw/
│   ├── processed/
│   └── output/
├── images/
│   └── architecture_diagram.png
├── logs/
│   ├── app.log
│   └── pipeline.log
├── sql/
│   └── sql/
│       └── analysis_queries.sql
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── pipeline.py
│   ├── logger.py
│   └── monitor.py
├── venv/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── requirements.txt
└── README.md