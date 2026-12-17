# Healthcare Claims Data Pipeline

A small project that takes messy healthcare claims data, checks its quality, cleans it, stores it in a database and analyzes it with SQL. All data is synthetic (fake), so no real patient information is used.

## Tools
Python, Pandas, SQL (SQLite), pytest, Git

## What each file does
- `generate_data.py` creates fake claims and eligibility data with deliberate errors
- `clean_validate.py` finds the errors, cleans the data and saves it to a database
- `queries.sql` and `run_queries.py` run SQL queries on the clean data
- `test_clean_validate.py` tests the cleaning and checking code

## Data problems it checks for
- Duplicate claims
- Missing or negative claim amounts
- Missing diagnosis codes
- Invalid dates

## How to run
    pip install -r requirements.txt
    python generate_data.py
    python clean_validate.py
    python run_queries.py
    pytest

## Ideas for later
Move the processing to PySpark, load the data into Snowflake and store files in AWS S3.