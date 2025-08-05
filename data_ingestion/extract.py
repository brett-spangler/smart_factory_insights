import os
import csv
import uuid
import random
import pandas as pd
from faker import Faker
from datetime import datetime
from config import DATA_DIR, CSV_PATH, NUM_RECORDS, logger

faker = Faker()

# Ensure folder exists
os.makedirs(DATA_DIR, exist_ok=True)

MACHINE_IDS = [f"M_{i:03d}" for i in range(1, 11)]
STATUS_OPTIONS = ["RUNNING", "STOPPED", "MAINTENANCE", "ERROR"]

def generate_event():
    """Generate a synthetic sensor data event."""
    temperature = round(random.uniform(20.0, 100.0), 2)
    status = random.choice(STATUS_OPTIONS)

    # Intelligent error generation
    error_code = None
    if status == "ERROR":
        if temperature > 80.0:
            error_code = "OVERHEAT"
        elif temperature < 25.0:
            error_code = "LOW_TEMP"
        else:
            error_code = "SYS_FAIL"
    elif status == "MAINTENANCE":
        error_code = random.choice(["CALIBRATION", "PART_REPLACEMENT", None])
    else:
        error_code = None  # Running or stopped usually don't throw codes

    return {
        "event_id": str(uuid.uuid4()),
        "timestamp": faker.date_time_between(start_date="-2d", end_date="now").isoformat(),
        "machine_id": random.choice(MACHINE_IDS),
        "temperature": temperature,
        "status": status,
        "error_code": error_code
    }

def write_to_csv(filename=CSV_PATH):
    """Generates synthetic sensor data and writes it to a CSV file."""
    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "event_id", "timestamp", "machine_id", "temperature", "status", "error_code"
        ])
        writer.writeheader()
        for _ in range(NUM_RECORDS):
            writer.writerow(generate_event())

def generate_data():
    """Generate synthetic sensor data and write to CSV file. Room for expansion."""
    write_to_csv()

def preview_data(preview_file=CSV_PATH):
    # Load the generated CSV
    df = pd.read_csv(preview_file)

    # Show top 5 rows
    logger.info(df.head())

    # Optional: Get a quick summary
    logger.info("\nSummary:")
    logger.info(df.describe(include='all'))

    # Check for missing values
    logger.info("\nMissing values per column:")
    logger.info(df.isnull().sum())


if __name__ == "__main__":
    logger.info("🚀 Generating sensor data...")
    generate_data()
    
    logger.info("🔍 Previewing sensor data summary...")
    preview_data()