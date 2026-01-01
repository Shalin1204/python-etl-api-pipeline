# Data Engineering ETL Pipeline (API → CSV → Database)

##  Overview
This project demonstrates a Python-based ETL (Extract, Transform, Load) pipeline that fetches user data from a REST API, cleans and transforms it, stores processed data as CSV files, and loads it into a relational database with proper logging and error handling.

---

## Project Architecture
API (JSON)
→
Extract (Python + Requests)
→
Transform (Pandas)
→
Processed CSV
→
SQLite Database

---

## Tech Stack
- Python 3.12
- Pandas
- Requests
- SQLite
- Logging

##  How to Run the Project 

1️⃣ Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

2️⃣ Install dependencies
```bash
Copy code
pip install -r requirements.txt
```

3️⃣ Run the pipeline
```bash
Copy code
python src/main.py
```

---

### Output
```bash
data/processed/users_clean.csv – cleaned user data

users.db – SQLite database with users table

logs/pipeline.log – pipeline execution logs
```
---

### Features

REST API data ingestion

Data cleaning & transformation

CSV-based staging layer

Database loading

Structured logging

Modular and scalable codebase

