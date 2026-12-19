# load.py

from urllib.parse import quote_plus 
import pandas as pd
from sqlalchemy import create_engine, text
from config import DB_CONFIG
import logging

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_engine():
    password = quote_plus(DB_CONFIG['password'])  # encodes @ safely
    url = (
        f"mysql+pymysql://{DB_CONFIG['user']}:{password}"
        f"@{DB_CONFIG['host']}/{DB_CONFIG['database']}"
    )
    return create_engine(url)

def load(df: pd.DataFrame):
    engine = get_engine()

    # Convert temp_category (Categorical) to string for MySQL
    df["temp_category"] = df["temp_category"].astype(str)

    with engine.begin() as conn:
        # Create table if it doesn't exist
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS weather_readings (
                id            INT AUTO_INCREMENT PRIMARY KEY,
                city          VARCHAR(100),
                timestamp     DATETIME,
                temperature   FLOAT,
                humidity      FLOAT,
                wind_speed    FLOAT,
                precipitation FLOAT,
                temp_category VARCHAR(20),
                date          DATE,
                hour          INT,
                month         INT,
                loaded_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY unique_record (city, timestamp)
            )
        """))

    # Insert — ignore duplicates on re-run
    df.to_sql(
        name="weather_readings",
        con=engine,
        if_exists="append",
        index=False,
        method="multi"
    )

    logging.info(f"Loaded {len(df)} records into weather_readings.")
    print(f"Loaded {len(df)} records to MySQL.")

if __name__ == "__main__":
    from extract import extract_all_cities
    from transform import transform
    raw = extract_all_cities()
    clean = transform(raw)
    load(clean)