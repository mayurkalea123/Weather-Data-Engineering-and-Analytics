# pipeline.py

import schedule
import time
import logging
from extract import extract_all_cities
from transform import transform
from load import load

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    print("\n--- Pipeline started ---")
    logging.info("Pipeline run started.")
    try:
        raw   = extract_all_cities()
        clean = transform(raw)
        load(clean)
        logging.info("Pipeline run completed successfully.")
        print("--- Pipeline complete ---\n")
    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print(f"ERROR: {e}")

# Run once immediately
run_pipeline()

# Then schedule every 6 hours
schedule.every(6).hours.do(run_pipeline)

print("Scheduler running. Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(60)