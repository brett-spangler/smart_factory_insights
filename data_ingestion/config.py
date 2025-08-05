import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

# Central paths
CSV_PATH = os.path.join(DATA_DIR, "sensor_data.csv")
DB_PATH = os.path.join(DATA_DIR, "factory.db")

# Constants
NUM_RECORDS = 1000

# Optional logging setup
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)