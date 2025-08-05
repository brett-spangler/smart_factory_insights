from sqlalchemy import create_engine, inspect
import os
from config import DB_PATH

# Create engine and inspector
engine = create_engine(f"sqlite:///{DB_PATH}")
inspector = inspect(engine)

# List all tables
tables = inspector.get_table_names()
print("Tables in database:")
for table in tables:
    print(f" - {table}")

# If sensor_data exists, print its columns
if "sensor_data" in tables:
    columns = inspector.get_columns("sensor_data")
    print("\n Columns in 'sensor_data':")
    for col in columns:
        print(f" - {col['name']} ({col['type']})")
else:
    print("\n 'sensor_data' table not found in the database.")

print("\n Views:")
for view in inspector.get_view_names():
    print(f" - {view}")