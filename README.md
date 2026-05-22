ETL Pipeline Project
An end-to-end ETL pipeline that extracts open healthcare data, transforms and validates it using Python, stores the processed output in Parquet format, and loads it into Google BigQuery for analytics and reporting.
Overview
This project demonstrates a production-style ETL workflow built with Python. It includes data extraction, cleaning, transformation, validation, logging, monitoring, and loading into cloud-based analytics infrastructure.
The pipeline is designed to be modular, maintainable, and scalable, making it suitable for data engineering practice and portfolio presentation.
Architecture
The pipeline follows this flow:
1.	Extract raw CSV data from the source
2.	Transform the data through cleaning and feature engineering
3.	Validate data quality and schema consistency
4.	Store processed data in Parquet format
5.	Load the final dataset into Google BigQuery
6.	Analyze results using SQL queries
Architecture Diagram
 
Tech Stack
•	Python
•	Pandas
•	NumPy
•	PyArrow
•	Google BigQuery
•	SQL
•	Docker
•	Logging & Monitoring
Project Structure
bash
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
Features
•	Modular ETL pipeline design
•	CSV data ingestion
•	Data cleaning and transformation
•	Validation checks for data quality
•	Conversion to Parquet format
•	BigQuery data loading
•	SQL-based analysis
•	Logging and monitoring support
•	Dockerized environment for reproducibility
Installation
1. Clone the repository
bash
git clone <your-repository-url>
cd Etl-Pipeline-Project
2. Create and activate a virtual environment
bash
python -m venv venv
source venv/bin/activate
For Windows:
bash
venv\Scripts\activate
3. Install dependencies
bash
pip install -r requirements.txt
Usage
Run the ETL pipeline with:
bash
python src/pipeline.py
Docker Usage
To build and run the project using Docker:
bash
docker-compose up --build
Data Workflow
•	Raw source files are placed in the data/raw/ directory
•	Processed datasets are saved in data/processed/
•	Final output files are stored in data/output/
•	Logs are written to the logs/ directory
•	SQL queries for analysis are available in sql/sql/analysis_queries.sql
BigQuery Integration
This project supports loading processed data into Google BigQuery for cloud-based analytics.
Before running the load process, ensure:
•	Google Cloud credentials are properly configured
•	BigQuery API is enabled
•	Target dataset and table exist or are created by the pipeline
Logging and Monitoring
The pipeline includes logging and monitoring components to help track execution, troubleshoot failures, and observe processing behavior.
Log files include:
•	logs/app.log
•	logs/pipeline.log
Example Use Cases
•	Building a portfolio-ready data engineering project
•	Practicing ETL workflow design
•	Learning Parquet-based storage optimization
•	Integrating Python pipelines with BigQuery
•	Running analytics with SQL on transformed datasets
Future Improvements
•	Add unit and integration tests
•	Implement orchestration with Apache Airflow
•	Add CI/CD pipeline support
•	Introduce schema evolution handling
•	Add support for multiple data sources
•	Improve monitoring with alerting dashboards

