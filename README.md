# YouTube-Statistics ETL Pipeline

## Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline for processing YouTube channel statistics data.

The pipeline extracts raw data from CSV files, applies data cleaning and feature engineering transformations, validates data quality using Pandera schemas, and loads the processed dataset into CSV or Parquet format.

The project demonstrates core Data Engineering concepts including:

* ETL pipeline design
* Data cleaning and transformation
* Schema validation
* Logging
* Automated testing with Pytest
* Configuration management
* Multi-format data loading

---

## Project Architecture

Raw CSV Data
↓
Extract
↓
Transform
↓
Validate
↓
Load
↓
Processed CSV / Parquet

---

## Features

### Extract

* Reads raw CSV files
* Handles file-not-found errors
* Logs extraction events

### Transform

* Standardizes column names
* Cleans categorical values
* Converts data types
* Removes duplicates
* Handles missing values
* Creates derived features:

  * channel_age
  * views_per_subscriber
* Creates a proper datetime column

### Validate

Data quality checks are enforced using Pandera.

Validation rules include:

* subscribers > 0
* video_views >= 0
* created_date is not null
* channel_age >= 0

### Load

Supports exporting data to:

* CSV
* Parquet

---

## Technologies Used

* Python
* Pandas
* Pandera
* PyYAML
* Pytest
* PyArrow

---

## Installation

Clone the repository:

git clone <https://github.com/Ema-Saad/youtube-etl-pipeline>

cd youtube-etl-pipeline

Install dependencies:

pip install -r requirements.txt

---

## Configuration

Update config.yaml:

input_path: data/raw/youtube_statistics.csv

output_path: data/processed/clean_data.parquet

---

## Running the Pipeline

python src/main.py

---

## Running Tests

pytest

---

## Example Output Features

The transformed dataset contains engineered features such as:

* channel_age
* views_per_subscriber
* created_date

These features support downstream analytics and reporting workflows.

---

## Future Improvements

* Load data into PostgreSQL
* Add GitHub Actions CI/CD
* Add Docker support
* Add data quality reporting
* Schedule pipeline execution with Apache Airflow or Prefect
