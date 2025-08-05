from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import pandas as pd
import os
from config import DB_PATH, CSV_PATH as DATA_PATH, logger

Base = declarative_base()
class SensorData(Base):
    __tablename__ = 'sensor_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(String)
    timestamp = Column(DateTime)
    machine_id = Column(String)
    temperature = Column(Float)
    status = Column(String)
    error_code = Column(String)  # Keep as String to allow NaNs and codes like "E102"

def sanitize_error_code(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def load_sensor_data():

    # Ensure data folder exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    # Connect to DB
    engine = create_engine(f"sqlite:///{DB_PATH}")
    Session = sessionmaker(bind=engine)
    session = Session()

    # Drop existing records
    session.query(SensorData).delete()
    session.commit()

    # Load and transform CSV
    df = pd.read_csv(DATA_PATH)
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    for _, row in df.iterrows():
        entry = SensorData(
            event_id=row['event_id'],
            timestamp=row['timestamp'],
            machine_id=row['machine_id'],
            temperature=row['temperature'],
            status=row['status'],
            error_code=sanitize_error_code(row['error_code'])
        )
        session.add(entry)

    session.commit()
    session.close()
    logger.info("✅ Sensor data loaded successfully.")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    engine = create_engine(f"sqlite:///{DB_PATH}")
    Base.metadata.create_all(engine)
    logger.info("🗄️ Database schema initialized.")

if __name__ == "__main__":
    init_db()
    load_sensor_data()