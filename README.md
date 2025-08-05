# Smart Factory Insights

A portable, repo-contained dbt project for transforming your factory sensor data.

## Project Structure

```
.
├── README.md
├── requirements.txt
├── data/
│   ├── factory.db
│   └── sensor_data.csv
├── data_ingestion/
│   ├── config.py
│   ├── extract.py
│   └── load.py
├── dbt/
│   ├── profiles.yml
│   ├── macros/
│   ├── models/
│   │   ├── marts/
│   │   └── staging/
│   ├── snapshots/
├── frontend_dashboard/
├── observability/
├── orchestration/
├── tests/
└── warehouse/
```

## Getting Started

### 1. Clone the Repository

```sh
git clone <repo-url>
cd smart_factory_insights
```

### 2. Set Up a Virtual Environment
```sh
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
#### (Skip if using projects venv.)
```sh
pip install -r requirements.txt
```

### 4. Set DBT Profile Location
Before running dbt commands, set the `DBT_PROFILES_DIR` environment variable so dbt uses the bundled `profiles.yml`:

**On Windows (cmd):**
```cmd
set DBT_PROFILES_DIR=%cd%\dbt
```

**On Windows (PowerShell):**
```powershell
$env:DBT_PROFILES_DIR="$PWD\dbt"
```

**On macOS/Linux:**
```sh
export DBT_PROFILES_DIR=$(pwd)/dbt
```

### 5. Run DBT

```sh
dbt debug
dbt run
dbt test
```

## Data Ingestion

The `data_ingestion` folder contains scripts for extracting and loading sensor data into the local SQLite database.

## Database

- The SQLite database is stored at `data/factory.db`.
- The dbt profile is configured in `dbt/profiles.yml`.

## Project Purpose

This project provides an end-to-end pipeline for ingesting, transforming, and analyzing factory sensor data using dbt and SQLite, with a focus